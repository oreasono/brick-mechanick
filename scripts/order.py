#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compare every part and colour of a design with UniMake's factory catalogue. Read-only: nothing is ordered.

    python3 scripts/order.py work/toll-gate
    python3 scripts/order.py work/toll-gate --ignore-colour

Colours have to match unless you pass --ignore-colour: then the right part in any colour counts.
The switch changes the summary. order.csv is the same either way and keeps every colour.

Needs a UniMake key in the environment variable UNIMAKE_MCP_KEY. In a terminal it can also be typed at a hidden prompt.
An agent that is already connected to UniMake's MCP server needs no key here: call search_parts with
{"query": "", "factory_only": true, "limit": 100, "offset": 0}, save each page as JSON, and pass the files with --pages, in any order.

Writes order.csv with one status per part and colour:
    match         the factory makes this part in this colour
    other_colour  the factory makes this part, in the colours listed
    not_listed    not in the catalogue: choose another part, or design it as a 3D-printed one
    printed       a 3D-printed part, ordered from its STL file
"""
import argparse
import csv
import getpass
import json
import os
import sys
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

ADDRESS = "https://studio.unimake.ai/agent-mcp"


class Studio:
    """Just enough of the MCP protocol to read the catalogue."""
    def __init__(self, key):
        self.headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                        "Authorization": f"Bearer {key}"}
        self.count = 0
        start = self.ask("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                        "clientInfo": {"name": "brick-mechanick", "version": "1.0"}})
        self.headers["MCP-Protocol-Version"] = start["protocolVersion"]
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})

    def send(self, message):
        request = urllib.request.Request(ADDRESS, json.dumps(message).encode(), self.headers)
        with urllib.request.urlopen(request, timeout=60) as reply:
            if reply.headers.get("Mcp-Session-Id"):
                self.headers["Mcp-Session-Id"] = reply.headers["Mcp-Session-Id"]
            return reply.headers.get("Content-Type", ""), reply.read().decode()

    def ask(self, method, params):
        self.count += 1
        kind, text = self.send({"jsonrpc": "2.0", "id": self.count, "method": method, "params": params})
        rows = [line[5:] for line in text.splitlines() if line.startswith("data:")] if "event-stream" in kind else [text]
        for row in rows:
            answer = json.loads(row) if row.strip().startswith("{") else {}
            if answer.get("id") == self.count:
                if "error" in answer:
                    raise RuntimeError(str(answer["error"])[:300])
                return answer["result"]
        raise RuntimeError(f"UniMake sent no answer to {method}")

    def page(self, offset):
        result = self.ask("tools/call", {"name": "invoke_tool", "arguments": {"name": "search_parts", "wait": True, "arguments": {
            "query": "", "factory_only": True, "limit": 100, "offset": offset}}})
        body = result.get("structuredContent") or json.loads(next(c["text"] for c in result["content"] if c["type"] == "text"))
        if result.get("isError"):
            raise RuntimeError(str(body)[:300])
        return body.get("result", body)

    def pages(self):
        offset = 0
        while offset is not None:
            page = self.page(offset)
            yield page
            offset = page.get("next_offset")


def catalogue(pages):
    """Every name a part goes by -> {catalogue number: colours}. Takes the pages in any order, stops if one is missing."""
    names, seen, total = defaultdict(dict), set(), None
    more = None
    for page in sorted(pages, key=lambda p: p.get("next_offset") or float("inf")):
        total = page["total"] if total is None else total
        if page["total"] != total or page.get("offset", len(seen)) != len(seen) or more is False:
            raise ValueError("These catalogue pages do not belong together. Save them again, all from one query")
        for row in page["parts"]:
            number, colours = str(row["part_id"]), {int(c) for c in row.get("color_codes") or []}
            if number.lower() in seen:
                raise ValueError(f"Duplicate catalogue number {number}")
            seen.add(number.lower())
            for name in (number, *map(str, row.get("alias_ids") or [])):
                names[name.lower()][number] = colours
        if "next_offset" in page:
            more = page["next_offset"] is not None
            if more and (not page["parts"] or page["next_offset"] != len(seen) or len(seen) >= total):
                raise ValueError("Missing or repeated catalogue page")
        else:
            more = None
    if not seen or len(seen) != total or more:
        raise ValueError(f"The catalogue is incomplete: {len(seen)} of {total} parts. Pass every page")
    return names


def compare(bom, names, printed=()):
    rows = []
    for (number, colour), n in sorted(bom.items()):
        if number in printed:
            rows.append([number, "3D-printed part", colour, n, "printed", "", ""])
            continue
        found = names.get(number.lower(), {})
        exact = [k for k, colours in found.items() if colour in colours]
        status = "match" if exact else "other_colour" if found else "not_listed"
        rows.append([number, brick.part_name(number), colour, n, status, " ".join(exact or found),
                     "" if exact else " ".join(map(str, sorted(set().union(*found.values()))))])
    return rows


def inventory_delta(previous, revised):
    """Count reusable, additional and leftover pieces by exact part number and colour."""
    old, new = Counter(previous), Counter(revised)
    if any(type(n) is not int or n < 0 for counts in (old, new) for n in counts.values()):
        raise ValueError("Part quantities must be non-negative integers")
    return {"reuse_max": old & new, "additional": new - old, "unused": old - new}


def coverage(rows):
    """Count original design numbers once, even with multiple colours or factory aliases."""
    listed, numbers = set(), set()
    found = total = printed = 0
    for number, _, _, quantity, status, _, _ in rows:
        if status == "printed":
            printed += quantity
            continue
        total += quantity
        numbers.add(number.lower())
        if status in ("match", "other_colour"):
            found += quantity
            listed.add(number.lower())
    return {"listed_pieces": found, "total_pieces": total, "listed_numbers": len(listed),
            "total_numbers": len(numbers), "printed_pieces": printed}


def summary(rows, ignore_colour=False):
    pieces = Counter()
    for row in rows:
        pieces[row[4]] += row[3]
    if not ignore_colour:
        lines = ["Checked by part number and colour",
                 ", ".join(f"{s}: {pieces[s]} parts" for s in ("match", "other_colour", "not_listed", "printed") if pieces[s] or s == "match")]
        for row in [r for r in rows if r[4] not in ("match", "printed")][:20]:
            lines.append(f"  {row[3]} x {row[0]} {row[1]}, colour {row[2]}: {row[4]}" + (f", available in {row[6]}" if row[6] else ""))
        return "\n".join(lines)
    counts = coverage(rows)
    lines = ["Checked by part number, in any colour"]
    for unit in ("pieces", "numbers"):
        found, total = counts["listed_" + unit], counts["total_" + unit]
        ratio = f"{found / total:.1%}" if total else "n/a"
        label = "Pieces" if unit == "pieces" else "Distinct part numbers"
        lines.append(f"{label}: {found}/{total} ({ratio})")
    if pieces["other_colour"]:
        lines.append(f"Only in another colour: {pieces['other_colour']} pieces, see other_colour in the CSV")
    if pieces["printed"]:
        lines.append(f"3D-printed parts: {pieces['printed']}")
    missing = Counter()
    for number, _, _, quantity, status, _, _ in rows:
        if status == "not_listed":
            missing[number.lower()] += quantity
    for number, n in missing.most_common(20):
        lines.append(f"  {n} x {number} not listed")
    if len(missing) > 20:
        lines.append(f"  {len(missing) - 20} more unlisted numbers in the CSV")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", help="folder with model.mpd, or a library module's name")
    ap.add_argument("--pages", type=Path, nargs="+", help="saved catalogue pages, instead of asking UniMake")
    ap.add_argument("--out", type=Path, help="result (default: order.csv next to the model)")
    ap.add_argument("--ignore-colour", "--ignore-color", action="store_true",
                    help="the right part in any colour counts (default: the colour has to match too)")
    a = ap.parse_args()
    source = brick.source_folder(a.model)
    model = brick.load(source)
    bom = model.bom()
    if a.pages:
        pages = [json.loads(p.read_text(encoding="utf-8-sig")) for p in a.pages]
    else:
        key = os.environ.get("UNIMAKE_MCP_KEY") or (getpass.getpass("UniMake key (hidden): ") if sys.stdin.isatty() else "")
        if not key.strip():
            sys.exit("Set UNIMAKE_MCP_KEY, or save the catalogue through your UniMake connection and pass --pages. Never put the key in a file here")
        pages = Studio(key.strip()).pages()
    rows = compare(bom, catalogue(pages), model.printed_parts)
    out = a.out or (source if source.is_dir() else source.parent) / "order.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["part", "name", "colour_id", "quantity", "status", "catalogue_number", "colours_available"], *rows])
    print(summary(rows, a.ignore_colour))
    print(out)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except urllib.error.HTTPError as e:
        sys.exit(f"UniMake answered {e.code}. " + ("Check the key" if e.code in (401, 403) else "Try again later"))
    except (OSError, ValueError, KeyError, RuntimeError) as e:
        sys.exit(f"Error: {e}")
