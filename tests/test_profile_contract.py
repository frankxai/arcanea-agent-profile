from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_validator():
    path = ROOT / "scripts" / "validate_profile.py"
    spec = importlib.util.spec_from_file_location("arcanea_validate_profile", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


REQUIRED_SKILLS = {
    "arcanea-first-session",
    "arcanea-task-contract",
    "arcanea-runtime-handoff",
    "arcanea-registry-discovery",
    "arcanea-publish-artifact",
    "arcanea-canon-audit",
    "arcanea-character-portrait",
    "arcanea-world-art",
    "arcanea-chapter-draft",
}

REQUIRED_DEMO_CARDS = {
    "resume-project",
    "capture-to-contract",
    "discover-capability",
    "runtime-handoff",
    "publish-artifact",
}


def load_yaml(relative_path: str) -> dict:
    return yaml.safe_load((ROOT / relative_path).read_text(encoding="utf-8"))


def test_distribution_owns_all_portable_product_surfaces() -> None:
    distribution = load_yaml("distribution.yaml")
    owned = set(distribution["distribution_owned"])

    assert {"skills", "docs", "templates", "cards.yaml"} <= owned


def test_required_p0_skills_are_installable() -> None:
    installed = {
        path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")
    }

    assert REQUIRED_SKILLS <= installed


def test_demo_cards_have_unique_ids_and_existing_skills() -> None:
    cards = load_yaml("cards.yaml")["cards"]
    ids = [card["id"] for card in cards]
    installed = {
        path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")
    }

    assert len(ids) == len(set(ids))
    assert REQUIRED_DEMO_CARDS <= set(ids)
    for card in cards:
        assert card["skill"] in installed, card
        assert card.get("outputs"), card
        assert card.get("acceptance"), card


def test_canonical_templates_are_valid_json() -> None:
    for relative_path in (
        "templates/project.json",
        "templates/provenance.json",
    ):
        data = json.loads((ROOT / relative_path).read_text(encoding="utf-8"))
        assert data["schemaVersion"] == "1.0"


def test_card_owners_implement_their_promised_behavior() -> None:
    cards = {card["id"]: card for card in load_yaml("cards.yaml")["cards"]}
    assert cards["resume-project"]["skill"] == "arcanea-start"
    assert cards["resume-project"]["outputs"] == ["project resume summary", "recommended next action"]
    assert cards["canon-audit"]["skill"] == "arcanea-canon-audit"
    assert cards["character-portrait"]["skill"] == "arcanea-character-portrait"
    assert cards["world-art"]["skill"] == "arcanea-world-art"
    assert cards["chapter-draft"]["skill"] == "arcanea-chapter-draft"

    resume = (ROOT / "skills/arcanea-start/SKILL.md").read_text(encoding="utf-8")
    assert ".arcanea/project.json" in resume
    assert "lastProvenanceEvent" in resume


def test_registry_is_not_wired_to_an_admin_credential() -> None:
    config_text = (ROOT / "config.yaml").read_text(encoding="utf-8")
    mcp_text = (ROOT / "mcp.json").read_text(encoding="utf-8")
    assert "SERVICE_ROLE" not in config_text
    assert "SERVICE_ROLE" not in mcp_text
    assert json.loads(mcp_text) == {"mcp_servers": {}}


def test_local_files_remain_canonical_when_sis_is_enabled() -> None:
    soul = (ROOT / "SOUL.md").read_text(encoding="utf-8")
    assert "local project files remain canonical" in soul
    assert "SIS as canonical" not in soul


def test_runtime_artifacts_are_ignored() -> None:
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("__pycache__/", "*.py[cod]", ".pytest_cache/"):
        assert pattern in gitignore


def test_privacy_and_architecture_are_shipped() -> None:
    for relative_path in (
        "docs/PRIVACY.md",
        "docs/PRODUCT_ARCHITECTURE.md",
        "templates/task-contract.md",
    ):
        path = ROOT / relative_path
        assert path.is_file()
        assert path.stat().st_size > 500


def test_standalone_validator_accepts_the_distribution() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_profile.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "Arcanea profile validation passed" in result.stdout


def test_validator_rejects_unsafe_owned_path(tmp_path: Path) -> None:
    profile = tmp_path / "profile"
    shutil.copytree(ROOT, profile, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    distribution = yaml.safe_load((profile / "distribution.yaml").read_text(encoding="utf-8"))
    distribution["distribution_owned"].append("../escape")
    (profile / "distribution.yaml").write_text(yaml.safe_dump(distribution), encoding="utf-8")

    validator = load_validator()
    errors = validator.validate(profile)
    assert any("unsafe distribution_owned path" in error for error in errors)
    for unsafe in (
        "C:/Windows/System32",
        r"C:\Windows\System32",
        "//server/share",
        r"\\server\share",
        "docs/name:stream",
        "CON",
        "con.txt",
        "AUX",
        "NUL",
        "COM1",
        "lpt9.log",
    ):
        assert not validator.safe_owned_path(unsafe)


def test_validator_rejects_invalid_card_field_types(tmp_path: Path) -> None:
    profile = tmp_path / "profile"
    shutil.copytree(ROOT, profile, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    cards = yaml.safe_load((profile / "cards.yaml").read_text(encoding="utf-8"))
    cards["cards"][0]["outputs"] = "not-a-list"
    cards["cards"][0]["acceptance"] = ""
    (profile / "cards.yaml").write_text(yaml.safe_dump(cards), encoding="utf-8")

    errors = load_validator().validate(profile)
    assert any("outputs must be a non-empty list" in error for error in errors)
    assert any("acceptance must be a non-empty string" in error for error in errors)


def test_validator_rejects_runtime_artifacts(tmp_path: Path) -> None:
    profile = tmp_path / "profile"
    shutil.copytree(ROOT, profile, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    artifact = profile / "skills" / "__pycache__" / "leak.pyc"
    artifact.parent.mkdir()
    artifact.write_bytes(b"bytecode")
    (profile / "docs" / ".env").write_text("SECRET=leak", encoding="utf-8")
    (profile / "templates" / "auth.json").write_text("{}", encoding="utf-8")
    errors = load_validator().validate(profile)
    assert any("runtime/build artifact" in error for error in errors)
    assert any("forbidden sensitive/runtime path" in error and ".env" in error for error in errors)
    assert any("forbidden sensitive/runtime path" in error and "auth.json" in error for error in errors)

    validator = load_validator()
    for mixed_case in (".ENV", "AUTH.JSON", "Memories", "STATE.DB-WAL", "BUILD_CACHE"):
        assert validator.is_forbidden_payload_name(mixed_case)


def test_stage_rejects_top_level_directory_symlink(tmp_path: Path) -> None:
    scripts = str(ROOT / "scripts")
    sys.path.insert(0, scripts)
    try:
        spec = importlib.util.spec_from_file_location("arcanea_stage_distribution", ROOT / "scripts/stage_distribution.py")
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(scripts)

    outside = tmp_path / "outside"
    outside.mkdir()
    link = tmp_path / "docs-link"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("directory symlinks are unavailable in this environment")
    with pytest.raises(ValueError, match="symlinks are forbidden"):
        module.reject_symlinks(link)

    source = tmp_path / "source"
    source.mkdir()
    with pytest.raises(ValueError, match="outside the source repository"):
        module.ensure_safe_target(source, source / "nested-stage")


def test_publish_skill_preserves_existing_packets_and_verifies_before_provenance() -> None:
    text = (ROOT / "skills/arcanea-publish-artifact/SKILL.md").read_text(encoding="utf-8")
    assert "Never overwrite" in text
    assert text.index("Verify") < text.index("Append provenance")


def test_release_stage_contains_only_manifest_owned_payload(tmp_path: Path) -> None:
    stage = tmp_path / "stage"
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "stage_distribution.py"), str(stage)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    distribution = load_yaml("distribution.yaml")
    assert {path.name for path in stage.iterdir()} == set(distribution["distribution_owned"])
    forbidden = {".git", ".hg", ".svn", ".jj", ".bzr", "__pycache__", ".pytest_cache"}
    assert not any(path.name in forbidden or path.suffix in {".pyc", ".pyo"} for path in stage.rglob("*"))


def test_release_stage_installs_and_force_reinstalls_cleanly(tmp_path: Path) -> None:
    hermes = shutil.which("hermes")
    if hermes is None:
        pytest.skip("Hermes CLI is not installed")

    stage = tmp_path / "stage"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "stage_distribution.py"), str(stage)],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    home = tmp_path / "hermes-home"
    env = {**os.environ, "HERMES_HOME": str(home)}
    command = [hermes, "profile", "install", str(stage), "--name", "arcanea-e2e", "--force", "-y"]
    first = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    assert first.returncode == 0, first.stdout + first.stderr

    installed = home / "profiles" / "arcanea-e2e"
    assert (installed / "docs" / "PRODUCT_ARCHITECTURE.md").is_file()
    assert (installed / "templates" / "project.json").is_file()

    (installed / "memories").mkdir(exist_ok=True)
    user_memory = installed / "memories" / "user.md"
    user_memory.write_text("preserve me", encoding="utf-8")
    (installed / "sessions").mkdir(exist_ok=True)
    user_session = installed / "sessions" / "keep.json"
    user_session.write_text("{}", encoding="utf-8")
    user_auth = installed / "auth.json"
    user_auth.write_text('{"test": "preserve"}', encoding="utf-8")
    user_config = installed / "config.yaml"
    config_marker = "\n# user-owned-e2e-marker\n"
    user_config.write_text(user_config.read_text(encoding="utf-8") + config_marker, encoding="utf-8")

    update = subprocess.run(
        [hermes, "profile", "update", "arcanea-e2e", "-y"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert update.returncode == 0, update.stdout + update.stderr
    assert "user-owned-e2e-marker" in user_config.read_text(encoding="utf-8")

    second = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    assert second.returncode == 0, second.stdout + second.stderr
    assert user_memory.read_text(encoding="utf-8") == "preserve me"
    assert user_session.read_text(encoding="utf-8") == "{}"
    assert json.loads(user_auth.read_text(encoding="utf-8"))["test"] == "preserve"

    skill_list = subprocess.run(
        [hermes, "-p", "arcanea-e2e", "skills", "list"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert skill_list.returncode == 0, skill_list.stdout + skill_list.stderr
    for skill in REQUIRED_SKILLS:
        assert skill in skill_list.stdout
    assert len(list((installed / "skills").glob("*/SKILL.md"))) == 15
    forbidden = {".git", ".hg", ".svn", ".jj", ".bzr", "__pycache__", ".pytest_cache"}
    assert not any(path.name in forbidden or path.suffix in {".pyc", ".pyo"} for path in installed.rglob("*"))
