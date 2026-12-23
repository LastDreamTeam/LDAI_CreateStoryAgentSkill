# SPDX-License-Identifier: AGPL-3.0-only
"""LDAI_CreateStoryAgentSkill 的契约、按需索引链接、维护 CLI 与脱敏校验测试。"""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "ld-createstory-online"
EXPECTED_REFS = (
    "intake-and-boundaries.md",
    "craft-and-techniques.md",
    "genre-and-spoken-polish.md",
    "pitfalls-and-cases.md",
    "glossary.md",
    "collaboration-workflow.md",
    "dev-writing-helper.md",
    "maintenance.md",
    "CC-BY-SA-4.0.txt",
    "AGPL-3.0-only.txt",
)


class SkillContractTest(unittest.TestCase):
    """Google: 校验技能元数据、按需引用完整性、本地链接、维护脚本行为及公开仓脱敏红线。"""

    def test_manifest_frontmatter_and_references(self) -> None:
        """Google: 确认 version.json 与 SKILL.md 元数据同步，且所有按需参考文件均存在非空。"""
        manifest = json.loads((SKILL_DIR / "assets" / "version.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "ld-createstory-online")
        self.assertEqual(manifest["repository"], "LastDreamTeam/LDAI_CreateStoryAgentSkill")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")

        skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        # Google: 提取 YAML frontmatter 块并校验基本约束，防止宿主解析失败。
        match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", skill_md, flags=re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md 缺少合法的 YAML frontmatter")
        frontmatter = match.group(1)
        self.assertIn(f"name: {manifest['name']}", frontmatter)
        self.assertIn(f"version: {manifest['version']}", frontmatter)
        self.assertIn("description:", frontmatter)
        self.assertNotIn("<", frontmatter, "frontmatter 不得包含尖括号")
        self.assertNotIn(">", frontmatter, "frontmatter 不得包含尖括号")
        # Google: 确认 platforms 与 tags 使用 YAML 块列表而非行内方括号，避免 Hermes inspect 富文本解析吞字。
        self.assertNotIn("platforms: [", frontmatter, "platforms 应使用 YAML 块列表格式")
        self.assertNotIn("tags: [", frontmatter, "tags 应使用 YAML 块列表格式")
        self.assertIn("仅 2 档创作/润色必过", skill_md, "SKILL.md 须明确 6 秒快检不误伤 1 档工程场景")
        self.assertIn("冲突仲裁铁律", skill_md, "SKILL.md 须包含规则冲突优先级仲裁")
        self.assertIn("严禁把案例里的特定意象", skill_md, "SKILL.md 须包含跨题材反过拟合红线")

        pitfalls_md = (SKILL_DIR / "references" / "pitfalls-and-cases.md").read_text(encoding="utf-8")
        self.assertIn("**P11**", pitfalls_md, "pitfalls-and-cases.md 应包含 P11 无中生有与虚假美化条目")
        self.assertIn("**P12**", pitfalls_md, "pitfalls-and-cases.md 应包含 P12 基础语文硬伤条目")
        self.assertIn("**P13**", pitfalls_md, "pitfalls-and-cases.md 应包含 P13 过度压缩电报腔条目")
        self.assertIn("12 项强制自检门禁", pitfalls_md, "pitfalls-and-cases.md 应包含 12 项强制自检门禁")
        self.assertIn("反过拟合红线", pitfalls_md, "pitfalls-and-cases.md 应包含反过拟合红线提示")

        workflow_md = (SKILL_DIR / "references" / "collaboration-workflow.md").read_text(encoding="utf-8")
        self.assertIn("【本句约束账本", workflow_md, "collaboration-workflow.md 应提供可直接套用的约束账本模板")
        self.assertIn("两轮停滞主动破局", workflow_md, "collaboration-workflow.md 应包含两轮停滞硬触发器")

        intake_md = (SKILL_DIR / "references" / "intake-and-boundaries.md").read_text(encoding="utf-8")
        self.assertIn("原话留档区", intake_md, "intake-and-boundaries.md 应明确原话留档不污染边界")

        genre_md = (SKILL_DIR / "references" / "genre-and-spoken-polish.md").read_text(encoding="utf-8")
        self.assertIn("七类跨题材快速定调矩阵", genre_md, "genre-and-spoken-polish.md 应包含七类跨题材定调矩阵")

        dev_md = (SKILL_DIR / "references" / "dev-writing-helper.md").read_text(encoding="utf-8")
        self.assertIn("一次顺读测试", dev_md, "dev-writing-helper.md 应包含一次顺读防电报腔规范")
        self.assertIn("1 档交稿前 4 条硬门禁", dev_md, "dev-writing-helper.md 应包含 1 档硬门禁")

        for ref in EXPECTED_REFS:
            ref_path = SKILL_DIR / "references" / ref
            self.assertTrue(ref_path.is_file(), f"缺少参考文件: {ref}")
            self.assertGreater(ref_path.stat().st_size, 0, f"参考文件为空: {ref}")
            if ref.endswith(".md"):
                self.assertIn(f"references/{ref}", skill_md, f"SKILL.md 路由索引未链接 {ref}")

    def test_markdown_relative_links_resolve(self) -> None:
        """Google: 扫描全仓 Markdown 文件内的相对路径链接，防止断链或拼写漂移。"""
        link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for md_path in ROOT.rglob("*.md"):
            if ".git" in md_path.parts:
                continue
            text = md_path.read_text(encoding="utf-8")
            for raw_target in link_re.findall(text):
                target = raw_target.strip()
                # Google: 跳过外链、纯锚点与 mailto，仅校验仓内相对路径文件是否存在。
                if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                file_part = target.split("#", 1)[0]
                if not file_part:
                    continue
                resolved = (md_path.parent / file_part).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"{md_path.relative_to(ROOT)} 中的相对链接失效: {raw_target}",
                )

    def test_maintain_show_and_config_isolated(self) -> None:
        """Google: 验证 maintain.py show 与 config 在外部临时目录正常工作，不污染技能树。"""
        with tempfile.TemporaryDirectory() as tmp:
            show_proc = subprocess.run(
                [sys.executable, "-B", str(SKILL_DIR / "scripts" / "maintain.py"), "--data-root", tmp, "show"],
                capture_output=True,
                text=True,
                check=True,
            )
            payload = json.loads(show_proc.stdout)
            self.assertEqual(payload["status"], "ready")
            self.assertEqual(payload["name"], "ld-createstory-online")
            self.assertEqual(payload["config"]["interval_days"], 7)
            self.assertEqual(payload["config"]["auto_update"], False)

            cfg_proc = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SKILL_DIR / "scripts" / "maintain.py"),
                    "--data-root",
                    tmp,
                    "config",
                    "--interval-days",
                    "14",
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            updated = json.loads(cfg_proc.stdout)
            self.assertEqual(updated["config"]["interval_days"], 14)

    def test_public_sanitization_guardrails(self) -> None:
        """Google: 扫描全仓文本文件，确保不含私网/公网 IP、凭据令牌、本机绝对路径或私人邮箱。"""
        ipv4_re = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
        allowed_ips = {"127.0.0.1", "0.0.0.0"}
        token_re = re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,})\b")
        # Google: 拦截常见 Windows/Unix 本机用户绝对路径与私人邮箱后缀，保护公开仓库隐私。
        local_path_re = re.compile(
            r"(?:[A-Za-z]:\\Users\\[A-Za-z0-9._-]+\\|/(?:Users|home)/[A-Za-z0-9._-]+/)"
        )
        personal_email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@(?:qq|163|126|gmail|outlook)\.com\b", re.IGNORECASE)

        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            rel = path.relative_to(ROOT)
            for ip in ipv4_re.findall(text):
                parts = [int(p) for p in ip.split(".")]
                if all(0 <= p <= 255 for p in parts) and ip not in allowed_ips:
                    self.fail(f"发现非预期 IPv4 地址 {ip}: {rel}")
            self.assertIsNone(token_re.search(text), f"发现疑似凭据令牌: {rel}")
            self.assertIsNone(local_path_re.search(text), f"发现本机绝对路径: {rel}")
            self.assertIsNone(personal_email_re.search(text), f"发现私人邮箱地址: {rel}")


if __name__ == "__main__":
    unittest.main()
