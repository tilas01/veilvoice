#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Regenerate everything generated, then run every check, in the right order.

    python tools/verify.py            # regenerate, then check
    python tools/verify.py --check    # check only, exactly as CI does
    python tools/verify.py --quick    # as either, without the three cargo steps

Any other argument is refused with a usage line and exit status 2, before
anything runs. A mistyped `--chek` used to be ignored, so the run regenerated
and staged the whole tree when the person had asked only to check it (F-351).

# Why this exists

Four generators write into this tree, and three of them read files the others
write. Run them in the wrong order, or edit a source file after running them,
and the committed output is one change behind -- which is not a visible fault.
It is a green local run and a red CI run ten minutes later.

That happened twice in one afternoon, both times the same way: edit a source
file, regenerate, edit another source file, commit. The search index is built
from *every tracked file*, so it goes stale when anything at all changes after
it is written.

The order below is the dependency order, and it is the whole point of the file:

  1. `assets/generate.py`      -- artwork, from nothing but itself
  2. `tools/release/card.py`   -- a card per release, drawn with 1's font
  3. `tools/docs/generate.py`  -- reads the Rust doc comments, writes the reference
  4. the checks, which must all see the same tree

The website, its search index and its pages are built and checked in
tilas01/veilvoice-website, against a checkout of this repository.
"""

import argparse
import os
import subprocess
import sys


def repo_root():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.abspath(os.path.join(here, ".."))


def run(root, label, command, capture=True):
    """Run one step. Returns (ok, output).

    Cargo steps are run with `RUSTFLAGS=-D warnings`, because that is what CI
    sets and a local check that does not match CI is worse than no local check:
    it passes, and then the push fails ten minutes later for something that was
    on screen the whole time. Three CI failures in one session came through
    exactly that gap -- an unused `mut`, a `needless_return`, a dead enum
    variant -- each a warning locally and an error there.
    """
    environment = dict(os.environ)
    if command and str(command[0]).startswith("cargo"):
        existing = environment.get("RUSTFLAGS", "")
        if "-D warnings" not in existing:
            environment["RUSTFLAGS"] = (existing + " -D warnings").strip()
    try:
        result = subprocess.run(
            command, cwd=root, shell=isinstance(command, str), env=environment,
            stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.STDOUT if capture else None,
        )
    except OSError as error:
        return False, "%s: could not run (%s)" % (label, error)
    output = (result.stdout or b"").decode("utf-8", "replace")
    return result.returncode == 0, output


def stage(root):
    """Stage everything, so the index walk sees newly written files.

    `git ls-files` lists *tracked* files. A generator that has just written a
    new page leaves it untracked, so the index built immediately afterwards
    does not contain it -- and CI, regenerating from the committed tree, finds
    one more file and fails with a message about drift that says nothing about
    why.
    """
    subprocess.run(["git", "add", "-A"], cwd=root,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def tree_state(root):
    """Every path git has something to say about, and what it says.

    Taken either side of the generators so the run can name what it wrote. It
    stages as it goes, with `git add -A`, so by the end the output of every
    generator is in the index and `git status` shows nothing unstaged. That is
    right for the walk the search index does and it is silent: a run that
    regenerated forty files and a run that regenerated none print the same
    last line, and a commit made *before* this ran does not contain any of
    them. Naming them is the difference between a side effect and a fact.
    """
    done = subprocess.run(["git", "status", "--porcelain", "-z"], cwd=root,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    state = {}
    fields = done.stdout.decode("utf-8", "replace").split("\0")
    at = 0
    while at < len(fields):
        entry = fields[at]
        at += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        # A rename or a copy carries the path it came from in the next field.
        if "R" in status or "C" in status:
            at += 1
        state[path] = status
    return state


GENERATORS = [
    # First. It depends on nothing that is generated -- it runs the test suite
    # and reads Cargo.toml -- and everything after it may quote what it
    # measures. It was written in last, which put it after the search index:
    # the index walked docs/ before this file had been rewritten and then
    # disagreed with it, on the very first run.
    ("measured numbers", [sys.executable, "tools/measured/generate.py"]),
    # Not a page but the workflows themselves: zizmor's safe fixes, kept only
    # when a second audit has fewer findings and the workflow guards below
    # still pass. Early, because the documentation reads the workflows.
    ("workflow hardening", [sys.executable, "tools/audit/workflows.py", "--fix"]),
    ("artwork", [sys.executable, "assets/generate.py"]),
    # After the artwork, because it loads `assets/generate.py` for the PNG
    # writer, the palette and the font rather than keeping copies of them, and
    # before the website, which puts each card at the top of its release.
    ("release cards", [sys.executable, "tools/release/card.py"]),
    # Drawn from the command output committed beside them. `--capture`, which
    # actually runs `veilvoice`, is a separate and manual step: it needs a
    # build, a machine and a person deciding the output is right. Everything
    # after that is a pure function of those text files, which is why this half
    # can be regenerated and checked here.
    # Before the drawings, which mirror the window captures into the website
    # and record their sizes: a crop after that copy would leave the two out of
    # step, and the size check in `terminal.py --check` is what would notice.
    ("screenshot borders", [sys.executable, "tools/shots/crop.py"]),
    # After the border comes off and before the corners go on. A capture is
    # taken taller than any tab needs, so that the longest one is not cut in
    # half, and this trims each picture back to what it actually contains.
    # Rounding first would round the corners of a picture that is about to
    # lose its bottom half.
    ("screenshot height", [sys.executable, "tools/shots/fit.py"]),
    # After the crop and the fit, never before them: rounding the corners of a
    # picture that still has a capture border rounds the border.
    ("screenshot corners", [sys.executable, "tools/shots/round.py"]),
    ("terminal drawings", [sys.executable, "tools/shots/terminal.py"]),
    ("documentation", [sys.executable, "tools/docs/generate.py"]),
    # Before the wiki, which carries this document as a page of its own.
    ("every command, and its place in the window",
     [sys.executable, "tools/docs/commands.py"]),
    # Reads the workspace, tools/audit/ and this file's own lists, so it goes
    # after the documentation and before the wiki that carries it.
    ("the developer guide", [sys.executable, "tools/docs/developers.py"]),
    # After the documentation generator, which owns the wiki directory:
    # these are per-program views of the user guide and land in it too.
    ("per-program guides", [sys.executable, "tools/docs/guides.py"]),
    # After the guides, because the wiki's landing page links to them.
    ("wiki landing and documents", [sys.executable, "tools/docs/wiki.py"]),
    # A picture of every crate and every source file, from the recorded
    # history and ROADMAP.md. Reads only sources, so it can go anywhere before
    # the index, which walks the README it writes beside them. `--record`, which
    # reads git, is a separate step: see the file.
    ("roadmap pictures", [sys.executable, "tools/docs/roadmap_pictures.py"]),
    ("the How it works picture", [sys.executable, "tools/docs/how_it_works.py"]),
    ("per-file graphs", [sys.executable, "tools/graphs/generate.py"]),
]

# Which generator has to run before which, and why, for the pairs where one
# writes a file the other reads or walks. Only those pairs: the list is not a
# second copy of the order above, it is the handful of orderings that are load
# bearing, and `ordering_faults` checks the order against them.
#
# This exists because the comment saying "before the source pages" sat on the
# demonstration step while the demonstration step ran *after* the source pages,
# and both were true-looking English. A comment cannot be run. A single pass
# over a changed demonstration therefore failed, and passed on a second run,
# which is the worst shape a build failure can have: it looks like a flake and
# it is not one.
MUST_RUN_BEFORE = [
    # None at the moment: every ordering rule here was about the website's
    # pages, which are built in tilas01/veilvoice-website now.
]


def ordering_faults():
    """Every pair in MUST_RUN_BEFORE that the generator list has back to front.

    Returns a list of sentences, empty when the order is right. Separate from
    `main` so it can be exercised without running a single generator.
    """
    at = {label: n for n, (label, _) in enumerate(GENERATORS)}
    faults = []
    for earlier, later, why in MUST_RUN_BEFORE:
        for label in (earlier, later):
            if label not in at:
                faults.append(
                    "%r is named in MUST_RUN_BEFORE and is not a generator, so "
                    "the ordering it describes is not being checked" % label)
        if earlier in at and later in at and at[earlier] > at[later]:
            faults.append(
                "%r runs after %r and must run before it: %s"
                % (earlier, later, why))
    return faults


CHECKS = [
    ("the old website address redirects", ["node", "website/redirect.test.js"]),
    ("the package definitions agree with the workspace", ["node", "tools/audit/packaging.test.js"]),
    ("the How it works picture and its Mermaid chart are current",
     [sys.executable, "tools/docs/how_it_works.py", "--check"]),
    ("the roadmap pictures match ROADMAP.md",
     [sys.executable, "tools/docs/roadmap_pictures.py", "--check"]),
    ("the redirect's list and kept files are here",
     [sys.executable, "website/redirect.py", "--check"]),
    # First, because a release whose README tells people to download the
    # previous version is a failure nothing else here would notice: the
    # command works, the verifier passes, and the reader gets the wrong
    # program.
    ("every copy of the version agrees with Cargo.toml",
     [sys.executable, "tools/release/version.py", "--check"]),
    ("every package installs what the workspace builds",
     [sys.executable, "tools/release/packaging.py"]),
    # Beside it, and for the same reason. A release's notes used to be a
    # hundred and twenty lines of shell inside the release workflow, so they
    # were seen for the first time when the release was published: v0.1.21
    # went out with no notes at all because a changelog heading was written
    # `## 0.1.21 - 2026-09-10` and the extraction wanted `## v0.1.21`. The
    # notes are built by a tool now, and this runs that tool's reading of the
    # newest entry on every push, which is the whole gain. Roadmap item 180.
    ("the newest release notes can be built from the changelog",
     [sys.executable, "tools/release/notes.py", "--check"]),
    ("no state file is written one place and read another",
     [sys.executable, "tools/audit/state_paths.py"]),
    # Roadmap item 126. A dependency is a decision, and a decision with no sentence
    # beside it is one nobody can revisit. The day this was added it found
    # three that no line of code referred to.
    ("every dependency says what it is for",
     [sys.executable, "tools/audit/dependencies.py"]),
    # The same question asked of this project's own code rather than of the
    # code it imports. `dead_code` stops at the crate boundary, so nothing was
    # watching whether a public item had a caller; five had none, and one of
    # them was keeping a private field and a clone per vault open alive behind
    # it, which is exactly the shape the compiler cannot report.
    ("every public item is reached by something",
     [sys.executable, "tools/audit/reachable.py"]),
    # Three documents list the crates and they listed thirteen, twelve and
    # thirteen of the twenty-seven. The front page of the website renders the
    # README, so the shortest of the three was what the site said this project
    # was made of.
    ("every crate appears in every table that lists the crates",
     [sys.executable, "tools/audit/crate_tables.py"]),
    # F-185. A build directory inside the repository is invisible to git,
    # because `.gitignore` matches `target/` at any depth, so it is never
    # reported and never cleaned. One had been rebuilt by this very tool on
    # every non-Windows machine and had reached fifteen gigabytes.
    ("no build output lives outside the one directory at the root",
     [sys.executable, "tools/audit/build_output.py"]),
    # Roadmap item 151. The mutation campaign itself is weekly, because half an hour
    # does not fit a per-push job. What fits here is the half that does not need
    # a campaign: every argued-for survivor is still about a line that is in the
    # file, and every file it names is one the campaign runs. Since F-250 an
    # entry names the line it is of rather than a line number, so this fires
    # when that line is edited rather than when code above it moves.
    ("every argued-for surviving mutant is still about the code it names",
     [sys.executable, "tools/mutants/check.py", "--lint"]),
    ("the comparison against the campaign objects to what it says it does",
     [sys.executable, "tools/mutants/check.py", "--self-test"]),
    # Beside it, and answering the other question. `dependencies.py` asks
    # whether somebody said why each dependency is here; this asks whether
    # anything is watching it. A manifest outside every Dependabot entry is
    # unmonitored quietly, which is worse than a dependency with a known
    # problem, because nobody is looking at it.
    ("every manifest is covered by a Dependabot entry",
     [sys.executable, "tools/audit/dependabot.py"]),
    # And the half of that guard which cannot be proved by running it here: a
    # check that reads only the file it guards is a check nobody has seen fail.
    # F-200 was an entry aimed at the wrong branch, and the reader in place
    # at the time stopped looking before `target-branch` and would have passed
    # either way. These cases are text, so the failing shapes are exercised.
    ("the Dependabot guard notices where a bump would land",
     [sys.executable, "tools/audit/dependabot.py", "--self-test"]),
    # And the third question about dependencies, which is whether the code
    # still compiles without the optional ones. Nine of the twelve release
    # jobs turn `veilvoice-audio`'s `live` feature off because `cpal` has no
    # backend for them, and nothing built that configuration until a module
    # lost its `#[cfg]` and failed all nine at once. Listed rather than built
    # here: `--build` is a compile, which belongs in CI beside the release
    # build rather than in a pass somebody runs before every commit.
    ("every feature selection a release builds is still declared",
     [sys.executable, "tools/audit/features.py"]),
    # The check that lets two accepted advisories stay accepted:
    # RUSTSEC-2023-0071 is about RSA private-key operations and
    # RUSTSEC-2026-0387 about timing leaks of secret integers, and this crate
    # only ever verifies a signature against a public key. It ran only in CI until now, which meant
    # the one guard behind a security argument was the one nobody could run
    # before pushing.
    ("no crate reaching pgp performs a private-key operation",
     [sys.executable, "tools/audit/rsa_usage.py"]),
    # A de-identifier whose randomness is predictable does not work, and a weak
    # draw produces output that looks exactly like a strong one. Rust puts the
    # three names that do not promise a cryptographic draw, `thread_rng`,
    # `SmallRng` and `StdRng`, in the most obvious crate.
    ("every random draw comes from the OS CSPRNG",
     [sys.executable, "tools/audit/randomness.py"]),
    # A tag is a label, not a version: whoever owns the action can move it, and
    # two of the ones here were branches rather than tags. An unpinned action
    # runs whatever it points at that morning, on a runner holding a checkout
    # and a token.
    ("every action a workflow runs is pinned to a commit",
     [sys.executable, "tools/audit/actions.py"]),
    # A job with no `timeout-minutes` runs until GitHub's six-hour default
    # kills it, and nothing here takes six hours. The job that reaches it has
    # stopped making progress, and six hours later it reads as a fault of the
    # runner rather than of the code, so it gets retried instead of read. The
    # renderer that could not finish four documents is why this is a check.
    ("every workflow job says how long it may take",
     [sys.executable, "tools/audit/job_limits.py"]),
    ("that guard catches a job with no limit",
     [sys.executable, "tools/audit/job_limits.py", "--self-test"]),
    # A write granted at the top of a workflow goes to every job in it,
    # including one added later by somebody who never read the block.
    # The website is https://veilvoice.dev/. Every file, in every folder, names
    # that and never the GitHub Pages address it moved from, which only
    # redirects. The same check runs in all three repositories.
    ("no file names the old GitHub Pages address",
     [sys.executable, "tools/audit/old_address.py"]),
    ("that guard catches every form of the old address",
     [sys.executable, "tools/audit/old_address.py", "--self-test"]),
    ("no workflow grants a write to every job",
     [sys.executable, "tools/audit/top_permissions.py"]),
    ("that guard catches a write at the top level",
     [sys.executable, "tools/audit/top_permissions.py", "--self-test"]),
    # And the token on that runner. `actions/checkout` leaves it in the
    # checkout's git configuration by default, where every later step can read
    # it, including the build scripts of every crate compiled after it.
    ("a checkout that never pushes does not keep the token",
     [sys.executable, "tools/audit/checkout_tokens.py"]),
    ("the checkout guard reads the shapes it is meant to",
     [sys.executable, "tools/audit/checkout_tokens.py", "--self-test"]),
    ("the CodeQL findings list reads SARIF as it should",
     [sys.executable, "tools/repo/sarif_summary.py", "--self-test"]),
    # The same hole as an unpinned action, one layer down. `--locked` pins a
    # tool's dependencies and not the tool, so `cargo install` without a
    # version builds whatever was published last, on the same runner.
    ("every tool a workflow installs with cargo is at an exact version",
     [sys.executable, "tools/audit/cargo_installs.py"]),
    ("that guard reads the shapes it is meant to",
     [sys.executable, "tools/audit/cargo_installs.py", "--self-test"]),
    # F-241. A PowerShell function that adds to a script's variable adds to a
    # copy of its own. The screenshot script found four kinds of broken capture
    # that way and forgot every one, then exited 0. Running that script needs
    # Windows and a window to photograph, so the scripts are read instead, and
    # the self-test is what shows the reading can fail.
    ("no PowerShell function keeps a script variable's change to itself",
     [sys.executable, "tools/audit/powershell.py"]),
    ("that guard catches what it claims to, as well",
     [sys.executable, "tools/audit/powershell.py", "--self-test"]),
    # zizmor reads the workflows for the attacks published against GitHub
    # Actions: script injection, dangerous triggers, tokens left in artefacts,
    # impostor commits, missing cooldowns. The guards above are this project's
    # own rules; this is everybody else's research. A reviewed exception stays
    # only with its reason written on its line.
    ("zizmor finds nothing in the workflows",
     [sys.executable, "tools/audit/workflows.py"]),
    ("that guard refuses a silent exception",
     [sys.executable, "tools/audit/workflows.py", "--self-test"]),
    # Characters that change what a file says without changing how it looks:
    # bidirectional overrides (Trojan Source), zero-width characters, and the
    # invisible tag characters that can hide a sentence of instructions.
    ("no tracked file hides text from its reader",
     [sys.executable, "tools/audit/hidden_text.py"]),
    ("that guard catches every hidden class",
     [sys.executable, "tools/audit/hidden_text.py", "--self-test"]),
    # The prose: British spelling, misspellings (codespell, when installed),
    # doubled words, a/an, placeholder and chat-like wording, and text cut
    # off mid-word by a generator. Unpushed commit messages are read too.
    ("the prose is spelt, worded and finished properly",
     [sys.executable, "tools/audit/wording.py"]),
    ("the wording guard catches what it claims to",
     [sys.executable, "tools/audit/wording.py", "--self-test"]),
    # F-170. The tag a release publishes must name the commit that was built,
    # or the reproducibility every other check exists to support is a claim
    # about a different tree than the one somebody would check out.
    ("the release step tags the commit it built",
     [sys.executable, "tools/audit/publishing.py"]),
    # F-259. A wiki with no repository behind it is a setting, not a fault in
    # the commit, so publishing to it is skipped with a warning rather than
    # failed. The skip is one step's answer that every later step must read,
    # and losing that in an edit shows only on the next release.
    ("a wiki that does not exist yet skips the publish, not fails it",
     [sys.executable, "tools/audit/wiki_publish.py"]),
    ("that guard catches what it claims to, too",
     [sys.executable, "tools/audit/wiki_publish.py", "--self-test"]),
    # F-204. Every other check in this file reads the working tree, and the
    # working tree is not what anybody else clones. A file that is present and
    # untracked reads exactly like a file that is committed, which is how an
    # `include_str!` fixture went out without the file it names and took the
    # whole workspace down on every clone but the one that wrote it. This is
    # the only check here that asks git rather than the disk, which is why it
    # belongs in the routine before a push and not only in CI.
    ("every file the build reads is in the repository",
     [sys.executable, "tools/audit/fixtures.py"]),
    ("that guard catches what it claims to",
     [sys.executable, "tools/audit/fixtures.py", "--self-test"]),
    # A hundred and eighty-four rows of the crate pages reached readers with
    # the brackets of a wiki link showing and every cell one column to the
    # left, because `[[text|Page]]` in a table cell ends that cell at the pipe.
    # Both generators escaped the pipes in the summary cell beside it and wrote
    # an unescaped one into the link themselves, so the escaping was there and
    # on the wrong cell. Counting cells against the heading finds the fault
    # rather than that one symptom.
    ("every table row fits its heading",
     [sys.executable, "tools/audit/tables.py"]),
    ("that guard catches what it claims to",
     [sys.executable, "tools/audit/tables.py", "--self-test"]),
    # F-235. The other git-reading check. Fifteen commits were pushed naming
    # an assistant as author or committer, because a cloud container presets
    # its own identity and some set it in variables that beat every config
    # file. This runs before the commit it protects is made, so it asks git
    # what the next commit would say as well as reading the unpushed ones.
    ("every commit to push is tilas01's, and so is the next one",
     [sys.executable, "tools/audit/authorship.py"]),
    ("the authorship guard catches what it claims to",
     [sys.executable, "tools/audit/authorship.py", "--self-test"]),
    ("a history rewrite moves every commit to the current address",
     [sys.executable, "tools/repo/rewrite.py", "--self-test"]),
    ("a signing key from the environment signs the next commit",
     [sys.executable, "tools/repo/signing.py", "--self-test"]),
    # F-242. The branch tidier is run by hand, rarely, from a machine that can
    # delete branches, which is the kind of tool that is found broken on the
    # day somebody needs it. It failed on every fresh clone, because of the
    # `origin/HEAD` every clone has. This makes a clone and reads it the way
    # the tool does.
    ("the branch tidier reads a fresh clone's branches",
     [sys.executable, "tools/repo/tidy.py", "--self-test"]),
    # Roadmap item 179. The updater builds a download URL from a platform label,
    # and the labels live in the release workflow as well as in Rust. Drift
    # either way is silent: a platform nothing is offered for, or a build asking
    # for an archive that has never existed.
    ("the updater can ask for every release that is published",
     [sys.executable, "tools/audit/release_targets.py"]),
    ("that guard catches what it claims to, too",
     [sys.executable, "tools/audit/release_targets.py", "--self-test"]),
    # F-236. The manual's table of what runs where said the static and
    # Raspberry Pi archives had the window and the live microphone, and both
    # are built command line only. The release page had it right and the two
    # were never compared.
    ("the manual's platform table says what the workflow builds",
     [sys.executable, "tools/audit/platform_table.py"]),
    ("that guard catches what it claims to, as well",
     [sys.executable, "tools/audit/platform_table.py", "--self-test"]),
    ("the app-manifest tooling works",
     [sys.executable, "tools/sign/selftest.py"]),
    # The installer packages are built on Windows and in Linux containers by
    # packages.yml, which nothing local can run. What can be checked here is
    # everything those builds are given: the product codes, the licence's
    # conversion to RTF, the Store manifest, the icons and the winget files.
    ("the Windows installer tooling works",
     [sys.executable, "tools/package/msi.py", "--self-test"]),
    ("the Store package's manifest and icons are complete",
     [sys.executable, "tools/package/msix.py", "--self-test"]),
    ("the Store and package icons are the right sizes",
     [sys.executable, "tools/package/icons.py", "--self-test"]),
    ("the winget manifests are written from the signed hash list",
     [sys.executable, "tools/package/winget.py", "--self-test"]),
    ("artwork matches its generator", [sys.executable, "assets/generate.py", "--check"]),
    # F-351. A mistyped option used to be ignored, and the run regenerated and
    # staged the tree when only a check had been asked for.
    ("verify.py refuses an argument it does not know",
     [sys.executable, "tools/verify.py", "--self-test"]),
    # F-352. `#![forbid(unsafe_code)]` in a crate root does not reach the
    # package's build script or its integration tests; the workspace lint does.
    ("every package forbids unsafe code in every target",
     [sys.executable, "tools/audit/unsafe_lints.py"]),
    ("that guard catches each way of losing it",
     [sys.executable, "tools/audit/unsafe_lints.py", "--self-test"]),
    # F-353. The published key had fallen behind the address commits are made from.
    # F-354. A link between documents breaks quietly when a file is renamed
    # or moved to another repository, and nothing that builds the code sees it.
    ("every link between the Markdown files leads somewhere",
     [sys.executable, "tools/audit/md_links.py"]),
    ("the link reader catches each kind of broken link",
     [sys.executable, "tools/audit/md_links.py", "--self-test"]),
    ("the wiki publisher rewrites page links and refuses the wrong folder",
     [sys.executable, "tools/docs/publish_wiki.py", "--self-test"]),
    ("the published key names the commit address",
     [sys.executable, "tools/audit/published_key.py"]),
    ("the key reader finds what is there and nothing else",
     [sys.executable, "tools/audit/published_key.py", "--self-test"]),
    # Roadmap item 183. The card is the release's own entry drawn as a
    # picture, so it goes stale the moment the entry is edited, and a picture
    # of the wrong release is worse than no picture.
    ("the release cards match CHANGELOG.md",
     [sys.executable, "tools/release/card.py", "--check"]),
    ("no screenshot has a capture border",
     [sys.executable, "tools/shots/crop.py", "--check"]),
    ("no screenshot has empty space below its content",
     [sys.executable, "tools/shots/fit.py", "--check"]),
    ("screenshots have rounded corners",
     [sys.executable, "tools/shots/round.py", "--check"]),
    ("terminal drawings match their output",
     [sys.executable, "tools/shots/terminal.py", "--check"]),
    # `--check` above runs the program, and will only do so from a build of
    # this tree. This proves it can tell the difference, on a throwaway tree
    # where a stale build can be arranged rather than waited for.
    ("the build a capture is compared against is of this tree",
     [sys.executable, "tools/shots/terminal.py", "--self-test"]),
    # The recorded sessions, re-run and compared. This is the check that would
    # have caught the demonstration inventing the verifier's output, and it is
    # the only one here that runs the programs rather than reading about them.
    # The witnessed session names the newest published release, so its rule
    # is held against tag lists where the answer is known (F-298).
    ("the witnessed session asks for a version that exists",
     [sys.executable, "tools/shots/sessions.py", "--self-test"]),
    ("recorded sessions match the programs",
     [sys.executable, "tools/shots/sessions.py", "--check"]),
    # Every check above this one is about the pictures as pictures: no capture
    # border, no empty space, one height, the right sizes on the page. A
    # picture of last month's window passes all of them, which is how
    # gui-about.png shipped a tab without its release-channel line. This is
    # the one that asks what the pictures are pictures *of*.
    ("the window captures are of this version",
     [sys.executable, "tools/shots/taken.py", "--check"]),
    ("documentation matches the source", [sys.executable, "tools/docs/generate.py", "--check"]),
    ("per-program guides match the user guide",
     [sys.executable, "tools/docs/guides.py", "--check"]),
    # Two questions in one: whether the wiki's prose pages still match the
    # documents they are converted from, and whether every link between its
    # pages names a page that exists. The second matters because a wiki link
    # to a missing page does not fail loudly: GitHub renders it as an
    # invitation to create that page, so a typo looks like a feature.
    ("the wiki matches the documents, and every link in it resolves",
     [sys.executable, "tools/docs/wiki.py", "--check"]),
    # F-341. The pages link to each other as `[text](Page)` now, because the
    # `[[Page]]` they used showed as bare brackets wherever `wiki/` is read
    # outside the wiki. The link reader has to see both forms.
    ("the wiki's link reader finds the links it should",
     [sys.executable, "tools/docs/wiki.py", "--self-test"]),
    # Every item on a published page has a sentence under it. This only
    # reported for a long time, because it found eighty-one things and a guard
    # that fails a build for eighty-one known things is one somebody turns off.
    # The last of those sentences was written on 2026-09-26 and it became a
    # check in the same commit, which is what its own module note said it would
    # do.
    ("every published item says what it is for",
     [sys.executable, "tools/audit/documented.py"]),
    # F-228. `veilvoice --help` names the commands that reach the network, and
    # the manual has a section explaining them. Two places naming one set is two
    # places to be wrong, and both were: F-222 was the manual denying that
    # `update` existed, and F-223 was found by hand while fixing F-222, because
    # the manual never named `veilvoice verify release` and running it to find
    # out what to write is what showed that asking it for help opened a
    # connection. The program's list is the authority and this only reads one
    # way, since the section legitimately mentions commands that reach nothing.
    # What a fresh machine needs, which four files have said and three of them
    # said differently. docs/INSTALL.md is the page a user is sent to and it
    # named no packages at all, so on Linux the build stopped with a linker
    # error about `alsa.pc`. docs/CONTRIBUTING.md named `libxdo-dev`, which
    # nothing in this tree has ever depended on.
    ("the build prerequisites are said the same way everywhere",
     [sys.executable, "tools/audit/build_prerequisites.py"]),
    ("that guard catches what it claims to as well",
     [sys.executable, "tools/audit/build_prerequisites.py", "--self-test"]),
    ("the manual names every command that reaches the network",
     [sys.executable, "tools/audit/network_claims.py"]),
    ("that guard catches what it claims to, including the case it got wrong first",
     [sys.executable, "tools/audit/network_claims.py", "--self-test"]),
    ("every command is documented, and its window location exists",
     [sys.executable, "tools/docs/commands.py", "--check"]),
    ("the developer guide matches the tree",
     [sys.executable, "tools/docs/developers.py", "--check"]),
    ("every crate's and file's graph is current",
     [sys.executable, "tools/graphs/generate.py", "--check"]),
    ("the graphs read renames, fixes and releases right",
     [sys.executable, "tools/graphs/generate.py", "--self-test"]),
    ("measured numbers match the tree",
     [sys.executable, "tools/measured/generate.py", "--check"]),
    ("the line counter is right about what a line is",
     [sys.executable, "tools/loc/count.py", "--self-test"]),
]

CARGO = [
    ("formatting", ["cargo", "fmt", "--all", "--check"]),
    ("clippy", ["cargo", "clippy", "--workspace", "--all-targets"]),
    ("tests", ["cargo", "test", "--workspace"]),
]


def parse_args(argv):
    """The options, or a usage line and exit status 2 for anything else.

    `allow_abbrev=False` because a prefix is a guess: `--che` reading as
    `--check` is harmless today and would not be once a second option starts
    with the same letters. `--self-test` is for the check list below and runs
    only the parsing.
    """
    parser = argparse.ArgumentParser(
        prog="tools/verify.py", allow_abbrev=False,
        description="Regenerate everything generated, then run every check.")
    parser.add_argument("--check", action="store_true",
                        help="check only, exactly as CI does; writes nothing")
    parser.add_argument("--quick", action="store_true",
                        help="leave out the three cargo steps")
    parser.add_argument("--self-test", action="store_true",
                        help="prove this argument parsing, then stop")
    return parser.parse_args(argv)


def self_test():
    """F-351: an argument this file does not know stops it before it starts."""
    def status(argv):
        try:
            parse_args(argv)
        except SystemExit as stop:
            return stop.code
        return 0

    with open(os.devnull, "w") as quiet:
        saved = sys.stdout, sys.stderr
        sys.stdout = sys.stderr = quiet
        try:
            results = {
                "--check": status(["--check"]),
                "--quick --check": status(["--quick", "--check"]),
                "--chek": status(["--chek"]),
                "--che": status(["--che"]),
                "check": status(["check"]),
                "--help": status(["--help"]),
            }
        finally:
            sys.stdout, sys.stderr = saved
    expected = {"--check": 0, "--quick --check": 0, "--chek": 2, "--che": 2,
                "check": 2, "--help": 0}
    wrong = [name for name in expected if results[name] != expected[name]]
    for name in wrong:
        print("tools/verify.py %s exited %s, expected %s"
              % (name, results[name], expected[name]))
    if not wrong:
        print("unknown arguments are refused before anything runs")
    return 1 if wrong else 0


def main():
    args = parse_args(sys.argv[1:])
    if args.self_test:
        return self_test()
    root = repo_root()

    # Before anything runs, because a generator order that is wrong wastes the
    # whole run and then fails a check that names the wrong thing: what goes
    # red is the file that was published stale, not the ordering that published
    # it.
    faults = ordering_faults()
    if faults:
        print("the generators are not in dependency order:")
        for fault in faults:
            print("  %s" % fault)
        print()
        print("Reorder GENERATORS, or correct MUST_RUN_BEFORE if the "
              "dependency it describes is no longer real.")
        return 1

    check_only = args.check
    # `--quick` runs everything except the three cargo steps. Those are most of
    # the wall time and almost none of the failures: what actually reaches CI
    # red, twice in one afternoon, is a generated file left behind by a commit
    # that added a source file. The search index walks every text file in the
    # tree, so adding one and not regenerating is enough. This is the check to
    # run before a push that touches no Rust; `tools/verify.py` whole is still
    # the one to run before a release.
    quick = args.quick
    failed = []

    touched = []
    if not check_only:
        print("regenerating, in dependency order")
        # The baseline is taken *after* a stage, so it is compared against the
        # same shape: `git add -A` turns " M" into "M " and every path would
        # otherwise read as changed by the first generator.
        stage(root)
        before = tree_state(root)
        for label, command in GENERATORS:
            stage(root)   # so the walk sees anything written by the step before
            ok, output = run(root, label, command)
            print("  %-16s %s" % (label, "ok" if ok else "FAILED"))
            if not ok:
                print(output)
                failed.append(label)
        stage(root)
        after = tree_state(root)
        touched = sorted(set(
            [path for path in after if before.get(path) != after[path]]
            + [path for path in before if path not in after]))
        print()

    print("checking" + (", without the cargo steps" if quick else ""))
    for label, command in CHECKS + ([] if quick else CARGO):
        ok, output = run(root, label, command)
        print("  %-34s %s" % (label, "ok" if ok else "FAILED"))
        if not ok:
            failed.append(label)
            for line in output.strip().splitlines()[-25:]:
                print("      " + line)

    print()
    if touched:
        print("this run wrote %d file(s), and has staged them:" % len(touched))
        for path in touched[:30]:
            print("  %s" % path)
        if len(touched) > 30:
            print("  and %d more" % (len(touched) - 30))
        print()
        print("They are in the index and not in a commit. If you committed")
        print("before running this, none of them is in that commit: commit")
        print("again or amend, and read `git status` before you push.")
        print()
    if failed:
        print("%d check(s) failed: %s" % (len(failed), ", ".join(failed)))
        return 1
    print("everything regenerated and every check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
