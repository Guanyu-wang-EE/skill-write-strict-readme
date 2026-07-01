#!/usr/bin/env python3
"""Audit README language balance without rewriting files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_RE = re.compile(r"[A-Za-z]")
CODE_FENCE_RE = re.compile(r"^\s*(```|~~~)")
TABLE_SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://\S+")
HTML_RE = re.compile(r"<[^>]+>")


def visible_text(line: str) -> str:
    line = LINK_RE.sub(r"\1", line)
    line = INLINE_CODE_RE.sub("", line)
    line = URL_RE.sub("", line)
    line = HTML_RE.sub("", line)
    return line.strip()


def audit_text(path: str, text: str, mode: str) -> list[str]:
    findings: list[str] = []
    in_code = False
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        if CODE_FENCE_RE.match(raw_line):
            in_code = not in_code
            continue
        if in_code or not raw_line.strip() or TABLE_SEPARATOR_RE.match(raw_line):
            continue

        cleaned = visible_text(raw_line)
        if not cleaned:
            continue

        cjk = len(CJK_RE.findall(cleaned))
        latin = len(LATIN_RE.findall(cleaned))
        is_table = "|" in raw_line

        if mode == "zh":
            if is_table and cjk == 0 and latin >= 25:
                findings.append(f"{path}:{line_no}: zh_table_english_only: {cleaned[:120]}")
            elif cjk == 0 and latin >= 80:
                findings.append(f"{path}:{line_no}: zh_long_english_only: {cleaned[:120]}")
        else:
            if cjk >= 8:
                findings.append(f"{path}:{line_no}: en_long_chinese_text: {cleaned[:120]}")
    return findings


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def run_self_test() -> None:
    zh_good = "\u7ed3\u6784\u4fdd\u6301\u5185\u8fd1\u4f3c (Structure-Preserving Inner Approximation, SPIA) \u7528\u4e8e\u8fb9\u754c\u8bc1\u636e\u3002"
    zh_bad = "| [`README.md`](README.md) | English repository navigation and validation command index |"
    en_bad = "This section \u5305\u542b\u4e00\u5927\u6bb5\u4e2d\u6587\u8bf4\u660e\u9700\u8981\u88ab\u62e6\u622a."
    assert not audit_text("README_zh.md", zh_good, "zh")
    assert audit_text("README_zh.md", zh_bad, "zh")
    assert audit_text("README.md", en_bad, "en")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit README language balance.")
    parser.add_argument("english_readme", nargs="?", type=Path)
    parser.add_argument("chinese_readme", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        print("SELF_TEST_OK")
        return 0

    if not args.english_readme or not args.chinese_readme:
        parser.error("english_readme and chinese_readme are required unless --self-test is used")

    findings = []
    findings.extend(audit_text(str(args.english_readme), read_text(args.english_readme), "en"))
    findings.extend(audit_text(str(args.chinese_readme), read_text(args.chinese_readme), "zh"))

    if findings:
        print("\n".join(findings))
        return 1
    print("LANGUAGE_BALANCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
