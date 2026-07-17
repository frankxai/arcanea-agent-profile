---
name: arcanea-world-art
description: "Create a canon-grounded location or faction visual brief and optional image-generation handoff."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, world, art, location, faction, image]
---

# Arcanea World Art

Use for the **World Art** card after a world entity exists.

## Output

Write `artifacts/world-art/<entity-slug>/prompt.md`. Generated media, when requested and available, belongs beside it.

## Steps

1. Resume `.arcanea/project.json`; resolve the active world and requested location/faction entity.
2. Require a canonical entity source. If absent, route to `arcanea-new-world` and create the entity before art direction.
3. Extract physical forms, culture, materials, palette, era, atmosphere, symbols, prohibited motifs, and visual doctrine.
4. Separate canonical facts from art-direction choices and unresolved decisions.
5. Draft a model-neutral brief plus provider-specific handoff notes. Model identifiers are optional routing hints.
6. Show the destination; never replace an existing prompt or generated image silently. Use a timestamped variant or ask.
7. Write/read back the prompt and verify all cited local paths resolve.
8. Generate only when explicitly requested and an image tool is available; otherwise provide the verified handoff.
9. Append provenance only after verification.

## Acceptance

- Brief cites the world entity and active visual/canon sources.
- Canon facts and creative choices are distinguishable.
- Existing artifacts are preserved.
- Output or blocker and real verification are reported.
