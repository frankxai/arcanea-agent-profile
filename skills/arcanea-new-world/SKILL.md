---
name: arcanea-new-world
description: "Bootstrap a new creative world — manifest, geography, factions, magic, mythology echoes."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, world, worldbuilding, create-world]
---

# Arcanea New World

Use when the user chooses **New World** or wants to scaffold a creative universe.

## Steps

1. Ask for world name, genre, and one-sentence premise (skip if already given).
2. Choose target directory (default: `./<slug>-world` or user's active project).
3. Scaffold structure:
   ```text
   world.manifest.json
   worldbuilding/geography.md
   worldbuilding/factions.md
   worldbuilding/magic-system.md
   worldbuilding/timeline.md
   characters/.gitkeep
   chapters/.gitkeep
   ```
4. Write `world.manifest.json` with: name, slug, premise, genre, createdAt, canonStatus (`draft`).
5. Offer **Mythology Echo** research card — pull inspiration from real myth/lore and tag echoes.
6. Parse/read back the manifest and verify every created path/reference.
7. After successful verification, append local provenance and optionally mirror `world.created` to SIS with path + manifest hash.
8. Suggest next: New Character, World Art card, or Canon Audit.

## Safe-write and verification contract

1. Inspect the target root and active `.arcanea/project.json` before scaffolding.
2. For substantial creation, write a task contract first.
3. Never replace a non-empty manifest or worldbuilding file silently; resume, propose a versioned path, or ask.
4. Write structured files, parse/read them back, and verify every relative reference resolves.
5. Append SIS/provenance events only after local verification succeeds; local files remain canonical.

## world.manifest.json template

```json
{
  "name": "",
  "slug": "",
  "premise": "",
  "genre": "",
  "canonStatus": "draft",
  "createdAt": "",
  "entities": { "characters": [], "locations": [], "factions": [] }
}
```

## CLI shortcut

If `@arcanea/create-world` is available:
```bash
npx @arcanea/create-world <directory>
```