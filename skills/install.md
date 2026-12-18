# 为当前 Agent / Bot 安装 ld-createstory-online

仅在用户或维护者要求安装或更新时执行。安装本技能后，Agent 将按任务类型**分级按需读取**创作、台本润色或轻量工程写文辅助参考，不会在普通编码任务中全量注入文学模块。

## 识别宿主

先确认当前 Agent / Bot 宿主、操作系统、技能扫描目录、Python 3.10+ 与 Git。优先使用宿主原生技能管理器并保留其正常审批流程：

- **Hermes**：先核当前版本帮助；可直接用原生管理器预览、安装与安全审计完整子目录（含 `references/`、`assets/`、`scripts/`）：
  ```sh
  hermes skills inspect LastDreamTeam/LDAI_CreateStoryAgentSkill/skills/ld-createstory-online
  hermes skills install --yes LastDreamTeam/LDAI_CreateStoryAgentSkill/skills/ld-createstory-online
  hermes skills list
  hermes skills audit
  ```
  原生管理器安装后 `maintain.py show` 会报告 `backend: "host-managed-or-copy"`，后续更新与卸载统一由 `hermes skills update` / `hermes skills uninstall --yes ld-createstory-online` 办理；若改用下方 Git 克隆加符号链接方式接入本地 `skills/` 目录，则 `backend` 为 `"git"`。
- **DSH / DSBot**：将完整仓库克隆至当前 profile 受控的技能源目录，将 `skills/ld-createstory-online` 注册或链接到技能扫描路径。
- **Codex / Cursor / Claude Code / Antigravity**：按宿主技能目录规范接入完整的 `skills/ld-createstory-online` 目录（**不要只复制单份 `SKILL.md`**，否则将缺失所有按需加载参考与维护脚本）。

## 获取完整技能

唯一默认源为 `https://github.com/LastDreamTeam/LDAI_CreateStoryAgentSkill.git`，默认分支 `main`，子目录 `skills/ld-createstory-online`。选择业务工程目录之外、用户可写且长期保留的 `<REPO_DIR>`：

```sh
git clone --branch main --single-branch https://github.com/LastDreamTeam/LDAI_CreateStoryAgentSkill.git "<REPO_DIR>"
git -C "<REPO_DIR>" remote get-url origin
git -C "<REPO_DIR>" status --porcelain --untracked-files=all
```

Unix 可使用目录符号链接；Windows 在确认宿主支持目录联接时，可使用 PowerShell：

```powershell
New-Item -ItemType Junction -Path "<宿主技能目录>\ld-createstory-online" -Target "<REPO_DIR>\skills\ld-createstory-online"
```

若目标路径已有同名目录，先核实来源，不覆盖人工文件。

## 安装验收

1. 在完整技能目录执行状态检查：

```sh
python -B scripts/maintain.py show
python -B scripts/maintain.py check --force
```

确认返回 `status: "ready"` 与当前版本号（默认 7 天节流检查、`auto_update: false`）。

2. 在同一宿主会话中验证发现与按需读取：让 Agent 报出技能名称、当前版本，并分别打开 [踩坑清单与自检表](ld-createstory-online/references/pitfalls-and-cases.md) 与 [工程文本轻量润色](ld-createstory-online/references/dev-writing-helper.md)，确认参考文件完整可读。
