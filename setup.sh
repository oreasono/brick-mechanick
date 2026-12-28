#!/bin/sh
# Install the checking tools into .tools/ inside this folder.
# Nothing is installed system-wide and no shell profile is changed. Delete .tools/ to undo.
#
#   ./setup.sh            tools to build, check and view designs (about 1 GB on disk)
#   ./setup.sh --hub      also the Pybricks tools, to check programs for LEGO hubs
#   ./setup.sh --video    also the tools to take pictures and record video from the motion viewer
#   ./setup.sh --render   also Mitsuba 3, for ray-traced pictures and video
#   ./setup.sh --check    only report what is installed
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tools=${BRICK_TOOLS:-$root/.tools}
nova_url=https://github.com/anteloc/ldraw-nova.git
nova_rev=379be7a4c7b0954a4bc87ac8690ba92dd770630e
mecha_url=https://github.com/anteloc/ldraw-mecha.git
mecha_rev=c09ad90caf4f4cba00b1542eb622de8e580e8498
mujoco=https://github.com/anteloc/ldraw-mujoco/releases/download/v0.5.0/ldraw_mujoco-0.5.0-py3-none-any.whl
uv_version=0.14.0
hub= video= render= check=
for arg in "$@"; do
  case "$arg" in
    --hub) hub=1 ;;
    --video) video=1 ;;
    --render) render=1 ;;
    --check) check=1 ;;
    *) sed -n '2,9p' "$0"; exit 2 ;;
  esac
done

report() {
  ok=0
  line() { if [ -e "$2" ]; then echo "  ready    $1"; else echo "  missing  $1"; [ "$3" = need ] && ok=1; fi; return 0; }
  echo "Tools in $tools"
  line "part library (LDraw)" "$tools/ldraw/parts/3001.dat" need
  line "assembly checks (ldraw-nova)" "$tools/ldraw-nova/ldraw_tools/geometry.py" need
  line "gear checks (ldraw-mecha)" "$tools/ldraw-mecha/ldraw_mechanisms/geometry.py" need
  line "collision and standing checks (ldraw-mujoco)" "$tools/python/bin/ldraw-mujoco" need
  line "hub program checks (Pybricks), optional: ./setup.sh --hub" "$tools/python/bin/mpy-cross-v6" optional
  line "pictures and video (Playwright), optional: ./setup.sh --video" "$tools/python/browser-started" optional
  line "ray-traced pictures (Mitsuba 3), optional: ./setup.sh --render" "$tools/python/renderer-started" optional
  return $ok
}
if [ -n "$check" ]; then report; exit $?; fi

for tool in git curl tar; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Install $tool first, then run ./setup.sh again." >&2; exit 2; }
done
mkdir -p "$tools"
tmp=$(mktemp -d "$tools/setup.XXXXXX")
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

fetch() { # folder, address, version, folders to keep...
  dir=$tools/$1 url=$2 rev=$3 name=$1; shift 3
  [ -d "$dir/.git" ] || git -c init.defaultBranch=main init -q "$dir"
  [ "$(git -C "$dir" rev-parse -q --verify HEAD 2>/dev/null || true)" != "$rev" ] || return 0
  echo "Downloading $name"
  git -C "$dir" remote get-url origin >/dev/null 2>&1 || git -C "$dir" remote add origin "$url"
  git -C "$dir" sparse-checkout set "$@"
  # Only the named folders are downloaded. The LFS settings skip pictures these tools do not need.
  export GIT_LFS_SKIP_SMUDGE=1
  git -C "$dir" fetch -q --depth 1 --filter=blob:none origin "$rev"
  git -C "$dir" -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false checkout -q FETCH_HEAD
}
fetch ldraw-nova "$nova_url" "$nova_rev" ldraw_tools data/offLibShadow data/categories
fetch ldraw-mecha "$mecha_url" "$mecha_rev" ldraw_mechanisms

uv=$(command -v uv || echo "$tools/uv")
if [ ! -x "$uv" ]; then
  case "$(uname -s)-$(uname -m)" in
    Darwin-arm64) platform=aarch64-apple-darwin ;;
    Darwin-x86_64) platform=x86_64-apple-darwin ;;
    Linux-x86_64) platform=x86_64-unknown-linux-gnu ;;
    Linux-aarch64) platform=aarch64-unknown-linux-gnu ;;
    *) echo "Use macOS, Linux, or Windows through WSL2." >&2; exit 2 ;;
  esac
  curl -fsSL --retry 3 "https://github.com/astral-sh/uv/releases/download/$uv_version/uv-$platform.tar.gz" | tar -xz -C "$tmp"
  mv "$tmp/uv-$platform/uv" "$uv"
fi
export UV_CACHE_DIR="${UV_CACHE_DIR:-$tmp/uv-cache}" UV_PYTHON_INSTALL_DIR="$tools/uv-python"
[ -x "$tools/python/bin/python" ] || "$uv" venv -q --python 3.12 "$tools/python"
if [ ! -f "$tools/ldraw/parts/3001.dat" ]; then
  if [ -n "${LDRAW_DIR:-}" ] && [ -f "$LDRAW_DIR/parts/3001.dat" ]; then
    echo "Using the part library in $LDRAW_DIR"
    ln -s "$LDRAW_DIR" "$tools/ldraw"
  else
    echo "Downloading the LDraw part library"
    curl -fsSL --retry 3 -o "$tmp/complete.zip" https://library.ldraw.org/library/updates/complete.zip
    "$tools/python/bin/python" -m zipfile -e "$tmp/complete.zip" "$tmp"
    mv "$tmp/ldraw" "$tools/ldraw"
  fi
fi

install() { "$uv" pip install -q --python "$tools/python/bin/python" "$@"; }
echo "Installing Python packages"
install "$mujoco" pyldraw3==1.7.0 jsonschema==4.26.0 pillow==12.1.0
[ -z "$hub" ] || install pybricks==4.1.1 pybricksdev==2.3.2 mpy-cross-v6==1.1.2
if [ -n "$render" ]; then
  install mitsuba==3.10.0 imageio-ffmpeg
  rm -f "$tools/python/renderer-started"
  if "$tools/python/bin/python" -B -c "import sys; sys.path.insert(0, sys.argv[1]); import render; render.load_mitsuba()" "$root/scripts" 2>/dev/null; then
    touch "$tools/python/renderer-started"
  else
    echo "The ray tracer did not start. On Linux it needs a system library, which an administrator installs:"
    echo "  sudo apt-get install -y libatomic1"
    echo "Then run ./setup.sh --render again. Everything else works without it."
  fi
fi
if [ -n "$video" ]; then
  install playwright imageio-ffmpeg
  # Google Chrome is used when it is there. Otherwise Playwright brings its own browser.
  chrome=
  [ -d "/Applications/Google Chrome.app" ] || command -v google-chrome >/dev/null 2>&1 || chrome=1
  rm -f "$tools/python/browser-started"
  if ! { [ -z "$chrome" ] || "$tools/python/bin/playwright" install chromium; } || ! \
     "$tools/python/bin/python" -B -c "import sys; sys.path.insert(0, sys.argv[1]); import viewer; viewer.Camera().__enter__().__exit__()" "$root/scripts" 2>/dev/null; then
    echo "The browser for pictures and video did not start. On Linux it needs a few system libraries, which an administrator installs:"
    echo "  sudo apt-get install -y libatomic1 && sudo $tools/python/bin/playwright install-deps chromium"
    echo "Then run ./setup.sh --video again. Everything else works without it."
  else
    touch "$tools/python/browser-started"
  fi
fi
echo
report
