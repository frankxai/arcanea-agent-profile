---
name: arcanea-publish-artifact
description: "Package a verified creative artifact with provenance and hand it to the isolated Publishing House profile."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, publish, artifact, provenance, publishing-house]
---

# Arcanea Publish Artifact

Use when a creator wants to move a book, article, visual package, or other finished artifact from creation into production/distribution.

## Boundary

This skill prepares and verifies a publish packet. Public posting, storefront mutation, paid ads, messages to third parties, and financial spend remain explicit approval gates in the `publishing-house` profile.

## Steps

1. Identify the canonical artifact and active `.arcanea/project.json`.
2. Create or load a task contract naming intended channels and explicit non-goals.
3. Run preflight:
   - source file exists and is readable
   - status/ownership/canon review recorded
   - expected supporting assets are present or marked missing
   - no credentials or private notes are embedded
4. Inspect `artifacts/<artifact-slug>/`. Never overwrite `publish-manifest.json`, `PUBLISH_HANDOFF.md`, or an existing packet silently. If either exists, show a proposed diff and require approval, or create a timestamped packet directory.
5. Write the new/approved `publish-manifest.json` with schema version, title, type, source paths, target channels, rights/ownership assertion status, and readiness (`draft`, `review`, or `approved`).
6. Write the new/approved `PUBLISH_HANDOFF.md` with summary, audience, metadata, required transforms, approvals, and acceptance.
7. Verify both packet files by readback, parse the JSON, and confirm every relative source/supporting path resolves. If verification fails, mark the contract blocked and do not write provenance.
8. Append provenance only after successful verification; record packet paths and checks without embedding private source content.
9. If Publishing House is installed, provide or execute the explicit command/handoff using its isolated profile. Do not copy its social/store credentials into Arcanea Agent.
10. Return exact packet paths, readiness, blockers, and the next approval required.

## Acceptance

- Publish packet is portable and self-contained.
- Artifact source is unchanged.
- Rights/canon/approval uncertainty is visible, never assumed.
- No external publication or spend occurs silently.
- Publishing House receives a bounded task contract and verifiable inputs.
