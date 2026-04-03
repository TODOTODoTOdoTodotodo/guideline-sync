---
name: global-agents-sync
description: Read a user-managed global instruction file at the start of work, then create or update the current repository's AGENTS.md so it embeds those global rules in a managed block while preserving repo-specific instructions.
---

# Global AGENTS Sync

## Overview

Use this skill when the user wants a single global instruction file to be loaded first and then copied into each repository's `AGENTS.md` so every task starts from the same base context.

## Workflow

1. Read the global instruction file path the user provides before making any repo changes.
2. Inspect the current repository's root `AGENTS.md`. If the repo root is unclear, resolve it with `git rev-parse --show-toplevel` from the working directory.
3. Run `scripts/sync_global_agents.py --global-file <path> --repo <repo-path>` to create or refresh the managed global block in the repo `AGENTS.md`.
4. Re-open the repo `AGENTS.md` and confirm:
- the managed block exists once
- the global content matches the source file
- repo-specific content outside the managed block was preserved
5. If the repository has no `AGENTS.md`, let the script create one and keep the placeholder section for repo-local additions.

## Rules

- Treat the user-provided global instruction file as the source of truth.
- Only manage the block between `<!-- BEGIN GLOBAL AGENTS BLOCK -->` and `<!-- END GLOBAL AGENTS BLOCK -->`.
- Do not rewrite or normalize repo-specific instructions outside the managed block unless the user explicitly asks.
- If the repo already keeps global notes manually, replace that section with the managed block instead of duplicating content.
- Prefer passing the repo path explicitly to the script so behavior is deterministic.

## Commands

- Sync current repo:
  `python3 ~/.codex/skills/global-agents-sync/scripts/sync_global_agents.py --global-file /path/to/global.md --repo /path/to/repo`
- Dry-run preview:
  `python3 ~/.codex/skills/global-agents-sync/scripts/sync_global_agents.py --global-file /path/to/global.md --repo /path/to/repo --dry-run`

## Output Contract

After running the sync, report:

- global source file used
- repo `AGENTS.md` path updated
- whether the file was created or updated
- whether repo-local content existed and was preserved
