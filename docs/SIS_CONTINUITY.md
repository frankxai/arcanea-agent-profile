# Optional SIS Continuity

Arcanea Agent works without SIS. Local project files are the portable source of truth; SIS is an optional continuity and project-graph accelerator.

## Default mode: local files

The guided first session creates:

- `.arcanea/project.json` — stable project identity and relative entity references
- `world.manifest.json` — active world index
- `.arcanea/contracts/` — bounded work agreements
- `.arcanea/provenance/` — append-only execution evidence

A new Hermes session can resume by reading those files. No SIS service, account, or MCP connection is required.

## SIS-enabled mode

Set `ARCANEA_SIS_HOME` only when a trusted local SIS installation is available, or configure an approved SIS MCP adapter. The initial adapter posture is **read/provenance-first**:

1. Resolve a local `projectId` to an optional SIS project ID.
2. Read continuity summaries/project graph when useful.
3. Append small provenance events with paths and hashes—not full private documents by default.
4. Keep SIS IDs as secondary references in `.arcanea/project.json`.
5. If SIS is unavailable, continue locally and mark sync pending; do not block creation.

## Ownership rules

- Creative files remain user-owned ordinary files.
- SIS must not become the only copy of canon or artifacts.
- Local project IDs remain stable across machines; SIS may map them to its own IDs.
- Sync never copies provider keys, OAuth tokens, raw secrets, or credential files.
- Conflicts produce a proposed diff or a new version. Never silently overwrite local canon.
- Delete/export behavior must be explicit per adapter.

## Public-profile limitation

This v0.3 profile documents the contract but does not enable a public SIS MCP by default. Environment-specific SIS paths are not portable and therefore must not be hard-coded into the distribution. Until a stable public adapter exists, skills should detect `ARCANEA_SIS_HOME`, use SIS only when reachable, and report local-only operation clearly.

## Adapter acceptance gate

A future SIS adapter is ready only when it proves:

- read-only project lookup works without admin credentials
- append provenance is separately permissioned
- offline/local fallback passes
- project IDs round-trip without duplicating canonical objects
- failures never corrupt local project files
- data flow and deletion behavior are documented in `docs/PRIVACY.md`
