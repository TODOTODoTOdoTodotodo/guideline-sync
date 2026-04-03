#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

BEGIN_MARKER = "<!-- BEGIN GLOBAL AGENTS BLOCK -->"
END_MARKER = "<!-- END GLOBAL AGENTS BLOCK -->"
REPO_SECTION_HEADER = "## Repo-Specific Instructions"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create or update a managed global instructions block in a repository AGENTS.md file."
    )
    parser.add_argument("--global-file", required=True, help="Path to the shared global instructions file.")
    parser.add_argument(
        "--repo",
        required=True,
        help="Repository path or any path inside the repository. The repo root AGENTS.md will be updated.",
    )
    parser.add_argument(
        "--agents-path",
        help="Optional explicit AGENTS.md path. Overrides the repo-root default.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the would-be file content instead of writing it.",
    )
    return parser.parse_args()


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(f"file not found: {path}")
    except OSError as exc:
        fail(f"failed to read {path}: {exc}")


def resolve_repo_root(repo_arg: str) -> Path:
    candidate = Path(repo_arg).expanduser().resolve()
    if candidate.is_file():
        candidate = candidate.parent
    if not candidate.exists():
        fail(f"repo path does not exist: {candidate}")

    try:
        result = subprocess.run(
            ["git", "-C", str(candidate), "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        )
        return Path(result.stdout.strip()).resolve()
    except subprocess.CalledProcessError:
        return candidate


def build_managed_block(global_file: Path, global_content: str) -> str:
    stripped = global_content.strip()
    lines = [
        BEGIN_MARKER,
        f"<!-- Source: {global_file} -->",
        "",
        "# Global Instructions",
        "",
        stripped,
        "",
        END_MARKER,
    ]
    return "\n".join(lines).rstrip() + "\n"


def merge_content(existing: str, managed_block: str) -> tuple[str, bool]:
    has_begin = BEGIN_MARKER in existing
    has_end = END_MARKER in existing
    if has_begin != has_end:
        fail("AGENTS.md contains only one global block marker; fix the file before syncing")

    if has_begin and has_end:
        start = existing.index(BEGIN_MARKER)
        end = existing.index(END_MARKER, start) + len(END_MARKER)
        before = existing[:start].rstrip()
        after = existing[end:].lstrip()
        pieces = []
        if before:
            pieces.append(before)
        pieces.append(managed_block.strip())
        if after:
            pieces.append(after.rstrip())
        return "\n\n".join(pieces).rstrip() + "\n", True

    existing = existing.strip()
    if not existing:
        content = (
            f"{managed_block.rstrip()}\n\n"
            f"{REPO_SECTION_HEADER}\n\n"
            "Add repository-local instructions below this heading.\n"
        )
        return content, False

    content = f"{managed_block.rstrip()}\n\n{existing}\n"
    return content, False


def main() -> None:
    args = parse_args()
    global_file = Path(args.global_file).expanduser().resolve()
    if not global_file.is_file():
        fail(f"global instruction file not found: {global_file}")

    repo_root = resolve_repo_root(args.repo)
    agents_path = Path(args.agents_path).expanduser().resolve() if args.agents_path else repo_root / "AGENTS.md"

    global_content = read_text(global_file)
    existed_before = agents_path.exists()
    existing_content = agents_path.read_text(encoding="utf-8") if existed_before else ""
    managed_block = build_managed_block(global_file, global_content)
    merged_content, replaced_existing_block = merge_content(existing_content, managed_block)

    if args.dry_run:
        print(merged_content, end="")
        return

    agents_path.parent.mkdir(parents=True, exist_ok=True)
    agents_path.write_text(merged_content, encoding="utf-8")

    action = "updated" if existed_before else "created"
    local_content_preserved = bool(existing_content.strip())
    print(f"global_file={global_file}")
    print(f"repo_root={repo_root}")
    print(f"agents_path={agents_path}")
    print(f"action={action}")
    print(f"replaced_managed_block={'yes' if replaced_existing_block else 'no'}")
    print(f"preserved_repo_local_content={'yes' if local_content_preserved else 'no'}")


if __name__ == "__main__":
    main()
