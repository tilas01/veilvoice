#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Every link inside the repository's Markdown leads somewhere.

# Why

A README is the first page anyone reads, and a link in it that goes nowhere
tells them the rest may not be looked after either. Links between documents
break quietly: a file is renamed or moved to another repository, a heading is
reworded, and nothing that builds or tests the code notices.

This reads every tracked Markdown file and checks each link that stays inside
the repository: the file or folder it names must be tracked, and a `#part`
must match a heading or an `id` in the file it points to, worked out the way
GitHub turns a heading into an anchor. Links to other sites are left alone,
because checking them needs the network and would fail a build for someone
else's outage. Code blocks and code spans are skipped, since a link shown as
an example is not a link.

`CHANGELOG.md` and `docs/AUDIT.md`, and their wiki copies, are skipped: they
are records of the past and may name files as they were.

The same file runs in all three VeilVoice repositories, wherever it sits in
the tree, so the root is asked of git rather than worked out from this path. Pure standard
library. `--self-test` proves each kind of broken link is caught and that
ordinary ones pass.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

SKIPPED_FILES = {"CHANGELOG.md", "docs/AUDIT.md",
                 "wiki/Doc-CHANGELOG.md", "wiki/Doc-AUDIT.md"}

FENCE = re.compile(r"^\s*(```|~~~)")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
INLINE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REFERENCE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+.*)?$")
HTML_ATTR = re.compile(r"\b(?:href|src)\s*=\s*\"([^\"]+)\"", re.I)
HTML_ID = re.compile(r"\b(?:id|name)\s*=\s*\"([^\"]+)\"", re.I)
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
EXTERNAL = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^//")


def prose_lines(text: str):
    """(line number, line) outside fenced code, with code spans blanked."""
    text = HTML_COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    fenced = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            yield number, CODE_SPAN.sub("", line)


