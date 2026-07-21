---
name: openclaw-docs
description: Provide current, source-backed guidance for OpenClaw from its official documentation, installed CLI/schema, and openclaw/openclaw repository. Use for OpenClaw setup, onboarding, configuration, agents, models, providers, channels, Gateway operations, tools, MCP, plugins, skills, automation, nodes, security, troubleshooting, upgrades, CLI usage, architecture, source-code questions, and implementation or migration work that depends on accurate OpenClaw behavior.
---

# OpenClaw Docs

Give accurate OpenClaw guidance and make narrow, verifiable changes. Prefer evidence for the user's installed version when it can differ from current public documentation.

## Work portably

- Use whatever read-only capabilities the host agent provides: web search/fetch, a browser, repository search, file reads, or shell commands.
- Do not depend on Codex-specific, Claude-specific, or OpenClaw-specific tool names.
- If web access exists, use the official documentation routes below. If only a shell is available, optionally run `python {baseDir}/scripts/fetch_openclaw_docs.py`.
- If neither the web nor a current local checkout is available, answer from available local evidence and label it as potentially stale.

## Classify the request

Choose the smallest applicable workflow:

1. **Explain or answer** — retrieve the exact official page and answer with a direct link.
2. **Diagnose** — inspect the installed version and read-only status output; explain the cause before changing anything.
3. **Configure or implement** — inspect the live schema and current value before proposing or applying a narrow change.
4. **Develop OpenClaw itself** — use the checked-out repository's `AGENTS.md`, local docs, source, tests, and package scripts at that revision.
5. **Compare versions or discuss releases** — use official releases, tags, and `CHANGELOG.md`; state the versions compared.

## Route sources

Use sources in this order, stopping when the claim is established:

1. **Installed/version-specific truth**
   - Run `openclaw --version` when the installed version matters.
   - For exact configuration fields, prefer the installed `openclaw config schema` or the available Gateway action for path-scoped schema lookup.
   - For exact CLI flags, use `openclaw <command> --help` for the installed binary.
2. **Official documentation**
   - Start at `https://docs.openclaw.ai/llms.txt` as the lightweight index.
   - Fetch an individual page as Markdown by appending `.md`, or request `Accept: text/markdown`.
   - Use `https://docs.openclaw.ai/llms-full.txt` only for broad offline search or when the relevant page cannot be identified.
3. **Official source**
   - Use `https://github.com/openclaw/openclaw` for implementation details, repository instructions, changelog, tags, and releases.
   - Prefer a tag matching the installed version when explaining version-specific internals; otherwise say that `main` may be newer.
4. **Issues and discussions**
   - Use official-repository issues or discussions only for unresolved bugs or maintainer context. Label workarounds as provisional unless documented or merged.

Read [source-map.md](references/source-map.md) for topic routes. Read [playbooks.md](references/playbooks.md) before configuration changes, troubleshooting, upgrades, or repository work.

## Answer from documentation

1. Reduce the question to two to six search terms.
2. Search `llms.txt`, then fetch the best matching page as Markdown.
3. Read the relevant section, not only the search excerpt.
4. Cross-check the installed schema, CLI help, or matching tag when the answer can vary by version.
5. Lead with the answer. Include exact commands or configuration only when supported.
6. Link directly to each official page or repository file used. Distinguish documented fact, source-code inference, and uncertainty.

## Change configuration safely

1. Determine the active OpenClaw version, config path/profile, and target agent or Gateway.
2. Inspect the exact live schema node before editing. Treat the live schema as authoritative for installed configuration.
3. Read the current value and surrounding configuration. Preserve unrelated settings, comments, secret references, and JSON5 structure.
4. Prefer the narrowest supported configuration command or Gateway config operation. Avoid replacing the whole config for one field.
5. Validate after the change with the installed CLI. Restart only if the relevant documentation or runtime says it is required.
6. Re-run the smallest relevant status or probe command and report what changed.

Do not expose tokens, passwords, auth profiles, pairing credentials, or secret-store values. Never invent config keys or assume that a key from `main` exists in an older installation.

## Diagnose before fixing

Start with the read-only ladder in [playbooks.md](references/playbooks.md). Capture the first failing layer: configuration, Gateway/service, authentication, channel transport, tool policy, sandbox, node, or provider/model. Explain the evidence and likely cause. Apply fixes only when the user requested a fix and the scope is clear.

## Handle mutations and security

- Treat install, update, config write, migration, plugin enable/disable, service restart, outbound messaging, credential changes, and destructive repair as state-changing operations.
- Preview the exact target and expected impact before consequential changes. Obtain user approval when the surrounding agent policy requires it.
- Prefer reversible changes and backups for material direct edits.
- Do not weaken sender allowlists, authentication, sandboxing, tool policy, TLS, origin checks, or install policy merely to make an error disappear.
- Treat third-party skills and plugins as untrusted code. Inspect their contents and provenance before enabling them.

## Keep guidance current

When the user asks for current, latest, supported, recommended, or secure behavior, retrieve live official sources during the task. Include the installed version and retrieval date when version drift could matter. If live retrieval fails, say which fallback was used and that it may be stale.
