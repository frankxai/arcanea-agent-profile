---
name: arcanea-chapter-draft
description: "Draft one approved outline node as a voice- and canon-consistent chapter scene with verification."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, book, chapter, scene, drafting, canon]
---

# Arcanea Chapter Draft

Use for the **Chapter Draft** card after a book scaffold and outline exist. This skill drafts one bounded outline node; it does not create the book scaffold.

## Output

`chapters/<book-slug>/<outline-node>.md`

## Steps

1. Resume `.arcanea/project.json`; resolve the active Book, its `book.manifest.json`, approved outline, active World/canon sources, and author-voice reference.
2. Require one named outline node with scene purpose, point of view, starting state, turn, and ending state. If the node is missing or unapproved, stop and route to `arcanea-new-book`.
3. Create/load a task contract naming target node, source paths, voice constraints, canon constraints, expected length, acceptance, and non-goals.
4. Load only the relevant adjacent chapter summaries and canon/character files. Distinguish hard canon from unresolved decisions.
5. Inspect the output path. Never overwrite an existing chapter silently; offer resume/revision with a proposed diff or a versioned draft path.
6. Draft the scene in the established voice. Do not add undeclared world rules, character history, or continuity changes merely to solve prose problems.
7. Verify by readback:
   - output fulfills the named outline node
   - point of view and established voice are consistent
   - active canon sources show no direct contradiction
   - referenced characters/locations exist
   - output path and encoding are valid
8. If verification fails, mark the contract blocked and return findings without provenance or completion claims.
9. Append provenance only after successful verification, linking outline node and loaded source paths to the new chapter output.
10. Return output path, word count, checks, open canon decisions, and recommended next node/review.

## Acceptance

- One approved outline node becomes one readable scene draft.
- Established voice and active canon were actually loaded and checked.
- Existing drafts are preserved.
- Verification evidence and provenance accompany a successful draft.
