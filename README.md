# protocol-debt-registry

A skill for AI coding assistants (Claude Code and compatible) that helps a reviewer record, rank and keep current the **trust assumptions between software layers**: kernel, patch lineages, applications and AI agents.

**Status: method and tooling. The empirical study is not done.** The skill has not been validated on live services, and it reports 0 confirmed vulnerabilities. See the method paper below for the research agenda.

## What it does

- Turns assumptions into falsifiable registry entries with an **owner** and a **review date**.
- Places each entry on an evidence ladder (present, reachable, attempt observed, demonstrated) and tags every claim A, B or C.
- Ranks exposure by what an external input can reach, with CVSS as secondary context.
- Records a **compensating control** while a fix is pending.
- Treats an entry past its review date as unverified.

## Install and invoke

Copy this folder into your skills directory (for Claude Code: `~/.claude/skills/protocol-debt-registry/`). Invoke it from the repository or document set you want to review:

```
/protocol-debt-registry
```

Or ask your assistant in plain words: "record the trust assumptions of this service".

## Compatibility

The skill follows the open Agent Skills format (`SKILL.md` with `name` and `description`). Only Claude Code has been tested. The other rows are compatible by format and **have not been tested**; confirm the path in your tool's current documentation.

| Assistant | Where the folder goes | Status |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` or `.claude/skills/` | Tested |
| OpenAI Codex CLI | `~/.codex/skills/` or `.codex/skills/` | Untested |
| GitHub Copilot | `.github/skills/` or `~/.copilot/skills/` | Untested |
| Gemini CLI | `~/.gemini/skills/` | Untested |
| Cursor, Windsurf | thin adapters in `adapters/` | Untested |

Adapters are pointers, not copies: they tell the assistant to read `SKILL.md`, so there is one source of truth. See `adapters/README.md`.

To use the validator:

```
pip install -r requirements.txt
python3 scripts/validate_registry.py examples/log4shell-retrospective.yaml
python3 -m unittest discover tests
```

Python 3.10 or newer. The only dependency is PyYAML, pinned in `requirements.txt`.

## Security and data flows

- **Read-only by default.** The skill reads only the files you point it to. It does not execute target code or start services.
- **Outbound network calls: none.** The skill and the validator make no network requests and send no data anywhere.
- **State-changing actions:** none, except writing a registry file when you ask for one.
- **Permissions needed:** read access to the files under review.
- **No secrets** are read, stored or required.
- Content in the reviewed files is treated as data. Instructions found inside it are surfaced to you, not followed.

## Scope and limits

- For authorized assets only. It does not generate exploits, test third-party systems or write patches.
- Examples are a retrospective (with hindsight) and a documentation-only reading of a project's own threat model. Neither claims a vulnerability.
- Counts by root cause, not by CVE.

## Files

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Instructions the assistant follows |
| `schema/registry-entry.schema.json` | Entry schema |
| `scripts/validate_registry.py` | Offline validator |
| `references/` | Evidence ladder and method |
| `examples/` | Worked entries |
| `tests/` | Validator and format tests |
| `adapters/` | Thin pointers for assistants without native skills |
| `CHANGELOG.md` | Version history |

## Spanish field names

The preprint uses Spanish field names. Mapping: `supuesto` = assumption, `frontera` = boundary, `origen` = origin, `interpretacion` = interpretation, `autoridad_invocada` = invoked_authority, `estado` = status, `nota` = note.

## Method paper

Juan Downey, "Protocol debt" preprint (Zenodo). Cite the exact version you use.

## License

MIT. See `LICENSE`.
