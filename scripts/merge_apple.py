#!/usr/bin/env python3
"""Merge the iCloud and Apple domain lists without changing DIRECT coverage."""
import argparse
from pathlib import Path
from convert_direct import read_rules


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("icloud", type=Path)
    p.add_argument("apple", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    sources = (
        ("iCloud", "icloud.txt", read_rules(args.icloud)),
        ("Apple", "apple.txt", read_rules(args.apple)),
    )
    all_seen, groups = set(), []
    for title, source, entries in sources:
        unique = [x for x in entries if x not in all_seen]
        all_seen.update(unique)
        suffixes = {host for kind, host in unique if kind == "DOMAIN-SUFFIX"}
        coverage = []
        for kind, host in unique:
            labels = host.split(".")
            # Prune only within a source group. Across groups we keep the original
            # scope unless two rules are exactly identical.
            start = 0 if kind == "DOMAIN" else 1
            extras = [".".join(labels[i:]) for i in range(start, len(labels))]
            if any(p in suffixes for p in extras):
                continue
            coverage.append((kind, host))
        groups.append((title, source, coverage))
    args.out.mkdir(parents=True, exist_ok=True)
    for name, policy in (("apple.lsr", ""), ("apple-local.txt", ",DIRECT")):
        lines = ["# Apple services - Loyalsoldier/clash-rules", ""]
        for title, source, rules in groups:
            lines += [f"# {title} source: {source}"]
            lines += [f"{kind},{host}{policy}" for kind, host in rules]
            lines += [""]
        (args.out / name).write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
