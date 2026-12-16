#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Copy the generated wiki pages into a checkout of the GitHub wiki.

    python3 tools/docs/publish_wiki.py wiki ../wiki-checkout
    python3 tools/docs/publish_wiki.py --self-test

# Why this exists

The pages in `wiki/` link to each other as `[text](Page.md)`, so they work
when you read the folder on GitHub, where `Page` alone is not a file (F-354).
Inside a GitHub wiki the same link opens the raw Markdown, and the form the
wiki wants is `[text](Page)`. So the pages cannot be copied across as they
are, and this is the one step that does it.

It is the same file in all three VeilVoice repositories, and the only way the
pages should reach a wiki. It replaces the wiki's own `*.md` pages, rewrites
a link to a page that is in the folder it copies from, and leaves everything
else alone: links to other sites, to files in the repository, quoted code and
fenced blocks.

# What it refuses

It writes only into a folder that has a `.git` of its own and is not the
folder it reads from. Pointing it at `wiki/` in the repository would rewrite
the tracked pages in place and break every link between them on GitHub, so
that is an error and not a mode.
"""

from __future__ import annotations

import os
import re
import shutil
import sys
import tempfile

FENCE = re.compile(r"^\s*(```|~~~)")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
# `](Page.md)` or `](Page.md#part)`: a bare page name with the extension.
PAGE_LINK = re.compile(r"\]\(([A-Za-z0-9_-]+)\.md(#[^)\s]*)?\)")


def for_wiki(text: str, pages: set[str]) -> str:
    """The same page with `.md` off each link to a page named in `pages`."""
    out, fenced = [], False
    for line in text.split("\n"):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            spans = [m.span() for m in CODE_SPAN.finditer(line)]

            def one(found: re.Match) -> str:
                start, end = found.span()
                if any(a <= start and end <= b for a, b in spans):
                    return found.group(0)
                if found.group(1) not in pages:
                    return found.group(0)
                return "](%s%s)" % (found.group(1), found.group(2) or "")

            line = PAGE_LINK.sub(one, line)
        out.append(line)
    return "\n".join(out)


def publish(source: str, checkout: str) -> int:
    source = os.path.abspath(source)
    checkout = os.path.abspath(checkout)
    if not os.path.isdir(source):
        print("publish_wiki: %s is not a folder" % source, file=sys.stderr)
        return 2
    if source == checkout or os.path.realpath(source) == os.path.realpath(checkout):
        print("publish_wiki: the destination is the folder the pages come from.\n"
              "  Point it at a checkout of the wiki, not at wiki/ in the repository.",
              file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(checkout, ".git")):
        print("publish_wiki: %s is not a git checkout, so it is not the wiki" % checkout,
              file=sys.stderr)
        return 2
    names = sorted(n for n in os.listdir(source) if n.endswith(".md"))
    pages = {n[: -len(".md")] for n in names}
    for name in os.listdir(checkout):
        if name.endswith(".md"):
            os.remove(os.path.join(checkout, name))
    for name in names:
        with open(os.path.join(source, name), encoding="utf-8") as handle:
            text = handle.read()
        with open(os.path.join(checkout, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(for_wiki(text, pages))
    print("  %d page(s) copied into the wiki" % len(names))
    return 0


def self_test() -> int:
    pages = {"Doc-A", "Home"}
    cases = [
        ("[a](Doc-A.md) [b](Doc-A.md#part) [c](Home.md)",
         "[a](Doc-A) [b](Doc-A#part) [c](Home)"),
        ("[a](Doc-Z.md) is not a page here", "[a](Doc-Z.md) is not a page here"),
        ("[a](docs/Doc-A.md) [b](https://example.org/Doc-A.md)",
         "[a](docs/Doc-A.md) [b](https://example.org/Doc-A.md)"),
        ("Write `[a](Doc-A.md)` for a link, or [b](Doc-A.md).",
         "Write `[a](Doc-A.md)` for a link, or [b](Doc-A)."),
        ("```\n[a](Doc-A.md)\n```\n[b](Doc-A.md)", "```\n[a](Doc-A.md)\n```\n[b](Doc-A)"),
    ]
    failures = []
    for text, expected in cases:
        got = for_wiki(text, pages)
        if got != expected:
            failures.append("%r gave %r, not %r" % (text, got, expected))
    with tempfile.TemporaryDirectory() as root:
        source = os.path.join(root, "wiki")
        checkout = os.path.join(root, "checkout")
        os.makedirs(source)
        os.makedirs(os.path.join(checkout, ".git"))
        with open(os.path.join(source, "Doc-A.md"), "w", encoding="utf-8") as handle:
            handle.write("[home](Home.md)\n")
        with open(os.path.join(source, "Home.md"), "w", encoding="utf-8") as handle:
            handle.write("[a](Doc-A.md)\n")
        with open(os.path.join(checkout, "Old.md"), "w", encoding="utf-8") as handle:
            handle.write("gone\n")
        if publish(source, checkout) != 0:
            failures.append("did not publish into a checkout")
        elif os.path.exists(os.path.join(checkout, "Old.md")):
            failures.append("left an old page behind")
        else:
            with open(os.path.join(checkout, "Home.md"), encoding="utf-8") as handle:
                if handle.read() != "[a](Doc-A)\n":
                    failures.append("did not rewrite a copied page")
        if publish(source, source) != 2:
            failures.append("agreed to write into the folder it reads from")
        if publish(source, os.path.join(root, "nowhere")) != 2:
            failures.append("agreed to write somewhere that is not a checkout")
    for line in failures:
        print("self-test: " + line)
    if failures:
        return 1
    print("  the wiki publisher rewrites page links and refuses the wrong folder")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(self_test())
    if len(args) != 2 or args[0].startswith("-"):
        print("usage: publish_wiki.py WIKI_FOLDER WIKI_CHECKOUT | --self-test", file=sys.stderr)
        sys.exit(2)
    sys.exit(publish(args[0], args[1]))
