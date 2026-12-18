# LDAI CreateStory Agent Skill

面向中文故事、台本、口播/配音稿、角色对白、书信与公开文案的 AI 编剧与润色技能（`ld-createstory-online`），同时为编码场景提供**按需单页加载**的代码注释与 Git Commit 人类可读性辅助。

**源码版本 0.1.1** · [Agent 安装说明](skills/install.md) · [技能入口](skills/ld-createstory-online/SKILL.md) · [更新记录](CHANGELOG.md) · [English](README.en.md)

---

## 为什么做这套技能

多轮高强度改稿实践反复证明，AI 写文最让创作者崩溃的通常不是“词汇量小”，而是反复踩中同一批结构性病灶：

- **把背景说明直搬台词**：创作者私下解释情绪用的类比或隐私细节，被原封不动贴进公开台本；
- **塑料感与语域撕裂**：写实困境段里突然堆砌“烛火/寒夜/人海”，或冒出古风文言、`彩蛋`、`奇遇`、`伏笔` 等出戏词；
- **换皮式多方案与低级逻辑错**：要求出 5 版只换近义词，甚至出现算术错、时间线矛盾、贬义词正用与近距撞词；
- **缺乏克制与留白**：核心情绪已经说满，仍画蛇添足解释动作过程，或误改作者已锁定的锚点字句。

`ld-createstory-online` 将这些实战教训脱敏沉淀为**可按需检索的创作规范、前后对照案例、专业术语表与交稿前 10 项自检门禁**，让新会话直接进入专业编辑状态，不必每次从头教起。

---

## 分级按需加载（避免过度注入）

本技能严格按当前任务分级加载，确保**非文案任务零污染**：

| 档位 | 当前任务 | 实际加载范围 |
|---|---|---|
| **0 档 · 不触发** | 纯编码、修 Bug、环境运维与配置排查 | 不加载任何参考文档 |
| **1 档 · 轻量工程辅助** | 优化代码注释、Git Commit、PR/Issue/CHANGELOG 的人类可读性 | 仅加载 [工程文本轻量润色](skills/ld-createstory-online/references/dev-writing-helper.md)（不注入文学/编剧模块） |
| **2 档 · 完整创作润色** | 故事、台本、口播/TTS 稿、角色对白、书信、公开 README 叙事文案 | 从 [SKILL.md](skills/ld-createstory-online/SKILL.md) 路由表按步骤选读 1–3 篇参考文档 |

### 技能模块导航

| 模块 | 解决什么问题 | 文件入口 |
|---|---|---|
| 需求定调与边界 | 素材三分法（可说/仅背景/禁区）、隐私抽象层、视角红线、四反原则与时间压缩校准 | [intake-and-boundaries.md](skills/ld-createstory-online/references/intake-and-boundaries.md) |
| 叙事与润色手法 | 留白断尾、因果即止、单点母题与轻词呼应、点面递进、语域统一、情感硬切、去油四斧 | [craft-and-techniques.md](skills/ld-createstory-online/references/craft-and-techniques.md) |
| 体裁与口播声韵 | 五类体裁判断矩阵 + 口播/TTS 连读避雷、多音字分离、停顿外置与近距撞词扫描 | [genre-and-spoken-polish.md](skills/ld-createstory-online/references/genre-and-spoken-polish.md) |
| 踩坑与对照案例 | 十一大高频反模式（含无中生有/虚假美化）、10 组脱敏 Before → After 演化案例与交稿前 10 项强制自检表 | [pitfalls-and-cases.md](skills/ld-createstory-online/references/pitfalls-and-cases.md) |
| 专业术语速查 | 30+ 编剧/修辞/口播/审稿诊断术语对照表，统一作者与 Agent 的沟通语言 | [glossary.md](skills/ld-createstory-online/references/glossary.md) |
| 多轮共创协作 | 锚点锁定铁律、真差异多方案协议、主动提议删尾权、作者直觉负反馈解码表 | [collaboration-workflow.md](skills/ld-createstory-online/references/collaboration-workflow.md) |
| 工程轻量写文 | 仅用于编码场景的注释意图表达与 Commit/PR 清晰度优化，服从仓库既有代码规范 | [dev-writing-helper.md](skills/ld-createstory-online/references/dev-writing-helper.md) |

---

## 效果对照示例（已脱敏）

| 场景 | 常见 AI 初稿（病灶） | 按本技能自检重写后（效果） |
|---|---|---|
| **口播咬字 + 语义纠偏** | `谁能用它，拿 AI 来做什么，都很重要。`（`AI` + `来` 双元音粘连；焦点偏权限） | `谁在用它，拿 AI 做什么，都很重要。` |
| **被迫离开的克制留白** | `交出去的心力照单全收，承诺却是空头支票，天平失衡，这场交换只能到此为止。`（直译僵硬 + 拖尾说教） | `他盼着，咱的故事终于有着落了。可一等就是两年，承诺终究落空，热忱凉成了灰。`（不用「离开」二字，留白断尾） |
| **重压与单点母题融入** | `几星烛火穿过人海，幸有二三真心相助，照亮了前路。一路理清扛过……`（塑料紫文 + 古风撕裂 + 数量矛盾 + 近距撞词） | `旧账、是非，凭空压下；人心百态，光怪陆离。就在快被现实吞没的时候，所幸，那万分之一的光如一场奇迹，再次照亮了方向。一路理清扛过……` |
| **工程代码注释** | `// 计算目标时间`（废话翻译代码，丢失单位与边界） | `// 先将秒统一为毫秒再扣除输出延迟；保留负值供预滚使用，不在此处截零。` |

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
