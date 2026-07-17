---
name: arcanea-new-research
description: "Research synthesis — mythology, lore datasets, MCP sources, citation-backed briefs."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, research, mythology, synthesis]
---

# Arcanea New Research

Use when the user chooses **New Research** or a mythology/lore inspiration pass.

## Steps

1. Define research question + scope (world, character, book, or open).
2. Select sources:
   - Web search / browse (Grok 4.3 preferred for speed)
   - Local vaults / SIS
   - Arcanea canon (`book/`, `.arcanea/lore/`) when relevant
   - User-provided datasets or MCP connectors
3. Run parallel scouts; synthesize with citations.
4. Write output:
   ```text
   docs/research/synthesis/<YYYY-MM-DD>_<slug>.md
   ```
5. Structure: Question → Findings → Mythology echoes → Implications for project → Next actions.
6. Propose links from findings to world entities when a world manifest is active; preserve unrelated entries and verify any accepted structured diff.
7. Read back the synthesis and citations, append local provenance, then optionally mirror `research.synthesis` to SIS with path + source list.

## Model routing

- Scout passes: **grok-4.3** when available, otherwise the user's active capable research model.
- Final synthesis / canon alignment: strongest reasoning model available under user auth.

## Safe-write and verification contract

- Inspect the destination before writing and never replace an existing synthesis silently; use a timestamped/suffixed path.
- A task contract is required for broad, sensitive, or publication-driving research.
- Claims must remain traceable to cited sources; distinguish sourced facts, interpretation, and speculation.
- Read back the synthesis, verify local links, and append provenance only after checks pass.
- SIS is optional and secondary; local output remains canonical when offline.