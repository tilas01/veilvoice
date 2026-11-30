#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read CHANGELOG.md: each release, its headlines, its summary and its files.

The release card and the release notes are built from what this reads, and the
website's releases page (in tilas01/veilvoice-website) imports it too, so the
changelog is read one way everywhere. It writes nothing itself.
"""

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "docs"))

import generate as docs  # noqa: E402

SOURCE = "CHANGELOG.md"

#: How a platform's label reads to somebody choosing a download.
#:
#: The labels themselves come from `release.yml` and are made for a build
#: matrix; "linux-arm64-musl-static" is exact and is not what somebody scanning
#: a list of downloads is looking for. Anything not named here falls back to
#: its label, so a platform added to the matrix appears on the page with an
#: ugly name rather than not at all.
PLATFORMS = {
    "windows-x86_64": "Windows, 64-bit",
    "macos-arm64": "macOS, Apple silicon",
    "macos-x86_64": "macOS, Intel",
    "linux-x86_64": "Linux, 64-bit",
    "linux-arm64": "Linux, ARM 64-bit",
    "linux-armv7-pi": "Raspberry Pi OS, 32-bit (command line only)",
    "linux-x86_64-musl-static": "Linux, 64-bit, static (command line only)",
    "linux-arm64-musl-static": "Linux, ARM 64-bit, static (command line only)",
    # The window ships beside the command line from v0.1.23 when it builds
    # (roadmap item 162), so what is true of every FreeBSD archive is this.
    "freebsd-x86_64": "FreeBSD, 64-bit (no live audio)",
    "openbsd-x86_64": "OpenBSD, 64-bit (command line only)",
    "netbsd-x86_64": "NetBSD, 64-bit (command line only)",
}

#: The workflow that decides what a release actually contains.
WORKFLOW = os.path.join(".github", "workflows", "release.yml")

#: The first release that publishes a contents list. See roadmap item 97.
CONTENTS_FROM = (0, 1, 15)


# --- checking a download ----------------------------------------------------
#
# The releases page is where somebody lands with a file they have just
# downloaded, and it was the one page that told them what changed without
# telling them how to check it. `docs/INSTALL.md` has always carried the
# instructions; a reader on this page had to know that and go and find it.
#
# So the tutorial is here as well, and it is **generated**, for the reason
# everything else on this site is: two hand-kept copies of a command are two
# copies that drift, and the copy on the page nobody edits is the one that goes
# wrong. Every command below is checked against the verifier's own help text,
# read out of `crates/veilvoice-verify/src/lib.rs`, when this page is built. A
# subcommand that is renamed or dropped fails the build here rather than
# teaching somebody to type something that no longer works.

VERIFIER_SOURCE = os.path.join("crates", "veilvoice-verify", "src", "lib.rs")

# Where the Verify tab's capture goes in the verification steps. A line of
# its own in the Markdown, which the releases page swaps for its picture.
FIGURE = "<!--verify-tab-figure-->"

# Where the documentation is, linked twice: to the file on GitHub, which is
# where it is written and where somebody with a checkout already has it, and to
# the page on this site that covers the same ground where there is one.
#
# Two links rather than a choice between them. The file is the source and reads
# the same in a terminal, a checkout and a release archive; the page is styled,
# searchable and does not require leaving the site. A reader wants whichever of
# those they are already in the middle of.
DOCS = [
    ("USER_GUIDE.md", "The whole application, screen by screen", "guide.html"),
    ("GUIDE_CLI.md", "Every command line command, with worked examples", None),
    ("GUIDE_GUI.md", "The desktop application on its own", None),
    ("GUIDE_VERIFY.md", "Checking a download, at length", "verify.html"),
    ("INSTALL.md", "Installing and verifying, per operating system", "download.html"),
    ("FAQ.md", "The questions people actually ask", "faq.html"),
    ("WHITEPAPER.md", "What the veiling does and why it cannot be undone",
     "crypto.html"),
    ("REPRODUCIBLE_BUILDS.md", "Building it yourself and comparing", None),
    ("SELF_SIGNING.md", "The code-signing certificate, and importing it", None),
    ("PACKAGING.md", "The deb, the RPM, the AUR recipe and the rest", None),
    ("USING_THE_CRATES.md", "Using VeilVoice as a library", None),
    ("AUDIT.md", "Every defect found and fixed, in order", None),
    # GitHub reads a security policy from the root, `.github/` or `docs/`, and
    # this is the one of the three where the rest of the documents already live,
    # so the table below needs no exception for it. The contributing guide sits
    # here for the same reason and is recognised the same way.
    ("SECURITY.md", "Reporting a vulnerability, and what counts as one", None),
    ("CONTRIBUTING.md", "Building it, the standing rules, and the house style",
     None),
    ("WEBSITE.md", "Both editions of this site, and what generates each page",
     None),
]

# The signing key's fingerprint, read from the crate that carries it rather
# than typed again. This is the one value in the whole chain that a person has
# to compare by eye, so a wrong copy of it here would be the worst possible
# defect on a page about verification.
FINGERPRINT_SOURCE = os.path.join("crates", "veilvoice-verify", "src", "check", "mod.rs")


def verifier_usage():
    """The verifier's own `--help` text, out of the source that prints it."""
    source = read(os.path.join(ROOT, VERIFIER_SOURCE))
    start = source.index('const USAGE: &str = "')
    end = source.index('\n";', start)
    return source[start:end]


