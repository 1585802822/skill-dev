#!/usr/bin/env python3
"""collect-samples.py — 从 Obsidian vault 采集写作偏好标记，按条写入 samples/pending.jsonl。

标记格式（单行内，备注可省）：
    ~~原文~~ #like %%备注%%
    ~~原文~~ #dislike %%备注%%

三道闸防重复：
    1. 同轮扫描内按「内容哈希（原文+极性）」去重——多个文件标了同一段，
       合并成一个条目、来源叠加（行号漂移不算新标记）；
    2. 已存在于 pending.jsonl → 不追加新行，只更新最后见到时间、备注（以新为准）、来源；
    3. 已存在于 done-hashes.txt → 跳过（用户已确认/拒绝过；
       唯一复活方式：手动删对应哈希行）。

计划任务一天跑一次。本脚本只做机械采集；聚类、归因、入库由
`/writing-preferences collect` 完成。

运行：uv run --no-project scripts/collect-samples.py
（samples/ 位于 skill 根目录，与 scripts/ 平级，脚本自动创建）
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

# ---- 配置（易变值集中在此，按机器情况调整）----
VAULT_ROOT = Path(r"D:\BaiduSyncdisk\OB Vault")  # Obsidian 库根目录
EXCLUDE_DIRS = {".obsidian", "_附件", ".trash", ".git"}  # 不扫描的目录
SAMPLES_DIR = Path(__file__).resolve().parent.parent / "samples"
PENDING_FILE = SAMPLES_DIR / "pending.jsonl"
DONE_FILE = SAMPLES_DIR / "done-hashes.txt"
SCAN_LOG = SAMPLES_DIR / "scan.log"
TODAY = date.today().isoformat()

# ~~原文~~ #like|#dislike %%备注%%（备注可选）；\b 防止 #liked 之类误配
MARK_RE = re.compile(
    r"~~(?P<text>.+?)~~\s*#(?P<polarity>like|dislike)\b\s*(?:%%(?P<note>.*?)%%)?"
)


def norm_text(s: str) -> str:
    """归一化原文用于哈希：去掉所有空白，避免排版差异误判成新标记。"""
    return re.sub(r"\s+", "", s)


def mark_hash(text: str, polarity: str) -> str:
    return hashlib.sha1(f"{polarity}|{norm_text(text)}".encode("utf-8")).hexdigest()


def load_done() -> set[str]:
    if not DONE_FILE.exists():
        return set()
    return {
        line.strip()
        for line in DONE_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }


def load_pending() -> dict[str, dict]:
    """读 pending.jsonl，返回 {hash: 条目}；文件缺失时返回空。"""
    if not PENDING_FILE.exists():
        return {}
    out: dict[str, dict] = {}
    for line in PENDING_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            item = json.loads(line)
            out[item["hash"]] = item
    return out


def iter_marks(path: Path):
    """逐行扫描单个 .md 文件，跳过代码围栏内部，产出 (行号, 原文, 极性, 备注)。"""
    in_fence = False
    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, raw in enumerate(text.splitlines(), 1):
        if raw.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in MARK_RE.finditer(raw):
            note = (m.group("note") or "").strip() or None
            yield lineno, m.group("text").strip(), m.group("polarity"), note


def scan() -> tuple[int, int, int, int, int]:
    """全库扫描。返回 (扫描文件数, 新增, 更新, 跳过已处理, 待处理总数)。"""
    done = load_done()
    pending = load_pending()
    files_scanned = added = updated = skipped = 0

    for path in sorted(VAULT_ROOT.rglob("*.md")):
        rel = path.relative_to(VAULT_ROOT)
        if set(rel.parts[:-1]) & EXCLUDE_DIRS:
            continue
        try:
            marks = list(iter_marks(path))
        except OSError:
            continue  # 同步盘瞬时锁定等，跳过
        files_scanned += 1
        for lineno, text, polarity, note in marks:
            h = mark_hash(text, polarity)
            if h in done:
                skipped += 1
                continue
            src = f"{rel.as_posix()}#L{lineno}"
            item = pending.get(h)
            if item is None:
                pending[h] = {
                    "hash": h,
                    "text": text,
                    "polarity": polarity,
                    "note": note,
                    "sources": [src],
                    "first_seen": TODAY,
                    "last_seen": TODAY,
                }
                added += 1
            else:
                changed = False
                known_files = {s.split("#", 1)[0] for s in item["sources"]}
                if rel.as_posix() not in known_files:
                    item["sources"].append(src)
                    changed = True
                if note and note != item.get("note"):
                    item["note"] = note
                    changed = True
                item["last_seen"] = TODAY
                if changed:
                    updated += 1

    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    with PENDING_FILE.open("w", encoding="utf-8") as f:
        for item in pending.values():
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    return files_scanned, added, updated, skipped, len(pending)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    if not VAULT_ROOT.is_dir():
        print(f"[collect] vault 不可达：{VAULT_ROOT}", file=sys.stderr)
        return 1
    files_scanned, added, updated, skipped, pending_total = scan()
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    with SCAN_LOG.open("a", encoding="utf-8") as f:
        f.write(
            f"{TODAY} | 扫描 {files_scanned} 个文件 | 新增 {added} | "
            f"更新 {updated} | 跳过(已处理) {skipped} | 待处理 {pending_total}\n"
        )
    print(
        f"[collect] 扫描 {files_scanned} 个文件：新增 {added}，更新 {updated}，"
        f"跳过 {skipped}，待处理共 {pending_total}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
