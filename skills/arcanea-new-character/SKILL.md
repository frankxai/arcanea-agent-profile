---
name: arcanea-new-character
description: "Forge a canon-consistent character using the 12-field Arcanean template."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, character, character-forge]
---

# Arcanea New Character

Use when the user chooses **New Character**.

## Steps

1. Collect: name, role (protagonist/antagonist/supporting), world link (if any).
2. Create `characters/<slug>.md` with 12 fields:

| Field | Content |
|-------|---------|
| Name | |
| Epithet | |
| Origin | |
| Motivation | |
| Fear | |
| Desire | |
| Flaw | |
| Gift | |
| Voice | 3 sample lines |
| Arc | beginning → turn → end |
| Relationships | |
| Sacred Gear | one iconic item |

3. Cross-check against active world manifest if present.
4. Offer **Character Portrait** through `arcanea-character-portrait`.
5. Propose the character-path addition to `world.manifest.json`; preserve unrelated entries and apply only after collision/approval checks.
6. Read back the character and manifest, verify all references, append local provenance, then optionally mirror `character.created` to SIS.

## Guardrails

- One Sacred Gear per character (PFP DNA rule when NFT-bound).
- Voice must be distinguishable in dialogue samples.
- Inspect the destination and active project before writing; never replace an existing character sheet silently.
- Updating `world.manifest.json` is a proposed structured diff: preserve unrelated entries, parse/read back the result, and require approval on conflict.
- Use a task contract for substantial canon creation and append provenance only after all references verify.