def fingerprint():
    """The signing key fingerprint, from the constant the programs compare."""
    source = read(os.path.join(ROOT, FINGERPRINT_SOURCE))
    found = re.search(r'pub const FINGERPRINT: &str = "([0-9A-F]{40})";', source)
    if not found:
        raise SystemExit(
            "%s no longer declares FINGERPRINT, so the page cannot state the "
            "fingerprint without typing it again" % FINGERPRINT_SOURCE
        )
    digits = found.group(1)
    return " ".join(digits[i:i + 4] for i in range(0, 40, 4))


# Each step: the heading, the command, and what a pass actually proves.
#
# The order is the order somebody meets the problem in, not the order the help
# lists them: the whole check first, then the pieces of it, then the parts that
# are about the *source* rather than the download.
VERIFY_CLI = [
    (
        "The whole check, in one command",
        "veilvoice verify",
        "Run it in the folder you downloaded to. It finds the release, checks "
        "the OpenPGP signature over `SHA256SUMS`, checks every archive against "
        "that list, checks `CONTENTS.sha256` against it as well, and then "
        "checks **every file you extracted** against `CONTENTS.sha256`. Each "
        "step runs only if the one before it passed. Entirely offline.",
    ),
    (
        "The same, pointed at a folder",
        "veilvoice verify auto ~/Downloads",
        "A named directory is checked and nothing else is searched. A path "
        "that is not there is refused by name rather than answered with a "
        "verdict about somewhere else.",
    ),
    (
        "The signature over the hash list, on its own",
        "veilvoice verify sums SHA256SUMS SHA256SUMS.asc",
        "This is the step everything else rests on. `SHA256SUMS` is a list of "
        "numbers; `SHA256SUMS.asc` is the detached OpenPGP signature over it. "
        "Until that signature checks out against the signing key, the list is "
        "just numbers somebody sent you.",
    ),
    (
        "One file, against the signed list",
        "veilvoice verify file veilvoice-vVERSION-linux-x86_64.tar.gz "
        "--sums SHA256SUMS --sig SHA256SUMS.asc",
        "The signature is verified **first**, and the file is compared against "
        "the list only after that passes. A pass means the download is "
        "**INTACT**: byte for byte the file that was published, signed by the "
        "VeilVoice key.",
    ),
    (
        "One file, with no hash list at all",
        "veilvoice verify file veilvoice-vVERSION-linux-x86_64.tar.gz "
        "--sha256 THE_HASH_YOU_WERE_GIVEN",
        "For when you have a hash rather than a signed list. What a match "
        "proves depends entirely on where that hash came from, and only you "
        "know that, so the tool says so instead of guessing. If it came from "
        "somebody else's independent build of the same tag, a match means the "
        "release is **REPRODUCIBLE**, which is the stronger claim.",
    ),
    (
        "Just the hash, verifying nothing",
        "veilvoice verify hash veilvoice-vVERSION-linux-x86_64.tar.gz",
        "Prints the SHA-256 and checks nothing, for when you want to compare "
        "it against something yourself.",
    ),
    (
        "The same check through your own GnuPG",
        "veilvoice verify gnupg",
        "The one thing no program can do for itself: the tool telling you a "
        "download is genuine came out of that download. This runs the `gpg` on "
        "your machine over the same signature, says it added the public key "
        "and how to remove it again, and prints the commands so you can run "
        "them yourself.",
    ),
    (
        "The key it is checking against",
        "veilvoice verify key",
        "Prints the signing key compiled into the program, and its "
        "fingerprint. Compare it against the fingerprint at the top of this "
        "section, against `README.md`, and against the website. It is the one "
        "step nothing can do for you.",
    ),
    (
        "What a pass actually proves",
        "veilvoice verify --explain",
        "INTACT and REPRODUCIBLE are different claims, and this is the "
        "difference written out in full.",
    ),
]

