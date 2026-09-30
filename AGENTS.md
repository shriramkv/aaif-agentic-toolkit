# AGENTS.md

Guidance for AI coding agents working in this repository.

## What this repo is
A hub that indexes the AAIF Agentic Toolkit. It holds no tool code. The tools live in their own repositories under github.com/shriramkv.

## Rules
- The single source of truth is `catalog.json`. Never hand-edit the generated sections of `README.md` (between the `<!-- ...:START -->` and `<!-- ...:END -->` markers).
- After changing `catalog.json`, run `python scripts/build_readme.py` and commit both files together.
- Every tool entry must use an existing `project` id and `stage` name from `catalog.json`.
- Keep `scripts/` standard-library only, Python 3.9+.
- Run `python -m unittest discover -s tests` before committing.
- Do not use em dashes in prose.
