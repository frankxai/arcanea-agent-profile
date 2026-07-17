---
name: arcanea-start
description: "Resume an Arcanea project from portable local state, then create a bounded next-action contract."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, project, resume, provenance, task-contract]
---

# Arcanea Start / Resume Project

Use when the user wants to begin, resume, or clarify an Arcanea project. Local project files are canonical; SIS is an optional secondary adapter.

## Resume path

1. Search the chosen/current directory and parents for `.arcanea/project.json`.
2. If found, parse it and require `schemaVersion`, `projectId`, `name`, `root`, `entities`, and `continuity`.
3. Resolve `root`, `activeWorld`, and every relative entity reference against the project root. Reject absolute references outside the root and report missing targets; never silently repair them.
4. Load the active world manifest and only the entity files needed for the requested work.
5. Read `continuity.lastProvenanceEvent`. If set, resolve and parse that provenance file; otherwise inspect the newest event in `.arcanea/provenance/` and label it inferred rather than canonical.
6. Summarize: project, active objects, last verified outputs/checks, blockers, and the next unfinished contract.
7. If SIS is configured and reachable, use it only to enrich lookup/continuity. Local files remain canonical when SIS disagrees or is offline.
8. Propose one next verified action. For substantial work, invoke `arcanea-task-contract` before execution.

## Bootstrap/fallback path

If `.arcanea/project.json` does not exist:

1. Load relevant `AGENTS.md`, `CLAUDE.md`, or repository instructions when present.
2. Do not treat planning files or chat history as a replacement project database.
3. Offer `arcanea-first-session` for a new creative project, or `arcanea-task-contract` for a bounded non-project task.

## Safe-write contract

- Resume is read-only until the user chooses an action.
- Never overwrite project, manifest, entity, contract, or provenance files silently.
- Structured-file changes use a proposed diff or a new version, followed by parse/readback verification.
- Append provenance only after output verification succeeds.

## Output

```text
Project:
Canonical project file:
Objects loaded:
Last provenance event:
Last verified result:
Open blockers/contracts:
Optional SIS status:
Recommended next action:
Verification performed:
```
