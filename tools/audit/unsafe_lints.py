#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Every package in the workspace forbids unsafe code in every target it builds.

# Why

Each crate root says `#![forbid(unsafe_code)]`, and that is a promise the
README makes in public. An attribute in `lib.rs` or `main.rs` covers that one
crate and nothing else. A build script is compiled as a crate of its own, and
so is every file under a package's `tests/`, so the promise had three build
scripts and six integration tests outside it (F-352). None of them contained
unsafe code, which is the only reason it had not mattered.

The workspace now sets `unsafe_code = "forbid"` under `[workspace.lints.rust]`
and every member opts in with `[lints] workspace = true`, which cargo applies
to every target of the package. This guard fails when the setting is removed
or weakened, or when a member, including one added later, does not opt in.

The fuzz targets stay outside on purpose: `libfuzzer-sys` generates an unsafe
entry point, so they cannot forbid it (F-331), and `fuzz/` is excluded from the
workspace for that reason among others.

Pure standard library. `--self-test` proves each way of failing is caught.
"""

from __future__ import annotations

import os
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))


def faults(root_manifest: dict, members: dict[str, dict]) -> list[str]:
    """What is wrong, one line each; empty when every package is covered."""
    found = []
    lints = root_manifest.get("workspace", {}).get("lints", {}).get("rust", {})
    level = lints.get("unsafe_code")
    if isinstance(level, dict):
        level = level.get("level")
    if level != "forbid":
        found.append('Cargo.toml: [workspace.lints.rust] must set unsafe_code = "forbid", '
                     "found %r" % (level,))
    for path, manifest in sorted(members.items()):
        if manifest.get("lints", {}).get("workspace") is not True:
            found.append("%s: needs [lints] workspace = true, or its build script "
                         "and tests may use unsafe code" % path)
    return found


def load(path: str) -> dict:
    with open(path, "rb") as handle:
        return tomllib.load(handle)


def check() -> int:
    root_manifest = load(os.path.join(ROOT, "Cargo.toml"))
    members = {}
    for member in root_manifest["workspace"]["members"]:
        path = member + "/Cargo.toml"
        members[path] = load(os.path.join(ROOT, path))
    wrong = faults(root_manifest, members)
    for line in wrong:
        print(line)
    if wrong:
        return 1
    print("all %d packages forbid unsafe code in every target" % len(members))
    return 0


def self_test() -> int:
    good_root = {"workspace": {"lints": {"rust": {"unsafe_code": "forbid"}}}}
    good_member = {"lints": {"workspace": True}}
    cases = [
        ("everything in place", good_root, {"a/Cargo.toml": good_member}, 0),
        ("the table form", {"workspace": {"lints": {"rust": {
            "unsafe_code": {"level": "forbid", "priority": 0}}}}},
         {"a/Cargo.toml": good_member}, 0),
        ("no workspace setting", {"workspace": {}}, {"a/Cargo.toml": good_member}, 1),
        ("deny rather than forbid", {"workspace": {"lints": {"rust": {
            "unsafe_code": "deny"}}}}, {"a/Cargo.toml": good_member}, 1),
        ("a member that does not opt in", good_root,
         {"a/Cargo.toml": good_member, "b/Cargo.toml": {}}, 1),
        ("a member that opts out", good_root,
         {"a/Cargo.toml": {"lints": {"workspace": False}}}, 1),
    ]
    failed = 0
    for name, root_manifest, members, expected in cases:
        got = len(faults(root_manifest, members))
        if (got > 0) != (expected > 0):
            print("self-test: %s gave %d fault(s)" % (name, got))
            failed += 1
    if failed:
        return 1
    print("the unsafe-code guard catches each way of losing the promise")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        print("usage: tools/audit/unsafe_lints.py [--self-test]", file=sys.stderr)
        sys.exit(2)
    sys.exit(self_test() if sys.argv[1:] else check())
