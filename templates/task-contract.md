# Arcanea Task Contract

**Contract ID:** `<YYYYMMDD-HHMM>-<slug>`  
**Status:** proposed | active | blocked | verified | cancelled  
**Project:** `<project id or path>`  
**Owner:** `<human or agent>`  
**Created:** `<ISO-8601>`

## Intent

One sentence describing the user outcome—not the implementation activity.

## Context loaded

- Canonical project file: `<.arcanea/project.json>`
- Relevant manifests/canon:
- User-provided sources:
- Prior decision/provenance records:

## Scope

- Concrete deliverable 1
- Concrete deliverable 2

## Non-goals

- Explicitly excluded concern
- Adjacent work that must remain untouched

## Files / surfaces

| Path or surface | Operation | Reason |
| --- | --- | --- |
| `<path>` | create / modify / read | `<why>` |

## Acceptance criteria

- [ ] Observable outcome a user can verify
- [ ] Required artifact exists at an exact path
- [ ] Existing user work remains intact

## Execution route

- Runtime/profile:
- Skills:
- Model/provider policy:
- Approval boundary:

## Verification

| Check | Command or inspection | Expected result |
| --- | --- | --- |
| Contract outcome | `<command>` | `<expected>` |

## Provenance

- Inputs:
- Sources:
- Models/tools:
- Output event path: `.arcanea/provenance/<event-id>.json`

## Rollback

Describe the smallest reversible action. Never use destructive rollback when a file copy, git revert, or removal of newly-created files is sufficient.

## Result

Fill only after execution:

- Status:
- Outputs:
- Verification evidence:
- Follow-up:
