#!/usr/bin/env python3
"""Validate the portable Arcanea Agent profile distribution."""

from __future__ import annotations

import json
import sys
from pathlib import Path, PurePosixPath
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover - environment diagnostic
    raise SystemExit("PyYAML is required: python -m pip install pyyaml") from exc

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_CARD_FIELDS = {"id", "title", "description", "skill", "task_class", "outputs", "acceptance"}
REQUIRED_OWNED = {"SOUL.md", "config.yaml", "mcp.json", "cards.yaml", "skills", "docs", "templates"}
REQUIRED_SKILL_FIELDS = {"name", "description", "version", "author", "license", "metadata"}
FORBIDDEN_ARTIFACT_NAMES = {"__pycache__", ".pytest_cache", "node_modules", ".git", ".hg", ".svn", ".jj", ".bzr"}
FORBIDDEN_SENSITIVE_NAMES = {
    ".env",
    "auth.json",
    "memories",
    "sessions",
    "logs",
    "plans",
    "workspace",
    "home",
    "cache",
    "dist",
}
WINDOWS_RESERVED_NAMES = {
    "con",
    "prn",
    "aux",
    "nul",
    *(f"com{number}" for number in range(1, 10)),
    *(f"lpt{number}" for number in range(1, 10)),
}


def load_yaml(path: Path, root: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(root)} must contain a YAML mapping")
    return data


def safe_owned_path(value: object) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    normalized = value.replace("\\", "/")
    if normalized.startswith("/") or normalized.startswith("//"):
        return False
    if len(normalized) >= 2 and normalized[0].isalpha() and normalized[1] == ":":
        return False
    posix = PurePosixPath(normalized)
    if posix.is_absolute() or ".." in posix.parts or posix.parts[0] in {"", "."}:
        return False
    for part in posix.parts:
        if ":" in part:
            return False
        windows_base = part.rstrip(" .").split(".", 1)[0].casefold()
        if windows_base in WINDOWS_RESERVED_NAMES:
            return False
    return True


def is_forbidden_payload_name(name: str) -> bool:
    folded = name.casefold()
    return (
        folded in FORBIDDEN_ARTIFACT_NAMES
        or folded in FORBIDDEN_SENSITIVE_NAMES
        or folded.startswith("state.db")
        or folded.endswith("_cache")
        or folded.endswith((".pyc", ".pyo"))
    )


def parse_skill(path: Path, root: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path.relative_to(root)} is missing YAML frontmatter")
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        raise ValueError(f"{path.relative_to(root)} has incomplete frontmatter")
    metadata = yaml.safe_load(parts[1])
    if not isinstance(metadata, dict):
        raise ValueError(f"{path.relative_to(root)} frontmatter must be a mapping")
    missing = REQUIRED_SKILL_FIELDS - set(metadata)
    if missing:
        raise ValueError(f"{path.relative_to(root)} missing frontmatter fields: {sorted(missing)}")
    name = metadata.get("name")
    if not isinstance(name, str) or not name:
        raise ValueError(f"{path.relative_to(root)} is missing frontmatter name")
    if name != path.parent.name:
        raise ValueError(f"{path.relative_to(root)} name must match its directory")
    if not isinstance(metadata.get("description"), str) or not metadata["description"].strip():
        raise ValueError(f"{path.relative_to(root)} description must be non-empty")
    hermes = metadata.get("metadata", {}).get("hermes") if isinstance(metadata.get("metadata"), dict) else None
    if not isinstance(hermes, dict) or not isinstance(hermes.get("tags"), list) or not hermes["tags"]:
        raise ValueError(f"{path.relative_to(root)} requires non-empty metadata.hermes.tags")
    return metadata


