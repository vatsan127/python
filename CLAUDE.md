# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal Python learning scratchpad, not an application. The goal behind it is Agentic AI
development — Python is the means, so examples should stay on the path toward that.

One file per topic, named `<n>_<topic>.py`, numbered in learning order (see README.md for the
current list). Each file is a standalone, top-to-bottom script of annotated examples that runs on
its own — no packages, no imports between files, no entry point, no dependencies beyond the stdlib,
no tests. A file must not depend on a variable defined in an earlier-numbered file.

Where new material goes:
- extends a topic that already has a file → append to that file, in its existing section order
- a new topic → the next number, and add a row to the README table

Don't duplicate a concept across files.

Personal git identity (`C:\personal_projects`) — never use the Comviva identity here.

## Environment

- venv at `.venv`, CPython 3.14.6 (`.venv/pyvenv.cfg`). Activate before running:
  `.venv\Scripts\Activate.ps1` (PowerShell) or `source .venv/Scripts/activate` (bash).
- Run a file: `python 4_strings.py`. Only `1_basics.py` blocks on `input()` — feed it stdin
  (`echo 5 | python 1_basics.py`) when running non-interactively.
- No requirements file / no third-party packages installed beyond pip.
- After editing, run the file end to end; a broken line mid-file silences everything below it.

## Editing these files

- Scripts are meant to be read as a lesson: comments explaining the concept and expected output are
  the content here, not noise. Keep them when editing.
- When moving code between files, move it verbatim — no renames or cleanup in the same pass.
- Don't silently fix lines unrelated to the change — flag them instead.
