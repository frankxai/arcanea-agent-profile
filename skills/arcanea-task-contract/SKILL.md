---
name: arcanea-task-contract
description: "Turn an idea, capture, or substantial request into an executable Arcanea task contract with verification and rollback."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, contract, capture, handoff, provenance]
---

# Arcanea Task Contract

Use when a request spans several steps, delegates to another runtime, modifies canon, publishes externally, or begins as an unstructured voice/chat capture.

## Output

Write `.arcanea/contracts/<YYYYMMDD-HHMM>-<slug>.md` using `templates/task-contract.md`. If no Arcanea project exists, write `./task-contracts/<...>.md` and mark the project association as pending.

## Steps

1. Extract the user's **intent** in one outcome sentence.
2. Load available project/canon context before asking the user to repeat details.
3. Separate confirmed facts, assumptions, and unresolved decisions.
4. Define the smallest coherent scope and explicit non-goals.
5. Name exact files/surfaces the work may read or change.
6. Add observable acceptance criteria and exact verification commands/inspections.
7. Select execution route: current Hermes tools, a specific Arcanea skill, native coding harness, or Publishing House.
8. Define approval boundaries for destructive, external, financial, social, or production actions.
9. Define a reversible rollback.
10. Write the contract without overwriting another contract; read it back and report its path.

## Capture mode

For noisy voice/chat input, preserve a short `Raw capture summary` section, not a full private transcript. Turn fragments into candidate deliverables and mark uncertain claims as `ASSUMPTION`.

## Guardrails

- A contract authorizes only its named scope.
- It never contains credentials or raw secrets.
- Production deploy, paid spend, public posting, account mutation, and canon-breaking changes remain approval-gated even if suggested in the capture.
- Do not execute a substantial task until its acceptance criteria are testable.
