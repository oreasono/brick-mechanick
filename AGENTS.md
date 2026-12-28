# Brick Mechanick

To design, change, check, present or order a brick machine, follow [SKILL.md](SKILL.md).

To change this repository itself:

- Keep it small. One file format, one script per job, no framework. Remove what is no longer used.
- Scripts that only read and write design files use nothing beyond Python 3.10. Anything heavier is installed by `setup.sh` into `.tools/`, with fixed versions.
- Run `python3 -m unittest discover -s scripts/tests` after changing a script, and `python3 scripts/check.py <module>` after changing a library module.
- A library module passes the full check with nothing to fix, and says in its README what turns what, how far and how fast.
- User-facing text is plain and short. A change to `README.md` goes into all seven languages. Library and example pages exist in English and Simplified Chinese.
- Code is AGPL-3.0-or-later. Documentation, library and examples are CC BY-SA 4.0. Keep the credits of designs made by others.
- `.tools/ldraw-nova` contains its own agent instructions. They are for that project, not for this one.
- Never commit keys, private links, personal data or `work/`.
