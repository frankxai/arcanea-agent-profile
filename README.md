# Arcanea Agent Profile

Hermes Agent profile for Arcanea — a local-first creative intelligence experience with persistent projects, worlds, characters, task contracts, provenance, and Publishing House handoffs.

## Product promise

**Your keys. Your files. Your worlds.** Project state and artifacts remain portable local files. Inference uses the provider/model selected in Hermes—xAI/Grok is the recommended creative default—so prompts and deliberately loaded project content are sent to that provider under the user's account and terms.

## Quick install

### 1. Install Hermes Agent + Desktop

Download from [Hermes Agent](https://hermes-agent.nousresearch.com/) (Windows EXE, macOS DMG, or Linux terminal install).

### 2. Create a release-safe payload and install

Until stock Hermes includes VCS-metadata exclusion, clone and install from a manifest-owned stage.

**Windows:**

```powershell
git clone https://github.com/frankxai/arcanea-agent-profile.git arcanea-agent-profile-src
py -3.13 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile install ./arcanea-agent-profile-release --name arcanea-agent --alias -y
```

**macOS/Linux:**

```bash
git clone https://github.com/frankxai/arcanea-agent-profile.git arcanea-agent-profile-src
python3 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile install ./arcanea-agent-profile-release --name arcanea-agent --alias -y
```

The staging command validates the source and copies only `distribution_owned` paths. It excludes repository metadata and runtime/build artifacts. See [`docs/INSTALL_COMPATIBILITY.md`](docs/INSTALL_COMPATIBILITY.md).

The shorter direct GitHub command works for ordinary first installs, but force reinstall on stock Hermes 0.18.2 is not a release-safe Windows path until the generic installer fix is upstream:

```bash
hermes profile install github.com/frankxai/arcanea-agent-profile --name arcanea-agent --alias -y
```

### 3. Launch

```bash
arcanea-agent chat
# or
hermes -p arcanea-agent desktop
```

One-shot Windows installer (from Arcanea repo):

```powershell
.\scripts\install-arcanea-agent.ps1
```

## Session types

| Launcher | Skill |
|----------|-------|
| Guided First Session | `arcanea-first-session` |
| Resume Project | `arcanea-start` |
| New World | `arcanea-new-world` |
| New Character | `arcanea-new-character` |
| New Book | `arcanea-new-book` |
| Chapter Draft | `arcanea-chapter-draft` |
| New Research | `arcanea-new-research` |
| Capture to Contract | `arcanea-task-contract` |
| Discover Capability | `arcanea-registry-discovery` |
| Runtime Handoff | `arcanea-runtime-handoff` |
| Publish Artifact | `arcanea-publish-artifact` |
| Canon Audit | `arcanea-canon-audit` |
| Character Portrait | `arcanea-character-portrait` |
| World Art | `arcanea-world-art` |
| Workflow card | `arcanea-workflow-cards` |

## Model defaults

- **grok-4.3** — default chat + fast research
- **grok-build** — image/video (via skills)
- **claude-opus-4-7** — canon/character (when user has Anthropic auth)

## What ships

- `SOUL.md` — identity + state-aware session launcher
- `config.yaml` — safe BYOK defaults for local project state; inference uses the configured remote or local provider
- `cards.yaml` — Content Studio workflow contracts
- `skills/` — guided creation, continuity, discovery, handoff, and publishing skills
- `templates/` — versioned project, task-contract, and provenance contracts
- `docs/PRODUCT_ARCHITECTURE.md` — object-first architecture and ownership boundaries
- `docs/PRIVACY.md` — explicit data map
- `docs/SIS_CONTINUITY.md` — optional, non-blocking SIS integration contract
- `mcp.json` — empty least-privilege MCP map; Registry discovery remains local/catalog-first until a public read-only adapter exists

## Validate this distribution

```powershell
py -3.13 scripts/validate_profile.py
py -3.13 -m pytest tests/test_profile_contract.py -q -o addopts=''
```

```bash
python3 scripts/validate_profile.py
python3 -m pytest tests/test_profile_contract.py -q -o addopts=''
```

## Relationship

- Product architecture: [`docs/PRODUCT_ARCHITECTURE.md`](docs/PRODUCT_ARCHITECTURE.md)
- Privacy/data map: [`docs/PRIVACY.md`](docs/PRIVACY.md)
- Optional SIS continuity: [`docs/SIS_CONTINUITY.md`](docs/SIS_CONTINUITY.md)
- Installer compatibility: [`docs/INSTALL_COMPATIBILITY.md`](docs/INSTALL_COMPATIBILITY.md)
- Product page: https://arcanea.ai/agent
- Upstream: https://github.com/NousResearch/hermes-agent
- Profile repo: https://github.com/frankxai/arcanea-agent-profile