---
name: ld-createstory-online
description: "Write, revise, and polish Chinese stories, game scripts, lore documents, character dialogues, spoken/TTS monologues, public letters, and product narratives across genres with structured funnel workflows, constraint tracking, anonymization, basic Chinese grammar/anti-telegraphic guardrails, and anti-cliche self-audits usable even by lightweight models. Progressive on-demand loading: skip entirely during pure coding/ops tasks; load ONLY references/dev-writing-helper.md when improving human readability of code comments, Git commits, PRs, changelogs, technical manuals, or collaborative engineering docs without injecting literary context."
version: 0.3.0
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

通用中文创作、改稿与润色技能：适用于**小说/故事、游戏剧本与世界观设定、角色对白、视频口播/TTS、公开信/公告、敏感现实叙述与产品叙事**等各类体裁；同时为工程与团队协作提供**隔离单页加载**的代码注释、Git Commit、知识库手册与方案文档人类可读性辅助。

本技能设计为**大小模型通用**：用明确的决策树、填空模板、可量化可读性红线与优先级裁决顺序替代抽象空话，确保轻量模型也能不漏约束、不过度注入、既不写华丽紫文也不写“看似母语却难懂”的压缩电报腔，稳定交出顺畅干净的成品。

## 1. 先判档位：三步 IF/THEN 决策树（严防过度注入）

接到任何任务时，按顺序匹配第一条命中的规则，**绝不越档加载无关文档**：

1. **IF** 任务是纯编码、修 Bug、排查配置、运维或脚本执行，且**不需要**写/润色面向人类的说明、注释、提交消息或协作文档 → **【0 档 · 不触发】停止！不加载任何参考文档。**
2. **IF** 任务是在工程或团队协作场景下写或优化**代码注释、Git Commit、PR、Issue、CHANGELOG、知识库维护手册、进度看板卡片、预算/技术方案或协作规范**的可读性 → **【1 档 · 轻量工程与协作文档辅助】只读 1 个文件：[dev-writing-helper.md](references/dev-writing-helper.md)，严禁加载任何文学/剧本/口播参考，跳过下方 2 档快检（改用该页内的 1 档可读性门禁）。**
3. **IF** 任务涉及任何体裁的**中文文案、故事、世界观设定、剧本、对白、口播、书信或公开 README 叙事**的创作、诊断或改稿 → **【2 档 · 创作与润色模式】按下方《按步骤选读表》只读当前步骤对应的 1–2 篇参考**；跨阶段复合任务按步骤增量补读，不要一口气全量灌入。

### 按步骤选读表（2 档专用）

| 我现在正处在哪个步骤 | 只读这 1–2 页 |
|---|---|
| **步骤 1 · 开工定调**：刚拿需求、分清能说/不能说、划分原稿不污染边界、确立角色视角与隐私边界 | [需求定调与信息边界](references/intake-and-boundaries.md) |
| **步骤 2 · 选体裁/写台本**：确定体裁水位（游戏对白/世界观设定/小说/口播/公告/产品），或处理配音/TTS 咬字与标点 | [体裁分型与口播声韵规范](references/genre-and-spoken-polish.md) |
| **步骤 3 · 润色提质**：改出文采、留白断尾、制造落差、去塑料感与去流水账 | [叙事手法与润色工具箱](references/craft-and-techniques.md) |
| **步骤 4 · 多轮磨稿/卡壳破局/定稿总审**：保护锁定句、记约束账本防忘词、连续 2 轮不满意破局、出多版真差异、全篇连读终审 | [多轮共创与漏斗收敛流程](references/collaboration-workflow.md) |
| **步骤 5 · 烂稿诊断与交稿前严审**：排查 P01–P13 反模式（含基础语文硬伤与防电报腔）、核对跨题材对照案例、过 12 项强制自检 | [踩坑清单、跨题材案例与自检表](references/pitfalls-and-cases.md) |
| **随时查阅 · 术语对齐**：快速核对“语域撕裂/主语暗换/电报腔/句式杂糅/气口/约束账本”等术语 | [创作与润色专业术语速查](references/glossary.md) |
| **工程与协作文档辅助（仅 1 档）**：代码注释、Commit、PR、知识库手册、预算/技术方案与协作规范可读性优化 | [工程文本轻量润色](references/dev-writing-helper.md) |
| **维护技能（仅显式要求时）**：查版本与显式安全更新 | [在线维护说明](references/maintenance.md) |

