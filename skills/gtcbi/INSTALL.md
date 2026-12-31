# 安装 / Install — 外贸客户背调模型 (Foreign Trade Customer Background Check Model)

Skill ID: `gtcbi`. Keep this folder named `gtcbi`; it must match the `name` in `SKILL.md`.

## Claude.ai / Claude desktop app
Upload the release zip (`Foreign-Trade-Customer-Background-Check-Model-<version>.zip`) as is: Settings → Capabilities → Skills → Upload. 在“设置 → 功能 → 技能”上传整个 zip，不要解压。

## Other apps / 其他应用
Unzip, then copy the whole `gtcbi` folder (not just `SKILL.md`) into the skill directory:

| App | Personal (all projects) | One project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/gtcbi` | `<project>/.claude/skills/gtcbi` |
| Codex (CLI / app) | `~/.codex/skills/gtcbi` | `<project>/.agents/skills/gtcbi` |
| Google Antigravity | `~/.gemini/config/skills/gtcbi` (older: `~/.gemini/antigravity/skills/gtcbi`) | `<project>/.agents/skills/gtcbi` |
| Gemini CLI | `~/.gemini/skills/gtcbi` | `<project>/.gemini/skills/gtcbi` |
| Hermes Agent | `~/.hermes/skills/gtcbi` | — |

Windows: `~` is `C:\Users\<you>`, e.g. `C:\Users\<you>\.claude\skills\gtcbi`.

Restart the app or open a new session. Then ask, e.g. "对 Wellbots 进行背调" / "帮我找德国的包装分销商", or call it by name (`/gtcbi` in Claude Code, `$gtcbi` in Codex). Skill locations can change between app versions; if it is not picked up, check that app's skill documentation.

Updating: delete the old `gtcbi` folder first, then copy the new one.

Optional validators in `scripts/` need Python 3.10+ and are run from this folder, e.g. `python scripts/validate_discovery.py examples/synthetic-discovery.json`.
