---
name: arcanea-character-portrait
description: "Create a canon-consistent character portrait brief, prompt, and optional image-generation handoff."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, character, portrait, image, canon]
---

# Arcanea Character Portrait

Use for the **Character Portrait** card after a character exists.

## Output

Write `artifacts/portraits/<character-slug>/prompt.md`. Generated media, when explicitly requested and available, belongs beside it with provenance.

## Steps

1. Resume `.arcanea/project.json` and resolve the requested character file plus active world/visual doctrine.
2. Refuse to infer a character solely from a name when no canonical sheet exists; offer `arcanea-new-character` first.
3. Extract visible traits, mood, materials, palette, setting, crop, angle, and declared constraints. Mark unknown visual facts as open decisions.
4. Draft a model-neutral art brief plus provider-specific handoff notes. Preferred model names are hints, never requirements.
5. Create the destination directory only after showing the path. Never replace an existing `prompt.md`; use a timestamped variant or request approval.
6. Write and read back the prompt. Verify it cites the source character/world paths and does not contradict locked canon.
7. If the user asks to generate an image and an image tool is available, generate from the verified prompt; otherwise return the exact handoff.
8. Append provenance after prompt/media verification.

## Acceptance

- Prompt resolves to an active character.
- Canon constraints and open decisions are explicit.
- Existing portrait artifacts are preserved.
- Output path and verification evidence are returned.
