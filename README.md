# LDAI CreateStory Agent Skill

通用中文创作、改稿与润色技能（`ld-createstory-online`）：覆盖**小说/故事、世界观设定与企划、游戏剧本与角色对白、视频口播/TTS、公开信/公告、敏感现实叙述与产品叙事**，同时为工程与团队协作提供**隔离单页加载**的代码注释、Git Commit、知识库手册与方案文档人类可读性辅助。

**源码版本 0.3.0** · [最新 Release 与标签](https://github.com/LastDreamTeam/LDAI_CreateStoryAgentSkill/releases) · [Agent 安装说明](skills/install.md) · [技能入口](skills/ld-createstory-online/SKILL.md) · [更新记录](CHANGELOG.md) · [English](README.en.md)

---

## 为什么做这套技能

多轮高强度改稿实践反复证明，AI 写文真正拖垮创作者的往往不是“辞藻不够华丽”，而是反复踩中同一批结构性与流程性病灶：

- **沟通内耗与反复失忆**：同一句磨十几轮，加一条新要求就忘掉前面说死的“别啰嗦/别念诗/别搬私下比喻”，反复横跳；
- **把背景说明直搬台词，或无中生有虚假美化**：把创作者私下解释情绪的类比原样贴进台词，或凭空脑补“温暖的家”“挚友”与未明时长；
- **塑料感与语域撕裂**：写实或悬疑段里突然堆砌“烛火/寒夜/人海”，或冒出古风文言、`彩蛋`、`奇遇`、`伏笔` 等出戏词；
- **换皮式多方案与低级逻辑错**：要求出 5 版只换近义词，甚至出现算术错、跨分句主语暗换、褒贬反噬与近距撞词；
- **基础语文硬伤与“看似母语却难懂”的电报腔**：动宾搭配错、句式杂糅、一字反转语义的高危误打（`可以/刻意`、`截至/截止`、`并分为/并非为`），或者为了省字把主语、指代和判断前提全砍光，让文档读起来像解码；
- **非文案任务被过度注入，协作手册却没人兜底**：编码、修 Bug 时不想被塞入编剧规范，但写代码注释、Git Commit、知识库手册、进度卡与方案文档时又需要“说人话、不套娃、不污染灵感原稿”的轻量约束。

`ld-createstory-online` 将这些实战经验脱敏并泛化到多题材场景，配以**三步 IF/THEN 决策树、填空模板（开工定调卡 / 5 行约束账本）、五级冲突仲裁梯、可量化断句/括号红线与 12 项自检门禁**——不仅大模型好用，**轻量/小模型 Agent 也能照表稳定执行**。

---

## 三档按需加载（避免过度注入）

| 档位 | 当前任务 | 实际加载范围 |
|---|---|---|
| **0 档 · 不触发** | 纯编码、修 Bug、环境运维与配置排查 | 零加载 |
| **1 档 · 轻量工程与协作辅助** | 优化代码注释、Git Commit、PR/Issue/CHANGELOG、知识库维护手册、进度卡与预算/技术方案的可读性 | **仅加载 1 页** [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md)（零文学注入、走 1 档 4 条硬门禁） |
| **2 档 · 通用创作润色** | 小说故事、世界观设定与企划、游戏对白、视频口播/TTS、公开信、敏感纪实、产品 README 叙事 | 从 [SKILL.md](skills/ld-createstory-online/SKILL.md)《按步骤选读表》按当前步骤选读 1–2 篇参考 |

### 技能模块导航

| 模块 | 解决什么问题 | 文件入口 |
|---|---|---|
| 需求定调与边界 | 开工 30 秒定调卡、素材 A/B/C 三分法、**原稿改造权限三分级（防污染灵感/原话）**、隐私抽象层、视角红线与四反原则 | [intake-and-boundaries.md](skills/ld-createstory-online/references/intake-and-boundaries.md) |
| 体裁与口播声韵 | **七类跨题材快速定调矩阵**（游戏/小说/口播/公告/纪实/产品/世界观设定）+ TTS 咬字、三连上声复合词、停顿外置与撞词/呼应界限 | [genre-and-spoken-polish.md](skills/ld-createstory-online/references/genre-and-spoken-polish.md) |
| 叙事与润色手法 | 留白断尾、因果即止、单点母题与轻词呼应、点面递进、语域统一、情感硬切、去油四斧 | [craft-and-techniques.md](skills/ld-createstory-online/references/craft-and-techniques.md) |
| 多轮共创与漏斗流程 | 四阶段漏斗收敛（基线→定锚→槽位精雕→全篇连读终审）、5 行约束账本、两轮停滞破局、4 轴防换皮与进度止损 | [collaboration-workflow.md](skills/ld-createstory-online/references/collaboration-workflow.md) |
| 踩坑、跨题材案例与自检 | **P01–P13 反模式（含基础语文硬伤与防电报腔）**、15 组跨题材 Before → After 对照案例、五级冲突仲裁顺序与 **12 项强制自检门禁** | [pitfalls-and-cases.md](skills/ld-createstory-online/references/pitfalls-and-cases.md) |
| 专业术语速查 | 40+ 编剧/修辞/口播/审稿/可读性与协作流程中英术语对照表，统一沟通语言 | [glossary.md](skills/ld-createstory-online/references/glossary.md) |
| 工程与协作写文（1 档） | 代码注释、Commit/PR、知识库手册、进度卡与方案文档可读性优化（去电报腔、防括号套娃、去糙留真），服从仓库既有代码规范 | [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) |

---

## 跨题材效果对照示例（已脱敏）

| 体裁 / 场景 | 常见 AI 初稿（病灶） | 按本技能自检重写后（效果） |
|---|---|---|
| **游戏 NPC 对白** | `这座遗迹见证了文明的兴衰，内部危机四伏，你必须勇敢前行。`（旁白腔说明书） | `别踩左边那块青砖。上个月还有两个不信邪的，装备到现在都没人敢下去捡。` |
| **悬疑/短篇小说** | `他回到家门口，感到一阵不安与恐惧，直觉屋里有人，心跳加速。`（告知式情绪标签） | `钥匙插进锁孔才转半圈，门就自己开了。屋里黑着，饮水机却刚响了一声加热的轻鸣。` |
| **口播咬字 + 留白** | `谁能用它，拿 AI 来做什么……；天平早已失衡，这场交换只能到此为止。`（双元音粘连 + 叠用标点 + 直译拖尾） | `谁在用它，拿 AI 做什么。` / `可一等就是两年，承诺终究落空，热忱凉成了灰。` |
| **产品/工程/协作文档** | `全面赋能生态` / `三镜各有一版能剪入，再追加；闭合的重复单不算实装`（营销八股 / 压缩电报腔 + 死译） | `先用三个必测镜头跑样片，每镜至少一版可剪入再追加预算；仅因重复而关闭的规划单，不算已完成实装。` |

---

## 快速安装

把下面这句话直接发给任意支持技能的 Agent / Bot：

```text
请阅读 https://github.com/LastDreamTeam/LDAI_CreateStoryAgentSkill/blob/main/skills/install.md，为当前宿主安装完整的 ld-createstory-online，并验证版本与按需参考文件齐全。
```

环境前提：支持技能的 Agent 宿主、Python 3.10+（用于维护脚本与契约测试）；Git 克隆安装方式还需本机 Git。详见 [分宿主安装步骤](skills/install.md)。

---

## 检查、更新与测试

在完整技能目录检查状态与显式更新（默认 7 天节流、`auto_update` 关闭，不注册后台任务）：

```sh
python -B skills/ld-createstory-online/scripts/maintain.py show
python -B skills/ld-createstory-online/scripts/maintain.py check --force
python -B skills/ld-createstory-online/scripts/maintain.py sync --idle --approve-update
```

在仓库根目录运行契约、链接与脱敏测试：

```sh
python -m unittest discover -s tests -v
```

## 许可

采用按文件类型分区的双许可方式：Markdown 规范正文与参考文档采用 CC BY-SA 4.0，脚本与测试代码采用 AGPL-3.0-only。详见 [LICENSE](LICENSE) 与 [NOTICE.md](NOTICE.md)。
