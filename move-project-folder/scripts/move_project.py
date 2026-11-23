#!/usr/bin/env python3
"""move_project.py — 幂等移动/重命名项目文件夹，并同步迁移 Claude Code 会话数据。

用法:
    uv run move_project.py <旧路径> <新路径> [--dry-run]
                           [--projects-dir DIR] [--claude-json FILE]

三个环节（项目文件夹 / Claude 会话目录 / .claude.json 项目键）各自独立检测状态：
已完成的跳过，未完成的执行。中途失败（如文件被占用）可关闭占用程序后安全重跑。
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

# 常见同步盘目录名（子串匹配，命中则提示重同步影响）
SYNC_ROOT_HINTS = ("baidusyncdisk", "onedrive", "dropbox", "坚果云", "nutstore")

# 中文 Windows 控制台默认 cp936，打印中文/符号可能抛 UnicodeEncodeError；统一改 UTF-8 输出
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def slugify(path: str) -> str:
    """Claude Code 会话目录编码（Windows 实测）：盘符转小写；
    字母、数字、`.`、`_`、`-` 原样保留，其余每个字符（含 `\\`、`:`、空格、非 ASCII）替换为 `-`。"""
    path = path.rstrip("/\\")
    out = []
    for i, ch in enumerate(path):
        if ch.isascii() and (ch.isalnum() or ch in "._-"):
            out.append(ch.lower() if i == 0 else ch)
        else:
            out.append("-")
    return "".join(out)


def norm(p: str) -> str:
    """路径比较归一化：统一反斜杠、去尾斜杠、小写（Windows 不区分大小写）。"""
    return p.rstrip("/\\").replace("/", "\\").lower()


def find_dir(projects_dir: Path, want_slug: str, hint: str):
    """按编码名定位会话目录：精确 → 忽略大小写 → 目录名片段兜底。
    返回 (目录或 None, 备注或 None)；多候选时不猜测，返回 None 并附说明。
    片段兜底排除本工具的产物（.bak 备份、_trash_ 回收目录），防止把备份误当会话目录。"""
    if not projects_dir.is_dir():
        return None, None
    exact = projects_dir / want_slug
    if exact.is_dir():
        return exact, None
    low = want_slug.lower()
    ci = [d for d in projects_dir.iterdir() if d.is_dir() and d.name.lower() == low]
    if len(ci) == 1:
        return ci[0], None

    def is_artifact(name: str) -> bool:
        return name.startswith("_trash_") or name.endswith(".bak") or ".bak-" in name

    frag = [d for d in projects_dir.iterdir()
            if d.is_dir() and not is_artifact(d.name) and hint.lower() in d.name.lower()]
    if len(frag) == 1:
        return frag[0], f"注意：编码规则计算的名字与实际不符，已按名称片段匹配到 {frag[0].name}"
    if len(frag) > 1:
        names = "、".join(d.name for d in frag)
        return None, f"警告：找到多个候选会话目录（{names}），跳过会话步骤，请人工确认"
    return None, None


def backup(path: Path) -> Path:
    """复制为 <名>.bak（已存在则加时间戳），返回备份路径。"""
    dst = path.with_name(path.name + ".bak")
    if dst.exists():
        dst = path.with_name(path.name + ".bak-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
    if path.is_dir():
        shutil.copytree(path, dst)
    else:
        shutil.copy2(path, dst)
    return dst


def main() -> int:
    ap = argparse.ArgumentParser(description="幂等移动项目文件夹并迁移 Claude Code 会话数据")
    ap.add_argument("old_path", help="项目旧路径")
    ap.add_argument("new_path", help="项目新路径")
    ap.add_argument("--dry-run", action="store_true", help="只打印状态与计划，不做任何改动")
    ap.add_argument("--projects-dir", default=str(Path.home() / ".claude" / "projects"),
                    help="Claude 会话目录所在位置（测试时可指向假数据）")
    ap.add_argument("--claude-json", default=str(Path.home() / ".claude.json"),
                    help=".claude.json 位置（测试时可指向假数据）")
    args = ap.parse_args()

    old, new = Path(args.old_path), Path(args.new_path)
    projects_dir, claude_json = Path(args.projects_dir), Path(args.claude_json)

    # ---------- 状态检测 ----------
    old_exists, new_exists = old.is_dir(), new.is_dir()
    if old_exists and new_exists:
        print(f"错误：旧、新路径都存在：\n  旧 {old}\n  新 {new}\n请人工确认内容归属，脚本不裁决冲突。")
        return 1
    if not old_exists and not new_exists:
        print(f"错误：旧、新路径都不存在：\n  旧 {old}\n  新 {new}")
        return 1
    folder_todo = old_exists  # 旧存新不存 → 待移动；旧不存新存 → 已完成，跳过

    hint = slugify(old.name)
    old_slug_dir, note1 = find_dir(projects_dir, slugify(str(old)), hint)
    new_slug_dir, note2 = find_dir(projects_dir, slugify(str(new)), slugify(new.name))
    for note in (note1, note2):
        if note:
            print(note)
    if old_slug_dir and new_slug_dir and old_slug_dir == new_slug_dir:
        new_slug_dir = None  # 同一目录，无需动作
    if note2 and new_slug_dir is None:
        return 1  # 新会话目录归属不明时不做改名/合并，避免写错目录
    session_action = ("merge" if old_slug_dir and new_slug_dir
                      else "rename" if old_slug_dir else "none")

    # .claude.json 项目键：分隔符与大小写不敏感匹配，新键沿用旧键风格
    json_key_old = json_key_new = None
    data: dict = {}
    if claude_json.is_file():
        try:
            data = json.loads(claude_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"警告：{claude_json} 不是合法 JSON，跳过项目键处理")
    projects = data.get("projects") if isinstance(data, dict) else None
    if isinstance(projects, dict):
        hits = [k for k in projects if norm(k) == norm(str(old))]
        if len(hits) > 1:
            print(f"警告：.claude.json 中有多个键匹配旧路径：{hits}，只处理第一个")
        if hits:
            json_key_old = hits[0]
            sep = "/" if "/" in json_key_old else "\\"
            json_key_new = str(new).rstrip("/\\").replace("/", sep).replace("\\", sep)
            json_key_new = ((json_key_new[:1].upper() if json_key_old[:1].isupper()
                             else json_key_new[:1].lower()) + json_key_new[1:])
            if json_key_new in projects:
                json_key_old = None
                print(f"跳过：.claude.json 中已存在新键 \"{json_key_new}\"")

    # ---------- 计划输出 ----------
    steps = []
    if folder_todo:
        steps.append(f"移动文件夹：{old} -> {new}")
    else:
        print(f"[已完成] 文件夹已在新路径：{new}")
    if session_action == "rename":
        steps.append(f"会话目录改名：{old_slug_dir.name} -> {slugify(str(new))}")
    elif session_action == "merge":
        steps.append(f"会话目录合并：{old_slug_dir.name} 并入 {new_slug_dir.name}（不覆盖同名）")
    else:
        print("[跳过] 无需处理的会话目录")
    if json_key_old:
        steps.append(f'.claude.json 改键："{json_key_old}" -> "{json_key_new}"')
    if not steps:
        print("所有环节均已完成，无需任何改动。")
        return 0

    print("\n计划动作：")
    for i, s in enumerate(steps, 1):
        print(f"  {i}. {s}")
    if args.dry_run:
        print("\n（dry-run，未做任何改动）")
        return 0

    # ---------- 执行 ----------
    done = []
    try:
        if old_slug_dir and session_action in ("rename", "merge"):
            done.append(f"备份会话目录 -> {backup(old_slug_dir)}")
        if json_key_old:
            done.append(f"备份 .claude.json -> {backup(claude_json)}")
        if folder_todo:
            shutil.move(str(old), str(new))
            done.append(f"移动文件夹 -> {new}")
        if session_action == "rename":
            target = projects_dir / slugify(str(new))
            old_slug_dir.rename(target)
            done.append(f"会话目录改名 -> {target.name}")
        elif session_action == "merge":
            moved = skipped = 0
            for item in old_slug_dir.iterdir():
                dest = new_slug_dir / item.name
                if dest.exists():
                    skipped += 1
                else:
                    shutil.move(str(item), str(dest))
                    moved += 1
            try:
                old_slug_dir.rmdir()  # 全移走才删得掉；有剩余则保留并报告
                done.append(f"会话目录合并：移入 {moved} 项，空目录已删除")
            except OSError:
                done.append(f"会话目录合并：移入 {moved} 项，跳过同名 {skipped} 项（原目录与备份保留）")
        if json_key_old:
            projects[json_key_new] = projects.pop(json_key_old)
            claude_json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf-8")
            done.append(f'.claude.json 改键 -> "{json_key_new}"')
    except OSError as e:
        print(f"\n失败：{e}\n通常是文件或目录被占用（编辑器/终端/Claude 会话）。本次已完成：")
        for s in done:
            print(f"  ✓ {s}")
        print("关闭占用程序后直接重跑本命令即可（已完成的步骤会自动跳过）。")
        return 1

    print("\n完成：")
    for s in done:
        print(f"  ✓ {s}")

    both = (str(old) + str(new)).lower()
    if any(h in both for h in SYNC_ROOT_HINTS):
        print("\n⚠️ 路径位于同步盘内：移动会被云端视为“删旧增新”，可能触发整目录重新同步；"
              "其它设备的选择性同步勾选与云端共享链接会失效。")

    print("\n验证清单：")
    print(f'  1. ls "{projects_dir / slugify(str(new))}"  应看到 .jsonl 与 memory/（如有）')
    print(f"  2. 编辑器打开 {new}，Claude Code 中 /resume 应列出历史会话")
    print("  3. 运行项目自带的测试/校验脚本")
    print("  4. 确认无误后可删除 .bak 备份")
    return 0


if __name__ == "__main__":
    sys.exit(main())
