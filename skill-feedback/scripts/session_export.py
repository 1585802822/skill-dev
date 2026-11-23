#!/usr/bin/env python3
"""session_export.py — 定位、检查、截断并导出 Claude Code 会话。

用法：
  uv run session_export.py locate  --cwd <path> [--projects-dir <dir>] [--session <id>] [--wait <秒>]
  uv run session_export.py inspect --jsonl <file> [--limit N]
  uv run session_export.py export  --jsonl <file> --out-dir <dir>
                                   [--cut-before <uuid> | --cut-pattern <regex>]
                                   [--rekey] [--apply]
  uv run session_export.py verify  --file <jsonl> [--forbid-pattern <regex>]

export 默认只做 dry-run；加 --apply 才写入。
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

# 中文 Windows 控制台常不是 UTF-8，统一一下输出编码
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DEFAULT_PROJECTS_DIR = Path.home() / ".claude" / "projects"

# 只匹配明确的入口；不要用宽泛的 "skill-dev"，讨论里会反复出现
DEFAULT_CUT_PATTERN = (
    r"<command-name>\s*/skill-feedback"
    r"|<command-message>\s*skill-feedback"
    r"|/skill-feedback\b"
    r"|把.{0,30}(会话|记录).{0,30}(发|导|送)"
    r"|导出.{0,30}(会话|记录)"
)

EXPORT_INSTRUCTION_RE = re.compile(
    r"<command-name>|<command-message>"
    r"|把.{0,30}(会话|记录).{0,30}(发|导|送)"
    r"|导出.{0,30}(会话|记录)"
)

COMMAND_RE = re.compile(r"<command-name>|<command-message>")


def slugify(path: str) -> str:
    """按 Claude Code 的项目目录编码规则生成 slug。"""
    path = path.rstrip("/\\")
    out: list[str] = []
    for i, ch in enumerate(path):
        if ch.isascii() and (ch.isalnum() or ch in "._-"):
            out.append(ch.lower() if i == 0 else ch)
        else:
            out.append("-")
    return "".join(out)


def read_raw_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def parse_lines(raws: list[str]) -> list[dict | None]:
    objs: list[dict | None] = []
    for raw in raws:
        try:
            obj = json.loads(raw)
        except (json.JSONDecodeError, TypeError):
            objs.append(None)
            continue
        objs.append(obj if isinstance(obj, dict) else None)
    return objs


def extract_text(obj: dict | None) -> str:
    if not obj:
        return ""
    msg = obj.get("message") or {}
    content = msg.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text") or "")
        return "\n".join(parts)
    return ""


def is_human_turn(obj: dict | None) -> bool:
    if not obj or obj.get("type") != "user":
        return False
    msg = obj.get("message") or {}
    if msg.get("role") != "user":
        return False
    content = msg.get("content")
    if isinstance(content, list):
        types = {c.get("type") for c in content if isinstance(c, dict)}
        if types and types <= {"tool_result"}:
            return False
    return True


def human_turns(raws: list[str]) -> list[dict]:
    turns = []
    for idx, obj in enumerate(parse_lines(raws)):
        if not is_human_turn(obj):
            continue
        text = extract_text(obj)
        turns.append(
            {
                "index": idx,
                "uuid": (obj or {}).get("uuid"),
                "text": text,
                "command": bool(COMMAND_RE.search(text)),
            }
        )
    return turns


def preview(text: str, width: int = 100) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text[:width] + ("..." if len(text) > width else "")


def find_session(
    projects_dir: Path,
    cwd: str,
    session_id: str | None,
    wait_seconds: float,
    marker: str | None = None,
) -> tuple[Path | None, str]:
    """返回 (会话文件, 说明)。找不到或有歧义时文件为 None。"""
    if session_id:
        direct = projects_dir / slugify(cwd) / f"{session_id}.jsonl"
        if direct.is_file():
            return direct, "按 --session 直接找到"
        hits = list(projects_dir.glob(f"*/{session_id}.jsonl"))
        if len(hits) == 1:
            return hits[0], "按 --session 跨项目找到"
        if len(hits) > 1:
            return None, "多个项目都有该 session：" + ", ".join(str(p) for p in hits)
        return None, f"找不到 session：{session_id}"

    project_dir = projects_dir / slugify(cwd)
    deadline = time.time() + max(0.0, wait_seconds)
    last_note = "没有候选会话"

    while True:
        candidates: list[Path] = []
        if project_dir.is_dir():
            candidates = sorted(
                project_dir.glob("*.jsonl"),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )[:10]

        # cwd 可能在会话中途变过；找不到就在最近 6 小时的会话里兜底
        fallback = False
        if not candidates:
            all_recent = sorted(
                projects_dir.glob("*/*.jsonl"),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )[:50]
            now = time.time()
            candidates = [p for p in all_recent if now - p.stat().st_mtime < 6 * 3600]
            fallback = True

        exact_hits: list[Path] = []
        command_hits: list[Path] = []
        keyword_hits: list[Path] = []
        for path in candidates:
            try:
                raws = read_raw_lines(path)
            except OSError:
                continue
            if marker and marker in "\n".join(raws):
                exact_hits.append(path)
                continue
            turns = human_turns(raws)
            if any(t["command"] and "skill-feedback" in t["text"] for t in turns):
                command_hits.append(path)
            elif any("skill-feedback" in t["text"] for t in turns):
                keyword_hits.append(path)

        chosen = exact_hits or command_hits or keyword_hits
        if chosen:
            chosen.sort(key=lambda p: p.stat().st_mtime, reverse=True)
            top = chosen[0]
            if len(chosen) > 1 and abs(top.stat().st_mtime - chosen[1].stat().st_mtime) < 120:
                listing = "\n".join(
                    f"  {p}  mtime={datetime.fromtimestamp(p.stat().st_mtime)}"
                    for p in chosen[:5]
                )
                return None, "多个候选会话都匹配，无法确定；请用 --session 指定：\n" + listing
            if exact_hits:
                note = "按 --marker 特征文本找到"
            elif command_hits:
                note = "按 /skill-feedback 命令找到"
            else:
                note = "按 skill-feedback 关键词找到"
            if fallback:
                note += "（当前 cwd 目录没有会话，已跨项目兜底；请核对 cwd）"
            return top, note

        if time.time() >= deadline:
            last_note = f"目录 {project_dir} 下没有找到包含 skill-feedback 的会话"
            break
        time.sleep(0.5)

    return None, last_note


def check_parent_chain(objs: list[dict | None]) -> list[str]:
    seen: set[str] = set()
    errors: list[str] = []
    for i, obj in enumerate(objs):
        if not obj:
            continue
        uid = obj.get("uuid")
        parent = obj.get("parentUuid")
        if parent and parent not in seen:
            errors.append(f"line {i + 1}: parentUuid {parent} 尚未出现")
        if uid:
            seen.add(uid)
    return errors


def dangling_tool_uses(objs: list[dict | None]) -> list[str]:
    used: list[str] = []
    results: set[str] = set()
    for obj in objs:
        if not obj:
            continue
        msg = obj.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for item in content:
            if not isinstance(item, dict):
                continue
            if item.get("type") == "tool_use" and item.get("id"):
                used.append(item["id"])
            elif item.get("type") == "tool_result" and item.get("tool_use_id"):
                results.add(item["tool_use_id"])
    return [uid for uid in used if uid not in results]


def session_id_of(objs: list[dict | None], fallback: str) -> str:
    for obj in objs:
        if obj and obj.get("sessionId"):
            return obj["sessionId"]
    return fallback


def last_human(objs: list[dict | None]) -> tuple[int, str] | None:
    found = None
    for i, obj in enumerate(objs):
        if is_human_turn(obj):
            found = (i, extract_text(obj))
    return found


def cmd_locate(args: argparse.Namespace) -> int:
    projects_dir = Path(args.projects_dir).expanduser()
    path, note = find_session(projects_dir, args.cwd, args.session, args.wait, args.marker)
    if not path:
        print(f"ERROR: {note}")
        return 1
    raws = read_raw_lines(path)
    objs = parse_lines(raws)
    turns = human_turns(raws)
    sid = session_id_of(objs, path.stem)
    print(f"file: {path}")
    print(f"session: {sid}")
    print(f"note: {note}")
    print(f"human_turns: {len(turns)}")
    if turns:
        print(f"last_human: {preview(turns[-1]['text'])}")
    return 0


def cmd_inspect(args: argparse.Namespace) -> int:
    path = Path(args.jsonl).expanduser()
    if not path.is_file():
        print(f"ERROR: 文件不存在：{path}")
        return 1
    raws = read_raw_lines(path)
    objs = parse_lines(raws)
    turns = human_turns(raws)
    print(f"file: {path}")
    print(f"session: {session_id_of(objs, path.stem)}")
    print(f"lines: {len(raws)}")
    print("human turns:")
    for turn in turns[: args.limit]:
        kind = "command" if turn["command"] else "human"
        uid = (turn["uuid"] or "")[:8]
        print(f"  line {turn['index'] + 1:>4} | {kind:<7} | {uid} | {preview(turn['text'], 90)}")
    if len(turns) > args.limit:
        print(f"  ... 还有 {len(turns) - args.limit} 条，用 --limit 调整")
    return 0


def decide_cut(raws: list[str], cut_before: str | None, cut_pattern: str | None) -> tuple[int | None, str]:
    objs = parse_lines(raws)
    if cut_before:
        for i, obj in enumerate(objs):
            if obj and obj.get("uuid") == cut_before:
                return i, f"cut-before uuid {cut_before} (line {i + 1})"
        return None, f"找不到 uuid：{cut_before}"

    pattern = re.compile(cut_pattern or DEFAULT_CUT_PATTERN)
    turns = human_turns(raws)
    for turn in reversed(turns):
        if pattern.search(turn["text"]):
            return turn["index"], f"cut-pattern 命中 line {turn['index'] + 1}"
    return None, "没有找到可用的截断锚点"


def trim_dangling(keep: list[str]) -> tuple[list[str], int]:
    """只裁掉“最后一条 human 之后”的不完整执行尾巴，不动更早的历史。

    典型场景：用户先 /skill-feedback 再讨论，截断点在讨论末尾；最后一条 human
    之后可能还有导出前的工具调用。保留最后的 assistant 文本分析，丢掉其后的执行。
    """
    objs = parse_lines(keep)
    last_h = -1
    for i, obj in enumerate(objs):
        if is_human_turn(obj):
            last_h = i
    if last_h < 0:
        return keep, 0

    results: set[str] = set()
    for obj in objs:
        if not obj:
            continue
        content = (obj.get("message") or {}).get("content")
        if isinstance(content, list):
            for item in content:
                if isinstance(item, dict) and item.get("type") == "tool_result":
                    if item.get("tool_use_id"):
                        results.add(item["tool_use_id"])

    cut_at = None
    for i in range(last_h + 1, len(objs)):
        obj = objs[i]
        if not obj or obj.get("type") != "assistant":
            continue
        content = (obj.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        has_text = any(
            isinstance(c, dict) and c.get("type") == "text" and (c.get("text") or "").strip()
            for c in content
        )
        ids = [
            c.get("id")
            for c in content
            if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("id")
        ]
        if has_text and all(uid in results for uid in ids):
            cut_at = i

    if cut_at is not None and cut_at + 1 < len(keep):
        return keep[: cut_at + 1], len(keep) - (cut_at + 1)
    return keep, 0


def backup_path(path: Path) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dst = path.with_name(path.name + f".bak-{stamp}")
    shutil.copy2(path, dst)
    return dst


def cmd_export(args: argparse.Namespace) -> int:
    source = Path(args.jsonl).expanduser()
    if not source.is_file():
        print(f"ERROR: 源文件不存在：{source}")
        return 1

    raws = read_raw_lines(source)
    cut_idx, cut_note = decide_cut(raws, args.cut_before, args.cut_pattern)
    if cut_idx is None:
        print(f"ERROR: {cut_note}")
        return 1

    keep = raws[:cut_idx]
    dropped = len(raws) - len(keep)
    keep, trimmed = trim_dangling(keep)

    keep_objs = parse_lines(keep)
    sid = session_id_of(keep_objs, source.stem)

    last = last_human(keep_objs)
    if not last:
        print("ERROR: 截断后没有任何 human 消息")
        return 1
    last_text = last[1]
    if COMMAND_RE.search(last_text) or EXPORT_INSTRUCTION_RE.search(last_text):
        print("ERROR: 截断后最后一条 human 仍是命令/导出指令，拒绝导出")
        print(f"  last human: {preview(last_text)}")
        return 1
    if not any(obj and obj.get("type") == "assistant" for obj in keep_objs):
        print("ERROR: 截断后没有 assistant 消息")
        return 1

    out_dir = Path(args.out_dir).expanduser()
    source_resolved = source.resolve()
    target_resolved = (out_dir / f"{sid}.jsonl").resolve()
    same_file = source_resolved == target_resolved

    new_sid = sid
    if same_file or args.rekey:
        new_sid = str(uuid.uuid4())

    target = out_dir / f"{new_sid}.jsonl"
    side_src = source.with_suffix("")
    side_dst = out_dir / new_sid

    print(f"source: {source}")
    print(f"target: {target}")
    print(f"session: {sid}" + (f" -> {new_sid}" if new_sid != sid else ""))
    print(f"{cut_note}")
    print(f"keep: {len(keep)} lines")
    print(f"drop: {dropped} lines" + (f" (trim dangling: {trimmed})" if trimmed else ""))
    print(f"last human: {preview(last_text)}")

    parent_errors = check_parent_chain(keep_objs)
    dangling = dangling_tool_uses(keep_objs)
    tail_dangling = dangling_tool_uses(keep_objs[last[0] + 1 :])
    if parent_errors:
        print("ERROR: 父链不完整：")
        for err in parent_errors[:5]:
            print(f"  {err}")
        return 1
    if tail_dangling:
        print(f"ERROR: 最后一条 human 之后仍有悬空 tool_use：{', '.join(tail_dangling[:5])}")
        return 1
    if dangling:
        print(f"warning: 历史中有 {len(dangling)} 个被中断的 tool_use（在最后一条 human 之前，不阻止导出）")

    if not args.apply:
        print("dry-run：未写入。确认后加 --apply。")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    if target.exists():
        backup = backup_path(target)
        print(f"backup: {backup}")

    if new_sid == sid:
        text = "\n".join(keep) + "\n"
    else:
        lines = []
        for obj in keep_objs:
            if obj is None:
                continue
            if "sessionId" in obj:
                obj["sessionId"] = new_sid
            lines.append(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
        text = "\n".join(lines) + "\n"
    target.write_text(text, encoding="utf-8")
    print(f"written: {target}")

    if side_src.is_dir():
        if side_dst.exists():
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            backup_side = side_dst.with_name(side_dst.name + f".bak-{stamp}")
            shutil.copytree(side_dst, backup_side)
            print(f"backup sidecar: {backup_side}")
        shutil.copytree(side_src, side_dst, dirs_exist_ok=True)
        print(f"sidecar: {side_dst}")

    print("done")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    path = Path(args.file).expanduser()
    if not path.is_file():
        print(f"ERROR: 文件不存在：{path}")
        return 1

    raws = read_raw_lines(path)
    objs = parse_lines(raws)
    failures: list[str] = []

    bad = [i + 1 for i, obj in enumerate(objs) if obj is None]
    if bad:
        failures.append(f"有 {len(bad)} 行无法解析（前几行：{bad[:5]}）")

    sid = session_id_of(objs, "")
    if not sid:
        failures.append("没有 sessionId")
    elif sid != path.stem:
        failures.append(f"sessionId {sid} 与文件名 {path.stem} 不一致")

    if not any(is_human_turn(obj) for obj in objs):
        failures.append("没有 human 消息")
    if not any(obj and obj.get("type") == "assistant" for obj in objs):
        failures.append("没有 assistant 消息")

    last = last_human(objs)
    if last:
        if COMMAND_RE.search(last[1]):
            failures.append("最后一条 human 是命令")
        if EXPORT_INSTRUCTION_RE.search(last[1]):
            failures.append("最后一条 human 是导出指令")

    parent_errors = check_parent_chain(objs)
    if parent_errors:
        failures.append(f"父链有 {len(parent_errors)} 处问题")

    dangling = dangling_tool_uses(objs)
    last_h_idx = last[0] if last else -1
    tail_dangling = dangling_tool_uses(objs[last_h_idx + 1 :])
    if tail_dangling:
        failures.append(f"最后一条 human 之后有 {len(tail_dangling)} 个悬空 tool_use")
    elif dangling:
        print(f"warning: 历史中有 {len(dangling)} 个被中断的 tool_use（在最后一条 human 之前，不阻止校验）")

    if args.forbid_pattern:
        pattern = re.compile(args.forbid_pattern)
        hits = [i + 1 for i, raw in enumerate(raws) if pattern.search(raw)]
        if hits:
            failures.append(f"--forbid-pattern 命中 {len(hits)} 行（前几行：{hits[:5]}）")

    if failures:
        print("FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PASS")
    print(f"  file: {path}")
    print(f"  session: {sid}")
    print(f"  lines: {len(raws)}")
    if last:
        print(f"  last human: {preview(last[1])}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="定位、检查、截断并导出 Claude Code 会话")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("locate", help="定位当前会话")
    p.add_argument("--cwd", default=str(Path.cwd()))
    p.add_argument("--projects-dir", default=str(DEFAULT_PROJECTS_DIR))
    p.add_argument("--session", default=None)
    p.add_argument("--marker", default=None, help="本次对话中的一句特征文本，用于精确定位")
    p.add_argument("--wait", type=float, default=3.0)
    p.set_defaults(func=cmd_locate)

    p = sub.add_parser("inspect", help="列出 human turns 与建议锚点")
    p.add_argument("--jsonl", required=True)
    p.add_argument("--limit", type=int, default=50)
    p.set_defaults(func=cmd_inspect)

    p = sub.add_parser("export", help="截断并导出会话")
    p.add_argument("--jsonl", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--cut-before", default=None)
    p.add_argument("--cut-pattern", default=None)
    p.add_argument("--rekey", action="store_true")
    p.add_argument("--apply", action="store_true")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("verify", help="校验导出文件")
    p.add_argument("--file", required=True)
    p.add_argument("--forbid-pattern", default=None)
    p.set_defaults(func=cmd_verify)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
