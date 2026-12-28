"""Build one ready-to-run ZIP for each supported system from src/file_manager.c.

    python -m pip install --require-hashes -r scripts/package-requirements.txt
    python scripts/package_native.py --version 0.1.0

The pinned Zig compiler targets every system from one machine, and the same input always gives the same
ZIP. Linux programs are fully static. Nothing here signs, uploads or publishes.
"""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "src" / "file_manager.c"
TARGETS = {
    "windows-x64": "x86_64-windows-gnu",
    "windows-arm64": "aarch64-windows-gnu",
    "macos-x64": "x86_64-macos.11.0",
    "macos-arm64": "aarch64-macos.11.0",
    "linux-x64": "x86_64-linux-musl",
    "linux-arm64": "aarch64-linux-musl",
}
NOTE = """File System Manager Using C, version {version}

Open {program} in a terminal and type help to see the commands. The program keeps its files in
memory. It never reads or changes files on your computer, and everything disappears when you quit.

Source and guide: https://github.com/test3457890/File-System-Manager-Using-C
"""


def build(target, version, output):
    program = "file_manager.exe" if target.startswith("windows") else "file_manager"
    with tempfile.TemporaryDirectory() as folder:
        binary = Path(folder) / program
        # Relative source paths and stripping keep this computer's folder names out of the program.
        subprocess.run([sys.executable, "-m", "ziglang", "cc", "-target", TARGETS[target], "-std=c11", "-Wall", "-Wextra",
                        "-Werror", "-pedantic", "-O2", "-s", "-o", str(binary), "src/file_manager.c"],
                       check=True, cwd=ROOT)
        path = output / f"File-System-Manager-{version}-{target}.zip"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, data, mode in ((program, binary.read_bytes(), 0o100755),
                                     ("README.txt", NOTE.format(version=version, program=program).encode(), 0o100644)):
                info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                info.create_system, info.external_attr = 3, mode << 16
                archive.writestr(info, data, zipfile.ZIP_DEFLATED)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    options = parser.parse_args()
    if not re.fullmatch(r"\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?", options.version):
        parser.error("use a version such as 0.1.0")
    options.output.mkdir(parents=True, exist_ok=True)
    lines = []
    for target in TARGETS:
        path = build(target, options.version, options.output)
        lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n")
        print(lines[-1], end="")
    (options.output / "SHA256SUMS").write_text("".join(lines), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
