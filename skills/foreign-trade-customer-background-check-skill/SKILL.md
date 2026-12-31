---
name: foreign-trade-customer-background-check-skill
description: 外贸客户背调模型 (Foreign Trade Customer Background Check Model). Use when finding B2B prospects or continuing a candidate list, researching or updating named companies, assessing supplier-buyer fit, verifying business contact paths, or exporting evidence-backed customer investigations. 适用于外贸找客户、开发客户、继续找一批候选、客户背调/背景调查、核实公司主体、联系人与采购路径核验、合作可行性判断、导出背调报告、把背调结果保存或同步到 Twenty CRM。
compatibility: Works with any Agent Skills host (Claude Code, Claude.ai, Codex, Google Antigravity, Gemini CLI, Hermes). Web search/source reading depend on host tools; optional validators need Python 3.10+.
metadata:
  version: "1.0.1"
  author: chengtxya142-prog
  homepage: https://github.com/chengtxya142-prog/Foreign-Trade-Customer-Background-Check-Skill
---

# 外贸客户背调模型 · Foreign Trade Customer Background Check Model V1.0.1

Skill ID: `foreign-trade-customer-background-check-skill`.

## Entry

There are two routes. Read [discovery and execution gate](references/discovery-and-gate.md) for both.

**Named target (direct check).** When the operator names a company (by name, website, email or social link) and asks to check or research it, e.g. "对 Wellbots 进行背调", start the research at once: the request itself authorizes it. Do not show a profile card, register a candidate for selection or ask for a start confirmation. Use seller context only if it is retrievable from saved defaults or stated by the operator; otherwise research the target side fully and mark seller fit "未评估（未提供供方画像）". At the end, offer once in one line to add a fit assessment if the operator gives their company and products.

**Prospect discovery (finding new customers):**

1. Check relevant host capabilities. Then confirm who the operator is: show the operator profile card (`PROFILE-r1`: company, industry, products, markets, customer types, cooperation objective) unchecked, prefilled only from retrievable defaults, and wait for explicit confirmation. No mode or time pressure skips this for discovery; with no default, ask and wait. Edits change this run's snapshot, not the defaults.
2. Recommend editable keywords or accept operator-only terms; obtain keyword confirmation before prospect discovery.
3. Show ten candidates initially by default; require an explicit quantity for each additional batch. Show unchecked candidates with company, country, website, preliminary match reason and inspected discovery source.
4. Wait for explicit selection plus final start confirmation before researching any candidate. A missing UI control is not permission: use candidate IDs and explicit textual confirmation. Before showing the profile card, check for an inline widget tool (in Claude apps it may be deferred; search for it) as described in [intake forms](references/forms.md). Where the host renders interactive forms, collect the profile card, candidate selection and manual candidates through the [intake forms](references/forms.md); the submitted text is the confirmation basis.
5. Named targets follow the direct-check route above, not this gate. Export-only work bypasses new research.
6. After approval, create one run per selected customer and continue the existing scoped F1–F6 workflow.

## Research and delivery

Read [operating rules](references/rules.md) before research and [output contract](references/output-contract.md) for delivery. For F1 identity and domain checks, [official sources](references/official-sources.md) is an optional starting list. For social media links and any reading through the operator's own logged-in account, follow [social sources](references/social-sources.md).

1. Declare entity, country, scope, mode, required deliverables and source restrictions. Read existing records before researching.
2. Verify identity first, including every email domain to be used, from any source, against the official domain on the company's website or LinkedIn page; follow the pause rule for conflicts. Research business, procurement and timing; then choose a route based on evidence and gaps.
3. Run a quick check first, present it and let the operator choose: save to CRM, pass to a deep check (remaining F2–F6) or stop. Deep work starts on an explicit pass, or at once when the request itself asks for a full or deep check (e.g. "完整背调", "深查"). Match depth to purpose. Preserve useful evidence. Budget exhaustion does not fulfill a required deliverable.
4. Compare buyer conditions with seller capabilities. Separate facts, hypotheses, unknowns and conflicts. Report which action each gap affects.
5. Independently report execution, deliverables, draft readiness, cooperation conditions and handoff. Default to no numerical score.
6. Refresh only affected facts when new evidence arrives; preserve historical dates and judgments. Apply the execution gate to newly scoped research, not a pure export.
7. Produce the requested output. If the current action is to contact the target and no draft was requested, ask once whether to draft it. The optional outreach module is draft-only; actual contact is a separate action, not part of research approval.

Do not transfer a source workflow's module number, fixed headcount, query quota or unapproved scoring policy into this generic model. Apply configured source exclusions before source selection. Read-only authorization and research approval do not authorize outreach or CRM writes.

## Optional CRM sync

To save results into a Twenty CRM workspace, read [Twenty CRM sync](references/crm-twenty.md) first. It is a separate, one-way action after research: check that Twenty tools are really connected, show the write plan, and write only after explicit confirmation of that plan. Without a connected CRM, say so and export instead.

For optional structured JSON and offline checking, see [discovery record](references/discovery-record.md). A pass is not authorization or proof of evidence quality.

## 中文入口

适用于跨行业 B2B 客户发现、客户背调、联系人路径核验、合作可行性判断和定向更新。指定客户背调（如“对 Wellbots 进行背调”）直接开始，不展示画像卡、不登记候选、不要求开始确认；没有可用的供方信息时照常完成客户侧调查，供需匹配标“未评估（未提供供方画像）”，结尾一句话提出可补充画像做匹配评估。找新客户（发现）时先读[执行门](references/discovery-and-gate.md)，开始前须展示操作人画像卡并取得明确确认，如“确认画像 PROFILE-r1”；正式研究先做快查，展示结果后由操作人选择写入 CRM、通过进入深查或停止，深查须明确通过；同一客户沿用同一 Run ID；正式研究、交付、文案就绪、实际发送分别判断。禁止把未知当负面、把检索结束当取得目标、把岗位线索当已验证个人。宿主支持交互表单时，画像卡、候选勾选和手动添加客户用[表单](references/forms.md)，提交原文即确认依据，否则用文字确认；社媒链接可作线索；用操作人已登录账号读取须先征得同意并遵守[社媒来源](references/social-sources.md)的频率与只读限制。需要把结果写入 Twenty CRM 时先读 [CRM 同步](references/crm-twenty.md)：单向写入，先展示写入计划并取得明确确认。
