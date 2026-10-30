#!/usr/bin/env python3
"""claude_doctor.py — 体检 Claude Code 会话目录与 .claude.json 项目键。

孤儿 = 会话目录存在，但其中会话记录的真实 cwd 已不存在（多为项目搬家/删除后的残留）。
slug 目录名不可逆推路径（`-` 可能是 `-`、`\\`、`:`、中文等），真实路径从 .jsonl 记录的
cwd 字段取得。

用法:
    uv run claude_doctor.py [--prune] [--yes]
                            [--projects-dir DIR] [--claude-json FILE]

默认只报告。--prune：孤儿目录移入 <projects-dir>/_trash_<日期>/（不真删），
死键从 .claude.json 删除（先整文件备份）。--yes 跳过确认。
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

MAX_SCAN_LINES = 200  # 从每个最新 .jsonl 头部最多读取的行数（cwd 在很前面的记录里）

# 中文 Windows 控制台默认 cp936，打印中文/符号可能抛 UnicodeEncodeError；统一改 UTF-8 输出
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f}{unit}" if unit != "B" else f"{n}B"
        n /= 1024


def dir_size(path: Path) -> int:
    total = 0
    for f in path.rglob("*"):
        if f.is_file():
            try:
                total += f.stat().st_size
            except OSError:
                pass
    return total


def extract_cwd(jsonl: Path) -> str | None:
    """从 .jsonl 头部记录提取真实 cwd；找不到返回 None。"""
    try:
        with jsonl.open(encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f):
                if i >= MAX_SCAN_LINES:
                    break
                line = line.strip()
                if not line or '"cwd"' not in line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                cwd = obj.get("cwd")
                if isinstance(cwd, str) and cwd:
                    return cwd
    except OSError:
        pass
    return None


def truncate(s: str, width: int) -> str:
    return s if len(s) <= width else s[: width - 1] + "…"


def main() -> int:
    ap = argparse.ArgumentParser(description="体检 Claude Code 会话目录与 .claude.json 项目键")
    ap.add_argument("--prune", action="store_true", help="清理：孤儿目录移入回收目录，死键删除（均有备份）")
    ap.add_argument("--yes", action="store_true", help="--prune 时跳过交互确认")
    ap.add_argument("--projects-dir", default=str(Path.home() / ".claude" / "projects"),
                    help="Claude 会话目录所在位置（测试时可指向假数据）")
    ap.add_argument("--claude-json", default=str(Path.home() / ".claude.json"),
                    help=".claude.json 位置（测试时可指向假数据）")
    args = ap.parse_args()

    projects_dir, claude_json = Path(args.projects_dir), Path(args.claude_json)
    if not projects_dir.is_dir():
        print(f"会话目录不存在：{projects_dir}")
        return 1

    # ---------- 会话目录体检 ----------
    rows = []
    for d in sorted(projects_dir.iterdir()):
        # 跳过回收目录与 move_project.py 的 .bak 备份（均非真实会话目录）
        if (not d.is_dir() or d.name.startswith("_trash_")
                or d.name.endswith(".bak") or ".bak-" in d.name):
            continue
        jsonls = list(d.glob("*.jsonl"))
        cwd = extract_cwd(max(jsonls, key=lambda f: f.stat().st_mtime)) if jsonls else None
        if cwd is None:
            status = "未知"  # 无会话记录或未找到 cwd，需人工判断
        else:
            status = "活" if Path(cwd).exists() else "孤儿"
        last = max((f.stat().st_mtime for f in jsonls), default=d.stat().st_mtime)
        rows.append({
            "status": status, "dir": d, "cwd": cwd or "-",
            "size": dir_size(d), "sessions": len(jsonls),
            "last": datetime.fromtimestamp(last).strftime("%Y-%m-%d"),
        })

    order = {"活": 0, "未知": 1, "孤儿": 2}
    rows.sort(key=lambda r: (order[r["status"]], r["dir"].name))
    print(f"{'状态':<4} {'目录':<46} {'大小':>9} {'会话':>4} {'最后使用':<11} 真实路径")
    for r in rows:
        print(f"{r['status']:<4} {truncate(r['dir'].name, 46):<46} {human_size(r['size']):>9} "
              f"{r['sessions']:>4} {r['last']:<11} {truncate(r['cwd'], 70)}")

    orphans = [r for r in rows if r["status"] == "孤儿"]
    unknown = [r for r in rows if r["status"] == "未知"]
    print(f"\n共 {len(rows)} 个会话目录：活 {sum(1 for r in rows if r['status'] == '活')}，"
          f"孤儿 {len(orphans)}，未知 {len(unknown)}")

    # ---------- .claude.json 死键 ----------
    dead_keys = []
    data: dict = {}
    if claude_json.is_file():
        try:
            data = json.loads(claude_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"警告：{claude_json} 不是合法 JSON，跳过项目键检查")
    projects = data.get("projects") if isinstance(data, dict) else None
    if isinstance(projects, dict):
        dead_keys = [k for k in projects if not Path(k).exists()]
        print(f".claude.json 项目键 {len(projects)} 个，其中死键 {len(dead_keys)} 个：")
        for k in dead_keys:
            print(f"  ✗ {k}")

    if not args.prune:
        if orphans or dead_keys:
            print("\n（仅报告；加 --prune 执行清理，孤儿目录移入回收目录而非删除）")
        return 0
    if not orphans and not dead_keys:
        print("\n没有可清理的内容。")
        return 0

    # ---------- 清理 ----------
    if not args.yes:
        reply = input(f"\n将移入回收目录 {len(orphans)} 个孤儿目录、删除 {len(dead_keys)} 个死键。"
                      "确认？[y/N] ")
        if reply.strip().lower() != "y":
            print("已取消。")
            return 0

    trash = projects_dir / ("_trash_" + datetime.now().strftime("%Y%m%d"))
    for r in orphans:
        trash.mkdir(exist_ok=True)
        dst = trash / r["dir"].name
        if dst.exists():  # 同名冲突加时间戳，绝不覆盖
            dst = trash / (r["dir"].name + "-" + datetime.now().strftime("%H%M%S"))
        shutil.move(str(r["dir"]), str(dst))
        print(f"  ✓ {r['dir'].name} -> {dst.relative_to(projects_dir)}")
    if orphans:
        print(f"孤儿目录已移入 {trash}（确认无误后手动删除该目录即可彻底清除）")

    if dead_keys:
        bak = claude_json.with_name(claude_json.name + ".bak")
        if bak.exists():
            bak = claude_json.with_name(
                claude_json.name + ".bak-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(claude_json, bak)
        for k in dead_keys:
            projects.pop(k, None)
        claude_json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
        print(f"死键已删除（原文件备份于 {bak.name}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
