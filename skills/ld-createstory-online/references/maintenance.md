# 在线版本检查与安全更新

`ld-createstory-online` 采用显式、非侵入式的本地维护脚本 `scripts/maintain.py`：

```sh
python -B scripts/maintain.py show
python -B scripts/maintain.py check --force
python -B scripts/maintain.py sync --idle --approve-update
python -B scripts/maintain.py config --interval-days 7 --auto-update off
```

- **日常免打扰**：日常创作、润色或编码写注释时无需联网检查技能版本；仅在安装验收、专门维护或用户明确要求时调用维护脚本。
- **默认检查周期**：默认每 **7 天**至多触发一次远端版本核对（仅在显式执行维护命令时发生），不注册操作系统后台服务或定时任务。
- **显式安全更新**：`auto_update` 默认关闭；仅在收到 `--approve-update`（或用户明确开启自动更新）且确认 `--idle` 空闲、Git 工作区完全干净、远端提交可 fast-forward 时，才先打包快照备份再执行合并。
- **状态外部隔离**：本地配置、检查状态与备份快照始终存放在技能目录之外的用户本地状态目录（`LOCALAPPDATA/LDAICreateStorySkill` 或 `~/.local/state/LDAICreateStorySkill`），不污染技能 Git 工作树。
