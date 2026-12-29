#!/usr/bin/env python3
"""
Automated data-integrity validator for FlagRain/Tangut-dictionary.

Checks:
1. Every JSON file in root and `sources/` is valid UTF-8 JSON and under 50 MB.
2. `characters.json` and `words.json`:
   - Array of objects with required string fields `tangut`, `chinese`, `english`.
   - Strictly sorted by Unicode code point of `tangut`, zero duplicates.
   - `characters.json` entries are single Tangut characters; `words.json` >= 2 chars.
   - No CJK characters or full-width CJK punctuation inside `english`.
3. `sources/han_xiaomang_*.json`, `sources/li_fanwen_characters.json`, `sources/phonology.json` (if present):
   - Strictly sorted by Unicode code point of `tangut`, zero duplicates.
4. `sources/buddhist_lexicon.json` and `sources/verb_dictionary.json`:
   - `totalEntries == len(entries)`, non-empty Tangut headwords, valid JSON.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_FILE_BYTES = 50 * 1024 * 1024  # GitHub 50 MB warning threshold
CJK_IN_EN_RE = re.compile(r"[\u2E80-\u9FFF\u3000-\u303F\uFF00-\uFFEF]")
TANGUT_ONLY_RE = re.compile(r"^[\U00017000-\U000187FF\U00018D00-\U00018D7F]+$")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_core_array(path: Path, min_len: int, max_len: int | None, errors: list[str]) -> None:
    size = path.stat().st_size
    if size >= MAX_FILE_BYTES:
        fail(errors, f"{path.name}: file size {size/1024/1024:.2f} MB exceeds 50 MB limit")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        fail(errors, f"{path.name}: expected non-empty JSON array")
        return

    prev_key = None
    seen: set[str] = set()
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            fail(errors, f"{path.name}[{i}]: expected object")
            continue
        for field in ("tangut", "chinese", "english"):
            if field not in item or not isinstance(item[field], str):
                fail(errors, f"{path.name}[{i}]: missing or non-string field '{field}'")
        tg = item.get("tangut", "")
        if not TANGUT_ONLY_RE.match(tg):
            fail(errors, f"{path.name}[{i}]: invalid Tangut headword {tg!r}")
        if len(tg) < min_len or (max_len is not None and len(tg) > max_len):
            fail(errors, f"{path.name}[{i}]: unexpected headword length {len(tg)} for {tg!r}")
        if tg in seen:
            fail(errors, f"{path.name}[{i}]: duplicate headword {tg!r}")
        seen.add(tg)
        if prev_key is not None and tg < prev_key:
            fail(errors, f"{path.name}[{i}]: not sorted by Unicode code point ({tg!r} < {prev_key!r})")
        prev_key = tg

        en = item.get("english", "")
        if CJK_IN_EN_RE.search(en):
            fail(errors, f"{path.name}[{i}] ({tg}): CJK char/punctuation in english: {en!r}")

    print(f"OK {path.name}: {len(data):,} entries ({size/1024/1024:.2f} MB)")


def check_sorted_source(path: Path, errors: list[str]) -> None:
    size = path.stat().st_size
    if size >= MAX_FILE_BYTES:
        fail(errors, f"{path.relative_to(ROOT)}: size {size/1024/1024:.2f} MB exceeds 50 MB limit")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        fail(errors, f"{path.relative_to(ROOT)}: expected non-empty JSON array")
        return
    keys = [x.get("tangut", "") for x in data]
    if keys != sorted(keys):
        fail(errors, f"{path.relative_to(ROOT)}: not sorted by Unicode code point")
    if len(keys) != len(set(keys)):
        fail(errors, f"{path.relative_to(ROOT)}: duplicate tangut headwords found")
    print(f"OK {path.relative_to(ROOT)}: {len(data):,} headwords ({size/1024/1024:.2f} MB)")


def check_structured_source(path: Path, errors: list[str]) -> None:
    size = path.stat().st_size
    if size >= MAX_FILE_BYTES:
        fail(errors, f"{path.relative_to(ROOT)}: size {size/1024/1024:.2f} MB exceeds 50 MB limit")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        fail(errors, f"{path.relative_to(ROOT)}: expected object with 'entries' list")
        return
    entries = data["entries"]
    if "totalEntries" in data and data["totalEntries"] != len(entries):
        fail(
            errors,
            f"{path.relative_to(ROOT)}: totalEntries ({data['totalEntries']}) != len(entries) ({len(entries)})",
        )
    if path.name == "buddhist_lexicon.json":
        top_allow = {"𗢪𗫂𘊹𘃜𘃸𗶴"}
        trailing_clitics = set("𗫂𘘣𘘥𘃞𗳒𗗙𘅍𗖌")
        leading_clitics = set("𗫂𗗙𗳒𘃞𘘣𘘥𗖀")
        for e in entries:
            t = e.get("t", "")
            if len(t) < 2:
                fail(errors, f"{path.relative_to(ROOT)}: 1-char headword '{t}' not allowed in Buddhist compound lexicon")
            if "𗫂" in t and t not in top_allow:
                fail(errors, f"{path.relative_to(ROOT)}: disallowed topic marker 𗫂 in '{t}'")
            if t and t[-1] in trailing_clitics:
                fail(errors, f"{path.relative_to(ROOT)}: disallowed trailing grammatical clitic in '{t}'")
            if t and t[0] in leading_clitics:
                fail(errors, f"{path.relative_to(ROOT)}: disallowed leading grammatical clitic in '{t}'")
    print(f"OK {path.relative_to(ROOT)}: {len(entries):,} entries ({size/1024/1024:.2f} MB)")


def main() -> int:
    errors: list[str] = []
    check_core_array(ROOT / "characters.json", min_len=1, max_len=1, errors=errors)
    check_core_array(ROOT / "words.json", min_len=2, max_len=None, errors=errors)

    sources_dir = ROOT / "sources"
    if sources_dir.is_dir():
        for name in (
            "han_xiaomang_characters.json",
            "han_xiaomang_words.json",
            "li_fanwen_characters.json",
            "phonology.json",
        ):
            p = sources_dir / name
            if p.is_file():
                check_sorted_source(p, errors)
        for name in ("buddhist_lexicon.json", "verb_dictionary.json"):
            p = sources_dir / name
            if p.is_file():
                check_structured_source(p, errors)

    if errors:
        print("\nVALIDATION FAILED:", file=sys.stderr)
        for err in errors[:30]:
            print(f"  - {err}", file=sys.stderr)
        if len(errors) > 30:
            print(f"  ... and {len(errors) - 30} more errors", file=sys.stderr)
        return 1

    print("\nAll dictionary integrity checks passed!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
