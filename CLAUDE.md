# CLAUDE.md

This file provides guidance to AI assistants (Claude and others) working with this repository.

## Repository Overview

**Name:** gpt-test
**Owner:** kevinparlee
**Status:** Early-stage / empty repository

This repository currently contains only a placeholder README. No application code, build system, tests, or CI/CD configuration has been added yet.

## Current State

```
gpt-test/
├── README.md       # Minimal placeholder (single heading)
└── CLAUDE.md       # This file
```

## Development Branch Convention

- All Claude-initiated work should be done on branches prefixed with `claude/`
- Branch names follow the pattern: `claude/<description>-<SESSION_ID>`
- Example: `claude/add-claude-documentation-2SKJD`
- Never push directly to `main` or `master` without explicit permission

## Git Workflow

1. Create or switch to the designated feature branch before making changes
2. Make focused, descriptive commits
3. Push using: `git push -u origin <branch-name>`
4. Open a pull request for review before merging

### Commit Message Style

Use clear, imperative commit messages:
```
Add CLAUDE.md with repository documentation
Fix bug in user authentication flow
Refactor database connection pooling
```

## Starting a New Project Here

When this repository gains actual code, update this file with:

- **Language/Runtime** — e.g., Node.js 20, Python 3.12, Go 1.22
- **Framework** — e.g., Express, FastAPI, Gin
- **Package Manager** — e.g., npm, pnpm, pip, go modules
- **Build Commands** — how to build, run, and test
- **Environment Setup** — required env vars, `.env` format
- **Code Style** — linter/formatter configuration and conventions
- **Testing** — test framework and how to run tests
- **CI/CD** — pipeline description and required checks

## Key Conventions for AI Assistants

- Read existing files before modifying them
- Prefer editing existing files over creating new ones
- Do not add unnecessary comments, docstrings, or boilerplate
- Keep changes focused on what was explicitly requested
- Do not push to branches other than the designated development branch
- Confirm before destructive git operations (force push, reset --hard, etc.)
- Check `git status` and `git diff` before committing to verify staged changes
