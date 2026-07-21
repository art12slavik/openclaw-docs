# OpenClaw Docs Skill

`openclaw-docs` is a portable Agent Skill that helps AI coding agents work with OpenClaw using current official documentation, the installed CLI/schema, and the `openclaw/openclaw` source repository.

## What it does

The skill instructs an agent to verify OpenClaw behavior before making recommendations or changes. It covers:

- installation, onboarding, and configuration;
- agents, models, providers, channels, and Gateway operations;
- tools, MCP servers, plugins, skills, automation, and nodes;
- security, upgrades, migrations, and troubleshooting;
- CLI, architecture, source-code questions, and repository development.

It prefers evidence for the user's installed OpenClaw version, protects credentials, starts diagnosis with read-only checks, and treats configuration or live-system mutations carefully.

## Why use it

OpenClaw changes over time, and commands or configuration remembered by an agent may be stale. This skill makes the agent consult first-party sources, distinguish verified facts from assumptions, and validate changes against the actual local version.

## Install

The easiest option is the open Agent Skills CLI, which supports Codex, Claude Code, Cursor, OpenClaw, and many other agents:

```bash
npx skills add art12slavik/openclaw-docs
```

Install globally for the current user:

```bash
npx skills add art12slavik/openclaw-docs --global
```

To target a particular supported agent, add `--agent <agent-id>`.

### Manual installation

Clone the repository to a stable location:

```bash
git clone https://github.com/art12slavik/openclaw-docs.git /path/to/openclaw-docs
```

Then copy or symlink the whole `openclaw-docs` directory into your agent's skills directory. The agent must be able to discover the included `SKILL.md`. Consult the agent's documentation for its project-level or global skills path.

You can also keep the repository anywhere and explicitly tell an agent:

```text
Use $openclaw-docs at /path/to/openclaw-docs to configure or troubleshoot OpenClaw using current official sources.
```

## Requirements and compatibility

- Any agent that supports the common `SKILL.md` Agent Skills format.
- Web or repository access is recommended for current source verification.
- Python 3 is optional and only needed for `scripts/fetch_openclaw_docs.py` when the agent has no native documentation fetcher.
- `agents/openai.yaml` improves discovery in compatible OpenAI clients but is not required by other agents.

## Included files

- `SKILL.md` — core agent instructions and safety rules.
- `references/source-map.md` — routing to authoritative OpenClaw sources.
- `references/playbooks.md` — troubleshooting, configuration, upgrade, and development workflows.
- `scripts/fetch_openclaw_docs.py` — restricted helper for fetching official documentation and repository files.

## Official sources

- [OpenClaw documentation](https://docs.openclaw.ai/)
- [OpenClaw repository](https://github.com/openclaw/openclaw)

This is an independent helper skill and is not an official OpenClaw project.
