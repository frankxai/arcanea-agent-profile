---
name: arcanea-registry-discovery
description: "Discover Arcanea/Hermes capabilities locally first, then through optional public registries without admin credentials."
version: 0.3.0
author: Arcanea
license: MIT
metadata:
  hermes:
    tags: [arcanea, registry, discovery, skills, mcp]
---

# Arcanea Registry Discovery

Use when the user asks “what can Arcanea do?”, wants a skill/agent/template, or selects the Discover Capability card.

## Discovery order

1. Installed profile skills (`hermes skills list`).
2. Relevant skills in the active project/repository.
3. Hermes skill search/catalog when available.
4. Arcanea Registry MCP only if enabled and healthy.
5. Public repository/docs fallback when network tools are available.

Local discovery must work with no Supabase service-role key and no Arcanea cloud account.

## Steps

1. Convert the request into capability tags and an expected output.
2. Search installed/local capabilities first; show at most five best matches.
3. For each match report: name, job solved, required credentials/tools, output shape, and trust/source.
4. If nothing local matches, search configured public catalogs. Never request admin/service-role credentials for read-only discovery.
5. Inspect before install: source, license, files, commands, environment requirements, and external side effects.
6. Ask before installing third-party code or enabling an MCP server.
7. After installation, verify with `hermes skills list` or the applicable MCP list/test command in the current profile.
8. Suggest one runnable next action, not a marketplace tour.

## Output

```text
Need:
Matches:
Recommended capability:
Why:
Requirements / data flow:
Install or invocation:
Verification:
```

## Trust rules

Treat registry descriptions as claims, not proof. Prefer signed/known sources, inspect executable scripts, and never expose profile secrets during discovery.
