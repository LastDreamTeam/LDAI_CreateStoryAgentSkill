# SPDX-License-Identifier: AGPL-3.0-only
"""ld-createstory-online 的本地版本检查与显式 fast-forward 更新工具。"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import urllib.request
from urllib.parse import urlsplit
import zipfile

NAME = "ld-createstory-online"
REPOSITORY = "LastDreamTeam/LDAI_CreateStoryAgentSkill"
ORIGIN = "https://github.com/" + REPOSITORY + ".git"
VERSION_URL = (
    "https://raw.githubusercontent.com/" + REPOSITORY + "/main/skills/" + NAME + "/assets/version.json"
)
SKILL = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = {"schema": 1, "interval_days": 7, "auto_update": False}


def parse_version(value: str) -> tuple[int, ...]:
    """Google: 校验严格的 X.Y.Z 语义化版本号并返回可比较的整数元组。"""
    if not isinstance(value, str) or not re.fullmatch(r"\d+\.\d+\.\d+", value):
        raise ValueError("Expected a stable semantic version")
    return tuple(map(int, value.split(".")))


def read_json(file: Path, default: dict | None = None) -> dict:
    """Google: 读取 UTF-8 JSON 文件；缺失且提供默认值时返回浅拷贝。"""
    if not file.exists() and default is not None:
        return dict(default)
    return json.loads(file.read_text(encoding="utf-8-sig"))


def write_json(file: Path, obj: dict) -> None:
    """Google: 先写入同目录临时文件再原子替换目标 JSON，避免中断导致半截损坏。"""
    temp = file.with_suffix(file.suffix + ".tmp")
    temp.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    # Google: 使用同目录 rename/replace 保证落盘原子性，不留下半写入状态。
    temp.replace(file)


def remote_manifest() -> dict:
    """Google: 从 raw.githubusercontent.com 拉取并校验远端 version.json 清单。"""
    request = urllib.request.Request(VERSION_URL, headers={"User-Agent": NAME})
    with urllib.request.urlopen(request, timeout=10) as response:
        # Google: 校验重定向后的最终主机名，防止被跳转至非预期域名。
        if urlsplit(response.url).hostname != "raw.githubusercontent.com":
            raise ValueError("Unexpected version endpoint redirect")
        data = json.loads(response.read(65536))
    if data.get("name") != NAME or data.get("repository") != REPOSITORY:
        raise ValueError("Unexpected remote skill identity")
    parse_version(data["version"])
    return data


class Maintainer:
    """Google: 管理本机外部状态目录、节流版本检查以及安全的 fast-forward Git 更新。"""

    def __init__(self, skill: Path = SKILL, data_root: str | None = None):
        """Google: 绑定技能目录并将配置与快照隔离存放到技能目录之外的本地状态目录。"""
        self.skill = Path(skill).resolve()
        self.manifest = read_json(self.skill / "assets/version.json")
        if self.manifest.get("name") != NAME or self.manifest.get("repository") != REPOSITORY:
            raise ValueError("Unexpected local skill identity")
        parse_version(self.manifest["version"])
        # Google: 默认状态目录放在用户本地数据区而非仓库内，避免污染 Git 工作树。
        base = (
            Path(data_root)
            if data_root
            else Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".local/state") / "LDAICreateStorySkill"
        )
        # Google: 对技能绝对路径取短哈希，确保同一主机多份独立安装互不串配置。
        instance = hashlib.sha256(str(self.skill).encode("utf-8")).hexdigest()[:16]
        self.data = base.expanduser().absolute() / NAME / instance
        self.data.mkdir(parents=True, exist_ok=True)
        self.config_file = self.data / "config.json"
        self.state_file = self.data / "state.json"

    @contextmanager
    def lock(self):
        """Google: 使用 O_EXCL 独占创建锁文件，阻止同一实例并发维护冲突。"""
        file = self.data / "maintenance.lock"
        descriptor = os.open(file, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            os.write(descriptor, str(os.getpid()).encode("ascii"))
            yield
        finally:
            os.close(descriptor)
            file.unlink(missing_ok=True)

    def config(self) -> dict:
        """Google: 读取并校验检查间隔与自动更新开关；配置非法时报错保留原文件不静默覆盖。"""
        value = read_json(self.config_file, DEFAULT_CONFIG)
        # Google: 使用精确 type 判断排除 bool 是 int 子类带来的误判。
        if (
            value.get("schema") != 1
            or type(value.get("auto_update")) is not bool
            or type(value.get("interval_days")) is not int
            or not 1 <= value["interval_days"] <= 365
        ):
            raise ValueError("Invalid configuration; preserved for inspection")
        if not self.config_file.exists():
            write_json(self.config_file, value)
        return value

    def git(self, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        """Google: 在技能目录上下文执行 Git 子进程，Windows 下禁用控制台弹窗。"""
        result = subprocess.run(
            ["git", "-C", str(self.skill), *args],
            capture_output=True,
            text=True,
            timeout=120,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        if check and result.returncode:
            raise RuntimeError("Git command failed: " + args[0])
        return result

    def backend(self) -> str:
        """Google: 判断当前安装属于官方 Git 克隆还是宿主托管副本。"""
        try:
            repo = Path(self.git("rev-parse", "--show-toplevel").stdout.strip()).resolve()
            origin = self.git("remote", "get-url", "origin").stdout.strip()
            if repo / "skills" / NAME == self.skill and origin.rstrip("/") in (ORIGIN, ORIGIN[:-4]):
                return "git"
        except (OSError, RuntimeError, subprocess.TimeoutExpired):
            pass
        return "host-managed-or-copy"

    def show(self) -> dict:
        """Google: 返回当前技能版本、安装方式、外部状态路径与维护配置。"""
        return {
            "status": "ready",
            "name": NAME,
            "version": self.manifest["version"],
            "backend": self.backend(),
            "skill_dir": str(self.skill),
            "data_dir": str(self.data),
            "config": self.config(),
            "state": read_json(self.state_file, {}),
        }

    def check(self, force: bool = False) -> dict:
        """Google: 按配置周期节流查询远端版本清单，失败时不改动已安装内容。"""
        config = self.config()
        state = read_json(self.state_file, {})
        now = dt.datetime.now(dt.timezone.utc)
        last = state.get("last_attempt")
        # Google: 未到检查周期且未传 --force 时直接跳过联网，减少日常打扰。
        if (
            last
            and not force
            and (now - dt.datetime.fromisoformat(last)).total_seconds() < config["interval_days"] * 86400
        ):
            return {"status": "not_due", "installed": self.manifest["version"], "latest": state.get("latest")}
        state["last_attempt"] = now.isoformat()
        try:
            remote = remote_manifest()
        except Exception:
            state["last_error"] = "official_version_check_failed"
            write_json(self.state_file, state)
            raise RuntimeError("Official version check failed; installed content was not changed")
        state.update(last_success=now.isoformat(), latest=remote["version"], last_error=None)
        write_json(self.state_file, state)
        status = (
            "update_available"
            if parse_version(remote["version"]) > parse_version(self.manifest["version"])
            else "up_to_date"
        )
        return {"status": status, "installed": self.manifest["version"], "latest": remote["version"]}

    def snapshot_files(self):
        """Google: 遍历技能目录普通文件用于备份快照，遇到内部软链或目录联接立即阻断。"""
        for directory, folders, files in os.walk(self.skill, followlinks=False):
            for folder_name in folders:
                child = Path(directory) / folder_name
                attributes = getattr(child.lstat(), "st_file_attributes", 0)
                # Google: 拒绝跟踪符号链接与 Windows Reparse Point，避免误打包外部路径。
                if child.is_symlink() or attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                    raise RuntimeError("Linked directory inside the skill requires review before updating")
            for file_name in files:
                file = Path(directory) / file_name
                if file.is_file() and not file.is_symlink():
                    yield file

    def sync(self, idle: bool = False, approve: bool = False, force: bool = False) -> dict:
        """Google: 仅在获准、空闲、main 分支干净且可 fast-forward 时先快照再合并更新。"""
        checked = self.check(force)
        latest = checked.get("latest")
        if not latest or parse_version(latest) <= parse_version(self.manifest["version"]):
            return checked
        if not (approve or self.config()["auto_update"]):
            return {**checked, "status": "update_confirmation_required"}
        if not idle:
            return {**checked, "status": "deferred_until_idle"}
        if self.backend() != "git":
            return {**checked, "status": "use_host_update_manager"}
        if self.data.resolve().is_relative_to(self.skill):
            raise RuntimeError("State directory must be outside the skill before updating")
        if self.git("branch", "--show-current").stdout.strip() != "main":
            raise RuntimeError("Pinned or non-main branch preserved")
        original_head = self.git("rev-parse", "HEAD").stdout.strip()
        if self.git("status", "--porcelain", "--untracked-files=all").stdout.strip():
            raise RuntimeError("Local modifications preserved; update stopped")
        self.git("fetch", "--no-tags", "origin", "main")
        fetched_head = self.git("rev-parse", "--verify", "FETCH_HEAD^{commit}").stdout.strip()
        fetched = json.loads(self.git("show", f"{fetched_head}:skills/{NAME}/assets/version.json").stdout)
        # Google: 核对远端实际提交内的清单版本与此前检查结果一致，防更新窗口内版本漂移。
        if fetched.get("name") != NAME or fetched.get("repository") != REPOSITORY or fetched.get("version") != latest:
            raise RuntimeError("Upstream changed after the check; check again before updating")
        if self.git("merge-base", "--is-ancestor", original_head, fetched_head, check=False).returncode:
            raise RuntimeError("History is not fast-forward; update stopped")
        files = list(self.snapshot_files())
        snapshots = self.data / "backups"
        snapshots.mkdir(exist_ok=True)
        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        snapshot = snapshots / ("skill-" + stamp + ".zip")
        with zipfile.ZipFile(snapshot, "w", zipfile.ZIP_DEFLATED) as archive:
            for file in files:
                archive.write(file, file.relative_to(self.skill))
        if self.git("status", "--porcelain", "--untracked-files=all").stdout.strip():
            raise RuntimeError("Worktree changed during snapshot; update stopped")
        self.git("merge", "--ff-only", "--no-overwrite-ignore", fetched_head)
        self.manifest = read_json(self.skill / "assets/version.json")
        return {"status": "updated", "version": latest, "snapshot": str(snapshot)}


def main() -> int:
    """Google: 解析命令行子命令并以 ASCII 安全 JSON 格式输出维护结果。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("show")
    for cmd_name in ("check", "sync"):
        item = sub.add_parser(cmd_name)
        item.add_argument("--force", action="store_true")
        if cmd_name == "sync":
            item.add_argument("--idle", action="store_true")
            item.add_argument("--approve-update", action="store_true")
    cfg = sub.add_parser("config")
    cfg.add_argument("--interval-days", type=int, choices=range(1, 366))
    cfg.add_argument("--auto-update", choices=("on", "off"))
    args = parser.parse_args()
    try:
        app = Maintainer(data_root=args.data_root)
        with app.lock():
            if args.command == "show":
                result = app.show()
            elif args.command == "check":
                result = app.check(args.force)
            elif args.command == "sync":
                result = app.sync(args.idle, args.approve_update, args.force)
            else:
                current = app.config()
                if args.interval_days is not None:
                    current["interval_days"] = args.interval_days
                if args.auto_update is not None:
                    current["auto_update"] = args.auto_update == "on"
                write_json(app.config_file, current)
                result = app.show()
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}, ensure_ascii=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
