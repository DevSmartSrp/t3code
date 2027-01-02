#!/usr/bin/env python3
"""Resolve i18n catalog merge conflicts by 3-way key union, textually.

Catalogs are one entry per line. Start from theirs (upstream) verbatim,
then append the entry lines ours added relative to the merge base,
copied byte-for-byte from ours. Keys upstream deleted are not
resurrected; no reformatting, so the diff stays the size of the SRP
keys. Fails loudly on any non-JSON conflict or unexpected layout.
"""
import json
import re
import subprocess
import sys

files = subprocess.check_output(
    ["git", "diff", "--name-only", "--diff-filter=U"], text=True
).split()
for f in files:
    if not f.endswith(".json"):
        sys.exit(f"unexpected non-JSON conflict: {f}")

    def stage(n):
        return subprocess.check_output(["git", "show", f":{n}:{f}"], text=True)

    base = json.loads(stage(1))
    ours_text = stage(2)
    ours = json.loads(ours_text)
    theirs_text = stage(3)
    theirs = json.loads(theirs_text)
    added = [k for k in ours if k not in base and k not in theirs]
    # Ours must not have modified a key theirs left untouched; that
    # would need a value-level merge this script does not do.
    modified = [
        k for k in ours
        if k in theirs and base.get(k) != ours[k] and theirs.get(k) == base.get(k)
    ]
    if modified:
        sys.exit(f"{f}: ours modified keys theirs kept: {modified}")
    lines = {}
    for line in ours_text.splitlines():
        m = re.match(r'^  "([^"]+)": ', line)
        if m:
            lines[m.group(1)] = line.rstrip(",")
    missing = [k for k in added if k not in lines]
    if missing:
        sys.exit(f"{f}: added keys not found as single lines in ours: {missing}")
    body = theirs_text.rstrip("\n")
    if not body.endswith("}"):
        sys.exit(f"{f}: unexpected catalog layout")
    body = body[: body.rfind("\n}")] if "\n}" in body else body[:-1]
    entries = [lines[k] for k in added]
    text = body + ",\n" + ",\n".join(entries) + "\n}\n" if entries else theirs_text
    json.loads(text)  # must stay valid JSON
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(text)
    subprocess.check_call(["git", "add", f])
    print(f"resolved {f}: +{len(added)} SRP keys, {len(theirs) + len(added)} total")
remaining = subprocess.check_output(
    ["git", "diff", "--name-only", "--diff-filter=U"], text=True
).split()
if remaining:
    sys.exit(f"still unmerged: {remaining}")
