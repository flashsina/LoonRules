#!/usr/bin/env python3
"""Convert Loyalsoldier's quoted Clash domain payload to two Loon files."""
import argparse
from collections import Counter
from pathlib import Path
import re

ENTRY = re.compile(r" +-[ \t]+'([a-z0-9.+-]+)'[ \t]*")
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
DOMAIN = re.compile(rf"{LABEL}(?:\.{LABEL})*")

def read_rules(source):
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "payload:":
        raise ValueError("Expected a Clash domain payload: header")
    result, seen = [], set()
    for lineno, line in enumerate(lines[1:], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        row = ENTRY.fullmatch(line)
        if not row:
            raise ValueError(f"Unsupported entry at source line {lineno}")
        value = row[1]
        if value.startswith("+."):
            rule = ("DOMAIN-SUFFIX", value[2:])
        else:
            rule = ("DOMAIN", value)
        if len(rule[1]) > 253 or not DOMAIN.fullmatch(rule[1]):
            raise ValueError(f"Unsupported domain at source line {lineno}")
        if rule in seen:
            raise ValueError(f"Duplicate at source line {lineno}")
        seen.add(rule)
        result.append(rule)
    if not result:
        raise ValueError("The input has no rules")
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    try:
        rules = read_rules(args.source)
    except (ValueError, OSError) as e:
        p.error(str(e))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "direct.lsr").write_text(
        "".join(f"{kind},{host}\n" for kind, host in rules), encoding="utf-8")
    (args.out / "direct-local.txt").write_text(
        "".join(f"{kind},{host},DIRECT\n" for kind, host in rules), encoding="utf-8")
    print(dict(Counter(kind for kind, host in rules)))

if __name__ == "__main__":
    main()
