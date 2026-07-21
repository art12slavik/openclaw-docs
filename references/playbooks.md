# OpenClaw playbooks

## Contents

- [Read-only troubleshooting](#read-only-troubleshooting)
- [Configuration change](#configuration-change)
- [Upgrade or migration](#upgrade-or-migration)
- [Repository development](#repository-development)
- [Source-backed response](#source-backed-response)

## Read-only troubleshooting

Run the smallest relevant commands, in this order, stopping when the failing layer is clear:

```bash
openclaw --version
openclaw status
openclaw status --all
openclaw gateway probe
openclaw gateway status
openclaw doctor
openclaw channels status --probe
openclaw logs --follow
```

Do not leave a follow-mode command running indefinitely. Capture a bounded sample when automation permits it.

Interpret the first failure:

1. Invalid config or doctor error → inspect exact live schema and current config.
2. Gateway not reachable → inspect service/runtime status and Gateway logs.
3. Gateway healthy but channel probe fails → inspect that channel's auth, pairing, sender policy, and transport page.
4. Agent responds but lacks capabilities → inspect effective tool profile, per-agent tool rules, sandbox, and skill allowlist.
5. Provider/model request fails → inspect provider auth, model id/catalog, compatibility settings, and the direct provider error.
6. Node-only capability fails → inspect pairing, node online state, permissions, and host selection.

Redact secrets and personal channel identifiers before sharing output.

## Configuration change

1. Record `openclaw --version` and identify the active profile/config path.
2. Resolve the exact schema node with the installed schema or Gateway path lookup.
3. Read the current value with the supported config getter or a narrowly scoped file read.
4. Prepare a minimal diff and explain whether it hot-applies or requires restart.
5. Apply only after change authorization is established.
6. Validate the config, run `openclaw doctor`, and repeat the relevant status/probe.

Prefer `openclaw config set <path> <value>` for a simple supported scalar change when it preserves the user's intended representation. Use a structured edit for complex JSON5 only when necessary. Never replace `~/.openclaw/openclaw.json` wholesale for a one-field change.

## Upgrade or migration

1. Capture the current version, installation method, active plugins, and backup/rollback path.
2. Read the official updating or migration page plus release notes for every skipped breaking boundary.
3. Check runtime requirements and plugin compatibility before installing.
4. Preview config migrations and distinguish automatic repair from destructive or irreversible cleanup.
5. Upgrade only within the user's authorized scope.
6. Verify version, Gateway health, doctor output, channels, critical tools, and automations.

Do not use `latest` blindly when the user requested a pinned version or reproducible deployment.

## Repository development

1. Read the root `AGENTS.md` and any closer nested `AGENTS.md` before edits.
2. Inspect local `docs/` and source at the checked-out commit before current web docs.
3. Use repository-provided package manager and scripts; do not infer commands from unrelated Node projects.
4. Keep generated config docs/schema in sync when repository instructions require it.
5. Run focused tests first, then broader validation proportional to the change.
6. Cite file paths and commit/tag when explaining internal behavior.

## Source-backed response

Use this compact shape:

1. Direct answer or recommendation.
2. Exact supported command/config snippet, if needed.
3. Version caveat or safety consequence, if material.
4. Direct links to the specific official docs or repository files.

Clearly label:

- **Documented:** stated in official docs.
- **Verified locally:** observed from installed CLI, schema, status, or source checkout.
- **Inferred from source:** reasoned from implementation rather than promised public behavior.
- **Uncertain:** official sources do not establish the claim.
