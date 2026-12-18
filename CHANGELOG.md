# Changelog

## 0.1.1 - 2026-12-19

- 整合三路隔离上下文模拟实测（0/1 档工程路由、2 档虚构口播台本、2 档对抗烂稿诊断）与 Hermes 原生技能管理器实测反馈：
  - 明确 `SKILL.md`「6 秒快检」仅适用于 2 档创作/润色（1 档工程辅助不套用文学快检），并明确跨阶段复合任务允许按阶段增量补读参考。
  - 将 `SKILL.md` frontmatter 的 `platforms` 与 `metadata.hermes.tags` 改为标准 YAML 块列表，避免在 `hermes skills inspect` 富文本预览中被误吞；同步细化 `skills/install.md` 的 Hermes 预览/安装/审计/卸载说明。
  - 新增反模式 **P11（无中生有与虚假美化）**，在自检门禁与术语表中显式补入**跨分句主语暗换**、**前后行为前提一致性**与**未明时空数字防脑补**。
  - 在 `intake-and-boundaries.md` 补充“原始草稿自带 C 类禁区词 vs 锚点锁定”冲突优先级与虚拟角色见证者正例；在 `collaboration-workflow.md` 增加多方案 4 轴至少分化 3 轴硬标准与混拼二次复检要求；在 `genre-and-spoken-polish.md` 补充跨词三连上声加多音字复合词处理细则。
  - 在 `craft-and-techniques.md` 引入跨题材短例并收敛重复长句至案例库链接，降低跨文档复贴与模板过拟合风险；统一 `dev-writing-helper.md` Commit 摘要字数口径（40 字以内，通常 15–30 字）。

## 0.1.0 - 2026-12-18

- 首次发布 `ld-createstory-online` 技能包与完整仓库骨架。
- 建立三级按需加载机制（0 档不触发 / 1 档工程注释与 Commit 轻量润色 / 2 档创作与台本润色路由），避免非文案任务过度注入。
- 沉淀脱敏后的需求定调与信息边界、叙事与润色手法工具箱、体裁分型与口播/TTS 声韵规范、十大反模式与 10 组 Before → After 对照案例库、30+ 专业术语速查词典，以及多轮共创协作协议。
- 配套发布 `skills/install.md`、`scripts/maintain.py` 及 `tests/test_skill_contract.py` 契约/链接/脱敏测试。
