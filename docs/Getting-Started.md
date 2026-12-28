# Getting started

## Prerequisites

Install GCC or Clang with C11 support. Git is optional if you download the repository as a ZIP.

## Build on Linux or macOS

```sh
cc -std=c11 -Wall -Wextra -pedantic -o file_manager src/file_manager.c
./file_manager
```

## Build on Windows (MinGW)

```powershell
gcc -std=c11 -Wall -Wextra -pedantic -o file_manager.exe src/file_manager.c
.\file_manager.exe
```

Run these commands from the repository root.

## First exercise

```text
help
mkdir school
cd school
touch assignment.txt
pwd
tree
rename assignment.txt project.txt
cd ..
tree
quit
```

All entries disappear when the process exits. No real file is created by `touch`.

## Troubleshooting

- **Compiler not found:** install GCC/Clang and verify it is on your PATH.
- **Missing `fs_lite.h`:** you are compiling the older coursework source; compile `src/file_manager.c` instead.
- **Invalid path:** create parent directories first and use `pwd` to check your current location.
- **Duplicate name:** each directory can have only one child with a given name.
- **Cannot delete directory:** remove its children first.
- **Spaces in names:** the command parser does not currently support quoted names.

## Testing

GitHub Actions builds the program with warnings treated as errors and runs scripted positive and negative smoke tests with sanitizers. See the [workflow](../.github/workflows/c-build.yml).

## Building packages for release

`python scripts/package_native.py --version 0.1.0` builds one ZIP per system, so users need no compiler. Install the pinned compiler first with `python -m pip install --require-hashes -r scripts/package-requirements.txt` on Linux x64. Building twice from the same source gives identical files.

The [package workflow](../.github/workflows/native-packages.yml) runs the command tests on Windows, macOS and Linux, on both x64 and ARM64. Its downloads are unsigned and meant for testing. Before a release:

1. Choose a licence for the repository.
2. Sign and timestamp the Windows programs, and sign and notarize the macOS programs. Rebuild the ZIPs with the signed programs.
3. Create and sign one schema-1 manifest per ZIP with the portfolio updater's tools.
4. Turn on immutable releases, then publish the ZIPs, manifests, signatures and `SHA256SUMS`.
