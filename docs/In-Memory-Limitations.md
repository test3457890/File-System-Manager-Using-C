# In-Memory Limitations and Expected Behaviors

This document explains how the standalone C11 implementation in [`src/file_manager.c`](../src/file_manager.c) behaves, what it intentionally does **not** do, and how to verify edge cases safely without touching host files.

The original coursework files under `File System Manager Using C/CS315 Proj/` are preserved unchanged for historical reference. They are separate from the standalone C11 implementation.

## 1. Volatile RAM-only storage

- Every virtual file and directory lives exclusively in heap-allocated `Node` structs (`calloc` / `free`).
- No `fopen`, `open`, `mkdir`, `unlink`, or `rename` system calls are used anywhere in `src/file_manager.c`.
- Exiting with `quit`, `exit`, or EOF releases the entire tree with `free_tree(root)` and discards all session state.
- There is no save/load, snapshot, or journaling format in this phase.

## 2. Files are metadata-only entries

- A virtual file (`directory == 0`) stores only its `name`, `parent`, and sibling `next` pointer.
- It holds no byte contents, permissions, timestamps, or host filesystem links.
- Attempting to traverse through a virtual file (for example `mkdir file/../other`, `cd file/..`, or `rm file/`) fails because `lookup` requires every intermediate component and any trailing-slash target to be a directory.

## 3. Name and path rules

| Rule | Limit / Behavior | Example |
| --- | --- | --- |
| Maximum name length | `NAME_MAX_LEN = 63` bytes | `mkdir` with 63 chars succeeds; 64 chars fails |
| Maximum input line | `LINE_MAX_LEN = 1024` bytes (including newline/NUL) | Longer lines drain to `\n` and print `Error: command too long` |
| Forbidden characters | `/`, `\`, spaces/tabs (whitespace splits args), ASCII control chars (`< 32`) | `rename a b/c` and `rename a b\c` fail |
| Reserved names | `.` and `..` cannot be created or used as a rename target | `touch .` fails |
| Duplicate siblings | Two direct children of the same parent cannot share a name | `mkdir alpha` twice fails; `mv a /b` fails if `/b/a` exists |
| Root protection | `/` cannot be removed, renamed, or moved; `..` at root stays at `/` | `rm /` fails; `cd /..` keeps `pwd` at `/` |

## 4. `ls` vs. `tree`

Both `ls [path]` and `tree [path]` currently call the same recursive `tree(n, 0)` helper, so `ls` displays descendants recursively rather than only immediate children.

## 5. Deletion, `cwd`, and cycle prevention

- `rm` deletes files and **empty** directories only. Removing a nonempty directory fails with `Error: not found, root, or nonempty directory`.
- If `cwd` itself is an empty directory and the user runs `rm .`, `remove_entry` moves `cwd` up to `n->parent` before freeing `n`, preventing a dangling `cwd` pointer.
- `mv <src> <dest>` walks `dest->parent` upward to reject moves into `src` itself or any descendant (`mv a a/b/c`), preventing cycles in the tree.

## 6. Reproducible example (zero host writes)

```text
fs> mkdir projects
Directory created
fs> cd projects
fs> touch readme.txt
File created
fs> mkdir sub
Directory created
fs> cd sub
fs> rm .
Removed
fs> pwd
/projects
fs> tree /
projects/
  readme.txt
fs> quit
```

Run the regression suite in an isolated empty directory under AddressSanitizer and LeakSanitizer:

```sh
cc -std=c11 -Wall -Wextra -Werror -pedantic -fsanitize=address,undefined -fno-omit-frame-pointer -g -o file_manager src/file_manager.c
ASAN_OPTIONS=detect_leaks=1 python3 tests/cli.py ./file_manager
```