# The half about the source rather than the download. Separate because it
# answers a different question and takes a great deal longer.
VERIFY_BUILD = [
    (
        "What a build needs on this machine",
        "veilvoice verify deps",
        "What is required to build VeilVoice here and which of it is already "
        "present. `--install` offers the missing pieces one at a time with the "
        "exact command shown before each question.",
    ),
    (
        "Build it, and compare against the published hashes",
        "veilvoice verify reproduce . --sums SHA256SUMS --sig SHA256SUMS.asc",
        "A signature says who made a file. Only a build says what it is made "
        "of. This compiles the workspace here and compares what came out "
        "against the published hashes for this platform, with the signature "
        "verified before any hash from the list is read. A difference is a "
        "**finding**, not an accusation: both hashes are printed and the exit "
        "status is deliberately not the one that means tampering.",
    ),
]

# Doing it entirely with tools that are not VeilVoice's. Taken from the same
# list `veilvoice verify gnupg` prints, in `veilvoice_verify::gnupg`, so the page and
# the program cannot come to say different things.
BY_HAND = [
    "gpg --import veilvoice-signing-key.asc",
    "gpg --verify SHA256SUMS.asc SHA256SUMS",
    "sha256sum -c SHA256SUMS --ignore-missing",
]

GUI_STEPS = [
    "Open **Verify** in the desktop application. Three slots are shown before "
    "you drop anything, because verifying needs three files and an interface "
    "that discovers that after the drop teaches people it is fiddly.",
    "Drop the **archive** you downloaded, the **`SHA256SUMS`** and the "
    "**`SHA256SUMS.asc`** on the window. A drop fills whichever slot the "
    "file's name says it is, in any order.",
    "Press the button once. It checks the signature over the hash list, then "
    "the archive against that list, then every file extracted out of the "
    "archive against the signed contents list, and then runs the GnuPG on "
    "this machine over the same signature.",
    "Read the three answers, which are drawn separately on purpose so a pass "
    "on one is never mistaken for a pass on another. A release published "
    "before v0.1.15 carries no contents list and simply has no such row. A "
    "GnuPG that will not run on this machine is drawn quietly: that is a fact "
    "about the computer and says nothing about the download.",
]


