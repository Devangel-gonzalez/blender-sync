#!/usr/bin/env python3
# ##### BEGIN GPL LICENSE BLOCK #####
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU General Public License as published by
#   the Free Software Foundation, either version 3 of the License, or
#   (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   You should have received a copy of the GNU General Public License
#   along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# ##### END GPL LICENSE BLOCK #####

"""PKG-01 build helper for the True Level fork of replication.

This script builds a local review wheel from the repository source tree. It
does NOT publish to PyPI and does NOT replace the addon's bundled wheel.

The official addon wheel must later be downloaded intact from PyPI after the
maintainer publishes this fork. This local wheel is for review/hash/runtime
checks only.

Why a helper at all, instead of just `python -m build --wheel`?
  * The fork source lives at the repo root (`replication/`) while the project
    metadata lives in `packaging/true-level-replication/`. A staging step is
    required either way to assemble a buildable project tree.
  * The staging copy normalizes `__version__` so source and wheel agree.
  * The actual wheel build is delegated to the standard `python -m build`
    when it is available (`--builder build`, the preferred release path).
  * A dependency-free stdlib builder (`--builder stdlib`) is kept as a
    fallback for environments without pip/build, and is what `--builder auto`
    falls back to. Release builds should use `--builder build`.

Usage, from the repository root:

    python3 tools/build_replication_fork.py --output dist/pkg01
    python3 tools/build_replication_fork.py --builder build --output dist/pkg01

The import package remains `replication`; the distribution name is
`true-level-replication`.
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

DIST_NAME = "true-level-replication"
IMPORT_NAME = "replication"
DEFAULT_VERSION = "0.10.4"
WHEEL_TAG = "py3-none-any"
# Fixed timestamp for reproducible local review builds.
ZIP_DATE_TIME = (2026, 11, 28, 0, 0, 0)


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def sha256_digest(data: bytes) -> str:
    digest = hashlib.sha256(data).digest()
    return "sha256=" + base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def stage_source(root: Path, staging: Path, version: str) -> None:
    source = root / IMPORT_NAME
    packaging = root / "packaging" / DIST_NAME

    if not (source / "__init__.py").exists():
        raise SystemExit(f"Missing source package: {source}")
    if not (source / "net" / "__init__.py").exists():
        raise SystemExit(
            "Missing replication/net/__init__.py. The fork must include the "
            "TCP transport package actually used by the addon."
        )

    shutil.copytree(
        source,
        staging / IMPORT_NAME,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )

    for name in ("pyproject.toml", "README.md", "LICENSE", "NOTICE.md"):
        shutil.copyfile(packaging / name, staging / name)

    # The published fork should carry the same version internally and in
    # METADATA. The repository source may still be at the old version while
    # PKG-01 is under review, so normalize the staging copy here and report it.
    init_path = staging / IMPORT_NAME / "__init__.py"
    init_text = read_text(init_path)
    new_text, count = re.subn(
        r'__version__\s*=\s*["\'][^"\']+["\']',
        f'__version__ = "{version}"',
        init_text,
        count=1,
    )
    if count != 1:
        raise SystemExit("Could not normalize __version__ in staging __init__.py")
    write_text(init_path, new_text)

    source_version = re.search(r'__version__\s*=\s*["\']([^"\']+)["\']', init_text)
    if source_version and source_version.group(1) != version:
        print(
            f"NOTE: source __version__ is {source_version.group(1)!r}; "
            f"staging wheel normalized to {version!r}. Apply the PKG-01 "
            "version patch before publication."
        )


def metadata_text(version: str, readme: str) -> str:
    lines = [
        "Metadata-Version: 2.1",
        f"Name: {DIST_NAME}",
        f"Version: {version}",
        "Summary: True Level: Playblast fork of the replication object replication library",
        "Author-email: True Level: Playblast maintainers",
        "License: GPL-3.0-or-later",
        "Project-URL: Homepage, https://gitlab.com/slumber/replication",
        "Project-URL: Upstream, https://gitlab.com/slumber/replication",
        "Project-URL: Fork, https://github.com/soilent-dev/true-level-playblast",
        "Requires-Python: >=3.7",
        "Requires-Dist: deepdiff==8.1.1",
        "Keywords: blender,replication,multi-user,playblast",
        "Classifier: Development Status :: 4 - Beta",
        "Classifier: Intended Audience :: Developers",
        "Classifier: License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)",
        "Classifier: Programming Language :: Python :: 3",
        "Classifier: Topic :: Software Development :: Libraries :: Python Modules",
        "Description-Content-Type: text/markdown",
        "License-File: LICENSE",
        "License-File: NOTICE.md",
        "",
        readme,
    ]
    return "\n".join(lines)


def wheel_text() -> str:
    return (
        "Wheel-Version: 1.0\n"
        f"Generator: true-level-pkg01 ({DEFAULT_VERSION})\n"
        "Root-Is-Purelib: true\n"
        f"Tag: {WHEEL_TAG}\n"
    )


def entry_points_text() -> str:
    return "[console_scripts]\nreplication-server = replication.server:cli\n"


def collect_files(staging: Path, version: str) -> dict[str, bytes]:
    files: dict[str, bytes] = {}

    for path in sorted((staging / IMPORT_NAME).rglob("*.py")):
        rel = path.relative_to(staging).as_posix()
        files[rel] = path.read_bytes()

    dist_info = f"{DIST_NAME.replace('-', '_')}-{version}.dist-info"
    files[f"{dist_info}/METADATA"] = metadata_text(
        version, read_text(staging / "README.md")
    ).encode("utf-8")
    files[f"{dist_info}/WHEEL"] = wheel_text().encode("utf-8")
    files[f"{dist_info}/entry_points.txt"] = entry_points_text().encode("utf-8")
    files[f"{dist_info}/top_level.txt"] = f"{IMPORT_NAME}\n".encode("utf-8")
    files[f"{dist_info}/licenses/LICENSE"] = (staging / "LICENSE").read_bytes()
    files[f"{dist_info}/licenses/NOTICE.md"] = (staging / "NOTICE.md").read_bytes()

    record_path = f"{dist_info}/RECORD"
    record_rows = []
    for name, data in sorted(files.items()):
        record_rows.append([name, sha256_digest(data), str(len(data))])
    record_rows.append([record_path, "", ""])

    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerows(record_rows)
    files[record_path] = buffer.getvalue().encode("utf-8")
    return files


def validate_record(files: dict[str, bytes]) -> None:
    dist_info_prefix = next(
        name.split("/")[0] for name in files if name.endswith(".dist-info/RECORD")
    )
    record_name = f"{dist_info_prefix}/RECORD"
    reader = csv.reader(io.StringIO(files[record_name].decode("utf-8")))
    for row in reader:
        if not row:
            continue
        name, digest, size = row
        if name == record_name:
            continue
        data = files[name]
        if digest != sha256_digest(data):
            raise SystemExit(f"RECORD hash mismatch: {name}")
        if size != str(len(data)):
            raise SystemExit(f"RECORD size mismatch: {name}")


def build_wheel(files: dict[str, bytes], output: Path, version: str) -> Path:
    output.mkdir(parents=True, exist_ok=True)
    wheel_name = f"{DIST_NAME.replace('-', '_')}-{version}-{WHEEL_TAG}.whl"
    wheel_path = output / wheel_name

    with zipfile.ZipFile(wheel_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=ZIP_DATE_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data)

    return wheel_path


def python_build_available() -> bool:
    try:
        import build  # noqa: F401
        return True
    except ImportError:
        return False


def build_with_python_build(staging: Path, output: Path) -> Path:
    """Preferred release path: delegate to the standard `python -m build`."""
    output.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--outdir", str(output), str(staging)],
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit("`python -m build` failed; see output above.")
    wheels = sorted(output.glob("*.whl"))
    if not wheels:
        raise SystemExit("`python -m build` produced no wheel.")
    return wheels[-1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="dist/pkg01",
        help="Output directory for the local review wheel (not addon wheels/).",
    )
    parser.add_argument(
        "--version",
        default=DEFAULT_VERSION,
        help="Fork version to build. Default: %(default)s",
    )
    parser.add_argument(
        "--builder",
        choices=("auto", "build", "stdlib"),
        default="auto",
        help=(
            "Wheel builder: 'build' uses python -m build (preferred for "
            "release); 'stdlib' uses the dependency-free fallback; 'auto' "
            "prefers build and falls back to stdlib. Default: %(default)s"
        ),
    )
    parser.add_argument(
        "--keep-staging",
        action="store_true",
        help="Keep the staging directory for inspection.",
    )
    args = parser.parse_args()

    root = repo_root()
    output = Path(args.output).resolve()
    staging_parent = Path(tempfile.mkdtemp(prefix="tl_replication_pkg01_"))
    staging = staging_parent / "staging"
    staging.mkdir()

    try:
        stage_source(root, staging, args.version)

        use_build = args.builder == "build" or (
            args.builder == "auto" and python_build_available()
        )
        if args.builder == "build" and not python_build_available():
            raise SystemExit(
                "--builder build requested but the 'build' package is not "
                "installed. Install it with: pip install build"
            )

        if use_build:
            print("Builder: python -m build (standard)")
            wheel_path = build_with_python_build(staging, output)
        else:
            if args.builder == "auto":
                print("Builder: stdlib fallback ('build' package not installed)")
            else:
                print("Builder: stdlib (explicit)")
            files = collect_files(staging, args.version)
            validate_record(files)
            wheel_path = build_wheel(files, output, args.version)

        data = wheel_path.read_bytes()
        print(f"Built local review wheel: {wheel_path}")
        print(f"sha256: {hashlib.sha256(data).hexdigest()}")
        print(f"size: {len(data)} bytes")
        print("This wheel is NOT published and does NOT replace wheels/.")
        if args.keep_staging:
            print(f"Staging kept at: {staging}")
        return 0
    finally:
        if not args.keep_staging:
            shutil.rmtree(staging_parent, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
