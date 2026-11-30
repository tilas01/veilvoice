#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Draw the README's "How it works" picture.

    python tools/docs/how_it_works.py           # write shared-assets/how-it-works.svg
    python tools/docs/how_it_works.py --check   # verify it is current

The README explains VeilVoice in one picture for somebody who has never used
it, and the Mermaid source of the same chart sits in a dropdown under it. The
picture is drawn by the same diagram engine as the documentation, in the same
palette, so it renders identically on GitHub, in a clone with no network, and
on the website.

The steps are written here, in plain words, and nowhere else. MERMAID below
is the same chart, and the README carries it verbatim: the check fails if the
README's copy and this one differ.
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import generate as docs  # noqa: E402

OUT = os.path.join("shared-assets", "how-it-works.svg")

NODES = [
    {"id": "in", "label": ["Your recording", "a voice someone could recognise"], "root": True},
    {"id": "vv", "label": ["VeilVoice", "on your own computer, offline"]},
    {"id": "print", "label": ["Your voiceprint", "pitch, timbre, accent: destroyed"]},
    {"id": "words", "label": ["Your words", "kept clear enough to transcribe"]},
    {"id": "vault", "label": ["Encrypted at rest", "before anything touches the disk"]},
    {"id": "out", "label": ["The new file", "the same words, not your voice"]},
]
EDGES = [("in", "vv"), ("vv", "print"), ("vv", "words"), ("words", "vault"), ("vault", "out")]
NOTE = "How VeilVoice works. Each box is a step, and each arrow leads to the next one."

MERMAID = """flowchart TD
  rec["Your recording"] --> vv["VeilVoice, on your own computer"]
  vv --> gone["Your voiceprint: destroyed"]
  vv --> words["Your words: kept"]
  words --> vault["Encrypted at rest"]
  vault --> out["The new file"]
  subgraph chart_key ["Key"]
    direction LR
    key_box["Box: one step"]
    key_arrow["Arrow: what happens next"]
  end"""


def picture():
    return docs.diagram_svg(docs.palette(ROOT), NODES, EDGES, width=640, note=NOTE)


def outputs():
    """The picture, and the website's copy when the site's files are here."""
    drawing = picture()
    files = {OUT: drawing}
    if docs.site_present(ROOT):
        files[os.path.join("website", "assets", "how-it-works.svg")] = drawing
    return files


def main():
    files = outputs()
    readme = docs.read(os.path.join(ROOT, "README.md"))
    if "--check" in sys.argv:
        problems = []
        for rel, want in sorted(files.items()):
            path = os.path.join(ROOT, rel)
            if not os.path.exists(path) or docs.read(path) != want:
                problems.append("%s is out of date" % rel)
        if MERMAID not in readme:
            problems.append("README.md's Mermaid chart differs from tools/docs/how_it_works.py")
        for problem in problems:
            print("  " + problem)
        if problems:
            print("\n  Run: python tools/docs/how_it_works.py, and copy MERMAID into README.md")
            return 1
        print("the How it works picture and its Mermaid chart are current")
        return 0
    for rel, want in sorted(files.items()):
        with io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(want)
        print("  wrote %s" % rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