def find_runtime_artifacts(root: Path, owned: set[str]) -> list[str]:
    errors: list[str] = []
    for relative in owned:
        if not safe_owned_path(relative):
            continue
        path = root / relative
        if not path.exists():
            continue
        candidates = [path] if path.is_file() else [path, *path.rglob("*")]
        for candidate in candidates:
            name = candidate.name
            display = candidate.relative_to(root)
            folded = name.casefold()
            if folded in FORBIDDEN_ARTIFACT_NAMES or folded.endswith((".pyc", ".pyo")):
                errors.append(f"runtime/build artifact in distribution payload: {display}")
            if folded in FORBIDDEN_SENSITIVE_NAMES or folded.startswith("state.db") or folded.endswith("_cache"):
                errors.append(f"forbidden sensitive/runtime path in distribution payload: {display}")
    return errors


def validate(root: Path = ROOT) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    owned: set[str] = set()

    try:
        distribution = load_yaml(root / "distribution.yaml", root)
        owned_values = distribution.get("distribution_owned", [])
        if not isinstance(owned_values, list):
            errors.append("distribution_owned must be a list")
            owned_values = []
        for value in owned_values:
            if not safe_owned_path(value):
                errors.append(f"unsafe distribution_owned path: {value!r}")
            elif value in owned:
                errors.append(f"duplicate distribution_owned path: {value}")
            else:
                owned.add(value)
        missing_owned = REQUIRED_OWNED - owned
        if missing_owned:
            errors.append(f"distribution_owned missing: {sorted(missing_owned)}")
        for relative_path in owned:
            if not (root / relative_path).exists():
                errors.append(f"owned path does not exist: {relative_path}")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        errors.append(str(exc))

    errors.extend(find_runtime_artifacts(root, owned))

    skills: set[str] = set()
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        try:
            metadata = parse_skill(path, root)
            skills.add(metadata["name"])
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(str(exc))

    try:
        cards = load_yaml(root / "cards.yaml", root).get("cards", [])
        if not isinstance(cards, list):
            errors.append("cards.yaml cards must be a list")
            cards = []
        seen: set[str] = set()
        for index, card in enumerate(cards):
            label = index
            if not isinstance(card, dict):
                errors.append(f"card {index} must be a mapping")
                continue
            label = card.get("id", index)
            missing = REQUIRED_CARD_FIELDS - set(card)
            if missing:
                errors.append(f"card {label} missing fields: {sorted(missing)}")
            for field in ("id", "title", "description", "skill", "task_class", "acceptance"):
                if field in card and (not isinstance(card[field], str) or not card[field].strip()):
                    errors.append(f"card {label} {field} must be a non-empty string")
            outputs = card.get("outputs")
            if not isinstance(outputs, list) or not outputs or not all(isinstance(item, str) and item.strip() for item in outputs):
                errors.append(f"card {label} outputs must be a non-empty list of strings")
            card_id = card.get("id")
            if card_id in seen:
                errors.append(f"duplicate card id: {card_id}")
            if isinstance(card_id, str):
                seen.add(card_id)
            if card.get("skill") not in skills:
                errors.append(f"card {label} references missing skill: {card.get('skill')}")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        errors.append(str(exc))

    try:
        mcp_data = json.loads((root / "mcp.json").read_text(encoding="utf-8"))
        if mcp_data != {"mcp_servers": {}}:
            errors.append("mcp.json must remain empty until a least-privilege public Registry adapter exists")
        config = load_yaml(root / "config.yaml", root)
        if config.get("mcp_servers") != {}:
            errors.append("config.yaml mcp_servers must match the empty mcp.json map")
        combined = (root / "mcp.json").read_text(encoding="utf-8") + (root / "config.yaml").read_text(encoding="utf-8")
        if "SERVICE_ROLE" in combined:
            errors.append("administrative service-role credentials are forbidden in the public profile")
    except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
        errors.append(str(exc))

    for relative_path in ("templates/project.json", "templates/provenance.json"):
        try:
            data = json.loads((root / relative_path).read_text(encoding="utf-8"))
            if data.get("schemaVersion") != "1.0":
                errors.append(f"{relative_path} must use schemaVersion 1.0")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative_path}: {exc}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Arcanea profile validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Arcanea profile validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
