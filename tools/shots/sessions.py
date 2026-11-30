#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recordings of the programs actually doing something.

    tools/shots/sessions.py --record   # run them and write the transcripts
    tools/shots/sessions.py --check    # verify the transcripts are current
    tools/shots/sessions.py --check --rerun-only   # only the ones re-runnable here

# Why this exists

The website's demonstration replayed ten `--help` screens. Those are real, and
they are the least interesting real thing the programs produce: a help screen
tells a reader what the flags are called and nothing about what happens when
you use one. Somebody deciding whether to trust this needs to see it work.

Everything here is a transcript of a real run. Not a plausible-looking
imitation, not a designer's idea of what the output would be: the bytes the
program wrote, captured from a terminal, with the same passphrases typed at the
same prompts a person would type them at.

# Why a pty rather than a pipe

The first attempt ran each command with its output piped, which is how the help
screens are captured, and three of the four sessions came out as refusals.
`veilvoice keygen` and `veilvoice anonymise` ask for a passphrase and check
whether there is a terminal to ask on; with a pipe there is not, so what got
recorded was the program correctly declining to run.

That refusal is worth showing and it is one of the sessions below. It is not
worth showing four times. So the recorder allocates a pseudo-terminal, which is
what a person has, and types at the prompts.

# What cannot be the same twice

A real run contains figures that are properties of the machine and the moment:
how much faster than realtime it processed the audio, and the millisecond range
the modulation seed rolls at, which is drawn fresh each time on purpose. The
committed transcript keeps the real ones, because it is a transcript. `--check`
normalises those spans on both sides before comparing, so a re-run on a
different machine does not fail for being a different machine, and every other
byte still has to match.

The list of what is normalised is short, explicit, and right here rather than
in a comment somewhere: anything not on it must be identical.

# The one that cannot be re-run offline

The verifier session checks a published release, which means the archive, the
hash list and the signature have to exist and be downloaded. That is a
maintainer step and it needs the network, so `--check` does not re-run it.

This transcript records the verifier checking a release that is **already
published**, so it cannot be made until the release exists. The order is bump,
tag, publish, re-record, commit.

Instead it holds the transcript to what the repository can prove about it: the
fingerprint in it must be the fingerprint of the signing key committed here,
the version in it must be the newest *published* version, and it must contain
the verdict lines the verifier is documented to print. A stale or invented
transcript fails all three.

The newest published version is the highest `vX.Y.Z` tag. Once the workspace
version has a tag of its own, that is the one required. Between a bump and the
publication it is the previous release, which is the only one a transcript can
name by then. This check used to ask for the workspace version outright, and
`promote.yml` runs it before the tag exists, so every new version failed the
release gate on a question that could not yet have an answer (F-298). With no
tags at all, as in a shallow clone, it falls back to the workspace version.

