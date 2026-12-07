#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Nothing in the repository points at the website's old GitHub Pages address.

    python tools/audit/old_address.py              # fail if any file names it
    python tools/audit/old_address.py --self-test  # check the reader itself

# Why

The website lives at https://veilvoice.dev/. It was first served from
tilas01's GitHub Pages address, under /veilvoice and then, briefly, under
/veilvoice-website. Both still redirect, but a link that
relies on a redirect is a link that breaks the day the redirect goes, and a
document that names the old address tells the reader the wrong place. So
every file names veilvoice.dev, and this fails the build the moment one does
not.

# What is checked

Every file git knows about, in every folder, read as text: tracked files and
new files not yet added, never what .gitignore leaves out. Any mention of that
GitHub Pages host fails, as a link or as plain text. This file never writes
the host out whole, so it is checked like any other file, and the website's
search index, which quotes it, stays clean too.

The only files allowed to name it are the few whose job is the redirect
itself, listed in ALLOWED: the page generator that keeps the old address
answering and its test. A file is added there only when it
cannot do its job without the old address, and the list says why.

The same file runs unchanged in tilas01/veilvoice, tilas01/veilvoice-website
and tilas01/veilvoice-integrity-protection-service: it finds the root of
whichever repository it is in, and entries in ALLOWED that a repository does
not have are simply not there to read.

Pure standard library.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys

# Written in two halves so this file does not name the host itself.
HOST = "tilas01" + ".github.io"
OLD = re.compile(re.escape(HOST), re.I)

# Files that must name the old address to do their job.
ALLOWED = {
    # tilas01/veilvoice: the pages its own GitHub Pages site still serves,
    # which turn an old address into the same page on veilvoice.dev, and the
    # test that feeds them old addresses.
    "website/redirect.py",
    "website/redirect.test.js",
    # tilas01/veilvoice-website: the importer rewrites old addresses into new
    # ones, and its test feeds it old addresses to prove that it does.
    "tools/import-site.py",
    "tests/test_site.py",
}

# Files that are not text. Anything else that will not decode is skipped too.
BINARY = (".png", ".gif", ".ico", ".icns", ".jpg", ".jpeg", ".webp", ".rgba",
          ".wav", ".mp3", ".flac", ".ogg", ".m4a", ".mp4", ".webm", ".zip",
          ".gz", ".xz", ".woff", ".woff2", ".ttf", ".otf", ".pdf", ".sig")


def root():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        out = subprocess.run(["git", "-C", here, "rev-parse", "--show-toplevel"],
                             check=True, capture_output=True, text=True).stdout.strip()
        if out:
            return out
    except (OSError, subprocess.CalledProcessError):
        pass
    return os.path.abspath(os.path.join(here, "..", ".."))


def files(top):
    """Every file git knows about or would add, relative to the root."""
    listed = subprocess.run(
        ["git", "-C", top, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        check=True, capture_output=True).stdout.decode("utf-8").split("\0")
    return sorted(rel for rel in set(listed) if rel)


def hits(text):
    """The 1-based line numbers that name the old host."""
    return [number for number, line in enumerate(text.splitlines(), 1) if OLD.search(line)]


def scan(top):
    found = []
    for rel in files(top):
        if rel in ALLOWED or rel.lower().endswith(BINARY):
            continue
        path = os.path.join(top, rel)
        if not os.path.isfile(path):
            continue
        try:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        except (UnicodeDecodeError, OSError):
            continue
        for number in hits(text):
            found.append("%s:%d" % (rel, number))
    return found


def self_test():
    cases = [
        ("see https://%s/veilvoice-website/faq.html" % HOST, [1]),
        ("[old](https://%s/veilvoice/#verify)" % HOST, [1]),
        ("plain text: %s/veilvoice" % HOST, [1]),
        ("upper case: %s" % HOST.upper(), [1]),
        ("fine\nhttps://veilvoice.dev/\nhttps://github.com/tilas01/veilvoice", []),
        ("line one\nline two names %s" % HOST, [2]),
    ]
    wrong = [(text, want, hits(text)) for text, want in cases if hits(text) != want]
    for text, want, got in wrong:
        print("  wrong: %r gave %s, wanted %s" % (text, got, want))
    if wrong:
        return 1
    print("  the old-address reader finds every form it should, and nothing else")
    return 0


def main():
    if "--self-test" in sys.argv:
        return self_test()
    top = root()
    found = scan(top)
    if found:
        print("these name the old GitHub Pages address; use https://veilvoice.dev/ instead:")
        for where in found[:40]:
            print("  " + where)
        if len(found) > 40:
            print("  ... and %d more" % (len(found) - 40))
        return 1
    print("  no file names the old GitHub Pages address")
    return 0


if __name__ == "__main__":
    sys.exit(main())