def check_verify_commands():
    """Every command shown on this page must exist in the verifier's help.

    The page is generated and the help is the source, so a subcommand renamed
    or dropped stops the build rather than leaving an instruction that fails
    for somebody who followed it. `veilvoice-verify` was a separate program
    until 0.1.18 and nine places went on saying so for a release; this is the
    same class of drift, caught before it is published rather than after.
    """
    usage = verifier_usage()
    missing = []
    for _title, command, _why in VERIFY_CLI + VERIFY_BUILD:
        words = command.split()
        # `veilvoice verify <sub>`, which is what the help lists.
        head = " ".join(words[:3])
        if head not in usage:
            missing.append(command)
            continue
        for word in words[3:]:
            if word.startswith("--") and word not in usage:
                missing.append("%s (the flag %s)" % (command, word))
    if missing:
        raise SystemExit(
            "these commands are on the releases page and not in the "
            "verifier's own help in %s:\n    %s\n"
            "  Either the help changed and the page has not, or the page is "
            "wrong. Fix whichever it is rather than removing this check."
            % (VERIFIER_SOURCE, "\n    ".join(missing))
        )


def verify_markdown(version):
    """The tutorial, as Markdown, for the same renderer the notes use."""
    check_verify_commands()
    out = []
    add = out.append

    add("## Check a download before you run it")
    add("")
    add("Every archive below is signed, and every release publishes the two "
        "files that let you check it: `SHA256SUMS`, a list of hashes, and "
        "`SHA256SUMS.asc`, the detached OpenPGP signature over that list. "
        "From v0.1.15 there is a third, `CONTENTS.sha256`, which is itself "
        "covered by `SHA256SUMS` and lists every file **inside** each archive, "
        "so the binary you are about to run can be checked and not merely the "
        "zip it arrived in.")
    add("")
    add("The signing key's fingerprint is:")
    add("")
    add("```")
    add(fingerprint())
    add("```")
    add("")
    add("Comparing that against the copy in `README.md` and the copy on the "
        "front page is the one step no program can do for you, because a "
        "program that came out of the download cannot vouch for the download.")
    add("")
    add("**The chain, end to end.** Every check below is one link in this, and "
        "each link is only worth anything if the one above it held:")
    add("")
    add("1. `SHA256SUMS.asc` is a detached OpenPGP signature, made with the "
        "key above, **over `SHA256SUMS`**. Verifying it is what ties "
        "everything under it to a person rather than to whoever served you "
        "the files. Skip it and the hash list is numbers of unknown origin, "
        "and comparing your file against numbers of unknown origin proves "
        "nothing at all.")
    add("2. `SHA256SUMS` holds the hash of **each archive** and the hash of "
        "**`CONTENTS.sha256`**, so the contents list is signed as well, by "
        "being covered by the list the signature is over.")
    add("3. `CONTENTS.sha256` holds the hash of **every file inside each "
        "archive**: `veilvoice`, `veilvoice-gui`, and everything shipped "
        "beside them.")
    add("")
    add("So the hash of the binary you are about to run traces back, link by "
        "link, to that one signature. Checking the archive stops at step 2 "
        "and tells you the *zip* was published; going on to step 3 tells you "
        "the *program* was, which is the question somebody actually has. "
        "Releases before v0.1.15 publish no `CONTENTS.sha256` and stop at "
        "step 2, and every command here says so at the time rather than "
        "quietly checking less.")
    add("")

    add("### With VeilVoice itself, no GnuPG required")
    add("")
    add("The verifier is part of `veilvoice`: it is not a separate download, "
        "and it carries the signing key compiled in, so it needs no GnuPG, no "
        "keyring and no network.")
    add("")
    for title, command, why in VERIFY_CLI:
        add("**%s**" % title)
        add("")
        add("```")
        add(command.replace("VERSION", version))
        add("```")
        add("")
        add(why)
        add("")

    add("### The same thing, with your own GnuPG and nothing of ours")
    add("")
    add("Three commands, in the folder you downloaded to. This is what "
        "`veilvoice verify gnupg` runs and prints, and it is worth typing "
        "yourself: the second opinion is the whole point.")
    add("")
    add("```")
    for command in BY_HAND:
        add(command)
    add("```")
    add("")
    add("`gpg --verify` answers whether the hash list is the one that was "
        "signed with the key above. `sha256sum -c` answers whether your files "
        "match that list. Both have to pass, and in that order: a hash list "
        "nobody checked the signature of proves nothing at all. On macOS and "
        "the BSDs the last command is `shasum -a 256 -c SHA256SUMS` or "
        "`sha256 -c SHA256SUMS`; the first two are the same everywhere.")
    add("")

    add("### In the desktop application")
    add("")
    add("`veilvoice-gui` runs the same code with the same key, so the answer "
        "is the same one; only the typing is different.")
    add("")
    for index, step in enumerate(GUI_STEPS, 1):
        add("%d. %s" % (index, step))
    add("")
    # The tab itself, as a sentinel the builder replaces with markup: this
    # renderer escapes raw HTML, which is right for it and means a picture has
    # to be put in from outside.
    #
    # A capture rather than a drawing. The file is re-taken from the running
    # window on every build, which is the difference between showing somebody
    # the program and showing them what it used to look like.
    add(FIGURE)
    add("")

    add("### Checking the source rather than the download")
    add("")
    for title, command, why in VERIFY_BUILD:
        add("**%s**" % title)
        add("")
        add("```")
        add(command)
        add("```")
        add("")
        add(why)
        add("")

    add("### What each answer is worth")
    add("")
    add("- **INTACT** means your file is byte for byte the one that was "
        "published: not truncated, not corrupted in transit, not swapped by "
        "whoever served it to you. The hash came from the signed list.")
    add("- **REPRODUCIBLE** is the stronger claim and needs a hash from "
        "somewhere else: somebody else's independent build of the same tagged "
        "source. It says the published binary corresponds to the published "
        "source, which a signature alone cannot.")
    add("- **A GnuPG that will not run** is a fact about your computer. It is "
        "not a failed check and nothing here treats it as one.")
    add("")
    add("Full instructions per platform, including Windows and the BSDs, are "
        "in [`docs/INSTALL.md`](https://github.com/%s/blob/%s/docs/INSTALL.md)."
        % (docs.REPO, docs.REF))
    return out