def slug(heading: str) -> str:
    """The anchor GitHub gives a heading."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    # Tags are dropped from the heading's own text, but not from inside a code
    # span, where `<a id="x">` is shown rather than used.
    pieces = re.split(r"(`+[^`]*`+)", text)
    text = "".join(piece if piece.startswith("`") else re.sub(r"<[^>]+>", "", piece)
                   for piece in pieces).replace("`", "").lower()
    kept = []
    for ch in text:
        if ch in " -_" or unicodedata.category(ch)[0] in "LN":
            kept.append("-" if ch == " " else ch)
    return "".join(kept)


def anchors(text: str) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        # An `id` quoted in a code span is text, not an anchor GitHub makes.
        found.update(HTML_ID.findall(CODE_SPAN.sub("", line)))
        match = HEADING.match(line)
        if match:
            base = slug(match.group(2))
            count = seen.get(base, 0)
            found.add(base if count == 0 else "%s-%d" % (base, count))
            seen[base] = count + 1
    return found


def links(text: str):
    """(line number, target) for every link in the prose."""
    for number, line in prose_lines(text):
        for pattern in (INLINE, HTML_ATTR):
            for target in pattern.findall(line):
                yield number, target
        match = REFERENCE.match(line)
        if match:
            yield number, match.group(1)


def faults(files: dict[str, str]) -> list[str]:
    """Broken links in `files`, a map of tracked path to its text or None."""
    tracked = set(files)
    folders = {path.rsplit("/", 1)[0] for path in tracked if "/" in path}
    folders |= {f.rsplit("/", i)[0] for f in list(folders) for i in range(1, f.count("/") + 1)}
    cache: dict[str, set[str]] = {}
    wrong = []
    for path, text in sorted(files.items()):
        if text is None or not path.endswith(".md") or path in SKIPPED_FILES:
            continue
        here = path.rsplit("/", 1)[0] if "/" in path else ""
        for number, target in links(text):
            if EXTERNAL.match(target):
                continue
            name, _, part = target.partition("#")
            name = unquote(name.split("?", 1)[0])
            if name:
                joined = name.lstrip("/") if name.startswith("/") else os.path.join(here, name)
                resolved = os.path.normpath(joined).replace(os.sep, "/")
                if resolved.startswith("../") or resolved == "..":
                    wrong.append("%s:%d: %s leaves the repository" % (path, number, target))
                    continue
                resolved = "" if resolved == "." else resolved.rstrip("/")
                if resolved not in tracked and resolved not in folders and resolved != "":
                    wrong.append("%s:%d: %s names nothing in the repository"
                                 % (path, number, target))
                    continue
            else:
                resolved = path
            if part and resolved.endswith(".md") and files.get(resolved) is not None:
                if resolved not in cache:
                    cache[resolved] = anchors(files[resolved])
                if unquote(part).lower() not in {a.lower() for a in cache[resolved]}:
                    wrong.append("%s:%d: %s has no heading #%s" % (path, number, target, part))
    return wrong


def tracked_files() -> dict[str, str | None]:
    here = os.path.dirname(os.path.abspath(__file__))
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=here, check=True,
                          capture_output=True, text=True).stdout.strip()
    listing = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True,
                             capture_output=True).stdout.decode().split("\0")
    files: dict[str, str | None] = {}
    for path in filter(None, listing):
        if path.endswith(".md"):
            with open(os.path.join(root, path), encoding="utf-8") as handle:
                files[path] = handle.read()
        else:
            files[path] = None
    return files


def check() -> int:
    files = tracked_files()
    wrong = faults(files)
    for line in wrong:
        print(line)
    if wrong:
        print("%d broken link(s)" % len(wrong))
        return 1
    count = sum(1 for p, t in files.items() if t is not None and p.endswith(".md"))
    print("every link between the %d Markdown files leads somewhere" % count)
    return 0


def self_test() -> int:
    files = {
        "README.md": (
            "# Title\n\n## Install it, now!\n\n### `veilvoice` itself\n\n"
            "[ok](docs/INSTALL.md) [ok](docs/INSTALL.md#the-fingerprint) [ok](#install-it-now)\n"
            "[ok](#veilvoice-itself) [ok](docs/) [ok](https://example.org/missing)\n"
            "[ok](assets/icon.gif) <img src=\"assets/icon.gif\"> [ok](mailto:a@b.c)\n"
            "`[code](nowhere.md)`\n\n```\n[fenced](nowhere.md)\n```\n"
            "<!-- [commented](nowhere.md) -->\n"
            "[bad file](docs/MISSING.md)\n"
            "[bad part](docs/INSTALL.md#no-such-heading)\n"
            "[bad here](#nowhere)\n"
            "<a href=\"docs/GONE.md\">bad html</a>\n"
            "[ref]: docs/ALSO-GONE.md\n"
            "[out](../other-repo/README.md)\n"
        ),
        "docs/INSTALL.md": "# Installing\n\n## The fingerprint\n\n[back](../README.md#title)\n",
        "assets/icon.gif": None,
        "wiki/Doc-X.md": "[ok](Doc-Y.md#top) [bad page](Doc-Nowhere.md)\n",
        "wiki/Doc-Y.md": "# Top\n",
        "CHANGELOG.md": "[old](docs/OLD.md)\n",
    }
    wrong = faults(files)
    expected = ["docs/MISSING.md", "#no-such-heading", "#nowhere", "docs/GONE.md",
                "docs/ALSO-GONE.md", "../other-repo/README.md", "Doc-Nowhere.md"]
    failures = [name for name in expected if not any(name in line for line in wrong)]
    if len(wrong) != len(expected):
        failures.append("%d faults, expected %d: %s" % (len(wrong), len(expected), wrong))
    if anchors("# Quoting `<a id=\"x\">` in templates\n") != {"quoting-a-idx-in-templates"}:
        failures.append("an id inside a code span was counted as an anchor")
    if slug("Install it, now!") != "install-it-now" or slug("`a_b` and [c](d)") != "a_b-and-c":
        failures.append("headings are not turned into anchors the way GitHub does")
    for line in failures:
        print("self-test: missed " + line)
    if failures:
        return 1
    print("the link reader catches every kind of broken link and passes the rest")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        print("usage: md_links.py [--self-test]", file=sys.stderr)
        sys.exit(2)
    sys.exit(self_test() if sys.argv[1:] else check())
