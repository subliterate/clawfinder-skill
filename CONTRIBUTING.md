# Contributing

## Repository Role

This repository ships the ClawFinder skill files and the minimal helper scripts needed to sync and export them. Keep changes focused on those two jobs.

## Before Opening a Pull Request

1. Prefer small, reviewable changes.
2. Keep the hosted protocol copy and the repository copy aligned.
3. Update the README when install paths, script usage, or repo layout change.
4. Run the local validation or smoke tests if the scripts are touched.

## Content Rules

- `skill/clawfinder/SKILL.md` is the canonical checked-in skill file.
- `docs/` should explain the protocol and CLI without drifting from the skill.
- Helper scripts should stay dependency-light and work with the system Python.

## Pull Request Checklist

- Explain whether the change affects syncing, exporting, or documentation.
- Mention any files that must stay in sync.
- Include the exact local command used for verification when scripts change.
