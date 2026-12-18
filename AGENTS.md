# LDAI_CreateStoryAgentSkill 维护说明

本仓库是公开分发的 `ld-createstory-online` 技能源，供各类支持技能的 Agent / Bot 按需加载使用。

- **严格公开脱敏**：新增或修改任何案例、正反例、术语说明或测试前，确认不得混入真实个人姓名、家庭隐私、具体合作方纠纷、未公开作品/地标、本机绝对路径、个人邮箱、私网/公网 IP 或凭据令牌。
- **守住按需加载边界**：`skills/ld-createstory-online/SKILL.md` 保持精炼总控与清晰路由索引，避免把长篇案例或文学细节直接灌入主入口；工程轻量辅助保持独立于 `references/dev-writing-helper.md`。
- **版本同步**：变更版本号时同步更新 `skills/ld-createstory-online/SKILL.md`、`skills/ld-createstory-online/assets/version.json`、`README.md`、`README.en.md` 与 `CHANGELOG.md`。
- **提交前验收**：运行 `python -m unittest discover -s tests -v`，确保元数据、相对链接、维护脚本与脱敏扫描全部通过；提交消息遵守公开仓库三段式规范。
