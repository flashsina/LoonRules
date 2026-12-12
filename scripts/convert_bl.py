#!/usr/bin/env python3
"""Convert a Loyalsoldier Clash domain payload to rules/BL.lsr.

Subscription lines have no policy. Choose the proxy policy in Loon.
This script writes only rules/BL.lsr.
"""
import argparse
from collections import Counter
from pathlib import Path

from convert_direct import read_rules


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
    (args.out / "BL.lsr").write_text(
        "".join(f"{kind},{host}\n" for kind, host in rules), encoding="utf-8")
    print(dict(Counter(kind for kind, host in rules)))


if __name__ == "__main__":
    main()
