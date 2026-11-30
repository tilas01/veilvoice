#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read the comment block at the top of a JavaScript or CSS file.

Shared by the per-file graphs here and by the pages about the website's own
source in tilas01/veilvoice-website, so both read a header the same way.
"""


def header_comment(text, kind):
    """The comment block at the top of a file, as lines of prose.

    Stops at the first line that is not part of it, so a file's header is
    whatever the author wrote before the code starts and nothing else.
    """
    lines = []
    if kind == "css":
        start = text.find("/*")
        if start != 0:
            return []
        end = text.find("*/")
        if end < 0:
            return []
        for raw in text[2:end].split("\n"):
            raw = raw.strip()
            if raw.startswith("*"):
                raw = raw[1:]
            lines.append(raw.strip())
    else:
        for raw in text.split("\n"):
            stripped = raw.strip()
            if not stripped.startswith("//"):
                if stripped == "":
                    # A blank line inside the header is part of it; a blank
                    # line after the header has already ended the block.
                    if lines:
                        break
                    continue
                break
            lines.append(stripped[2:].strip())
    # The licence line is machinery, not prose.
    while lines and lines[0].startswith("SPDX-License-Identifier"):
        lines.pop(0)
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return lines
