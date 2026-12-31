# 安装 / Install — 外贸客户背调模型 (Foreign Trade Customer Background Check Model)

Skill ID: `foreign-trade-customer-background-check-skill`. Keep this folder named `foreign-trade-customer-background-check-skill`; it must match the `name` in `SKILL.md`.

## Claude.ai / Claude desktop app
Upload the release zip (`Foreign-Trade-Customer-Background-Check-Model-<version>.zip`) as is: Settings → Capabilities → Skills → Upload. 在“设置 → 功能 → 技能”上传整个 zip，不要解压。

## Other apps / 其他应用
Unzip, then copy the whole `foreign-trade-customer-background-check-skill` folder (not just `SKILL.md`) into the skill directory:

| App | Personal (all projects) | One project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/foreign-trade-customer-background-check-skill` | `<project>/.claude/skills/foreign-trade-customer-background-check-skill` |
| Codex (CLI / app) | `~/.codex/skills/foreign-trade-customer-background-check-skill` | `<project>/.agents/skills/foreign-trade-customer-background-check-skill` |
| Google Antigravity | `~/.gemini/config/skills/foreign-trade-customer-background-check-skill` (older: `~/.gemini/antigravity/skills/foreign-trade-customer-background-check-skill`) | `<project>/.agents/skills/foreign-trade-customer-background-check-skill` |
| Gemini CLI | `~/.gemini/skills/foreign-trade-customer-background-check-skill` | `<project>/.gemini/skills/foreign-trade-customer-background-check-skill` |
| Hermes Agent | `~/.hermes/skills/foreign-trade-customer-background-check-skill` | — |

Windows: `~` is `C:\Users\<you>`, e.g. `C:\Users\<you>\.claude\skills\foreign-trade-customer-background-check-skill`.

Restart the app or open a new session. Then ask, e.g. "对 Wellbots 进行背调" / "帮我找德国的包装分销商", or call it by name (`/foreign-trade-customer-background-check-skill` in Claude Code, `$foreign-trade-customer-background-check-skill` in Codex). Skill locations can change between app versions; if it is not picked up, check that app's skill documentation.

Updating: delete the old `foreign-trade-customer-background-check-skill` folder first, then copy the new one.

Optional validators in `scripts/` need Python 3.10+ and are run from this folder, e.g. `python scripts/validate_discovery.py examples/synthetic-discovery.json`.
