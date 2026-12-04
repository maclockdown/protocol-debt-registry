# Adapters

Assistants that read the Agent Skills format natively only need the folder copied to their skills directory (see the main README). These adapters are for tools that read project rules instead.

Each adapter only points to `SKILL.md`. Copy the whole `protocol-debt-registry/` folder into your project first, so the pointer resolves.

| File | For | Place it at |
| --- | --- | --- |
| `AGENTS.md.snippet` | Codex, Copilot, Cursor and other tools that read `AGENTS.md` | append to your project's `AGENTS.md` |
| `cursor-rule.mdc` | Cursor | `.cursor/rules/protocol-debt-registry.mdc` |
| `GEMINI.md.snippet` | Gemini CLI | append to your project's `GEMINI.md` |

Status: untested. The adapters make no network calls and change no files by themselves.