def archives():
    """Every archive a release publishes, as `(label, filename pattern)`.

    **F-101.** This was a hand-written list of five, kept beside the build
    matrix by nothing but attention, and the two had drifted: it linked
    `macos-aarch64` and `linux-aarch64`, which have never existed under those
    names, and it omitted six platforms that do. Two dead links and six missing
    ones, on every release entry, on the page whose entire job is to be the
    list of downloads.

    That is F-71's shape again -- two things only ever compared against each
    other -- so the fix is not to correct the five names. `release.yml` is the
    file that decides what gets built and what each archive is called, and this
    reads it. A platform added to the matrix appears here; a label renamed
    there cannot leave a dead link here.

    Parsed with a regular expression rather than a YAML library, because this
    project's website build has no dependencies and adding one for eleven lines
    would be the larger cost. The shape being matched is the matrix's own
    `label:` and `archive:` pair, and the three BSD jobs name their output
    directly; both are asserted to be present, so a workflow rewritten into a
    shape this cannot read fails the build rather than quietly publishing a
    page with no downloads on it.
    """
    text = read(os.path.join(ROOT, WORKFLOW))
    found = []

    # The build matrix: a `label:` and, below it, the `archive:` kind.
    for match in re.finditer(
        r"^\s*label:\s*(\S+)\s*$\n(?:^\s*#.*$\n)*^\s*archive:\s*(\S+)\s*$",
        text,
        re.M,
    ):
        found.append((match.group(1), match.group(2)))

    # The BSD jobs, which are not in that matrix and name their archive in the
    # staging step. Always a tarball; there is no BSD zip.
    for match in re.finditer(r'out="veilvoice-(?:\$\{\{[^}]*\}\}|\$VERSION_TAG|\$\{VERSION_TAG\})-([^"\s$]+)"', text):
        found.append((match.group(1), "tar.gz"))

    if len(found) < 5:
        raise SystemExit(
            "%s: only %d archives could be read out of %s.\n"
            "  The page's download list is derived from that workflow, so a\n"
            "  shape this cannot read would publish a page with no downloads."
            % (OUT, len(found), WORKFLOW)
        )

    out = []
    seen = set()
    for label, kind in found:
        if label in seen:
            continue
        seen.add(label)
        out.append((PLATFORMS.get(label, label), "veilvoice-v{v}-%s.%s" % (label, kind)))
    return out


