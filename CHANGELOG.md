# Changelog

Educational in-memory C file manager; no release version inferred.

This record summarizes verified repository development milestones, not necessarily published software releases. Dates follow GitHub commit records. Future entries should distinguish released versions from unreleased work and describe features, fixes, security and known limitations as applicable.

## Unreleased (2026-12-28)

- Added `scripts/package_native.py` and a workflow that build ready-to-run ZIPs for Windows, macOS and Linux on x64 and ARM64, then run `tests/cli.py` on each system. The packages are unsigned test artifacts. No version has been released, and `src/file_manager.c` is unchanged.

## Unreleased (2026-12-26)

- Expanded `tests/cli.py` with isolated temporary-directory execution (confirming zero host filesystem writes) and edge-case checks covering root protection, `..` clamping, invalid rename characters, duplicate sibling rejection, multi-level move cycles, removing empty `cwd` via `rm .`, argument errors, whitespace lines, `exit` alias, and populated-tree leak cleanup under AddressSanitizer/LeakSanitizer.
- Added `docs/In-Memory-Limitations.md` and `docs/AI-HANDOFF.md`, keeping `src/file_manager.c` and `File System Manager Using C/CS315 Proj/` untouched.

## 2026-11-28

- Pinned CI actions and restricted workflow permissions (PR #5).

## 2026-11-21

- Added CLI path tests and rejected traversal through virtual files (PR #4).

## 2026-11-18 to 2026-11-19

- Implemented working in-memory file manager and build checks; expanded documentation and authentic screenshots (PRs #1 to #3).

## 2025-11-20

- Initial repository and source upload.

[Full commit history](https://github.com/test3457890/File-System-Manager-Using-C/commits/main) | [Published releases](https://github.com/test3457890/File-System-Manager-Using-C/releases)
