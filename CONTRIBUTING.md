# Contributing

1. **保持本公开仓库完全脱敏**：严禁提交任何真实个人隐私、家庭或合作纠纷原貌、本机绝对路径、私人邮箱、真实公网/内网 IP 或凭据令牌；新增案例一律先抽象脱敏再入库。
2. **保持按需加载与精炼密度**：新增经验按主题归入 `skills/ld-createstory-online/references/` 对应模块，并同步维护 `SKILL.md` 路由表，不向主入口堆砌长篇正文。
3. **运行测试验收**：修改文档或脚本后，运行 `python -m unittest discover -s tests -v`，确认全部契约、相对链接与脱敏扫描测试通过。
4. **公开提交规范**：提交说明遵循 [LastDreamTeam/LDAI_CodeStyleAgentSkill](https://github.com/LastDreamTeam/LDAI_CodeStyleAgentSkill) 的公开仓库提交规范（首行摘要，空行后写 `##问题：` 与 `##解决：`）。
