---
name: arcanea-canon-audit
description: "Audit a draft against active Arcanea canon and write a source-cited proposed-diff report."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, canon, audit, world, verification]
---

# Arcanea Canon Audit

Use for the **Canon Audit** card or before canon-sensitive publication.

## Output

Write a new file at `artifacts/canon-audits/<timestamp>-report.md`. Never overwrite canon or the source draft.

## Steps

1. Resume through `.arcanea/project.json`; require an active world/canon source and a named draft.
2. Create a task contract when the audit spans multiple files or influences publication.
3. Load only the canon files relevant to entities, timeline, factions, magic, terminology, and voice present in the draft.
4. Record each finding as:
   - severity: blocker / contradiction / ambiguity / suggestion
   - draft location and excerpt
   - canon source path and heading/line evidence
   - explanation
   - proposed change to the **draft**, or an explicit canon-decision request
5. Separate direct contradictions from missing/ambiguous canon. Do not invent a canon rule to close a gap.
6. Write a new report path; if it exists, add a timestamp/suffix rather than replace it.
7. Verify every cited local path exists and read back the report.
8. Append provenance only after verification; include report and source paths, not full private documents.

## Acceptance

- Every contradiction cites source canon.
- No canon or draft file is modified.
- Proposed changes are visibly proposals.
- Report path and verification evidence are returned.
