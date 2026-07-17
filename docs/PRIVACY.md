# Privacy and Data Map

Arcanea Agent is designed as a **local-first, bring-your-own-provider** Hermes profile. The base profile does not operate an Arcanea credential proxy and does not require an Arcanea cloud account.

## What lives where

| Data | Default location / owner | Sent externally when |
| --- | --- | --- |
| Provider API keys and OAuth tokens | Hermes local credential/config surfaces | Hermes calls the provider selected by the user |
| Conversations and sessions | Hermes local profile session store | The selected model provider receives prompts needed for inference |
| Project index | Project-local `.arcanea/project.json` | Never by the profile alone |
| Worlds, characters, books, artifacts | User-selected project directory | A tool/provider is explicitly used to process them |
| Task contracts | Project-local `.arcanea/contracts/` | A handoff is explicitly sent to another runtime |
| Provenance events | Project-local `.arcanea/provenance/` | Optional SIS/other adapter is enabled |
| SIS continuity | User-configured `ARCANEA_SIS_HOME` or MCP | Only after optional setup |
| Arcanea Registry | Not wired in v0.3; local/catalog discovery only | A future least-privilege public adapter is explicitly configured |
| Publishing credentials | Isolated `publishing-house` profile | User configures its connectors and approves workflows |

## Profile behavior

- BYOK: provider relationships and billing remain between the user and provider.
- No model credential custody by Arcanea in v0.
- No telemetry is added by this profile.
- Arcanea Registry is not wired in v0.3; discovery uses installed/local skills and configured public catalogs until a least-privilege read-only adapter exists.
- SIS is optional; local project files remain authoritative and usable without it.
- Workflows must not write secrets into project, contract, provenance, or canon files.
- Substantial writes use task contracts and explicit verification.
- Existing files are never silently replaced; workflows propose a diff, create a versioned file, or ask before overwrite.

## What a model may see

The active model receives the current conversation plus local content the agent deliberately loads to complete the task. Do not place credentials, private keys, unreleased sensitive material, or regulated personal data in prompts unless you understand and accept the selected provider's terms.

## Optional integrations

MCP servers, web search, image generation, native coding harnesses, SIS, and Publishing House connectors each have their own data flow. Enabling an integration is an explicit product boundary. Review its command, environment requirements, provider terms, and output destinations before use.

## Export and deletion

Creative artifacts are ordinary files: back them up, version them with Git, move them, or delete them using normal filesystem tools. Hermes profile sessions and memory are managed with Hermes profile/session commands. Removing this profile does not delete project directories created elsewhere.

## Reporting a privacy issue

Open a private security report through the Arcanea repository security channel. Do not paste live API keys, OAuth tokens, private manuscripts, or personal data into public issues.
