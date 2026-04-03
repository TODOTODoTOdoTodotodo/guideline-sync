# Guideline Sync

This repository stores a shared global `AGENTS.md` file and the `global-agents-sync` skill used to copy that global guidance into repository-local `AGENTS.md` files.

## Files

- `AGENTS.md`: Shared global instruction source.
- `skills/global-agents-sync`: Skill definition, agent metadata, and sync script.

## Usage

Copy the skill into your Codex skills directory or manage it from this repository directly.

```bash
python3 skills/global-agents-sync/scripts/sync_global_agents.py \
  --global-file /path/to/guideline-sync/AGENTS.md \
  --repo /path/to/repository
```

Preview without writing:

```bash
python3 skills/global-agents-sync/scripts/sync_global_agents.py \
  --global-file /path/to/guideline-sync/AGENTS.md \
  --repo /path/to/repository \
  --dry-run
```