#: The three files every release carries beside its archives.
BESIDE = [
    ("SHA256SUMS", "the hash of every file above"),
    ("SHA256SUMS.asc", "the signature over that list"),
    ("veilvoice-signing-key.asc", "the public key it was signed with"),
]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().replace("\r\n", "\n")


def releases(text):
    """Every `## vX.Y.Z` heading and the lines under it, newest first."""
    lines = text.split("\n")
    found = []
    current = None
    for line in lines:
        match = re.fullmatch(r"## v(\d+\.\d+\.\d+)\s*", line)
        if match:
            current = {"version": match.group(1), "body": []}
            found.append(current)
            continue
        # A new top-level heading that is not a release ends the one before it,
        # so `## Unreleased` above them does not swallow the first release and
        # anything after the last does not get appended to it.
        if line.startswith("## ") and current is not None:
            current = None
            continue
        if current is not None:
            current["body"].append(line)
    return found


def earlier(text):
    """The versions covered by a combined `## vX.Y.Z and earlier` heading.

    `CHANGELOG.md` keeps one section for the first six releases, which says in
    full: "See the release notes for each tag." That is honest and it left them
    off this page entirely, because the pattern above matches `## vX.Y.Z` and
    nothing else. Six published versions with no entry, no summary and no
    download links, on the page whose whole job is to be the list.

    So the heading is read for what it says: every patch version of that series
    from zero up to and including the one named. This project has released
    0.1.0, 0.1.1 and so on with no gaps -- which is checked, by the version
    ordering guard added as roadmap item 95 -- so the enumeration is a fact about the
    file rather than a guess about the world.

    Their notes genuinely are on their release pages and this page says so
    rather than inventing a summary for a section that has none.
    """
    match = re.search(r"^## v(\d+)\.(\d+)\.(\d+) and earlier\s*$", text, re.M)
    if not match:
        return []
    major, minor, patch = (int(part) for part in match.groups())
    return ["%d.%d.%d" % (major, minor, n) for n in range(patch, -1, -1)]


#: The heading that begins a release's technical half, exactly.
#:
#: Roadmap item 180. Everything from this heading to the end of an entry is
#: the reproducibility table, the audit findings, the dependency changes and
#: the measurements; everything above it is what is new and what was fixed.
#:
#: **Declared rather than guessed.** The alternative was to sort an entry's
#: sections by what their headings sound like, and a rule that reads
#: "Dependencies, reviewed one by one" as technical and "The window draws at
#: the display's rate" as a feature is a rule that will be wrong, quietly, on
#: a release nobody re-reads.
#:
#: It lives here rather than in `tools/release/notes.py`, which is the other
#: thing that needs it, because every other piece of `CHANGELOG.md` parsing is
#: here and one file that knows the shape of that document is the whole point.
#: `notes.py` imports it; the reasoning about what the two halves are for is
#: written there, where the release's own notes are built.
TECHNICAL_MARKER = "### Technical detail"


def trimmed(lines):
    """The same lines with the blank ones at each end removed."""
    out = list(lines)
    while out and not out[0].strip():
        out.pop(0)
    while out and not out[-1].strip():
        out.pop()
    return out


def split_entry(lines):
    """One entry, as (what is new and what was fixed, the technical half).

    The marker line itself belongs to neither: it is a heading for a section
    that becomes a document of its own, and a document does not open with a
    heading saying it is itself. An entry with no marker is all of it "what is
    new", which is what every published release already says, so nothing in
    the past changes meaning.
    """
    for at, line in enumerate(lines):
        if line.rstrip() == TECHNICAL_MARKER:
            return (trimmed(lines[:at]), trimmed(lines[at + 1:]))
    return (trimmed(lines), [])


