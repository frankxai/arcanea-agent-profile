#!/usr/bin/env python3
"""Create a VCS-free, manifest-owned Arcanea profile release stage."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import yaml

from validate_profile import is_forbidden_payload_name, safe_owned_path, validate

SOURCE = Path(__file__).resolve().parents[1]


def reject_symlinks(path: Path) -> None:
    if path.is_symlink():
        raise ValueError(f"symlinks are forbidden in release payload: {path}")
    candidates = [path] if path.is_file() else path.rglob("*")
    for candidate in candidates:
        if candidate.is_symlink():
            try:
                display = candidate.relative_to(SOURCE)
            except ValueError:
                display = candidate
            raise ValueError(f"symlinks are forbidden in release payload: {display}")


def ignore_forbidden(_directory: str, names: list[str]) -> set[str]:
    return {name for name in names if is_forbidden_payload_name(name)}


def ensure_safe_target(source: Path, target: Path) -> None:
    source = source.resolve()
    target = target.resolve()
    try:
        target.relative_to(source)
    except ValueError:
        return
    raise ValueError(f"stage target must be outside the source repository: {target}")


def stage_distribution(target: Path) -> None:
    ensure_safe_target(SOURCE, target)
    source_errors = validate(SOURCE)
    if source_errors:
        raise ValueError("source validation failed:\n" + "\n".join(f"- {error}" for error in source_errors))

    manifest = yaml.safe_load((SOURCE / "distribution.yaml").read_text(encoding="utf-8"))
    owned = manifest["distribution_owned"]
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"stage target must be absent or empty: {target}")
    target.mkdir(parents=True, exist_ok=True)

    for relative in owned:
        if not safe_owned_path(relative):
            raise ValueError(f"unsafe distribution_owned path: {relative!r}")
        source = SOURCE / relative
        reject_symlinks(source)
        destination = target / relative
        if source.is_dir():
            shutil.copytree(
                source,
                destination,
                ignore=ignore_forbidden,
            )
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)

    staged_errors = validate(target)
    if staged_errors:
        raise ValueError("staged payload validation failed:\n" + "\n".join(f"- {error}" for error in staged_errors))


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: stage_distribution.py <empty-target-directory>", file=sys.stderr)
        return 2
    try:
        stage_distribution(Path(argv[1]).resolve())
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"Arcanea release staging failed: {exc}", file=sys.stderr)
        return 1
    print(f"Arcanea release stage ready: {Path(argv[1]).resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
