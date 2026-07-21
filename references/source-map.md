# Official source map

Use this file to choose the narrowest official source. Do not load every page.

## Discovery

- Documentation index: <https://docs.openclaw.ai/llms.txt>
- Full documentation corpus: <https://docs.openclaw.ai/llms-full.txt>
- Documentation home: <https://docs.openclaw.ai/>
- Official repository: <https://github.com/openclaw/openclaw>
- Repository releases: <https://github.com/openclaw/openclaw/releases>
- Repository changelog: <https://github.com/openclaw/openclaw/blob/main/CHANGELOG.md>

Append `.md` to an OpenClaw documentation page URL for a clean Markdown representation.

## Topic routes

| Topic | Start here | Version-specific check |
|---|---|---|
| First install and onboarding | `https://docs.openclaw.ai/start/getting-started.md` | `openclaw --version`, `openclaw onboard --help` |
| CLI commands | `https://docs.openclaw.ai/cli/index.md` | `openclaw <command> --help` |
| Configuration workflow | `https://docs.openclaw.ai/gateway/configuration.md` | live config schema and current value |
| Configuration field map | `https://docs.openclaw.ai/gateway/configuration-reference.md` | `openclaw config schema` or path-scoped Gateway schema lookup |
| Agents and sessions | `https://docs.openclaw.ai/gateway/config-agents.md` | live schema |
| Tools and custom providers | `https://docs.openclaw.ai/gateway/config-tools.md` | live schema and provider diagnostics |
| Channels | find the exact `channels/<name>` page through `llms.txt` | channel status/probe and live schema |
| Gateway operations | `https://docs.openclaw.ai/cli/gateway.md` | `openclaw gateway --help` and status/probe |
| Skills | `https://docs.openclaw.ai/tools/skills.md` | installed skill paths, allowlists, and snapshot |
| Plugins | find `plugins` and `plugins/manifest` through `llms.txt` | installed plugin inspect output |
| MCP | find `mcp` through `llms.txt`; also inspect configuration reference | live schema and projected runtime tools |
| Automation | find the exact `automation/*` page through `llms.txt` | current job/task status and CLI help |
| Models and providers | find exact provider/model pages through `llms.txt` | installed catalog, auth state, live schema |
| Security and sandboxing | find `gateway/security` and `gateway/sandboxing` through `llms.txt` | current policy, exposure, and audit output |
| Troubleshooting | `https://docs.openclaw.ai/help/troubleshooting.md` | installed status, doctor, probe, and logs |
| Updating and migrations | find `install/updating` and the relevant migration page through `llms.txt` | current version, target version, release notes |
| Architecture and internals | local checkout docs and source, then official repository | tag or commit matching the deployment |

## Source interpretation

- Treat installed schema and CLI help as authoritative for the installed binary.
- Treat current docs as authoritative for current public behavior.
- Treat repository source at a matching tag as authoritative for implementation details of that release.
- Treat `main` as potentially newer than a user's installation.
- Treat issues, pull requests, and discussions as evidence of ongoing work, not released behavior, unless merged and present in the relevant release.
