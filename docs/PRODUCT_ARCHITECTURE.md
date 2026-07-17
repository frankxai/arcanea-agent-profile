# Arcanea Agent Product Architecture

**Status:** active v0.3 contract  
**Date:** 2026-07-17  
**Decision:** profile-first, object-first, local-first; thin desktop as a projection over portable contracts.

## Executive decision

Arcanea Agent is not a second agent runtime. Hermes remains the narrow-waist runtime for provider auth, sessions, tools, skills, MCP, cron, gateway, and desktop delivery. Arcanea owns the creator experience: persistent project objects, guided workflows, canon continuity, task contracts, provenance, Publishing House handoff, and optional SIS continuity.

The first product proof is not “the assistant answered well.” It is: a new creator installs the profile, creates a World and Character in fifteen minutes, closes the session, and can resume from portable local files.

## Architecture

```text
Surfaces
  Stock Hermes Desktop / CLI / Gateway
  Thin Arcanea Desktop (optional projection)
                  |
Arcanea experience layer
  SOUL + workflow cards + guided skills
                  |
Portable domain contracts (canonical v1)
  .arcanea/project.json
  world.manifest.json
  characters/*.md
  .arcanea/contracts/*.md
  .arcanea/provenance/*.json
                  |
Optional adapters
  SIS project graph | Arcanea Registry MCP | Publishing House profile
                  |
Hermes runtime
  auth | providers | tools | sessions | memory | MCP | cron
```

## Ownership boundaries

| Concern | Source of truth | Rule |
| --- | --- | --- |
| Provider credentials | Hermes profile auth / local secret store | Arcanea never copies or custodies credentials |
| Creative project identity | `.arcanea/project.json` | Portable, versioned, relative references |
| World canon | `world.manifest.json` + project canon files | Skills propose diffs; no silent overwrite |
| Work agreement | `.arcanea/contracts/*.md` | Required for substantial or delegated work |
| Execution evidence | `.arcanea/provenance/*.json` | Records sources, outputs, tools/models, checks |
| Cross-runtime continuity | SIS, when enabled | Adapter mirrors IDs/events; local files remain usable without SIS |
| Discovery | Local skills first, Registry MCP optional | Public browsing must not require admin credentials |
| Publishing operations | `publishing-house` profile | Explicit handoff, separate secrets and autonomy policy |

## Canonical object contracts

### Project

`templates/project.json` defines the portable index. IDs are stable and references are relative to project root. `schemaVersion` enables future migration without guessing. The file identifies active world and entity paths but does not duplicate their contents.

### Task contract

`templates/task-contract.md` specifies intent, scope, non-goals, owned surfaces, acceptance, route, verification, provenance, and rollback. This is the handoff boundary between Arcanea Agent and native coding or publishing runtimes.

### Provenance event

`templates/provenance.json` is append-only evidence. An event links intent and inputs to outputs and verification. It must never contain API keys, OAuth tokens, raw secret values, or full private chat transcripts.

## User experience state machine

```text
UNINITIALIZED
  -> FIRST_SESSION (minimal intent capture)
  -> PROJECT_READY (project + world + character persisted)
  -> ACTIVE (resume, create, research, contract)
  -> HANDOFF (native runtime or Publishing House)
  -> VERIFIED (provenance packet written)
  -> ACTIVE
```

A profile session determines state by reading files, not hidden UI state. The branded desktop may render the same state, but must not introduce an incompatible database as the canonical store.

## Workflow-card contract

Every card has:

- unique `id`
- installable `skill`
- `task_class` routing hint
- concrete `outputs`
- observable `acceptance`
- optional target `profile`

Cards are launch metadata, not implementations. Skills own behavior. This permits identical workflows in stock Hermes Desktop, CLI, gateway, and a later Arcanea desktop.

## Extension and fork policy

Use this order: profile → skill → MCP → plugin → desktop-only UI → Hermes core patch. Core changes must satisfy the Arcanea patch ledger and should be upstreamed when generic. Provider auth, agent loop, session schema, approvals, and gateway internals remain upstream-owned.

## Security and privacy

The product is BYOK with local-first project state. Secrets remain in Hermes-managed local credential surfaces. Files written by workflows are explicit. Inference sends prompts and deliberately loaded context to the configured provider. Registry MCP is not wired until a least-privilege public adapter exists; other MCP integrations are optional. No telemetry is added by this profile. Any Hermes/runtime telemetry behavior remains upstream-owned and must be assessed/configured separately. See `docs/PRIVACY.md`.

## Runtime routing

- General Arcanea orchestration: active user-selected model; Grok is the recommended creative default.
- Image/video: configured image-generation tool/provider.
- Canon-sensitive review: strongest reasoning model available under user auth.
- Code: handoff contract to Codex, Claude Code, OpenCode, Gemini, or another installed native harness.
- Publishing: isolated `publishing-house` profile.

Model names in cards are recommendations, not guaranteed inventory. Skills must fall back to the active capable model rather than fail because a preferred identifier is absent.

## P0 acceptance gates

1. Manifest-owned release staging installs, updates, and force-reinstalls without VCS/runtime metadata; normal update preserves user config and force reinstall preserves protected auth/runtime state. Direct stock-Hermes GitHub install remains blocked on the generic installer hardening release.
2. Guided first session creates portable project, world, and character artifacts without overwriting files.
3. Five demo cards resolve to installed skills and name outputs + acceptance.
4. Privacy and data ownership are discoverable from README/SOUL.
5. Profile contract tests validate YAML, JSON templates, cards, skills, and shipped docs.

## Next architectural gates

- Add SIS only through a read/provenance-first adapter with stable local IDs.
- Add Registry browse mode without Supabase service-role credentials.
- Package a thin desktop only after measured onboarding friction proves the profile path insufficient.
- Add cloud sync/team workspaces only as opt-in replicas of the portable file contracts.
- Defer managed model keys, usage resale, and marketplace payouts until repeated paid demand exists.