HEADLINE = re.compile(r"\*\*(.+?)\*\*[.:]?$")


def headlines(lines):
    """The bold lines an entry uses as a heading for one change.

    From v0.1.13 an entry is written as a bold line naming a change with the
    detail in bullets under it. Before that an entry is a bullet list under
    `### Added` and there are none, which callers handle by falling back to
    `summary` rather than by inventing one.

    A bold run inside a sentence is not a heading, so the whole line has to be
    the bold run. `**Nothing was deleted and nothing behaves differently.**`
    appears mid-bullet in v0.1.22 and is emphasis, not a heading for anything.
    """
    found = []
    for line in lines:
        text = line.strip()
        if not text.startswith("**"):
            continue
        match = HEADLINE.fullmatch(text)
        if match:
            found.append(match.group(1).strip())
    return found


def unreleased(text):
    """The lines under `## Unreleased`, which is what the next version holds."""
    lines = text.split("\n")
    out = []
    taking = False
    for line in lines:
        if line.strip() == "## Unreleased":
            taking = True
            continue
        if taking and line.startswith("## "):
            break
        if taking:
            out.append(line)
    return out


def summary(body):
    """The first thing a release says about itself, for the closed heading.

    Three shapes appear in this file across nine releases, and taking the first
    line works for none of them:

    * A paragraph, hard-wrapped at about eighty columns. Taking one line stops
      mid-sentence, which produced "a window that does" for v0.1.14.
    * A paragraph opening in bold. A naive bullet test skips it and then takes
      the continuation, which produced "a console window and could fail with no
      message at all." for v0.1.11.
    * A `### Added` heading and then a bullet list, which is how the older
      releases are written. Skipping bullets takes the *continuation* of the
      first one, which produced "SHA-256 manifest of VeilVoice's own files"
      starting mid-sentence for v0.1.7.

    So the whole first block is collected, whatever shape it is, joined, and cut
    at a sentence. A bullet keeps its text and loses its marker: for those
    releases the first bullet genuinely is the first thing said.
    """
    # A block that is nothing but a bold label is a heading written in bold
    # rather than with hashes, and saying nothing more than that. `v0.1.17`
    # opens `**In short**`, and taking it gave a row in the list reading
    # "v0.1.17  In short", which is a label that labels nothing. Skip those and
    # take the block under them. Now that every release on the page is closed
    # by default, this line is all a reader has to go on.
    LABEL = re.compile(r"^\*\*[^*]{1,40}\*\*[.:]?$")

    block = []
    for line in body:
        text = line.strip()
        if not text:
            if block:
                break
            continue
        if text.startswith(("#", "|", ">", "```")) or LABEL.match(text):
            if block:
                break
            continue
        marker = re.match(r"(?:[-*+]\s+|\d+\.\s+)", text)
        if marker:
            if block:
                break
            text = text[marker.end():]
        block.append(text)
    if not block:
        return ""

    text = " ".join(block)
    text = re.sub(r"\(https?://[^)]*\)", "", text)
    text = re.sub(r"[*`_\[\]]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    stop = text.find(". ")
    if stop > 30:
        text = text[: stop + 1]
    # Short enough to read as a label beside the version rather than as a
    # paragraph. The notes themselves open below and begin with this same
    # sentence, so a long one is printed twice on the release that is open by
    # default, which looks like a mistake.
    if len(text) > 72:
        text = text[:72].rsplit(" ", 1)[0] + "..."
    return text


def beside_for(version):
    """The files a release of this version carries beside its archives.

    `CONTENTS.sha256` is new in v0.1.15 and linking it on an older release
    would be a dead link among live ones, which teaches people that the links
    here are unreliable. So the version decides.
    """
    out = list(BESIDE)
    parts = tuple(int(n) for n in version.split("."))
    if parts >= CONTENTS_FROM:
        out.insert(
            1,
            (
                "CONTENTS.sha256",
                "the hash of every file inside those archives",
            ),
        )
    return out
