---
name: arcanea-runtime-handoff
description: "Route a verified Arcanea task contract to the best installed native coding or execution harness."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, handoff, codex, claude-code, opencode, gemini]
---

# Arcanea Runtime Handoff

Use when work belongs in a native coding/runtime harness rather than the current creative conversation.

## Routing policy

| Work | Preferred route when installed |
| --- | --- |
| Large repository implementation | Codex or Claude Code in an isolated branch/worktree |
| Architecture/review/canon-sensitive code | strongest reasoning harness available |
| OpenCode/Arcanea Code ecosystem | OpenCode / Arcanea Code |
| Google-stack or Gemini-specific task | Gemini CLI |
| Small local edit already covered by Hermes tools | stay in Hermes; do not hand off ceremonially |

Preference never overrides user choice, repository instructions, or available authentication.

## Steps

1. Require or create an `arcanea-task-contract` with files, non-goals, acceptance, verification, and rollback.
2. Inspect repository instructions and clean/dirty Git state before choosing an execution surface.
3. Detect installed harnesses using safe version/help commands; never install or authenticate one without user intent.
4. Choose one route and explain it in one sentence. Avoid multi-agent fan-out unless tasks are truly independent.
5. Write `.arcanea/handoffs/<contract-id>.md` containing:
   - contract path
   - repository/worktree path
   - selected runtime
   - self-contained prompt
   - allowed files and forbidden scope
   - verification commands
   - required return packet
6. For code changes, use an isolated branch/worktree according to repository doctrine. Never run two editing agents in one tree.
7. Launch through available Hermes delegation/terminal tooling only when the user requested execution and safety gates permit it.
8. Require return: changed files, actual test output, blockers, and commit/branch if created.
9. Verify the external result in the parent surface before marking the contract verified.
10. Append a provenance event linking contract → handoff → outputs.

## Acceptance

A future agent can execute the handoff packet without this chat context; scope is bounded; user-owned dirty work is preserved; returned claims are independently verifiable.
