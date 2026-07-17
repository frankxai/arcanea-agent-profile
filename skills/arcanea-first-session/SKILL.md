---
name: arcanea-first-session
description: "Guide a creator from an empty folder to a persistent Arcanea project, first world, and first character."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, onboarding, first-session, world, character]
---

# Arcanea First Session

Use for first launch, “help me begin,” or when no `.arcanea/project.json` exists. The outcome is a durable first win in fifteen minutes—not an onboarding lecture.

## Contract

Create, without overwriting:

```text
.arcanea/project.json
.arcanea/contracts/<timestamp>-first-session.md
.arcanea/provenance/<event-id>.json
world.manifest.json
worldbuilding/geography.md
worldbuilding/factions.md
worldbuilding/magic-system.md
worldbuilding/timeline.md
characters/<character-slug>.md
books/
artifacts/
```

Use the installed profile templates when available (`templates/project.json`, `templates/task-contract.md`, `templates/provenance.json`). If profile-root templates are not directly visible, reproduce their documented schema from `docs/PRODUCT_ARCHITECTURE.md`.

## Steps

1. **Detect state before asking questions.** Search the chosen directory for `.arcanea/project.json` and `world.manifest.json`. If found, stop onboarding and offer `arcanea-start` to resume.
2. **Ask one compact prompt** for only:
   - project/world name
   - genre or medium
   - one-sentence premise
   - first character name and role (optional; offer a generated seed)
3. **Choose the root.** Default to `./<project-slug>` only when no active project directory was supplied. Show the path before writing.
4. **Create a task contract** from the template. Acceptance: project, world, and character are persisted and readable after a new session.
5. **Create directories safely.** Never replace an existing non-empty file. On collision, propose resume, a versioned name, or a different root.
6. **Write `.arcanea/project.json`** with stable slug-based `projectId`, ISO timestamps, relative entity paths, and local-files continuity.
7. **Write `world.manifest.json`** using `arcanea-new-world` fields plus `schemaVersion: "1.0"`; register the manifest in project entities.
8. **Create the first character** through the 12-field `arcanea-new-character` structure. Keep unknown fields as explicit `TBD`, not invented canon. Link its relative path in both project and world manifests.
9. **Write minimal worldbuilding stubs** containing premise-derived questions, not large speculative lore dumps.
10. **Verify by readback:** parse both JSON files, confirm referenced character exists, and list exact output paths.
11. **Write provenance event** with inputs, outputs, active model/tools, and verification evidence. Do not include secrets or full chat text.
12. **End with one next action:** deepen the world, create a book, or run Mythology Echo.

## Acceptance

- User reaches project-ready state without needing to understand Hermes internals.
- All canonical references are relative and resolve.
- A restart can detect and resume the project from files alone.
- No existing user content was overwritten.
- Result includes paths and real verification evidence.

## Failure behavior

If any write or parse check fails, leave the task contract `blocked`, report the exact failed path/check, and do not claim onboarding completed.
