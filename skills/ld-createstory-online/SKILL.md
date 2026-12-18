---
name: ld-createstory-online
description: "Write, revise, and polish Chinese stories, scripts, spoken/TTS monologues, character dialogues, letters, and public copy with strict register control, anonymization, and anti-cliche self-audits. Progressive on-demand loading: skip entirely during pure coding/ops tasks; load ONLY references/dev-writing-helper.md when improving human readability of code comments, Git commits, PRs, or changelogs without injecting literary context."
version: 0.1.1
author: "LD (LastDream / 最后的梦)"
license: "CC-BY-SA-4.0; scripts: AGPL-3.0-only"
platforms:
  - linux
  - macos
  - windows
metadata:
  hermes:
    tags:
      - storytelling
      - scriptwriting
      - copywriting
      - polishing
      - dialogue
      - dev-writing
---

# LD CreateStory Online

面向中文故事、台本、口播/配音稿、角色对白、书信与公开文案的创作、改稿与润色技能；同时为工程开发提供**按需单页加载**的注释与 Commit 人类可读性辅助。

核心目标不是“替作者堆华丽辞藻”，而是**准确听懂创作意图、守住隐私与视角边界、消除 AI 塑料感与常识失误、把字句打磨到像活人说话且耐得住回味**。

## 1. 分级触发与按需加载（避免过度注入）

本技能严格按任务类型分层加载，禁止在无关任务中整包灌入文学规范：

| 档位 | 适用场景 | 加载策略 |
|---|---|---|
| **0 档 · 不触发** | 纯算法实现、修 Bug、环境运维、配置排查，且无对外文本或可读性润色需求 | **不加载任何参考文档**，保持零上下文占用。 |
| **1 档 · 轻量工程辅助** | 写/改代码注释、Git Commit 消息、PR/Issue 描述、CHANGELOG 或简短技术说明，需要更清晰易读 | **仅加载** [工程文本轻量润色](references/dev-writing-helper.md)，**禁止加载**编剧、修辞或口播模块。 |
| **2 档 · 文案与创作模式** | 故事、台本、口播稿、对白、书信、宣传语、公开 README 叙事文案的撰写、拆解与多轮润色 | 先读下方总纲，再按当前步骤从路由表**按需挑选 1–3 篇**参考文档；跨阶段复合任务（如单轮同时要求脱敏、声韵、多版发散与自检）按阶段增量补读，避免为了硬卡篇数漏读关键边界或自检表。 |

### 按当前任务选读参考文档

| 当前任务 | 必读参考 |
|---|---|
| 刚接手需求、分析背景素材、处理敏感/真实经历或人设视角 | [需求定调与信息边界](references/intake-and-boundaries.md) |
| 需要改出文采、调整节奏、去油去塑料感、安排意象或隐晦冷讽 | [叙事手法与润色工具箱](references/craft-and-techniques.md) |
| 判断不同体裁写法，或处理视频口播、配音、TTS 咬字与字幕断句 | [体裁分型与口播声韵规范](references/genre-and-spoken-polish.md) |
| 反复改稿仍不满意、检查逻辑/褒贬/AI 味、或交稿前自检 | [踩坑清单、前后对照案例与自检表](references/pitfalls-and-cases.md) |
| 对齐编剧/文学/口播专业概念，或解读“出戏/念诗感/语域撕裂”等反馈 | [创作与润色专业术语速查](references/glossary.md) |
| 与作者多轮磨稿、保护已定锚点、被要求“出 5 版/10 版” | [多轮共创协作协议](references/collaboration-workflow.md) |
| 编码场景下润色代码注释、Git Commit、PR 或变更说明（不加载文学模块） | [工程文本轻量润色](references/dev-writing-helper.md) |
| 检查技能版本或执行显式安全更新 | [在线维护说明](references/maintenance.md) |

## 2. 六条跨体裁总纲

1. **先分三类素材，再落第一笔**：把用户给的材料明确分成「可进正文」「仅作定调背景（说给 AI 听，绝不照搬）」「隐私/引战禁区」。绝不照搬私下解释情绪用的生活比喻，也绝不无中生有脑补温情关系或未明时空细节。
2. **视角与身份不越位**：严格区分「说话者」「创作者/当事人」「观众」。不编造雇佣身份、人际关系或装不知情的感叹；虚拟角色/代述者不冒领非本人创作的作品归属。
3. **语域统一，克制优于堆砌**：写实困境段绝不突然念古诗或甩网游黑话（如 `彩蛋`、`奇遇`、`伏笔`）；意象宁缺毋滥，高浓度母题全篇只落在最配得上的高潮点一次。
4. **因果饱满处果断断尾**：前句情绪与因果已经蓄满时直接收笔留白，不画蛇添足解释“于是他离开了”“后来他被救了”。
5. **给多方案就给真差异，锁锚点就一字不改**：出多版时必须在结构、节奏、修辞或落点上真正分化，严禁同骨架换皮；用户确认保留的片段逐字锁定，不得顺手改写。
6. **先自审，再交稿**：发给用户前必须完成下方 6 秒快检，把算术错误、时间矛盾、褒贬反噬、近距撞词与 AI 紫文拦截在自己手里。

## 3. 交稿前 6 秒快检（仅 2 档创作/润色必过）

> **作用域边界**：本节面向 **2 档**创作与润色输出；**1 档**工程文本辅助无需套用文学/口播快检，仅按 [dev-writing-helper.md](references/dev-writing-helper.md) 核验事实准确、边界约束、脱敏及仓库既有规范。高风险敏感叙述或多方案改稿在通过本 6 秒快检外，还须对照 [pitfalls-and-cases.md](references/pitfalls-and-cases.md) 的 10 项强制自检门禁逐条复核。

- **主语与视角对不对？** 说话者有没有越权自夸、冒领作者身份、摆不合年龄的架子或替观众总结中心思想？
- **隐私与公关稳不稳？** 有没有泄露具体亲属/纠纷/合作方靶子？有没有卖惨、凡尔赛、伸手党感或引战火药味？
- **逻辑、算术与时间通不通？** 数量比（如「万分之一」与「寥寥几人」）、时间线（如「下午」与「连夜」）、行为动因（如「被迫折返」与「奔向归途」）是否自洽？
- **词性与语域打不打架？** 有没有贬义词正用、大词小用、小学生陈词（`光阴`、`欢喜`、`心之所向`）、破沉浸词（`彩蛋`、`奇遇`、`伏笔`）？
- **读出来顺不顺、重不重？** 默读一遍（口播稿尤其注意双元音粘连、多音字与气口）；跨相邻两句查重字与意象撞车（如连用两次「前路」）。
- **能不能再砍短一截？** 删掉冗余过渡词、行程流水账与结果后的重复解释，意思是否更锋利？

## 4. 在线维护

日常创作、润色或写注释时**无需**联网查版本。仅在安装验收、专门维护或用户要求时，在完整技能目录执行：

```sh
python -B scripts/maintain.py show
python -B scripts/maintain.py check --force
```

详细更新规则见 [maintenance.md](references/maintenance.md)。