Pure standard library.
"""

from __future__ import annotations

import argparse
import difflib
import io
import os
import pty
import re
import select
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import wave
import math

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "shared-assets", "screenshots")

# The width a recorded terminal is. The same figure the help-screen drawings
# use, so the two sit beside each other without one of them wrapping oddly.
COLUMNS = 88

# Spans that are a property of the machine or the moment rather than of the
# program. Normalised on both sides before `--check` compares; the committed
# transcript keeps whatever the real run produced.
VOLATILE = [
    # "125.9x realtime" is how fast this processor happened to be.
    (re.compile(r"\d+(?:\.\d+)?x realtime"), "<speed>x realtime"),
    # "1371-1973 ms" is drawn from the CSPRNG before every roll, on purpose:
    # a fixed period would be a period an observer could measure.
    (re.compile(r"\d+-\d+ ms, drawn fresh"), "<range> ms, drawn fresh"),
    # Argon2id timings, where a build prints them.
    (re.compile(r"in \d+(?:\.\d+)? ?m?s\b"), "in <duration>"),
]


def steady(text: str) -> str:
    """A transcript with the parts that cannot repeat replaced."""
    for pattern, replacement in VOLATILE:
        text = pattern.sub(replacement, text)
    return text


def binary(name: str) -> str | None:
    target = os.environ.get("CARGO_TARGET_DIR") or os.path.join(ROOT, "target")
    exe = name + (".exe" if os.name == "nt" else "")
    for profile in ("release", "debug"):
        path = os.path.join(target, profile, exe)
        if os.path.exists(path):
            return path
    return None


def sample_wav(path: str, seconds: float = 3.0, rate: int = 16000) -> None:
    """A synthetic voiced tone to veil.

    Generated rather than committed, for the same reason every other picture
    in this repository is generated: a binary blob in the tree is a thing
    nobody can check. It is a harmonic series over a wobbling fundamental,
    which is close enough to a voiced vowel for the engine to find a pitch in
    and is nobody's actual voice, which matters for a file that ships.
    """
    frames = []
    for n in range(int(rate * seconds)):
        t = n / rate
        f0 = 120 + 12 * math.sin(2 * math.pi * 0.7 * t)
        value = 0.0
        for harmonic, amplitude in enumerate([1.0, 0.6, 0.45, 0.3, 0.22, 0.15], start=1):
            value += amplitude * math.sin(2 * math.pi * f0 * harmonic * t)
        edge = min(t, seconds - t)
        envelope = min(1.0, edge / 0.2)
        frames.append(int(max(-1.0, min(1.0, value / 3.0)) * envelope * 20000))
    with wave.open(path, "w") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(b"".join(struct.pack("<h", f) for f in frames))


def run_in_terminal(argv, cwd, typed=(), limit=90.0) -> str:
    """Run a command on a pseudo-terminal, typing at its prompts.

    `typed` is sent one line at a time, each after the program has gone quiet,
    which is what "wait for the prompt" means without parsing the prompt. A
    program that asks for nothing gets nothing.
    """
    pid, fd = pty.fork()
    if pid == 0:  # pragma: no cover - the child never returns
        os.chdir(cwd)
        os.environ["COLUMNS"] = str(COLUMNS)
        os.environ["LINES"] = "40"
        # A terminal that claims no capabilities, so nothing writes cursor
        # movement or colour into a file meant to be read as text.
        os.environ["TERM"] = "dumb"
        os.environ["NO_COLOR"] = "1"
        os.execv(argv[0], argv)

    out = bytearray()
    queue = list(typed)
    deadline = time.time() + limit
    quiet = 0.0
    while time.time() < deadline:
        ready, _, _ = select.select([fd], [], [], 0.3)
        if ready:
            try:
                chunk = os.read(fd, 4096)
            except OSError:
                break
            if not chunk:
                break
            out += chunk
            quiet = 0.0
            continue
        quiet += 0.3
        if queue and quiet >= 0.9:
            os.write(fd, queue.pop(0).encode() + b"\n")
            quiet = 0.0
        elif not queue and quiet >= 2.0:
            break
    try:
        os.waitpid(pid, 0)
    except ChildProcessError:
        pass
    os.close(fd)
    return out.decode("utf-8", "replace").replace("\r\n", "\n")


def clean_transcript(text: str) -> str:
    """Trailing spaces off, one trailing newline, no blank run longer than one."""
    lines = [line.rstrip() for line in text.split("\n")]
    tidied = []
    for line in lines:
        if not line and tidied and not tidied[-1]:
            continue
        tidied.append(line)
    while tidied and not tidied[-1]:
        tidied.pop()
    return "\n".join(tidied) + "\n"


PASSPHRASE = "correct horse battery staple"

# Every session: what it is called, what it is for, the steps, and how it is
# checked. `rerun` sessions are reproduced here on demand; `witnessed` ones
# need a published release and are held to what this repository can prove.
SESSIONS = [
    {
        "name": "anonymise",
        "programme": "veilvoice",
        "title": "Veiling one recording",
        "note": "The whole point of the program, on a three second recording, "
                "with the result sealed to a key so nothing is typed.",
        "how": "rerun",
        "steps": [
            {"show": "veilvoice keygen",
             "argv": ["keygen"],
             "typed": [PASSPHRASE, PASSPHRASE]},
            {"show": "veilvoice anonymise interview.wav -o veiled.veil --encrypt-to veilvoice.pub",
             "argv": ["anonymise", "interview.wav", "-o", "veiled.veil",
                      "--encrypt-to", "veilvoice.pub"]},
        ],
        "files": {"interview.wav": "sample"},
    },
    {
        "name": "refusal",
        "programme": "veilvoice",
        "title": "What it does with no terminal to ask on",
        "note": "The same command in a script, where nobody can type a "
                "passphrase. It stops, says why, and writes nothing.",
        "how": "rerun",
        "pipe": True,
        "steps": [
            {"show": "veilvoice anonymise interview.wav -o veiled.wav",
             "argv": ["anonymise", "interview.wav", "-o", "veiled.wav"]},
        ],
        "files": {"interview.wav": "sample"},
    },
    {
        "name": "unencrypted",
        "programme": "veilvoice",
        "title": "Asking for it in the clear, and being told what that means",
        "note": "The escape hatch exists. It says in full what you are giving "
                "up before it uses it.",
        "how": "rerun",
        "pipe": True,
        "steps": [
            {"show": "veilvoice anonymise interview.wav -o veiled.wav --encrypt false --yes",
             "argv": ["anonymise", "interview.wav", "-o", "veiled.wav",
                      "--encrypt", "false", "--yes"]},
        ],
        "files": {"interview.wav": "sample"},
    },
    {
        "name": "info",
        "programme": "veilvoice",
        "title": "What this build can do",
        "note": "Every version, whether live audio is available on this "
                "machine, and the network answer.",
        "how": "rerun",
        "pipe": True,
        "steps": [
            {"show": "veilvoice info", "argv": ["info"]},
        ],
        "files": {},
    },
    {
        "name": "verify",
        # The verifier stopped being a binary of its own in 0.1.18 and became
        # `veilvoice verify`. The recording follows it rather than being
        # dropped: this is the session a nervous user most wants to see before
        # they run anything.
        "programme": "veilvoice",
        "title": "Checking a download",
        "note": "The published release, its signed hash list, and the same "
                "question asked again of your own GnuPG.",
        "how": "witnessed",
        "pipe": True,
        "steps": [
            {"show": "veilvoice verify auto .", "argv": ["verify", "auto", "."]},
        ],
        "files": {},
    },
]


def make_files(where, wanted):
    for name, kind in wanted.items():
        if kind == "sample":
            sample_wav(os.path.join(where, name))
        else:
            raise SystemExit("unknown fixture kind %r" % kind)


def record_one(session, release_dir=None):
    """Run one session and return its transcript."""
    exe = binary(session["programme"])
    if exe is None:
        raise SystemExit(
            "no `%s` build found. Run:\n"
            "    cargo build --release -p veilvoice-cli"
            % session["programme"])

    if session["how"] == "witnessed":
        if not release_dir:
            raise SystemExit(
                "the %s session checks a published release.\n"
                "  Download the archive, SHA256SUMS, SHA256SUMS.asc and the\n"
                "  signing key into one folder and pass --release <FOLDER>."
                % session["name"])
        where = release_dir
        temporary = None
    else:
        temporary = tempfile.mkdtemp(prefix="veilvoice-session-")
        where = temporary
        make_files(where, session["files"])

    try:
        parts = []
        for step in session["steps"]:
            parts.append("$ " + step["show"])
            argv = [exe] + step["argv"]
            if session.get("pipe"):
                # No terminal on purpose: this is what a script sees, and for
                # three of these it is also simply the shorter way to the same
                # bytes because nothing is asked.
                done = subprocess.run(argv, cwd=where, capture_output=True, check=False)
                text = (done.stdout or b"") + (done.stderr or b"")
                parts.append(text.decode("utf-8", "replace").replace("\r\n", "\n"))
            else:
                parts.append(run_in_terminal(argv, where, step.get("typed", ())))
        return clean_transcript("\n".join(parts))
    finally:
        if temporary:
            shutil.rmtree(temporary, ignore_errors=True)


def path_for(name):
    return os.path.join(OUT, "session-%s.txt" % name)


def read(path):
    with io.open(path, encoding="utf-8") as handle:
        return handle.read()


def workspace_version():
    text = read(os.path.join(ROOT, "Cargo.toml"))
    found = re.search(r'(?m)^version = "([0-9]+\.[0-9]+\.[0-9]+)"$', text)
    return found.group(1) if found else None


def signing_fingerprint():
    """The fingerprint of the key this project signs with.

    Read from `FINGERPRINT` in `veilvoice_verify::check`, which is the constant the
    verifier itself compares the embedded key against. That is the source
    rather than a copy of it: a transcript naming a different key fails
    against the same value the program uses, not against a second written
    down somewhere for humans.
    """
    text = read(os.path.join(ROOT, "crates", "veilvoice-verify", "src", "check", "mod.rs"))
    found = re.search(r'pub const FINGERPRINT: &str = "([0-9A-F]{40})"', text)
    return found.group(1) if found else None


RELEASE_TAG = re.compile(r"^v([0-9]+)\.([0-9]+)\.([0-9]+)$")


def release_tags():
    """The `vX.Y.Z` tags in this clone. Early builds such as `v0.1.23-beta.1`
    are left out: the transcript records the verifier on a release."""
    try:
        listed = subprocess.run(
            ["git", "tag", "--list", "v*"], cwd=ROOT, capture_output=True,
            text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return []
    return [tag for tag in listed.split() if RELEASE_TAG.match(tag)]


def published_version(workspace, tags):
    """The version the witnessed transcript can name, from the workspace
    version and the release tags.

    The workspace version once it has a tag, since a transcript of the release
    being cut is then possible and required. Before that, the highest tag,
    because the newest release anybody can have downloaded is the newest one
    published. With no tags, the workspace version, so a clone without tags
    still asks the question rather than silently passing it.
    """
    versions = []
    for tag in tags:
        found = RELEASE_TAG.match(tag)
        if found:
            versions.append(tuple(int(part) for part in found.groups()))
    if not versions or ("v%s" % workspace) in tags:
        return workspace
    return "%d.%d.%d" % max(versions)


def names_version(transcript, version):
    """Whether `version` appears as a whole version, so 0.1.2 is not found
    inside 0.1.22."""
    pattern = r"(?<![0-9.])" + re.escape(version) + r"(?![0-9]|\.[0-9])"
    return re.search(pattern, transcript) is not None


def check_witnessed(name, transcript, tags=None):
    """What this repository can prove about a transcript it cannot re-run."""
    problems = []
    fingerprint = signing_fingerprint()
    workspace = workspace_version()
    version = published_version(workspace, release_tags() if tags is None else tags) if workspace else None
    if not fingerprint:
        problems.append("no 40-character fingerprint found in README.md to compare against")
    elif fingerprint not in transcript:
        problems.append("does not name the signing key %s that README.md publishes" % fingerprint)
    if version and not names_version(transcript, version):
        # CI passes `--rerun-only` and skips this one, because a clone there
        # may have no tags. The release gate in `promote.yml` fetches the tags
        # and runs `tools/verify.py` whole, so it is asked there.
        problems.append(
            "does not mention %s, the newest published version, so it is from "
            "an older release. Download %s and re-record with\n"
            "      python tools/shots/sessions.py --record --release <folder>"
            % (version, version))
    for required in ("ok    signature over the hash list is good",
                     "ok    sha256 matches",
                     "INTACT."):
        if required not in transcript:
            problems.append("does not contain %r, which the verifier prints on a pass" % required)
    return problems


def record(release_dir):
    os.makedirs(OUT, exist_ok=True)
    for session in SESSIONS:
        if session["how"] == "witnessed" and not release_dir:
            print("  skipped  %-12s needs --release <FOLDER>" % session["name"])
            continue
        transcript = record_one(session, release_dir)
        with io.open(path_for(session["name"]), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(transcript)
        print("  recorded %-12s %d lines" % (session["name"], transcript.count("\n")))
    return 0


def difference(committed, fresh, most=24):
    """The lines that differ, normalised, as a diff somebody can read.

    Written because this check once failed on a loaded machine, once in
    twenty-odd runs, and said only that the transcript "is not what the program
    prints now". That is not enough to act on: a failure nobody can explain is
    a failure that gets re-run until it passes, which is how a real change in
    the program's output would be dismissed as a flake.

    The comparison is on the *normalised* text, because that is what `check`
    compares, so what is printed here is exactly what it disagreed about rather
    than a second opinion. Capped, because a transcript that has diverged
    entirely is a wall of output that says less than its first ten lines.
    """
    diff = list(difflib.unified_diff(
        steady(committed).split("\n"),
        steady(fresh).split("\n"),
        fromfile="committed",
        tofile="now",
        lineterm="",
    ))
    if not diff:
        # Equal here and unequal in `check` is impossible, and saying so is
        # better than printing nothing and looking like there was no difference.
        return "    (the normalised texts compare equal here, which cannot happen)\n"
    shown = diff[:most]
    out = "".join("    %s\n" % line for line in shown)
    if len(diff) > most:
        out += "    ... and %d more lines\n" % (len(diff) - most)
    return out


def check(rerun_only=False):
    problems = []
    checked = 0
    for session in SESSIONS:
        path = path_for(session["name"])
        if session["how"] == "witnessed" and rerun_only:
            continue
        if not os.path.exists(path):
            problems.append("%s: never recorded" % os.path.relpath(path, ROOT))
            continue
        committed = read(path)
        checked += 1
        if session["how"] == "witnessed":
            for problem in check_witnessed(session["name"], committed):
                problems.append("%s: %s" % (os.path.relpath(path, ROOT), problem))
            continue
        fresh = record_one(session)
        if steady(fresh) != steady(committed):
            problems.append(
                "%s is not what the program prints now.\n%s"
                "    Run: tools/shots/sessions.py --record"
                % (os.path.relpath(path, ROOT), difference(committed, fresh)))
    if problems:
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        return 1
    print("  %d recorded sessions match the programs" % checked)
    return 0


def self_test():
    """The version rule, against tag lists where the answer is known (F-298)."""
    problems = []
    cases = [
        # Between the bump and the tag: the previous release, not the bump.
        ("0.1.23", ["v0.1.21", "v0.1.22"], "0.1.22"),
        # Once the new version is tagged, it is the one required.
        ("0.1.23", ["v0.1.22", "v0.1.23"], "0.1.23"),
        # By version, not by name: v0.1.9 sorts after v0.1.10 as text.
        ("0.1.11", ["v0.1.9", "v0.1.10"], "0.1.10"),
        # An early build is not a release.
        ("0.1.23", ["v0.1.22", "v0.1.23-beta.1"], "0.1.22"),
        # No tags, as in a shallow clone: the workspace version.
        ("0.1.23", [], "0.1.23"),
    ]
    for workspace, tags, want in cases:
        got = published_version(workspace, tags)
        if got != want:
            problems.append("published_version(%r, %r) is %r, want %r" % (workspace, tags, got, want))
    for transcript, version, want in [
        ("veilvoice-v0.1.22-linux", "0.1.22", True),
        ("veilvoice-v0.1.22-linux", "0.1.2", False),
        ("version 0.1.220", "0.1.22", False),
        ("version 10.1.22", "0.1.22", False),
        ("version 0.1.22.", "0.1.22", True),
    ]:
        if names_version(transcript, version) != want:
            problems.append("names_version(%r, %r) should be %r" % (transcript, version, want))
    for problem in problems:
        print("  " + problem, file=sys.stderr)
    if problems:
        return 1
    print("  the witnessed session's version rule holds in %d cases" % (len(cases) + 5))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--record", action="store_true", help="run the sessions and write them down")
    parser.add_argument("--check", action="store_true", help="verify the transcripts are current")
    parser.add_argument("--release", metavar="FOLDER",
                        help="a folder holding a downloaded release, for the verifier session")
    parser.add_argument("--rerun-only", action="store_true",
                        help="check only the sessions that can be re-run here, "
                             "skipping the one that records a published release")
    parser.add_argument("--self-test", action="store_true",
                        help="check the version rule for the witnessed session")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.record:
        return record(args.release)
    return check(rerun_only=args.rerun_only)


if __name__ == "__main__":
    raise SystemExit(main())