## 2. 六条跨体裁总纲与五级冲突仲裁

> **泛用红线**：参考文档中的案例只演示结构原理与修改思路，**严禁把案例里的特定意象或原句跨题材照搬进不相关的新作品**。

1. **先分素材与改稿边界，再落第一笔**：把输入拆成「A 可进正文」「B 仅作定调背景（绝不照搬原喻）」「C 隐私/引战禁区」，同时守住**原话留档保护区**（灵感库、随手记、日记、引用原文默认不覆写不污染）。绝不无中生有脑补温情关系或未明时空细节。
2. **先定结构与落点，再抠单字辞藻**：叙事顺序、视角立场、体裁水位与核心母题位置未定前，不急着雕琢辞藻；涉及真实外部作品/典故时先核原貌再化用。
3. **语域统一，好懂优于装腔**：同段保持单一语域水位；核心意象只在最重处单点落一次；既不堆砌华丽紫文，也不把主语、指代与判断前提砍成难懂的压缩电报腔，基础语文搭配、断句与标点必须过关。
4. **多轮磨稿必记约束、两轮卡壳必破局**：难句第 2 轮起锁死前后、切入 `[____]` 槽位限字精雕并维护 5 行约束账本；连续 2 轮未过关时停止蒙头换词，主动给结构诊断或历史碎片对照。
5. **给多方案就给真差异，锁锚点就一字不改**：多方案必须在骨架、口语度、意象、落点 4 轴中至少分化 3 轴；作者确认保留的片段逐字锁死。
6. **冲突仲裁铁律（两条规则打架时，严格按此从高到低裁决）**：
   **`1. 事实、隐私与不脑补底线 > 2. 视角与语域沉浸感 > 3. 情绪真实度 > 4. 跨句有意呼应 > 5. 远距机械避重字`**

## 3. 交稿前 6 秒快检（仅 2 档创作/润色必过）

> **作用域边界**：本节仅适用于 **2 档**创作与润色；**1 档**工程与协作文档辅助只按 [dev-writing-helper.md](references/dev-writing-helper.md) 的 4 条硬门禁核验准确、易读、边界与项目规范。高风险敏感文本、多方案或定稿总审前，须再过 [pitfalls-and-cases.md](references/pitfalls-and-cases.md) 的 12 项强制自检门禁。

- **边界与防脑补**：有没有把 B 类私下比喻、C 类隐私靶子搬进正文，或误改原话留档区、擅自脑补温情关系与未明数字？
- **视角与人设**：说话者有没有越权冒领归属、摆年龄架子、讲旁白腔大道理或乱贴职业标签？
- **基础语文、逻辑与主语**：有没有动宾搭配错、句式杂糅、高危反义误字（`截至/截止`、`可以/刻意`、`并分为/并非为`、`的/地/得`）、`、和` 标点冗余，或比例/时间线错、跨分句主语暗换？
- **词性与语域**：有没有贬义词正用、大词小用、小学生套词（`光阴`/`欢喜`/`心之所向`）或破沉浸词（`彩蛋`/`奇遇`/`伏笔`）？
- **声韵、断句与重字**：连同前后两句默读，有没有语音粘连、非标叠用标点（`。……`）、>60 字无断句或三层因果套娃、>35 字句中巨型括号，或 1–2 句内无意撞词？（注意区分 30+ 字外有意呼应！）
- **精炼不电报、留白不残缺**：删掉行程流水账和结果后的重复解释，同时确认没有为了省字砍掉主语、指代对象和必要判断前提。

## 4. 在线维护

日常创作、润色或编码时**无需**联网查版本。仅在安装验收、专门维护或用户要求时，在完整技能目录执行：

```sh
python -B scripts/maintain.py show
python -B scripts/maintain.py check --force
```

详细更新规则见 [maintenance.md](references/maintenance.md)。
