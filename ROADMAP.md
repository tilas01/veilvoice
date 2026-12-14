<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# VeilVoice: roadmap

**What is built, what is coming, and roughly when.** One roadmap item is one
feature: written, tested, documented and merged. A roadmap item is not ticked
because the code compiles. It is ticked when the thing works, has tests, has
documentation, and survives the checks in CI.

Estimates are in working days and they are estimates. Where a roadmap item
depends on something outside this project, such as a platform's rules or a
decision that has not been taken, that is written down rather than absorbed
into a number.

**Where we are now:** **v0.1.23 is released**, signed and published for
eleven platforms -- OpenBSD included since v0.1.11. Everything below the line
marked *shipped* is work in progress.

This line used to name v0.1.14 while three releases went out past it, which is
why the version in it is now checked against `Cargo.toml` by
`tools/release/version.py` along with every other copy of it.

Since v0.1.20: the build was found red and made green, which is where this
round started rather than where it ended. The offline proof had never run a
single one of its last three steps, because the first of them asked for a
privilege the runner does not grant; two platforms were failing on tests that
opened a file panel and an audio device on machines that have neither. Then the
Studio's decoys, which had been written and reached by nothing; a vault found by
opening it rather than by its name, so a decoy is not told apart by reading a
folder; state that lives beside the program when you ask it to; an About tab
that prints the exact paths; a setup card that reads this machine instead of
asserting things about it; acceleration as a switch; and a choice, before the
button, of which side of the engine a take keeps. Four defects, F-160 to F-163.

Since v0.1.18: the whole repository was read for security, memory safety,
correctness, reproducibility, optimisation and accuracy, and everything it found
was fixed. The Studio vault stopped decrypting a recording through unprotected
memory on its way into locked memory; the demonstration on the website is the
real programs on the page rather than a hand-drawn model behind a button; the
roadmap page holds eight GPU layers instead of 162; and the counts, the versions
and the binary names that had drifted are now derived or checked rather than
repeated. Eight defects, F-149 to F-156.

Since v0.1.16: the window is genuinely idle when nobody is touching it, and the
cause of the frames it was drawing was found by asking the toolkit rather than
by reasoning about the code. The toolkit itself moved forward two versions, the
About tab reports the graphics driver that actually drew the window, and a
crash caused by a missing system library names the library and the package that
carries it.

Since v0.1.15: a guide for each program a release then shipped, three of them at
the time and two since 0.1.18, in the documentation, in the wiki and in every
release archive; installing as a dropdown per system;
verification and reproducible-build scripts for Linux, macOS, WSL, the BSDs and
Windows; and the website republished automatically after a release.

Since v0.1.14: the verifier checks every file you extracted and then asks your
own GnuPG the same question, offering to install it if you have none; the
release page lists every archive of every release; and the desktop application
opens at a size you can read.

**Every item on this page is linkable on its own.** The
[roadmap page](https://veilvoice.dev/roadmap.html) gives each one
an anchor: item 98 is at `roadmap.html#m98`, and each heading below has one
too, so a single roadmap item can be sent to somebody without sending the whole
list.

---

## Legend

| | |
|---|---|
| **done** | Built, tested, documented, in `main` |
| **next** | Started or specified in detail, being worked on now |
| **planned** | Specified, not started |
| **blocked** | Cannot proceed until something outside the code changes |

---

## Shipped

| # | Item | Status |
|---:|---|---|
| 1 | DSP engine: phase discard, many-to-one normalisation, CSPRNG modulation | **done** |
| 2 | Accent neutralisation, on by default | **done** |
| 3 | Cryptography: Argon2id, X25519+ML-KEM-768, XChaCha20-Poly1305 | **done** |
| 4 | Encryption at rest, by default, plaintext never touching disk | **done** |
| 5 | App lock: Argon2id verifier, persisted rate limit | **done** |
| 6 | Audio: device enumeration, live path, decode, WAV write | **done** |
| 7 | Metadata stripping: tags, EXIF/GPS, chunk-level RIFF cleaner | **done** |
| 8 | Microphone and camera monitor (Windows, Linux) | **done** |
| 9 | Tamper detection, unprivileged half (`veilvoice-guard`) | **done** |
| 10 | Secure erase, with an honest account of flash storage | **done** |
| 11 | CLI and desktop app | **done** |
| 12 | Website, wiki, no-JavaScript edition, legal gate | **done** |
| 13 | Search over the whole repository and website, with a static fallback | **done** |
| 14 | Portable release verifier needing no GnuPG (`veilvoice-verify`) | **done** |
| 15 | Install scripts for Windows, Linux and macOS | **done** |
| 16 | Reproducible signed releases on ten platforms | **done** |
| 17 | Four audit rounds: 47 defects found and fixed | **done** |

## In progress

| # | Item | Status | Estimate |
|---:|---|---|---|
| 18 | Documentation generator: a page, flowchart and banner for every crate and **every** `.rs` file, mirrored to the website and the GitHub wiki | **done** | - |
| 20 | Repository panel no longer shows a README's own markup as text | **done** | - |
| 21 | Write the missing module documentation for the 14 files that had almost none | **done** | - |
| 22 | Website split into a page per section, every published link still working | **done** | - |
| 23 | Motion and polish: smooth loading and scrolling, hover, CSS-first tooltips | **done** | - |
| 24 | Demonstration animation: a voice going in, the mark lighting up, an unidentifiable wave coming out | **done** | - |
| 25 | Cycling line of project facts, slow enough to read: CSS rather than an image, so it follows the reader's theme and needs no script | **done** | - |
| 26 | Every website theme in the app, plus user-defined palettes with contrast computed rather than assumed | **done** | - |
| 27 | Interactive workflow diagrams that open the relevant source, highlighted, in the site's palette | **done** | - |
| 28 | Randomised, user-configurable ratchet interval, with invalid input refused rather than clamped | **done** | - |
| 30 | Installer with a window: Tokyo Night, animated, and **portable** described as the normal case rather than as something missing | **done** | - |
| 31 | Optional companion setup: VB-CABLE on Windows, PipeWire on Linux, BlackHole on macOS, and Audacity everywhere, detected if present and installed only if confirmed | **done** | - |
| 32 | The site's search presented as an **index**, and animated | **done** | - |

## Security and monitoring features

Each of these is a crate of its own, so that another project can depend on one
without taking all of them. Every one is **opt-in**, and every one states what
it cannot do as plainly as what it can.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 33 | Screen-capture detection: which recorders are running, muted per program by an allowlist | **done** | - |
| 35 | Keyboard and mouse activity monitoring, reported as the heuristic it is | **done** | - |
| 36 | Ransomware canaries and mass-change rate detection, now `veilvoice_guard::sentry` | **done** | - |
| 37 | Learn what runs, then allowlist it, with time-limited grants and a log, now `veilvoice_watch::appctl` | **done** | - |
| 38 | `veilvoice-policy`: settings sealed with the existing post-quantum cryptography, and shaped so they can only be tightened | **done** | - |
| 39 | Privileged mode: an opt-in service, and an elevated no-service mode, with the difference visible to the user | **done** | - |
| 40 | Alert on driver and kernel-module installation; cross-view checks | **done** | - |
| 65 | **Failsafe**: on by default: notice the moment another program picks up a *real* microphone while you are being veiled, warn, and close it | **done** | - |
| 41 | Notification overlay: rounded, translucent, contrast computed, or an alert, or off | **done** | - |
| 42 | Duress and decoy passwords | **done** | - |

## Conversations, subtitles and video

Asked for after v0.1.12. One recording, several speakers, each given a
different voice and each voiceprint destroyed just as thoroughly; names and
subtitles; and an optional video of the result.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 46 | **Conversation mode**: tell the engine a recording holds more than one speaker, and give each a distinct voice while destroying every voiceprint | **done** | - |
| 47 | Up to ten speakers, each with a name, carried into the audio and into subtitles | **done** | - |
| 48 | A rolling seed **per speaker**, at a randomised interval inside a range the user sets, with no interval hardcoded and a fresh one at every launch | **done** | - |
| 49 | **Video output**: the waveform, a circle per speaker in their palette colour or their own picture inside a coloured ring, a title, and a black or image background with padding | **done** | - |
| 50 | A **preview** of the video and of the voices before anything is generated | **done** | - |
| 51 | An **asynchronous pipeline**, every speaker rendering at once rather than in sequence | **done** | - |
| 52 | Every crate and every `.rs` file explained: the technical workflow in a paragraph, then the same thing in plain words | **done** | - |
| 53 | The website on mobile, and on every engine: not only the one it was written in | **done** | - |
| 54 | **Seventh audit round** across the whole tree, then the production deploy | **done** | - |

## Building it yourself, and proving the download matches

Asked for after the conversation work. Today `veilvoice-verify` answers one
question, *is this download the one that was published*, and answers it
without GnuPG, without a network client of its own, and without ever holding a
private key. The request is to make the same program answer the harder
question: **is the published build the one this source produces**, and to have
it set your machine up so you can find out.

The program is renamed `veilvoice-setup-tools`, because checking a signature is
then the smallest thing it does.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 55 | **Build the whole repository from source**, from the tool itself: find or install a toolchain, pin it to `rust-toolchain.toml`, and run the same build the release does | **done** | - |
| 56 | **Reproducibility check**: build here, hash what came out, and compare it against the published `SHA256SUMS` entry for this platform, saying which files matched and which did not | **done** | - |
| 57 | **The hashes are trusted only after the signature is**: verify the detached signature over `SHA256SUMS` against the project key *before* any hash from it is compared, and refuse rather than warn if it does not verify | **done** | - |
| 58 | **Set the machine up per platform**: the build dependencies each operating system actually needs, detected, named with who ships them, and installed only on an explicit yes | **done** | - |
| 59 | **Custom install**: CLI, desktop app, or both, from a build you just made or from a download you just verified | **done** | - |
| 60 | **Four verbosity levels**: nothing, minimal, normal (the default) and everything, applied to every one of the above, with the exit status carrying the answer when the output carries nothing | **done** | - |

## Group mode, where you can see it

The engine has handled several speakers since roadmap item 46. The desktop app
has never shown it. These are about making the thing visible and usable rather
than about the signal, which is already done.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 61 | **Group mode in the desktop app**, shown as a mode rather than hidden in a flag: off by default, a toggle that does not persist, and a separate tick for "always start in group mode" | **done** | - |
| 62 | **A name and a colour per speaker in the app**: the colour chosen automatically to be as distinct as the number of speakers allows, overridable per speaker, and drawn from every palette the website offers | **done** | - |
| 63 | **Live levels while a recording is running**, in the app and in the terminal | **done** | - |

## Seeing it before you install it

Asked for after v0.1.14. Everything here is about the same problem from two
sides: somebody deciding whether to trust this, and somebody using it and not
being sure it is working. Neither is answered by more features.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 66 | **The live monitor**: what is going in and what is coming out, on every tab, on by default, and a preview that lets you hear yourself veiled before anybody else does | **done** | - |
| 67 | **An interactive demonstration on the website**: the inside of the application and of the command line, laid out in the site's own colours, that a reader can click through before downloading anything | **done** | - |
| 68 | **A frequently asked questions page**, answering what gets asked rather than what is convenient to answer | **done** | - |
| 69 | **A drawn graphic for every workflow chart**: coloured arrows, an explanation inside the picture, and every word wrapped rather than running off the edge | **done** | - |
| 70 | **This roadmap, published as a page**, with a picture of what is done and what is not, generated from this file so the two cannot disagree | **done** | - |
| 71 | **A video of the roadmap**, scrolling what is finished, with a short pause and a countdown before it repeats | **done** | - |
| 72 | **The front page animation, in more depth**: the same picture, saying what the engine actually does to the signal rather than one word | **done** | - |
| 73 | **A full security and functionality audit, and an optimisation pass, before the next deploy**: the whole tree, both halves, and the last thing that happens | **done** | - |

## The lock, the guard, and a window that does not stutter

Asked for after the tenth audit round. Four of these are one subject seen from
different sides: the app lock is the weakest control this project ships, it is
described as such in several places, and the request is to make it as strong as
it can honestly be made rather than to keep apologising for it.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 74 | **The lock screen tells an attacker nothing**: no explanation of what the lock is or is not worth while it is locked, the account of that moved to the documentation and to the unlocked application, and a small animation in its place | **done** | - |
| 75 | **`veilvoice-guard` inside the desktop application**: the integrity record taken at the first launch and checked at every one after, sealed under the app-lock passphrase where there is one | **done** | - |
| 76 | **The app lock, hardened as far as it honestly goes**: an authentication tag under the passphrase, two copies with the spare administrator-owned where the platform allows it, restoration when one goes, randomised names and masked contents, and a report that only the passphrase can clear | **done** | - |
| 77 | **What the lock is worth, written down properly**: one account, in the documentation, separating the parts that are real from the parts that are only obscurity | **done** | - |
| 78 | **Every website palette in the application, chosen from the interface** | **done** | - |
| 79 | **A window that does not stutter**: the interface measured rather than described, every task off the drawing thread, and the smallest amount of code that does it | **done** | - |

## Finally

| # | Item | Status | Estimate |
|---:|---|---|---|
| 44 | Fifth audit round: every vulnerability class across the tree, twelve findings written up individually (F-48 to F-59) | **done** | - |
| 45 | **v0.1.10 released**: ten platforms, signed, and verified by hand after publication | **done** | - |
| 80 | **Ready for the release audit**: the RPM built, `lintian` run and its findings fixed, manual pages generated from the binaries, 32-bit re-run over the new code, and the parser campaign run over all six targets with a seed corpus kept | **done** | - |

---

## Encrypted volumes: Cryptomator, VeraCrypt, and the disk underneath

| # | Item | Status | Estimate |
|---:|---|---|---|
| 81 | **Find the encrypted volumes this machine already has**: detect an installed Cryptomator or VeraCrypt, and the vaults and mounted volumes each is offering, without asking either to do anything | **done** | - |
| 82 | **Write veiled output into a chosen volume**: a destination that is a Cryptomator vault or a mounted VeraCrypt volume, remembered, and used for every export | **done** | - |
| 83 | **The hidden-volume question, asked properly**: asked before the first write, three answers, and a job that will not start until one is given | **done** | - |
| 84 | **The guided path, for when detection fails**: plain instructions, a folder chosen by hand, and the same confirmation a detected one gets | **done** | - |
| 85 | **What full-disk encryption is for, said once and said properly**: BitLocker, FileVault, LUKS and LUKS2, and the OpenBSD and FreeBSD equivalents, single-sourced and shown in both | **done** | - |
| 86 | **The app lock as a key, not only a verifier**: the app-lock passphrase seals everything VeilVoice veils, automatically, as an option that says what it costs | **done** | - |

---

## Asked for after the encrypted volumes

| # | Item | Status | Estimate |
|---:|---|---|---|
| 87 | **A video of a veiled recording**: a black frame and the audio, so a recording can be posted where only video is accepted | **done** | - |
| 88 | **Import from every format OBS writes**: bring in a recording made elsewhere, video or audio, and take the sound out of it | **done** | - |
| 89 | **Veil the other person afterwards**: the interviewee given their own voice in post, through the group plan that already exists | **done** | - |
| 90 | **GnuPG verification inside the window**: in the verify tab, beside the hash check, using the GnuPG somebody already has | **done** | - |
| 91 | **`veilvoice-verify` finds the release itself**: GnuPG arguments where wanted, and an `auto` that looks in Downloads, checks the archive, and checks what came out of it | **done** | - |
| 92 | **An autolock timeout**: on at half an hour, from five minutes to forty eight hours, chosen from a list or typed, with the range itself adjustable, and offered during first-run setup | **done** | - |
| 93 | **Group mode explained where it is used**: how to build a plan, what each field does, and what happens without one | **done** | - |
| 94 | **Release notes people can actually read**: every release listed newest first, its notes opening in place, and every file one click away | **done** | - |
| 95 | **One version per release, in order, enforced**: the tag, the workspace and every package definition checked against each other before a release can go out | **done** | - |
| 96 | **v0.1.15 released**: the audit run over everything since v0.1.14, CI green, and the release published | **done** | - |
| 97 | **A verifier anybody can use, checking everything**: one press or one command checks the signature, the archive, every file you extracted, and then asks your own GnuPG the same question | **done** | - |

---

## The window, and the things that were marked done and were not

Two rows above were marked **done** before they were, and this section exists
partly to say so. Roadmap item 79 declared a window that does not stutter,
twice: once when the drawing thread was cleared, and again when a repaint timer
was removed and the improvement measured. Both changes were real and neither
reached the cause, which was the animated logo asking for another frame thirty
times a second whether or not anybody could see it. Roadmap item 95 declared
one version per release enforced, and the enforcement covered the package
definitions and not the twelve other places, the README's install block among
them, that repeat the version by hand.

Neither is being un-marked. What was done was done. The correction is that a
roadmap item means the work described happened, not that the symptom is gone,
and this list is more useful if the difference is visible.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 98 | **A window that is genuinely idle**: the cause of the frames found by asking the toolkit rather than by reasoning, the animation stopped when the window is unfocused or being dragged, and the result measured to nothing | **done** | - |
| 99 | **The window toolkit brought forward**: `eframe` and `egui` from 0.29 to 0.32, which is what made the frames answerable, and the runtime dependency it added declared everywhere a package can declare it. Brought forward again to 0.36 with roadmap item 148, which took `ttf-parser` out of the dependency graph and one advisory out of the exception list with it | **done** | - |
| 100 | **What drew the window, reported**: the graphics choices named in the source with their reasoning, and the driver actually obtained shown on the About tab, read from the driver | **done** | - |
| 101 | **Crash reports about the failure they are about**: the closing note chosen from the panic rather than the same guess every time, and a missing system library named along with the package that carries it | **done** | - |
| 102 | **One version, in one file**: every other copy derived from `Cargo.toml` or checked against it, with the files that keep a history added to rather than rewritten | **done** | - |
| 103 | **v0.1.17 released**: the idle window fixed at the cause, the toolkit upgraded, and the release published | **done** | - |

---

## Asked for while v0.1.17 was being built

Everything here came from one message and they belong together: somebody
arriving at this project for the first time, deciding whether to trust it,
installing it, and finding their way around it without reading a manual.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 104 | **A demonstration that is the program**: five recorded sessions of the real binaries replayed on the website, re-run and compared on every build, sitting with the screenshots | **done** | - |
| 105 | **A crash report offered rather than buried**: the report already written to disk surfaced above whatever tab you land on, with what it contains listed and readable in full before anything leaves your machine, and the filing left to the person | **done** | - |
| 106 | **A first run that explains itself**: one card per tab saying what it is for, skippable, and after an upgrade only the tabs that are new, with portable and installed said plainly on the last card | **done** | - |
| 109 | **An obfuscated program folder**: VeilVoice's own files encrypted under names derived from the app-lock passphrase, with decoys among them, so the lock protects data rather than only a window | **done** | - |
| 110 | **A first-run setup and tour**: the app lock, the recording passphrase and the autolock explained and offered once, skipping whichever is already set | **done** | - |
| 111 | **Host the website locally**: a script and an nginx config that serve `website/` exactly as GitHub Pages does, so the site survives the repo or Pages going down, and is the audit surface during development | **done** | - |
| 112 | **A self-signed code certificate** beside the OpenPGP key: a detached, signed `APPMANIFEST.json` describing each binary, verify scripts for Unix and Windows, and an import tutorial, for organisations that want a known publisher without breaking reproducible builds | **done** | - |

**What was checked before estimating that, rather than after.** The same rule
that turned the speaker-detection question from planned into a measurement was
applied here: the Android target was installed and the workspace was compiled
against it.

* **The engine, the crypto and the metadata cleaner build for
  `aarch64-linux-android` as they are.** No conditional compilation, no
  substitutions, nothing to port. That is the part of VeilVoice that does the
  actual work, and it is already portable.
* **Live capture has a real path.** `cpal` reaches Android through `oboe`, and
  the dependency resolves. It failed here only for want of the NDK, which is a
  missing tool on this machine rather than a missing backend, and that is a
  materially different answer from the BSDs, where the backend does not exist.
* **The window is the work.** `eframe` on Android needs `android-activity` with
  one of `game-activity` or `native-activity` chosen, an activity entry point
  in place of `main`, and a `cargo-apk` or `cargo-ndk` packaging step. None of
  that exists in this tree today, and none of it is a decision anybody is
  waiting on.
* **The interface is laid out for a mouse and a wide window.** Nine tabs in a
  strip, hover text carrying real explanation, and file dialogues. A phone
  build is not a recompilation of the desktop one.

So the estimate stands as work rather than as a question, which is why this is
**planned** and not blocked. iOS is the half that may not be possible: it needs
macOS to build and an Apple Developer ID to sign, and this project is published
under a pseudonym on purpose, which is the same wall already documented for
kernel drivers. That will be answered before anything is promised.

## Asked for after v0.1.18

The app lock already turns the app-lock passphrase into a key that seals
everything VeilVoice writes (roadmap item 86). This asks for the same
protection one layer in: the secrets and the veiling state while they are in
memory, so that a program which can read another process's RAM, a rootkit or a
debugger, reads ciphertext rather than a passphrase or a voiceprint.

The honest limit is stated with the feature rather than after it. Data the CPU
is actively working on has to be plaintext for the instant it is used, and an
attacker already running as the kernel can wait for that instant. This raises
the cost of an external read and narrows the window to nearly nothing; it does
not claim to beat an adversary who already owns the machine.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 113 | **Memory that reads as ciphertext from outside the process**: the app-lock key holds the secrets and the veiling state encrypted in RAM with the same post-quantum sealing used at rest, each value decrypted only for the moment it is used and re-sealed straight after, so a scan of the process's memory finds no passphrase and no voiceprint | **planned** | 20 |
| 114 | **A layout no two copies share**: the in-memory shape of that protected state varied per build and per run, so a scanner tuned to one copy of VeilVoice does not recognise the next, and no fixed offset survives from one binary to another. No junk and no decoy RAM: the footprint is unchanged, the protection is in the arrangement rather than in bulk | **planned** | 10 |
| 115 | **Tamper noticed, and the source named**: an attempt to read or write VeilVoice's memory from another process detected where each operating system allows it, the app locked and the person told, and the reaching process identified as far as the platform permits, on Windows, macOS, Linux and the BSDs. Where a platform cannot say, it says that rather than guessing | **planned** | 20 |
| 116 | **One author in the history, and every commit verified**: the commit history rewritten so the whole of it matches the attribution rule this project already states, with the assistance credit staying exactly where a reader looks for it (the README, and the footer of every page) rather than in a trailer that makes a second contributor of it, and every commit in the history signed rather than only the recent ones. Trees are unchanged by this, so reproducible builds still verify | **done** | - |
| 117 | **A demonstration you navigate rather than watch**: the website's demo driven by the reader, a header per part of the program, and the screenshots for whichever they pick shown under it. Not an imitation of the interface: the real captures, the ones the build already regenerates and compares, so the demo cannot drift from the program. The command line gets the same treatment, a worked case per thing somebody actually wants to do, explained rather than listed, and the site's own Demo link lands on the section and opens it | **done** | - |
| 118 | **Told when anything touches VeilVoice at all**: every attempt to open, read, write or attach to one of VeilVoice's processes surfaced to the person, not only the ones that succeed, with what reached in named as far as the platform will say. Built on roadmap items 113 to 115 rather than beside them: the memory is already sealed, this is the part that says somebody tried | **planned** | 15 |
| 119 | **A verdict, and then a choice**: something reaching into VeilVoice is reported with what it did and what VeilVoice can prove about it, and the person decides: remove it, quarantine it, or mark it a false positive that is remembered. The decision is the person's, always, because a program that silently uninstalls another program on a heuristic is a worse problem than the one it set out to solve | **planned** | 12 |
| 120 | **The allowlist that cannot be worn as a disguise**: a signed antivirus reading VeilVoice's memory is what antivirus does, and flagging Defender as a rootkit would train somebody to ignore the warnings. So known-good is recognised by a verified code signature checked at the moment of the access, never by a process name, a path or a hash somebody can copy. An allowlist entry permits the read and still records it, still shows it in the log, and never widens to the file storage or the app lock: nothing on it can turn into a way through the protection roadmap items 113 to 115 provide. Stated limit, as everywhere: an attacker who already holds the kernel can forge what the kernel is asked, and this says so rather than promising otherwise | **planned** | 18 |
| 121 | **A studio vault that needs both keys**: every recording the studio makes, and every preview it holds, sealed into one vault whose key exists only when the app lock *and* the at-rest passphrase have both been given. Neither alone derives it, so a stolen laptop with the app unlocked opens nothing and a known recording passphrase without the app opens nothing. The same post-quantum sealing used everywhere else, held in the same page-locked, zeroizing memory, with the same honest report of how much the operating system actually agreed to lock | **done** | - |
| 122 | **Recording Studio**: the place recording happens, with the vault already open because both locks were answered on the way in. Capture, monitor, preview and re-take without a plaintext file existing at any point, and a session that locks itself back up when the app does rather than staying open behind a screensaver | **done** | - |
| 123 | **Recording Browser**: everything in the vault, listed with what it is and when it was made, played back by decrypting into page-locked memory rather than writing a temporary file somebody would have to remember to shred, whole rather than in blocks because the container is sealed and authenticated as one piece. Export is a deliberate act with its own warning, because leaving the vault is the moment the protection ends | **done** | - |
| 124 | **Neither lock alone, proven rather than asserted**: tests that open the vault with each secret in turn and get nothing, and a stated account of what the pair does and does not buy. It raises the cost of a stolen machine and of a guessed passphrase; it does not defeat somebody watching the process while both are entered, and that is written beside the feature rather than left implied | **done** | - |
| 125 | **A pass for size and speed, changing no behaviour**: the tree read for the things that accumulate rather than the things that break. Work repeated that could be done once, allocations in paths that run per frame or per sample, generic code instantiated more times than it needs to be, dependencies pulled in for one function, and anything the compiler is doing twice. Measured before and after, with the binary size and the timings recorded, and **not one behavioural change**: every test that passed before passes after, or the change is reverted rather than argued for | **done** | - |
| 126 | **Written so the next pass finds nothing**: the practices that pass established are now the standing way this project is written, in `docs/CONTRIBUTING.md`, and three of the four are enforced by a build rather than by somebody remembering. No audio callback may allocate, block or print, checked by a test that reads the callbacks themselves rather than by the comments that said so. Every dependency says what it is for on the line that declares it, checked in CI, which found three on its first run that no line of code referred to. Work that can be done once is done once, and the comment says what made it constant. The fourth is a habit and is written as one: the reading happens before the push rather than to the tree once a year | **done** | - |
| 128 | **The BSDs built twice, like everywhere else**: FreeBSD, OpenBSD and NetBSD were the three platforms whose archives said `not-verified (built once, in a VM)`, which was honest and was the only gap in the reproducibility claim. The second build now happens in the same VM, with the same path remapping and the same `SOURCE_DATE_EPOCH` the other ten platforms use, and the verdict is published in the release notes beside theirs. **At v0.1.19 all three reported `reproducible`**, so every one of the eleven targets is now verified rather than eight of them. A BSD that stops reproducing says so in those words rather than quietly dropping the line | **done** | - |
| 129 | **A BSD reader can check their own copy either way**: all three routes written up per system rather than left as a Linux instruction somebody has to translate. `veilvoice verify` on its own is the same command everywhere and needs no GnuPG, no network and none of the system's own tools, which is why it is offered first and why a BSD reader has nothing to translate. The second opinion is where systems differ, and the script now has a spelling for the BSDs: it had two, Linux and macOS, and a BSD reader fell through to the Linux one and was told to run a command this project's *other* script says they do not have. That is F-167. The guide's table of which system runs what is checked against the program rather than typed beside it, and the one command this project has not run on a BSD, installing GnuPG on OpenBSD and NetBSD, is left unsaid rather than guessed | **done** | - |
| 130 | **The live scramble moved into the Studio**: veiling as it runs has stopped being a separate tab and is what the Studio does. It was already the same engine, the same ratchet and the same virtual-cable routing on both screens, which is what made two of them wrong rather than merely redundant: the Studio recorded with whichever devices the other tab happened to be set to, and each tab started a session of its own, so veiling on one and recording on the other opened the same microphone twice. There is one starter now. The tab is the voice above and the take below, the voice half works with the vault shut because veiling a call has never needed a vault, and ending a take leaves the veiling running | **done** | - |
| 131 | **Both sides of the glass, kept or discarded**: the Studio asks which of the two to keep before the button rather than after it, because a recording of somebody's real voice is not a thing to discover having made. The veiled voice is selected, both is offered, and the microphone on its own is offered last. Anything that keeps the microphone says so in the same words the plaintext path uses: it is sealed in the vault as strongly as anything else, and it is still a recording anybody who opens the vault can hear who was speaking in. Never remembered between runs and reset when the window locks, for the reason group mode is not remembered. Both kept means two takes, the unveiled one named for it. The command line's `record` keeps the veiled voice only and is unchanged: this is a Studio decision, made where the vault that receives it is | **done** | - |
| 132 | **Audio that says when it was interfered with**: a device swapped or unplugged mid-session, and another program taking the microphone while a take is running, are noticed and shown rather than recorded silently. This row used to open by asking for the samples reaching the recorder to be *checked* against what the engine produced. They cannot differ: the recorder is fed from inside the output callback, from the same slice the engine has just written into, so that check is a buffer compared with itself. It is a property to keep rather than one to measure, and a test reads the source for it. What was actually missing was the report: the platform announces a stream error on a callback of its own, and both of them were `eprintln!` and nothing else, so on Windows, where the window has no console, a microphone unplugged mid-call was silent. Stated limit up front, beside the report rather than after it: this notices interference with VeilVoice's own path and cannot vouch for a microphone that was already lying | **done** | - |
| 133 | **Every guest, veiled and plain, side by side**: two bars per speaker in group mode, what went into each of their turns and what the engine produced from it, drawn as the render walks the file. One bar answers "is something being written" and not "is this person being veiled", which is the question somebody rendering an interview is asking; two that move differently are the only thing on screen showing the engine is between them. Under them, in the same words the live meters use, what they cannot show. The row asked for this **live**, and that half is roadmap item 147: group mode works on a recording that already exists and never opens a device, the live path opens one input, and there is no per-guest live signal in this tree to draw. The one-microphone live case already has its two bars, in the Studio | **done** | - |
| 134 | **Decoy vaults, as many as you choose**: the Browser asks whether to make dummy vaults and how many, sizes them from the real one so they are indistinguishable by size, and fills them with encrypted nonsense under keys that are thrown away. Cracked, one yields bytes that will not parse as anything: a decoy is not a vault with weak contents, it is a vault whose contents never existed. Asked there rather than at first run, because a decoy is sized from the real vault and at first run there is not one yet. The real vault is found by trying each directory rather than by name, so a decoy is not told apart by reading the folder either. The count defaults from the free space actually detected rather than from a number picked here, and the honest limit is stated: this raises the cost of a search, it does not make the real vault unfindable to somebody who watches you open it | **done** | - |
| 135 | **Setup inside the app, with defaults it worked out**: first run ends on a card that reads this machine rather than asserting anything about it. Where recordings will go and how much room is free there, read from the operating system and said as an hour of veiled audio rather than as a number of bytes. How many devices there are to record from and play to. What the window will ask the graphics driver for, with the tick that turns it off. Every one says what it costs, and where the machine will not answer the card says that instead of printing a figure nobody measured. Nothing on it has to be answered and nothing is a gate | **done** | - |
| 136 | **Portable first, and it tells you where it is**: a folder called `veilvoice-data` beside the program makes the settings, the vaults and the lock live in it, so a copy on a stick stays a copy on a stick. Opted into rather than detected, because "beside the program if that is writable" would move an ordinary installation's state the day somebody unpacked it somewhere writable, and the symptom would be an empty vault. The About tab prints the exact paths it is using and says which of the two arrangements is in force, rather than leaving somebody to guess. Installing later can carry those settings over or leave them, and that is a question the install button waits for rather than a default, because the answer differs for a shared machine and a private one. Carried means copied, never moved, and nothing already at the destination is replaced | **done** | - |
| 137 | **Acceleration on unless you turned it off**: the window asks the platform for a hardware context and accepts a software one, so a virtual machine, a remote desktop or a server with no card still opens. One tick in Settings turns the asking off, for the machines where a driver accepts and then draws badly: a hybrid-graphics laptop handing over the wrong adapter, or a black window on a broken OpenGL path. That case cannot be detected, because from inside the process it looks like success, so it is a switch rather than a measurement and the honest limit is said where the tick is. The About tab shows what was asked for beside what the driver actually gave, which is the pair that answers "why is this slow" | **done** | - |
| 139 | **A video of who said what, from the Studio**: **done.** The preview page and the video file are now two drawings of one recording rather than a picture and a black rectangle. A circle per speaker in their own colour, whoever is talking lit, a level under each name that moves with the sound, the waveform and a playhead. **The frames are drawn here**, as pixels: `raster` is a canvas with rectangles, antialiased circles and a PNG writer, and `font` is a five-by-seven monospace face of ninety-five glyphs written out in the file. Neither borrows anything, because the drawing is SVG and no ffmpeg can be assumed to read SVG, and pulling in a rasteriser to convert it would have undone the argument the ffmpeg module already makes about large C libraries. The one dependency is `miniz_oxide` for the deflate PNG needs, which was already in this tree under `flate2`. **A picture is written when the picture changes**, not thirty times a second: the playhead moves a pixel at a time rather than a frame at a time, so ten minutes at thirty writes hundreds of files rather than eighteen thousand, and the saving is reported rather than claimed. A short recording holds nothing and should not, because the playhead crosses the whole waveform however long the recording is. That is why the ffmpeg command is a concat list with a duration per picture rather than a numbered sequence, which would have played an hour of conversation in a few seconds. Names outside printable ASCII cannot be drawn by a face this size and come out as boxes; the render **names them** rather than letting somebody find out by watching. Single-person recordings take the same path as a group of eight | **done** | 6 |
| 140 | **Resolutions somebody would actually pick**: 1080p as the default, with 1440p, 2160p and a custom size offered, rather than the 1280x720 the renderer starts at today. The size the display is actually running at is offered as a preset where the platform will say, and where it will not the list is simply the fixed ones: a guess about somebody's monitor is worse than a menu | **done** | - |
| 141 | **How much code this actually is, counted one way and said once**: a functional line count in the README, and the same count per crate in each crate's own documentation, with the definition stated where it is used: a line holding code, not a blank line and not a comment. Deliberately a **new** number rather than a redefinition of an existing one. The per-file line counts already printed on the generated pages, in the artwork and in the reference links are a different measure, counted differently, and are left exactly as they are: changing what an existing number means, everywhere it appears, to match a new definition would silently alter every page and link that carries one | **done** | - |
| 138 | **v0.1.19, the audited release**: the full audit of roadmap item 127 run over the whole repository, everything it finds fixed, and the tag cut on what came out. Not the code alone: the documentation, the website, the packaging, the scripts and the reproducibility, and the optimisation pass, because a release audited in part is a release described inaccurately. The Studio is deliberately **not** in it. A release named after a feature that is still being written is the thing this roadmap exists to prevent, so 0.1.19 is the release that says the tree is sound and 0.1.20 is the one that says what was built on it | **done** | - |
| 127 | **The full final audit, and what counts as complete**: no part of this repository is signed off until every part of it has been. Security, memory safety and the post-quantum surface; correctness and QA over every crate; reproducibility of the build and of every generated artefact; the documentation, the website, the packaging and the scripts; **and the optimisation pass above**, because bloat that nobody measured is a claim nobody checked. A round that covers the code and skips the documentation, or covers both and skips whether the thing still builds byte for byte, is not a final audit and is not to be described as one | **done** | - |
| 142 | **The demonstration on the page, and the drawing of it gone**: the recorded terminal sessions and the photographs of the window both on the front page in the order somebody meets them, neither behind a button. The hand-drawn CSS model of the application is removed rather than relabelled: it sat beside photographs of the same interface and asked a reader to work out which to believe, on a site whose argument is that they should not have to take anybody's word for anything | **done** | - |
| 143 | **`veilvoice verify`, said that way everywhere**: nine places still described a `veilvoice-verify` executable that stopped being published at 0.1.18, three of them lists the program itself reads. The lists are now taken from the job that publishes the binaries, and a test reads the repository the way a reader does and fails on anything telling somebody to run a program that is not there | **done** | - |
| 144 | **Staleness as an invariant rather than a habit**: `docs/CONTRIBUTING.md` now states that a change is not finished until everything describing it has changed with it, that a fact appearing twice is derived or checked rather than repeated, and that the only exception is a record of the past. Written down because the two roadmap items above were the same failure found twice, in different files, months apart | **done** | - |
| 145 | **The Recording Studio, in full**: everything roadmap items 121 to 137 specify, built and working together rather than as parts. Recording in an environment that never lets a plaintext sample reach the disk, sealed post-quantum into a vault that needs both the app lock and the at-rest passphrase, held in page-locked zeroizing memory. It shows, at all times and both live and on replay, whether the voice being recorded is veiled or not: **done**, and the part that was missing was the running take, which said the clock and not which voice it was keeping, so a take of somebody's real voice looked exactly like one that was not for the whole of the recording. It has its own failsafe, separate from the application's, so a fault in the Studio stops the Studio rather than the recording: **done**. The device a take is being recorded from going away is the fault it catches, and it stores what was captured and stops, rather than discarding it, retrying, or moving the recording onto a microphone the person did not choose. Group mode records every guest with the same guarantees: **done**, and it is roadmap item 147, because group mode never opens a device and the live path opened one input. A room in the Studio opens one per guest, veils each into a voice of their own, and stores a take per guest beside the mix, in the same vault, under the same lock and with the same choice of which side to keep. The output is rendered inside the vault, viewed and listened to inside the vault, and leaving it is an export: a deliberate act, warned about, because that is the moment the protection ends. Something like a recording studio somebody already knows how to use, that happens to be secure, rather than a security tool somebody has to learn to record with. No longer carries a version number: it was aimed at v0.1.20, that release shipped with the parts named in their own entries, and a target date a release has already passed is worse than none | **done** | - |
| 146 | **The Studio release**: 145 with the Browser, the decoys, the setup and the BSD reproducibility, tagged after its own audit round rather than on the strength of an earlier one. An audit covers the tree it was run on and no other. v0.1.20 carried the vault, both tabs, the render settings, the corrections, the player and the BSD double build, and was audited in its own round; the decoys, the machine card, the portable arrangement, the acceleration switch and the choice of which side to keep landed after it. So this describes the release after 0.1.20, and says so rather than keeping a number that has gone | **planned** | 8 |
| 147 | **Several microphones at once, veiled and metered each**: one input per guest, each veiled by its own engine with its own seed and destination voice, mixed into the one output a call or a recorder hears. The capture path is `veilvoice_audio::room`: a recorder per guest and one for the mix, one sample rate agreed across every device before anything opens, a ring per guest so one microphone's clock drifting is that guest's dropped samples rather than everybody's, and the honest account the row asked for as a number rather than a promise, since the output callback runs every engine before it returns and the load is the sum of their realtime factors against the deadline they share. The mix is summed and clipped and **never limited**, because a limiter is a dynamics processor and this program's whole claim is about what changes a voice. The Studio drives it: a guest list with a name and a microphone each, two bars per guest with the load and the clipping count beside them, and a take that stores the mix and every guest separately, veiled or unveiled on the same choice the single microphone has. The Studio holds one session or the other and never both, which is one field rather than two so it cannot be got wrong. Two guests on one microphone is refused by name before anything opens, the default device included, because one microphone carrying two people is one signal and veiling it gives both of them the same voice | **done** | - |
| 148 | **The window draws at the display's rate, and says so**: the animations ran at twenty frames a second by design, from a constant in the mark and a fifty-millisecond cadence in the busy path, and a reader with a 144 Hz display saw that as judder. The sixteen-millisecond veiling path was worse than it looks: a display at sixty shows a frame every 16.67 ms, so asking for one "within sixteen" misses the frame it wanted and lands on the next, which is thirty asked for as sixty. **Done**, and not by choosing a bigger number: while anything is moving the window asks for the next frame now and vsync spaces it, so it draws once per refresh at whatever the display runs at. That is also what makes the display measurable, since neither `egui` nor `eframe` exposes a refresh rate: frames paced that way are the display's own, and the median of the last thirty-two is a figure one slow frame cannot move, clamped between 30 and 240. Settings offers 30, 60, 90, 120, 144, 165 and 240 for somebody who wants fewer frames on a battery, and a live readout in the header. The About tab carries what it is aiming at, what the display measured, the rate as drawn and how many frames arrived late; a frame more than half again late is late, and two seconds of that says so once, naming what the window is drawing with. Idle still draws nothing. Nothing in the measurement allocates, locks or prints per frame | **done** | - |
| 149 | **A signature check that needs only a signature check**: `veilvoice verify` and the Verify tab check an RSA-4096 OpenPGP signature over `SHA256SUMS`, and do it through `pgp`, which brings an entire OpenPGP implementation, `rsa`, `aes`, `aes-gcm`, `aes-kw` and the whole RustCrypto generation it was written against. That last part is why every cryptographic crate in this tree is held a generation back: moving them while `pgp` stays would compile two copies of each primitive into both binaries. The job is a reader for exactly what a detached signature over a text file is, the packet framing, the hashed subpackets, the RSA-PKCS1-v1.5 verify over SHA-256 and SHA-512, with nothing else in it, tested against the published signatures of every release and against the fixtures the fuzz targets already hold. When it lands, `pgp` and `rsa` leave the graph, RUSTSEC-2023-0071 leaves the exceptions with them, and the ten held majors move in one commit | **planned** | 20 |
| 150 | **The meters above a call**: the live monitor had two places to sit and both were inside the VeilVoice window, which on a call or while streaming is behind the thing being talked into, so the one picture of what a microphone is doing was covered exactly when it mattered. A third choice now: a small window of its own, kept above other windows, off the task bar, draggable and resizable, drawing the same two levels and the same sentence about what a level cannot tell you. Not the default, because a window that puts itself above everything is a thing to ask for. Closing it brings the strip back rather than turning the meters off, since the close button belongs to the window manager and pressing it means "not in my way". Where a platform will not give a second window it falls back to the floating card, which is the same thing inside the window | **done** | - |
| 151 | **Mutation testing, as a check rather than as an afternoon**: changing the code a line at a time and asking whether any test objects is the only thing this project runs that asks whether an assertion exists for what came back, as opposed to whether an input was explored. Its first run over four cryptographic files found fifteen changes the whole suite accepted, including one that replaced the randomness adapter with a constant. All three parts are in. `mutants.yml` runs the campaign weekly over the eight cryptography files and dispatches before a release, and its verdict is not a number: `tools/mutants/check.py` compares the run against `tools/mutants/survivors.txt`, a committed list where every entry carries the argument for why that mutant cannot be killed, so a new survivor is a diff somebody reads and a survivor that has been killed fails too, because the list would then claim something untrue. The campaign was extended to the app lock, the studio vault, the obfuscated store and the reversible encodings: 674 mutants, 81 survivors, and four rounds of writing tests and re-measuring brought that to fifteen, every one of them argued. And `tools/audit/build_output.py` fails the build on any build output outside the root `target/`, which is F-185, because the fifteen gigabytes the first attempt died on turned out to be written by this project's own tooling on every machine that is not Windows | **done** | - |
| 152 | **The numbers the README states, written by the tool that measures them**: the functional line count and the test count appear in `README.md`, on the front page and in one row of `docs/AUDIT.md`, and all four are typed by hand and compared against the tree by the website suite. The comparison is right and the typing is the problem: every change to any Rust file moves the line count, so a commit that touches code and does not touch those four places fails a check that has nothing to do with what the commit was for. Four times in one round was the measurement. `tools/measured/generate.py` now writes all ten of them from the numbers it already takes, using the same anchors the suite checks, so the tool that writes a claim and the suite that checks it cannot disagree about where the claim is. The comparison stays exactly as it was: it is the guard, and it no longer doubles as the thing that catches a person on every push | **done** | - |
| 153 | **A link into a page lands on what it names**: the site's header is sticky, so a fragment jump puts the heading underneath it unless the target is pushed down clear of the bar. The amount it was pushed by was one number, `90px`, and the header is 133px at desktop widths, 171px where the navigation wraps to three rows, 115px on a phone, 143px at 320px and 81px on the reference pages. The rule also covered sections and the two larger headings only, so every entry on the releases page and every roadmap entry got nothing at all. Driven in a browser, 425 of 430 fragment links on this site landed wrong. The offset is measured from the header now and re-measured when the window changes shape or a font arrives late, the landing is held for a second afterwards because pictures below the fold can still move the page and it lets go the moment the reader scrolls, and where somebody landed is outlined briefly, which under reduced motion is an outline that sits there rather than fading. Navigation itself is untouched: no click is prevented and no history entry written, because the full-size screenshot viewers open through `:target`. F-191 | **done** | - |
| 154 | **What this project says it is made of, checked against what it is**: the front page renders the README, the README lists the crates twice and the library guide lists them a third time, and the three had drifted to thirteen, twelve and thirteen rows against a workspace of twenty-seven. The missing fifteen included both halves of the download verifier, the failsafe, the video renderer and the workspace store. `tools/audit/crate_tables.py` reads the workspace and all three tables on every build and fails naming each crate a table has missed, so the next crate cannot be added without them. The sentences stay hand-written, because one assembled from a crate name is padding. F-192 | **done** | - |
| 155 | **Companion software installed for you, wherever that can honestly be done**: today VeilVoice detects ffmpeg, Audacity, GnuPG and the audio routing drivers, and offers a package-manager line where the platform has one and its own page where it does not. That leaves the Windows reader, who has no package manager by default, doing the most work on the platform where the routing driver matters most. This finishes the job per operating system and per architecture: the release that matches the machine, fetched and checked against its published hash before anything is run, then installed. Where the software has an installer of its own, that installer is run and the install path is its question to ask, because a program that answers it on the installer's behalf is a program guessing at somebody else's layout. Where there is no installer, the default location for the platform is used unless the person names another, and where a package manager already governs the machine it stays in charge rather than being worked around. Nothing proprietary is ever installed silently: its licence is still accepted by the person it binds. The same routes from `veilvoice companions` and from the About tab, one list, one implementation, with progress, cancel and resume as the existing installs already have | **planned** | 25 |
| 156 | **Every page says where it lives, and a crawler is told it may read the site**: `og:image` was `shared-assets/banner.png` on every page, a relative address, and the crawlers that read that tag do not resolve one. Every link to this site posted anywhere had always shown no picture, and nothing about the page looked wrong. There was no canonical address either, so one page reachable two ways was two pages to an index, and two pages carried no preview tags at all. `tools/site/seo.py` builds all of it from what each page already says, every generator that writes a page calls it, and `robots.txt` and a sitemap covering all 398 pages exist where there were none. Checked twice on purpose: once that each page is what the generator would write, once that what the generator writes is correct. F-194 | **done** | - |
| 157 | **The banner moves on the no-JavaScript page too**: that edition showed the still while the main site animated the same artwork, both drawn by `assets/generate.py` from the same source. It shows the animation now, with the still image still served to anybody who has asked their system for less movement, chosen by markup rather than by a script because that page runs none | **done** | - |
| 158 | **Fewer crates, chosen by what somebody would actually take**: twenty-seven crates for one application, seven of them under seven hundred lines and four used by exactly one caller. Full modularity is not free: every split is a published surface, a `Cargo.toml`, a README, a banner, a page of the reference and a row in every table that lists them, and a reader deciding what to depend on had to read twenty-seven descriptions to find the two they wanted. Thirteen now, drawn at what somebody would realistically take on its own. The six observers became `veilvoice-watch`, the two alarms and the safety catch became `veilvoice-guard`, the verifier absorbed both of its backends, the renderer absorbed the graphics probe that answers one question for it, the decoy passphrase joined the cryptography it is part of, the update check joined the installer, and the saved profiles joined the settings. Nothing was deleted and no behaviour changed: every module kept its name, its tests and its page, and the whole suite passed before and after | **done** | - |
| 159 | **The wiki becomes the documentation, and publishes itself**: the wiki held the reference, a page for each of the thirteen crates and each source file in them, and three guides, and nothing else. No `Home`, so a reader arrived at whichever page GitHub picked; no `_Sidebar`, so there was no list of the rest; and none of the prose that answers what somebody actually arrives asking, how to build it, how to check a download reproduces, how to contribute, what the website is made of. Those are pages now, converted from the documents rather than written again, so `--check` fails on a difference and there is no second copy to go stale. Two documents that did not exist were written to be converted: `docs/CONTRIBUTING.md` and `docs/WEBSITE.md`, the second covering both editions of the site and all twelve scripts. A guard walks every `[[link]]` in all 202 pages, because a wiki link to a missing page renders as an invitation to create it rather than as an error, so nothing else would ever notice. And a workflow pushes the lot to the wiki repository, which is where a reader looks and where none of it was | **done** | - |
| 160 | **The lock and the unlock are one control**: the button that locks the window and the button that unlocks it were written where each was needed and sized by whatever its own text happened to measure, so one was 46 points wide beside a 132-point dropdown and the other was the word `unlock` padded with literal spaces, eight points taller than the password field beside it and four points off its middle. Roadmap item 123 fixed the height of the first and said the width was a different complaint; it was the same complaint. One width for the picker and both buttons, each button's height taken from whatever it stands beside, and the field grown to the button rather than the button squashed to the field. Measured in a headless frame rather than read off a photograph, on the rows that ship rather than on replicas of them, with a test that fails if controls left to themselves happen to agree anyway. F-196 | **done** | - |
| 161 | **The whole wiki, on the website**: the site's `wiki.html` was hand-written and covered some of the same ground as the real wiki in its own words, which is how it came to tell readers the desktop application has five tabs for as long as it has had eleven. Every page of the wiki is a page of this site now, generated from the same documents, with the reference linked rather than published twice and every fragment the old page carried kept as an anchor, because a published address cannot be redirected. Rendered by the site's own Markdown renderer rather than a third implementation of one. Publishing it found three defects in the documents it renders: a contents entry pointing at a heading that had been renamed, the front page showing readers the literal text `<details>` twenty-two times, and an HTML entity in a place nothing renders entities. And the screens no capture had ever contained: the locked window, and the four pages of the Settings tab behind its menu | **done** | - |
| 162 | **The window on the BSDs**: FreeBSD, OpenBSD and NetBSD get the command line and no desktop application. The reason is one dependency: `cpal` has no backend for them, so live capture cannot work, and `veilvoice-cli` already has a `live` feature that is turned off for the FreeBSD build while file de-identification, encryption, metadata cleaning and the verifier carry on working. `veilvoice-gui` has no such feature, so the whole window is unbuildable there for the sake of the two tabs that need a microphone. This adds one: the window built without live capture, with the Studio and the Monitor saying plainly that this platform cannot capture rather than being quietly missing, which is the same rule the Monitor already follows on macOS. Then a FreeBSD job that builds it in the same VM the command line is built in, with the X11 and Wayland packages installed, reproducibly and published beside the rest. OpenBSD and NetBSD have no runner and no VM action, so they stay a source build with instructions rather than a claim. What would make live capture work there is a `sndio` or OSS backend in `cpal`, which is somebody else's repository and is named here rather than promised. **The build half is in**: `veilvoice-gui` has the `live` feature, and with it off `veilvoice-audio` offers the same five modules with the same signatures, every constructor refusing with one sentence that says what still works, and every type that stands for a running thing holding an `Infallible`, so no session, recorder or player can exist and nothing pretends to measure a microphone. The window builds that way without a line of the Studio changing, `tools/audit/features.py` reads the new selection out of the FreeBSD job and compiles it on Linux on every push, and the FreeBSD job builds and compares the window beside the command line, shipping the command line alone if the window fails. **The notices are in**: a build without live audio says at the top of the Studio, before anything is pressed, that this system cannot capture, in the same sentence every refusal uses (`veilvoice_audio::WHY_NO_CAPTURE`), says what still works and draws none of the controls that could only refuse; the Browser greys out **play** with the reason beside it. What remains is the download labels once a release carries the window | **planned** | 4 |
| 163 | **ffmpeg present before it is needed, and asked for rather than assumed**: three commands need it, `import`, `video` and the Studio's render, and each found out at the moment it was used and printed the install line. That is the right refusal and the wrong time: somebody learns their recording cannot be turned into a video after they have finished making it. **Landed so far**: `veilvoice_setup::needs` asks once, in one place, whether ffmpeg and GnuPG are here and whether this copy is installed or portable, and a no is remembered per companion in a text file the reader can open and delete, because a question asked at every launch is a question people learn to dismiss without reading. `veilvoice record` says before the recording what turning it into a video will need, rather than after it, and says nothing at all when ffmpeg is there or the reader has said no. Portable is never reported as a fault, which a test asserts. **Still to come**: the offer to fetch each one. The download is checked against a hash published for that platform before anything is run, the licence is shown for anything that is not free software, and the window gets the same notice at launch that the command line now gives. A copy of ffmpeg is not shipped inside the archives: it is eighty megabytes per platform that this project cannot build reproducibly, cannot sign, and would then be answerable for the security of. Fetching a named build and checking it is the same promise the verifier makes about VeilVoice itself, which is the only form of this that is honest | **next** | 5 |
| 164 | **Verifying any copy of VeilVoice, from anything, in one step**: the verifier answers a precise question and asks the reader to assemble the inputs first. Point it at an archive instead, and it takes the archive apart itself: the signature, the hash list, the contents manifest and the signing key that came with it, then every file inside, reporting each. The key an archive carries is **never** trusted for the answer: its fingerprint is compared against the one compiled into this binary, and a key that does not match is the whole verdict, because a download that brings its own key and its own signature verifies perfectly against itself and means nothing. And a whole-machine pass: find every copy of VeilVoice on this computer, installed or unpacked, old or current, remember where they were found, and verify each against the published sums for the version it claims to be, saying plainly for any version it cannot reach a signed list for. Both from `veilvoice verify` and from the Verify tab, with everything the verifier does today still there. `veilvoice verify archive` takes a `.tar.gz` or a `.zip` apart and hashes every file inside it against the signed contents list without unpacking anything, and `auto` does the same for each archive it finds. The key a download carries is compared by fingerprint against the compiled-in one and never used to verify: a key that is not ours ends the check there. `veilvoice verify machine` finds every copy on the computer, installed or unpacked, identifies each by its own hash against the signed lists already present, never runs any of them to ask what they are, reports a copy no list covers as unchecked rather than as a pass, and writes down what it found so the next pass can say what has changed | **done** | 15 |
| 165 | **A build from `dev`, for anybody who wants one**: development happens on `dev` and releases are cut from `main`, which leaves somebody who wants the newest work either building it or waiting. This publishes the same reproducible archives from `dev` under a tag that says so, `v0.1.23-beta.1` rather than `v0.1.23`, marked as a prerelease on GitHub so it is never what the download page offers by default, built by the same workflow with the same signing and the same hash lists. The window and the command line say which they came from: an early build reports its channel in the About tab and beside the update check, and the update check looks along the channel the running copy came from rather than quietly moving somebody from one to the other. Nothing about a beta is less checkable than a release; it is checkable and *newer*, which is the only claim being made for it What is built: the release workflow already marks a tag carrying a `-` as a prerelease, so the plumbing was the app's half. The channel is read from the version a build carries rather than compiled into it, which is the whole design: a prerelease version *is* a prerelease by semantic versioning, so the binary stays a pure function of its source and a rebuilder needs no extra input to reproduce it. `veilvoice info` and the About tab print it, the update check reads the page for its own stream and says which, and the version comparison implements semantic versioning's precedence rules rather than refusing a prerelease outright as it used to, tested against the specification's own examples | **done** | - |
| 166 | **The documentation a reader and a developer each arrive wanting**: two documents that did not exist. `docs/COMMANDS.md` is the whole command line, thirty-two commands where the user guide showed twelve, each with what it is for in plain words, a line to copy, and where the same job is in the window or why there is no such place: the two halves of VeilVoice do not match one to one and nothing said which was which. `docs/DEVELOPERS.md` is the shape of the repository, which the per-file reference cannot be: the crates and what each is for, where to start reading for nine kinds of change, the rules that stop a change getting in, every guard in `tools/audit/` read from its own docstring, and every check read from `tools/verify.py`'s lists. Both are generated and both are guarded: a command with nothing written about it fails a build, a window location that is not a tab fails a build, a path that has moved fails a build, and clap's own tree is walked against the command document from the other direction. Both become pages of the wiki and of the website through the generators that already do that | **done** | - |
| 167 | **Nothing in the window ever freezes, and nothing flashes a terminal**: several buttons do their work on the thread that draws. The window stops answering, a console window appears and vanishes on Windows, and the only sign of progress is that the application has gone white. Every one of them moves to a worker: looking for GnuPG, opening a vault, decrypting in the Browser, hashing for the verifier, the companion probes, the graphics probe, and any subprocess at all, which is spawned with its console suppressed. In their place, in the window, a smooth indicator beside the control that started it, what it is doing in words, and an estimate **only where one can honestly be given**: a hash of a known length can say how far through it is; a key derivation cannot, and will say so rather than invent a bar. A test drives each of these and fails if a frame takes longer than a frame should Every one of them runs on a worker now and reports back through a channel the drawing thread reads with `try_recv`, never waits on. Two had to be moved twice, because the first move stopped at the button and the work the button led to stayed behind: the file picker was on a worker and the render it chose a folder for was not, and the unlock was on a worker while the folder it unlocked was read on the frame the answer arrived. Every subprocess in both crates goes through one wrapper that suppresses the console, which is read out of the source by a test rather than watched for, because a console window that appeared for a tenth of a second is not a thing any test can see. The indicator is one function and it makes the estimate rule structural: a bar only exists where something was given a total, which is the verifier's hash against the file's length and a round of decoys against the number asked for, and everywhere else it is a spinner with the reason in a sentence, which is the key derivation, the ffmpeg render and the companion look. A test refuses a bar drawn anywhere but there. Two tests hold the rest: one reads every drawing function in the crate and names the line that waits, and one drives five panels headlessly and fails on a frame over 25 milliseconds | **done** | - |
| 168 | **Alignment, measured, everywhere, and text that does not move**: hovering a label shifts it by a pixel, because the hover state changes a weight or a padding rather than only a colour. Beside that, the sizes of every button, field and picker are decided in the place each is written, so rows that should line up do not. One pass over the whole interface: every interactive control measured in a headless frame against the control it sits beside, for height, width, vertical centre and left edge; the ones that differ brought onto the same rules that roadmap item 160 gave the lock and unlock buttons; and a guard that fails a build when a row stops agreeing. Hover and selection change colour and nothing else, which is the rule that stops text moving The guard came first and found the defect on its first run. It reads the paint list, since egui keeps its own record of where every control ended up but keeps it to itself, gathers the control backgrounds into rows by vertical overlap so that no list of rows has to be kept up to date, and compares each row for height and vertical centre, and each row's left edge against every other's for a near miss, because three points of indent is a mistake and forty is a decision. What it found: an unselected option is laid out by egui **without** its frame, and the frame carries a one-point stroke, so the moment the pointer arrives the option is two points wider and two taller, its own text moves a point down and right, and every control after it in the row shifts along. That was every row of options in the window, thirty of them, and it also made a row of options 25 points high sit beside a 27-point button. One shared control now allocates the frame in every state, so hover changes the fill and the border's colour and nothing about the shape, and a row of options is the height of the button beside it. Width is measured and deliberately not compared across a row: Settings has five options 67 to 98 points wide because their labels are words of different lengths, and a guard needing six exceptions on its first run is a guard nobody trusts. Width where it matters is two halves of one idea, which is roadmap item 160's rule and is guarded where that number lives | **done** | - |
| 169 | **One loading animation, used everywhere, that respects reduced motion**: the window has a spinner in some places, a changed label in others and nothing at all in most. One indicator, drawn once, with the sentence beside it saying what is happening, used by every worker roadmap item 167 creates. Under the system's reduced-motion setting it becomes a static progress statement rather than a spinning thing, because that setting is somebody saying movement hurts There is one now, `progress::strip`, and the twelve spinners are gone. It takes the resolved motion setting rather than reading the preference itself, since that is resolved once a frame against the system setting and an environment override and a second reader of it is a second answer. The indeterminate case is a bar and not a spinner because a bar can hold still: egui's spinner reads no setting and takes none, so every panel that drew one was a panel ignoring somebody who had said movement hurts. The travelling highlight and the still third of a bar were already written, in Setup, with the reasoning in their own comment; that drawing moved rather than being written a second time. Two tests hold it: one reads the whole crate and refuses a spinner or an `egui::ProgressBar` anywhere, and one drives the indicator at two times a second apart and fails if it moved under reduced motion, or if it did not move when motion was allowed | **done** | - |
| 170 | **The best settings are already chosen**: a first run should be fast, smooth and private without anybody opening Settings. The defaults are measured on the machine rather than written down: the frame rate follows the display, the graphics path is whichever the probe says is quickest here, the autolock is on, encryption at rest is on, and animation follows the system. Every one of them is still a setting, and the tour is where somebody changes them, so this is a better starting point rather than a decision taken away. Three of the five turned out to be measured already and undescribed: the frame rate is the display's own, taken from the intervals between frames, animation is resolved against the system's reduce-motion setting every frame rather than recorded once, and the autolock went on in item 92. The drawing path is new: a run with no settings file asks this machine what graphics devices it has, and a machine whose only device draws on the processor starts on the software path instead of spending every launch asking for hardware that is not there. The look costs a subprocess, is taken once and written down, and says so rather than claiming a measurement it could not take. Encryption at rest is on, which exposed F-199: the preference was cleared on the first frame of every run that had no app lock yet, so it is held now until there is a lock to apply it to | **done** | - |
| 171 | **The tour is an overlay, and it sets the application up**: it was a card per tab that replaced the body of the window and was shown once. It is a walkthrough now, drawn over the window as a modal so the tab a stop describes is on screen while it describes it, and it can be asked for again from Settings under Interface at any time. The setup comes before the descriptions, because a passphrase is a decision and a tab is a paragraph: the app lock, encryption at rest, the decoy passphrase, whether this copy is installed or portable, and a walk through every heading in Settings, read from the menu's own list rather than written out again. It offers rather than acts where acting is a commitment, so a password is set here and installing this copy puts somebody in front of the Install tab instead. It adapts to what is already set: a stop with nothing left to offer is dropped before it starts rather than shown greyed out, and the app lock is not asked for again thirty seconds after the first-run card asked. What is stored is the list of stops shown, which is what carries the setup to the people who most need it: somebody who has had VeilVoice installed for a year has every tab key stored and none of the setup ones, so the next launch offers them the setup, once. Escape closes it and a stray click on the shade deliberately does not, and a passphrase typed into it is wiped on every way out. The decoy stop is written and gated off until roadmap item 173 gives it something to set | **done** | - |
| 172 | **Start again, properly**: a reset that puts this machine back to a new install. Settings, the walkthrough's memory, the policy the command line mandated, the mandate itself, the decoys, the vault index and the veiled files: all of it. **It works by exclusion**, which is the part that matters: it removes everything in the folder and keeps only what it was asked to keep, so a state file added in a later release is removed too rather than surviving a reset that said it had gone. `veilvoice_crypto::layout` is what puts a name on each thing so somebody can read what they are about to lose; it does not decide what goes, and anything it has never heard of is described as one of the files VeilVoice writes and removed with the rest. Looking and removing are separate calls: the plan reports every thing with its size, how much there is altogether, and whether any of it is irreplaceable, and nothing is touched until somebody has seen it. Where it is irreplaceable the word RESET has to be typed, in the window and at a terminal alike, and `--yes` is deliberately not accepted in its place; `--confirm RESET` carries the word for a machine with no terminal. **With an option to keep the keys**, which is the default because it is the safer of the two: the app lock stays exactly as it is, so somebody resetting a misconfigured interface can still open the recordings they kept. The vaults go either way, because that is what starting again means. Both halves run on a worker, since counting a vault and unlinking one both walk the disk. Two honest limits are stated rather than papered over: it deletes rather than overwrites, for the reason `shred` gives about flash storage, and an administrator's copy of the lock under `/etc` is named in the plan as something this cannot reach, because left behind it restores the app lock by itself | **done** | - |
| 173 | **The decoy passphrase, configurable, and decoys that stay convincing**: `veilvoice decoy` explains what a decoy is and cannot set one. Setting, changing and removing it from both the command line and the window, with the same account of what it is worth printed either way. And the decoy vaults stop being static: they track the real vault's shape as it grows, so a folder does not show one busy vault and several that stopped changing months ago, a startup check says whether they still look right, and decoys the reader made themselves can be removed in one action | **planned** | 9 |
| 174 | **Stealth mode, off by default and modular**: a toggle that takes VeilVoice's name and mark out of the window, out of the About tab, off the lock screen and out of the command line's own output, and strips the icon from the executables so a file listing does not announce it either. Three switches rather than one, for the window, for the command line, or both, because somebody may want a plain terminal tool and a normal-looking window or the reverse. The name comes back on unlock, with the app lock's own passphrase. **It is off unless somebody turns it on**, it is in Settings where a reader can find it, the tour covers it, and the limits are stated plainly: this changes what a person glancing at your screen sees, and nothing at all about what a program reading your disk sees | **planned** | 11 |
| 175 | **Export from the Browser, the way a recorder does it**: a thumbnail for every video in the list, and an export that asks the questions a recording tool asks: audio, video, or both; a container and a codec; a quality, from a lossless master down to something that fits in a message; and, for the video, the whole look. Typeface, a colour that can be a gradient, how strongly the wave answers the sound, how many seconds of it are shown at once and how quickly it settles. Templates for every theme the application already has and several more chosen because they look right in motion, and defaults that are high quality and smooth without anybody opening the advanced half. **The audio out is lossless whatever the video is**, because the recording is the point and the picture is a carrier. **The library half is in**: `veilvoice_video::export` asks the three questions and refuses a combination `ffmpeg` would refuse, naming one that works; `veilvoice_video::motion` draws the moving wave from a timeline of levels settled once along the whole recording, so it settles the same way at any frame rate, with sixteen templates (one per theme and seven more) and a thumbnail drawn with the same look. Every combination it offers was encoded with a real `ffmpeg` and the audio decoded back bit for bit from MP4, MKV and MOV. WebM is not offered, because it carries no lossless audio. **The Browser half is in**: every recording in the list has a small picture drawn on a worker that holds the vault weakly, so shutting it stops them, and never written anywhere. **export** opens the form under a recording, with the advanced half behind one chip, and a combination that would be refused is named with the button withheld. The render loads the recording, lets the vault go and pipes frames it draws itself into `ffmpeg`, so the bar counts real frames; sound alone says why it has none. Nothing is written over, and a failed render leaves no half file. The black-picture MP4 the Browser used to offer is gone: it is one of the files the form makes, with a picture | **done** | 12 |
| 176 | **Locked by default, and a key pair made for you**: the autolock is off until somebody finds it, and the hybrid post-quantum key pair that makes sealing a recording to somebody else possible is a command line away. Both become the offered default in the window: the lock on with a sensible delay, and `keygen` run for the reader, on a worker with a loading indicator, if they say yes in the tour. Nothing is generated behind their back, and what a key pair is for is said in one sentence before it is made | **planned** | 5 |
| 177 | **The real window, running on the website**: the demonstration is ten screenshots and a caption each. egui runs in a browser, so the same source compiles to WebAssembly and `veilvoice-gui` runs on the page, drawn by the same code as the desktop application and therefore identical to it: every tab, every menu and submenu, the themes, the settings, the walkthrough and the app lock, which locks and unlocks with a passphrase the visitor sets for the session. **It opens as an overlay** over the page the visitor was reading, closes back to the same place, and works on a phone. **It veils nothing, and says so inside the window itself**: the voice engine is left out of the browser build, and a button that would process a recording says in place that this is a demonstration, rather than pretending to. Everything else that touches the machine is absent rather than faked as well: no microphone, no files, no keys kept past the tab. Built by the release workflow from the same commit so it cannot show an older version than the one being offered, and checked in CI so it cannot go stale. **It is added to the screenshots, not put in their place**: the photographs of the window, the recorded terminal sessions and the SVG drawings all stay, and are retaken whenever the window changes, for the no-JavaScript edition and for anybody who would rather look than run something. It sits on the website first, beside the screenshots and the terminal of **190**, with a link from the README, since GitHub will not run a script | **planned** | 18 |
| 190 | **The command line, running on the website**: `veilvoice` in a terminal that opens as an overlay, like the window of **177**, and that a visitor types into. **It opens in the site's own look**: the theme the website is showing, including one the visitor picked instead of Tokyo Night, and a coding font, JetBrains Mono, rather than whatever monospace the page uses. **An orange retro mode is one switch away**: a CRT screen with a solid block cursor and a prompt like an early Unix machine, with the commands unchanged. Its settings panel changes the theme, the font and the font size, remembered in that browser only, and lists every keyboard shortcut in a legend. **It behaves like a small Unix shell**: it opens in a home folder of its own with a few sample recordings in it, and `cd`, `ls`, `pwd`, `cat`, `clear`, `help` and command history work as they do at a real prompt. **The VeilVoice programs are on its path and answer exactly as the real ones do**, because their help, their option parsing and their messages are the same Rust compiled to WebAssembly from the release commit, and `veilvoice-gui` opens the window of **177**. **It helps the way an editor does**: Tab completes a command, a subcommand or a flag; the rest of the most likely command is shown faintly ahead of the cursor; and typing a dash opens a list of the flags that apply there, each with its one-line description from the program's own help. All of it animated briefly and quietly, never in the way of typing. As with the window, nothing is veiled and nothing leaves the tab: a command that would process audio explains that it does that on your own machine. **It is added to the recorded sessions, not put in their place**: those stay as the record of what the real binaries printed, and are re-recorded when the commands change. Built and checked with **177**, from the same commit | **planned** | 12 |
| 178 | **The wiki is the whole manual, and the two copies are one**: the wiki was the documents converted, which makes a wiki out of what happened to have been written rather than out of what a reader needs. Three pages were missing and are now written. `docs/START_HERE.md` is the first half hour for somebody who has just downloaded a release and has not run it: check the download before running it, which way round the three ways of checking actually work, what happens on a first launch, a first veiled recording, and the two limits that catch people out. `docs/GUARD.md` is what VeilVoice records about its own files, what sealed and unsealed records are each worth, and what a report of a change is and is not evidence of. `docs/UPDATING.md` had no equivalent anywhere: why nothing checks unless a button is pressed, what the answer is worth, the four steps of an update, and why the change report afterwards is the update rather than a tamper. All three are single sources published to both the wiki and the website by the generators that already did that. **And the coverage is checked rather than intended**: a document in `docs/` or at the root that no wiki page carries fails a build, and so does one naming a group the landing page has no heading for. Both failures used to be silent, and a silently missing page is indistinguishable from a page nobody wrote | **done** | - |
| 179 | **An updater that does the update**: the check reported a version and stopped, which left the reader to download, verify and replace by hand. `veilvoice update` fetches the archive published for this platform along with `SHA256SUMS`, `SHA256SUMS.asc` and `CONTENTS.sha256`; verifies the signature against the key compiled into the copy already running, then the archive, then the contents list, then **every file inside the archive**, hashed where it lies without unpacking anything; opens it only then, with the system's own `tar`, and hashes what came out against the same signed list, because an extractor is a program too; and replaces the binaries beside the running copy, old one moved aside first and moved back if the write fails, so at no point is there no program there. All of the checking is `veilvoice-verify`'s existing code rather than a second implementation of it, which is why roadmap item 164 had to land first. It updates **the copy you are running**, not an installation it has guessed at, because portable is an ordinary way to use VeilVoice. The objection the old module stated, that an update checker which can install its own answer can be made to install somebody else's, is answered rather than dropped: the answer it installs has to carry a signature made by a key that is already inside the binary asking, and nothing still runs unless somebody asks it to. **The integrity record is handled honestly across an update**: a new installation's files are new, so the old record reported every one of them as changed, every time, which is how people learn to dismiss the one alarm that matters. The record is re-taken as part of the update, after the signature has been checked and not before, and written unsealed unless the reader is there to seal it. With an app lock set the passphrase is **required** and asked for before anything is downloaded, because an update that went ahead without it would leave new files under a sealed record of the old ones, which at the next unlock is indistinguishable from tampering. The platform labels the download URL is built from live in the release workflow as well as in Rust, so `tools/audit/release_targets.py` fails a build on drift either way: a platform told nothing is offered for it, or a build asking for an archive that has never existed | **done** | - |
| 180 | **Release notes for a reader, with the technical half a click away**: a release opens with the files, by platform and with the name of each, then how to check them before running them, then a plain list of what is new and what was fixed. Everything else, the reproducibility result per platform, the audit findings, the dependency changes and the measurements, moves to `TECHNICAL.md`, published beside the archives and folded into the notes as well so nobody downloads a file to read a paragraph. Where the split falls is **declared** in `CHANGELOG.md`, by a heading reading exactly `### Technical detail`, rather than guessed from what a section's title sounds like. The website's releases page makes the same split from the same function, so the two places a reader can read one release cannot disagree about its shape. The notes themselves stopped being a hundred and twenty lines of shell inside the release workflow and became `tools/release/notes.py`, which CI runs against the newest entry on every push: a release's notes used to be seen for the first time at the moment of publishing, which is how v0.1.21 went out with none at all. `TECHNICAL.md` is staged before `SHA256SUMS` is computed, so the signature covers it | **done** | - |
| 181 | **Titles look like titles**: the headings in Settings are the words `appearance`, `motion`, `interface`, `security` and `storage`, in lower case, in a menu where every other label is capitalised. They are titles and are written as ones The heading and the deep-link name are now two fields rather than one. They were the same string doing both jobs, so capitalising what a reader sees would have renamed `--settings-page appearance`, renamed the capture file and moved the address the website publishes that picture at, none of which is what was asked for. The key stays lower case and a test asserts it is the heading lowercased, so the two are checked against each other rather than left to agree by habit | **done** | - |
| 182 | **The wiki actually publishes, and `dev` finds out before `main` does**: the `wiki` workflow had failed on all seven runs it had ever had, every one of them on `main`, six seconds in, and its own error message was right about why: a GitHub wiki is a git repository at `<repo>.wiki.git` that is not created by enabling the wiki in Settings, only by saving a first page through the web interface. So none of the generated pages in `wiki/` had ever reached the place a reader looks, and the website's copy, written by a different tool in a different workflow, is what readers have had instead. The missing repository was one of two faults and the smaller one. The workflow ran on `main` alone, where the only pushes are release merges, while every wiki change is pushed to `dev`, so it produced no result for any of them and a branch with no result beside it reads exactly like a branch that passed. It is two jobs now: `check` runs on both branches and on pull requests and asserts what publishing needs before publishing is the thing that finds out, and `publish` still runs from `main` alone, which was always right, because what is published describes what has been released. `publish` also tries to create the wiki repository itself before telling a person to, and names the one-time step if GitHub refuses. `tools/docs/wiki.py` gained a check that `wiki/` holds only what a flat wiki can take, since the copy was `cp wiki/*.md` and a page written into a subdirectory would have been left behind in silence. F-199 | **done** | - |
| 183 | **A picture of what changed, published with every release**: a release was described in words in two places and the only image either carried was the project's banner, which is the same picture for every version and says nothing about this one, so every link to a release posted anywhere showed the same card. A card per release now: the version and the changes that release led with, drawn by `tools/release/card.py` in the site's own palette, with the same hand-drawn pixel font and the same PNG writer the banner and the mark already use, so this adds no dependency. **The words are not a second copy of the notes**: they are read out of `CHANGELOG.md` by the same functions `tools/site/releases.py` uses to build the page, and the two entries that use bold for a label rather than for a change are named with the reason rather than caught by a rule about length, because any rule short enough to catch `**In short**` also catches a real heading. An entry with no headline changes at all falls back to the sentence the releases page already shows beside that version. **No date**, deliberately: `CHANGELOG.md` carries none and neither does the site, so there is nothing in the tree to draw and a date from the clock would differ between a build and its check. Shown at the top of each release's entry on the website, and at the top of the notes on GitHub, addressed at that release's own tag so it cannot start showing a later card. Checked as every other generated thing is, in `tools/verify.py` and in CI: a card that does not match what `CHANGELOG.md` says fails a build, and a card left behind by an entry that has gone is removed rather than kept, because a picture of the wrong release is worse than none | **done** | - |
| 184 | **Found without being asked**: three places in the window answer the question "what is on this machine?" and two of them answer it only once a button has been pressed. The Verify tab no longer waits: it starts the look itself, on a thread, and says it is looking rather than that nothing has been looked for. The companion probe in Setup and the encrypted-volume scan in Storage still do, so somebody who has ffmpeg installed is told it is missing until they find a small grey button, and a mounted Cryptomator volume is absent from a list that looks complete. Both take the shape the Verify tab now has: started when the tab is first shown, off the paint thread, and re-run when the window has reason to think the answer has changed rather than on a timer. "Look again" stays, because somebody who has just installed something should not have to wait to be noticed. It sits after roadmap items 167 and 169 because the worker and the indicator are theirs, and doing it first would be writing both a third time | **planned** | 4 |
| 185 | **The recordings are watched too, and the check happens at unlock**: `veilvoice-guard` inside the window watches the program and the app lock, which is roadmap item 75 and is what tells somebody their copy of VeilVoice has been altered. It says nothing about the vault, so a veiled recording replaced, truncated or deleted while the machine was somebody else's for an afternoon is noticed by nothing at all. The vault's files join the record, and the check runs where it can mean something rather than at launch: after the app lock is satisfied and the vault is open, because only then can a changed file be named as a recording instead of as a hash that moved. The honest limits are the ones `docs/GUARD.md` already states, plus the one this adds: VeilVoice writes to the vault itself, so the record is re-taken as part of every write it makes, and a change it cannot account for is the only kind worth reporting. It belongs beside roadmap item 173 rather than after it: the decoys' startup check and this are the same walk over the same folder, and building them apart means walking it twice | **planned** | 6 |
| 186 | **A version is cut by the repository, not by remembering how**: `ci.yml` tested every push and `release.yml` built every tag, and between them sat a paragraph of `docs/CONTRIBUTING.md` performed by hand: check the version, check the notes, check the items are done, check the audit round happened, merge, tag, dispatch. The one clause with machinery behind it, the refusal to publish a release with no `CHANGELOG.md` section, fired in the last step of the last job, after twelve build jobs and after `main` had already moved. A `promote` workflow inverts that order: everything askable is asked first, from a fresh checkout rather than from a working tree, and `main` moves only once all of it has passed. `tools/release/readiness.py` is the six-clause half of it and runs anywhere, so a laptop can answer what a release is still waiting on. Starting it stays a person's decision, because a version is cut when a group is finished and audited rather than on a date; everything after that decision is not. The same reading found the two checks `tools/verify.py` makes that no CI job ran, both of them needing a compiled program, which is how a recorded session disagreed with its program for two commits with the whole matrix green. F-207 and F-208 | **done** | - |
| 187 | **Ten buttons in the window are sized by the spaces in their labels**: F-196 established that two literal spaces at each end of a label are not a width but two glyphs of whatever font the reader has, and F-257 found the rule guarded over one string in one function while twelve buttons were written that way. Two are repaired, in `security.rs` and `decoys.rs`, and the remaining ten are in `app.rs` and `studio.rs`, which are being rewritten for roadmap item 167. Each is one line: drop the padding and take the width from `layout::emphasised_width`, or from `layout::choice_width` where the button is one of a row of answers. `no_button_is_sized_with_literal_spaces` lists the ten and fails both when an eleventh appears and when a listed one is repaired and left on the list, so this item is finished when that list is empty and the list and its paragraph go with it. It sits after 167 because the files are being restructured and ten one-line edits dropped into that cost more than they buy. F-257 | **planned** | 1 |
| 107 | **VeilVoice on a phone**: an Android package a person installs without developer tools, signed, published beside the desktop archives and verifiable the same way. Roadmap item 52 established that the code compiles for Android; what is missing is the NDK in the release build, a capture path that uses the platform's own audio rather than ALSA, a window that works at a phone's size, and a signing key that does not require a legal identity, all four set out in *VeilVoice on a phone* above along with why iOS is a separate question. It sits last because it is worth more once there is a Studio to put on the phone, and because none of the desktop work is waiting on it | **planned** | 10 |


## Calls, and sharing them

Asked for on 9 October 2026: record a phone call, iPhone or Android, with each
person on it veiled or left as they are and recorded or not, set up the way
group mode sets up speakers, all of it behind the app lock; and share the
recording peer to peer, end-to-end encrypted, with an optional password.

What was found before anything was built, so the items below promise only what
can be delivered. Plugging a phone into a computer does not give the computer
the call. Android has refused call audio to ordinary apps since Android 9 and
dropped its USB audio accessory mode in Android 8, and iOS has never offered
call audio to an app at all. What does work is the call running through the
computer: Phone Link on Windows takes calls from Android and from an iPhone,
a Mac takes calls from an iPhone, Linux can act as a Bluetooth hands-free
headset, and any calling program on the desktop is already there. In every one
of those, the other side comes out of the computer's speakers and you go into
its microphone, and `cpal` 0.18, which VeilVoice already uses, can record the
computer's own output on Windows, on macOS from 14.6 and on Linux through
PipeWire. So the two sides arrive as two separate tracks, which is what makes a
choice per person exact rather than a guess. A headset splitter cable from the
phone into an audio interface gives the same two tracks for any phone, and the
call recorders built into iOS 18.1 and some Android diallers give one mixed
track that VeilVoice can already import.

A link that opens anywhere on the internet and fetches the file straight from
your machine is not possible without somebody else's server: two computers
behind home routers cannot find each other unaided, so WebRTC needs a server
to introduce them and often another to relay the data. Either one breaks
*Offline by construction*, so the sharing item offers what keeps that promise.

Three choices went to the maintainer. The first is made: all three routes, in
the order the call is most useful in, so the two-track recorder first, then
the splitter cable, then the import. How consent to recording is handled and
how a recording is shared are still open, and the rows are rewritten to the
answer when it comes.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 188 | **Recording a phone call, one track per side**: the call runs through the computer (Phone Link, an iPhone call on a Mac, Bluetooth hands-free on Linux, or a calling program), and VeilVoice records you from the microphone and the other side from the computer's own output, as separate tracks. Each person is a speaker in the sense group mode means, with a name and a colour, and each can be veiled or left as they are, and recorded or not recorded at all; a person who is not recorded is never written anywhere. Everybody starts veiled and recorded. Several people on the far end arrive as one track and are told apart with the speaker plan conversation mode already uses. Built in this order: the recorder; then a guide to the splitter cable, which is the same recorder pointed at an audio interface and works for any phone and any call; then an import view, where a call the phone recorded itself is brought in and its people are marked by hand. The recording goes only into the encrypted vault, the view needs an app lock and asks for one when there is none, and it locks with the rest of the window. A notice the first time it is switched on says that the law on recording calls differs by country and by state | **next** | 8 |
| 189 | **Sharing a call, end-to-end encrypted**: a recording written for one recipient, encrypted under an optional password or sealed to their public key with the hybrid scheme `veilvoice keygen` already makes, alongside a single page that opens it in any browser with no network. It is carried however the reader likes: a messenger, an email, a USB stick. A link that works on the same network only, served once and then closed, is the peer-to-peer variant, and is the first listening socket this project would have, so it is off unless asked for. A link across the internet is not offered, for the reason above | **planned** | 6 |


## The roadmap and the releases, as things to explore

Asked for on 30 October 2026, with the two demonstrations above. The roadmap
page is a long table and a scrolling picture, and the history of the releases
is a list of version headings. Both are worth being able to look around in.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 191 | **The roadmap you can search**: the scrolling picture of what is done stays as the preview, and opening it brings the whole roadmap up as an overlay. Every item is in it, searchable by number, word or status as you type, filterable by status, and each result opens the item itself with its link. It is generated from this file, like the page and the picture, so the three cannot disagree, and it works with a keyboard alone and on a phone | **planned** | 4 |
| 192 | **Every release on one line, left to right**: a full-screen overlay that draws the project's history as a timeline across the screen, one mark per release, and animates what each one brought onto it as it is reached: features added, fixes, and security fixes in their own colour by severity, critical, high, medium and low. A legend names every colour and shape. It is generated from `CHANGELOG.md` and `docs/AUDIT.md`, so a release cannot appear on it with a different story than its notes tell. The audit does not give every finding a severity today, so each security finding gets one, written once beside its number and checked by the build so none is left out. The motion stops for anybody who has asked their system for reduced motion | **planned** | 5 |

## Installing it the way your system already installs things

Asked for in October 2026: Windows installers alongside the portable zip, the
Microsoft Store and winget, an AppImage and an RPM, and later a way for anybody
on Linux or a BSD to add this project's own repository to the package manager
they already use, so VeilVoice updates with everything else.

Every one of these is built in CI from source with open tools, lands in the
signed `SHA256SUMS` like every other download, and installs the same two
programs the zip carries, so `veilvoice verify machine` checks an installed copy
against the release whichever way it came. The Store and winget are a
convenience, never a requirement: the zip and the install scripts keep working
exactly as they do.

| # | Item | Status | Estimate |
|---:|---|---|---|
| 193 | **Two Windows installers**: MSIs built with WiX 5, an open-source toolchain, one for the person installing it with no administrator prompt and one for everybody on the computer. Each program is its own box in the installer, the desktop application and the command line, both ticked by default so either can be left out; the command line puts its folder on `PATH` as a further box that is ticked by default and can be cleared, and take it off `PATH` again on uninstall. `packages.yml` installs each on a Windows runner, runs both programs, checks `PATH` was added and removed, installs again with each program left out in turn, and uninstalls. The installer is not code-signed, which the release notes and `docs/PACKAGING.md` say plainly: its hash is in the signed list, and the Store copy is the one Microsoft signs | **next** | 2 |
| 194 | **VeilVoice in the Microsoft Store**: an MSIX built from the same two programs, with `veilvoice` reachable from any terminal through an app execution alias, signed by Microsoft at no cost when it is certified, and updated by the Store. The package, its tiles and the listing text are ready; the Store needs the developer account and the reserved name, which are tilas01's to create | **blocked** | 1 |
| 195 | **winget**: `winget install` by the Store ID once the listing is live, which installs the same Microsoft-signed package and updates through the Store, and a community manifest for the per-user MSI for machines without the Store, written from the signed `SHA256SUMS` by `tools/package/winget.py` | **blocked** | 1 |
| 196 | **New releases reach the Store and winget by themselves**: a workflow after each release that submits the new package through the Partner Center submission API and opens the winget pull request with komac, each switched on by secrets tilas01 creates, and doing nothing until they exist | **planned** | 2 |
| 197 | **An AppImage and an RPM**: the AppImage built on the oldest supported Ubuntu so it runs on every distribution from that age onwards, starting the window by default and the command line as `veilvoice`; the RPM built by `rpmbuild` in Fedora from a source tarball, checked with `rpmlint`, installed and run | **next** | 1 |
| 198 | **Add this project's repository to your package manager**: a signed repository that apt, dnf, zypper, pacman, xbps, apk, Portage and the BSDs' `pkg` can each be pointed at once, after which VeilVoice updates whenever everything else does, as a binary or built from source, for every architecture the release builds. A separate AUR package for those who want one, with pacman's own repository offered first because some Arch users will not use the AUR at all. A tutorial per package manager on the website, the wiki and the README, each one tried on a clean machine before it is published. Parked until tilas01 starts it | **planned** | 10 |
| 199 | **Phone apps, each in a repository of its own**: an iPhone app in Swift, published as an IPA, and the Android app of roadmap item 107, linked from this repository. At least five releases away, and started only when tilas01 says when and how, including whether they live here instead | **blocked** | - |
| 200 | **Scoop and Chocolatey**: a Scoop bucket of this project's own that installs the portable zip and updates itself from the signed `SHA256SUMS`, and a Chocolatey package that installs the machine-wide MSI with the same choices as its boxes, through Chocolatey's moderation. Both prepared privately with a tutorial each, and each updated by the release workflow once tilas01 has created the bucket and the account | **planned** | 1 |
| 201 | **Homebrew for Intel and Apple Silicon Macs**: a tap of this project's own, `brew install tilas01/veilvoice/veilvoice`, building the tagged source on the Mac that installs it, with prebuilt bottles for both kinds of Mac made on GitHub's own runners, and homebrew-core once the project meets its bar. MacPorts after it | **planned** | 1 |
| 202 | **Signed AUR packages**: `veilvoice` built from the release tag, which makepkg refuses unless tilas01's key signed the tag; `veilvoice-bin`, the release tarball, checked against the signed `SHA256SUMS`; and `veilvoice-git`. Every AUR commit is signed with the same key, by the release workflow, so a release reaches the AUR without tilas01's computer | **planned** | 1 |
| 203 | **`veilvoice verify <link>`**: paste a release download link and the verifier fetches that file into a private temporary folder, checks its signature and hash, confirms from its first bytes which platform and kind of package it is, and on Windows asks Windows for the Authenticode verdict, then removes the folder. The link is read, never followed: only a release of this repository is accepted, and the address is rebuilt from the constants already compiled in, so the verifier still cannot be pointed at an arbitrary host | **planned** | 2 |

---

## The things that are not just work

Some of the roadmap items above depend on something other than effort, and
pretending otherwise would make this roadmap a wish list. They are named rather
than numbered, because a number changes whenever a row above it does -- which is
exactly what happened when the USB work was dropped from this list.

**Transcription: the decision has now been taken, and it is a narrow one.**
Roadmap item 43 was blocked because VeilVoice talks to no servers at all and CI
fails the build if a network client appears anywhere in the dependency graph,
one of the few claims a reader can check in ten seconds, and a large part of
why this project is worth trusting.

The decision is: **transcription may happen, and anything that leaves this
machine is the veiled audio, never the recording.** That is a smaller trade than
it first looks, because the veiled audio is the thing this project exists to
produce: the words are intact and the voiceprint is gone, so a provider given it
receives a transcribable recording of a voice that is not anybody's. Sending the
original would hand a biometric to a third party, and that is the thing being
refused rather than the transcription.

Three rules go with it, and they are what keep the front page true:

* **Off by default, and never a default.** No transcription happens unless it
  is switched on for that run.
* **The guarantee is kept in the dependency graph.** Nothing here adds an HTTP
  client to VeilVoice: a local model is reached by running the program the user
  already installed, and a provider is reached by shelling out to the system's
  own transfer tool, the same arrangement the release verifier has used for
  downloads since it existed. The CI job that fails on a network client stays
  exactly as it is.
* **The claim is reworded where it appears, not quietly kept.** "It talks to no
  servers. Ever." becomes true-with-a-named-exception the moment this ships, and
  the wording changes in the same commit as the code, not after it.

Not every provider accepts audio input, and that is not a small caveat: an API
that takes text and images does not take a WAV, whatever else it can do. Which
providers actually accept audio is a fact about somebody else's service that
this machine cannot check offline, so it is checked *from a machine that can*
before a line of it is written, the same rule that turned roadmap item 64 from
planned into blocked, one paragraph down, and saved a feature that would have
shipped unable to work.

**Detecting who is speaking: decided in principle, and then measured, and the
measurement moved it.**

The decision stands: VeilVoice ships no model, and uses software you already
have or nothing. What changed is *which* software, and it changed because the
promise a few paragraphs up, "that gets checked before anything is built
rather than discovered by a user", was kept.

`ollama` was the named candidate. It was checked on a machine that has it:

* **It is there and it is detectable.** Found at an absolute path, version
  0.32.5, with seven models installed. The companion-detection pattern works on
  it exactly as it does on Audacity.
* **None of it transcribes speech.** Every model on that machine is a text
  model. ollama's registry is language and vision models; speech-to-text is not
  what it hosts. Detecting ollama and offering "transcription" through it would
  have produced a feature that cannot work, on a machine where every check
  passed.
* **Running it is not free.** A single `ollama list` started a background
  server, opened a local UI port, started an update checker on an hourly timer,
  and made a network request to GitHub, all of it in the first two seconds,
  none of it asked for. For most programs that is unremarkable. For this one it
  means "VeilVoice can use ollama" would have to be read as "VeilVoice can
  start a background service that phones home on a timer", and that has to be
  said in those words or not offered.

So roadmap item 64 is **blocked**, on a question rather than on effort: local
speech-to-text means a Whisper-family program such as `whisper.cpp` or
`faster-whisper`, and speaker diarisation means a third thing again. Which of those to detect,
and whether starting any of them is acceptable given what was measured above,
is the maintainer's call. Roadmap item 43 is blocked behind the same question
for its local half.

The two honest paths that exist today, one microphone per person or a turn
list, remain, and remain the default. A machine with none of this installed
behaves exactly as it does now.

**Privileged mode and driver alerting cannot reach kernel level on Windows
or macOS.** Loading a
kernel driver on 64-bit Windows requires an EV code-signing certificate issued
to a verified legal entity and then Microsoft's attestation signing. macOS
requires an Apple Developer ID and an entitlement Apple grants case by case.
Both are identity checks, and this project is published under a pseudonym on
purpose. **The decision taken is to ship the administrator version**, which is
most of the protection and none of the pretence, and to say plainly that
kernel-level enforcement is unavailable on those two platforms and why. Linux
and OpenBSD have no such gate.

**"Builds for every operating system" will mean "builds for the one it is
running on".** Roadmap items 55 to 58. A build needs that platform's headers and
linker: `veilvoice-cli` cannot be compiled for Linux from this machine today
because `alsa-sys` needs ALSA's headers, and a macOS build needs Apple's SDK,
which Apple's licence does not allow to be redistributed or run elsewhere.
Every other crate cross-checks cleanly with `--target`, and that is a *type
check*, not a binary anyone should install.

So the honest shape is: the tool builds VeilVoice for the machine it is on, and
compares that against the published build **for that platform**. Three machines
give you three platforms verified, which is exactly how a reproducible-build
claim is normally checked, and it is a real answer rather than a pretended one.
Where a cross-target check *is* possible the tool will offer it and will label
it as what it is.

**Reproducibility is a property of the release, not of the checker.** Roadmap
item 56 can only report what it finds. If a build here and the published build
differ, that is a finding to publish, not a bug in the tool to paper over --
and the first version will print both hashes and the differing file names
rather than a verdict, because "not reproducible" has several causes and most
of them are boring.

**The one thing roadmap item 55 does not do is install the compiler.** It
reports the Rust toolchain like any other dependency, found or missing and with
the version, and points at rustup, which is how the Rust project ships it. It
does not run that installer. rustup downloads a compiler, writes to the home
directory and edits the shell profile, and all three belong to the person whose
machine it is rather than to a program acting for them. Every other dependency
on Linux is offered through the system package manager under the rule below.

**A dependency probe can be wrong in the direction that matters, and one was.**
The Windows linker check looked for `link` on `PATH` and reported whatever it
found. On the first machine it ran on that was Git for Windows'
`usr/bin/link.exe`, GNU coreutils' hardlink utility, which shares a name with
Microsoft's linker and has nothing to do with building Rust. It said the linker
was present; the build would then have failed. There is no honest probe for it,
because cargo finds MSVC through the registry rather than `PATH`, so it now says
it cannot tell and lets the build be the judge. Recorded as F-68.

**Roadmap items 48 and 63 are each half-built, and stay open until both halves
are.** Roadmap item 48's per-speaker seeding is done: every speaker gets its
own seed and its own destination, so there is nothing shared between them. What
is missing is the *randomised interval inside a range the user sets*, which is
roadmap item 28 and is still open. Roadmap item 63's levels are done and run in
the terminal during `veilvoice live`; the wave **per speaker** is not, because
it needs per-speaker capture, which live mode does not have. Rounding either of
these up to done would be the overstatement this project's second rule exists
to prevent.

**A reproducibility checker that always says no is worse than none.** Roadmap
item 56's first version ran `cargo build --release` and nothing else, so it
would have reported every user's build as differing from the published one, for
the dull reason this repository has documented since before the checker
existed: absolute paths are baked into panic messages and debug info, and
removing them is the build environment's job. Two builds of this tree in two
directories on this machine produced three differing binaries out of three,
measured. It now reproduces the release environment instead of approximating
it: the same `--remap-path-prefix` for source and `CARGO_HOME`, the same
`SOURCE_DATE_EPOCH` from the commit, the same per-linker flag, the same
explicit `--target`, and prints every one of them before building, because a
comparison whose settings are invisible cannot be checked by whoever reads the
result. A test compares the flags against `release.yml` itself, so changing one
and not the other fails the build. Recorded as F-70.

**Installing build dependencies means running somebody else's package manager.**
Roadmap item 58. That is the same trade the companion setup already makes and
it gets the same rule, which predates this roadmap: detect what is there, say
what each thing is and who ships it, and install only on an explicit yes --
never silently, never ticked by default. What it will not do is add a network
client to VeilVoice: it shells out to the tool the platform already has,
exactly as the verifier does for downloads today, so the guarantee that this
project's own dependency graph contains no HTTP client is unchanged.

**"Nothing" is a real verbosity level and needs the exit status to carry the
answer.** Roadmap item 60. A tool that prints nothing and returns zero on
failure is worse than a noisy one. Every operation gets a distinct non-zero
status, and they are documented, before the quiet mode exists.

**"Every engine" is a claim only one engine has been asked about.** Roadmap
item 53. The mobile half is done and was done by measurement: twelve pages at
five viewport widths, with and without scripts, and eight separate causes of
horizontal scrolling found and fixed -- a grid item's default minimum width, an
unshrinkable table of code names, a tooltip that pushed the front page sideways
while closed, two sections missing their gutters, and a note in the header that
only appears when scripts are off. None of them was visible from the source.

All of it was measured in Chromium, because that is the engine on this machine.
Firefox and WebKit have rendered none of it. The stylesheet has long carried
fallbacks written *for* those engines -- `-webkit-backdrop-filter` for Safari 17
and earlier, a solid colour before every `color-mix`, `:focus-visible` split
into its own rule -- and `tools/site-tests/css.test.js` (now in veilvoice-website) checks that each is
still there. That is reading the specification carefully; it is not the same as
having looked. The roadmap item stays open until something other than Chromium
has drawn the page.

**A seed cannot roll faster than a frame, and a frame is 5.3 ms.** The
request was for a rolling interval between 0.7 ms and 2.7 ms. The engine
analyses audio in frames of 1024 samples with 75 % overlap, so it produces one
set of modulation parameters every 256 samples -- 5.33 ms at 48 kHz. Rolling
the seed more often than that changes nothing, because there is nothing in
between to change. Making the frame short enough would mean a 128-point
transform, which is 375 Hz per bin: too coarse to find a formant, which is the
thing being moved. So the interval will be settable in milliseconds and
randomised inside the range asked for, it will be **quantised to whole frames**,
and the interface will report the interval that is actually in force rather
than the one that was typed. Rolling every single frame is what the whole
requested range comes to, and that is already the fastest this can honestly go.

**Video needs an encoder, and this project ships no codec.** A window of
waveform and circles is straightforward to draw; turning a few thousand frames
into a file somebody can play is not, and writing an H.264 encoder is not a
sensible thing for this project to do. The plan is to render the frames here
and produce the video through `ffmpeg` when it is present -- detected and
offered exactly as the other companions are, never bundled, never installed
without an explicit yes -- and to always write a self-contained animation that
needs nothing else installed, so the feature still produces something on a
machine without it. What will not happen is a silent dependency on a program
the user did not know they were running.

**Hiding VeilVoice's own window from a screen recorder needs `unsafe`.**
Roadmap item 34. Excluding a window from capture is `SetWindowDisplayAffinity`
on Windows, and the equivalents on macOS and under Wayland; all of them are
foreign-function calls, and every crate in this workspace carries
`#![forbid(unsafe_code)]`, which is on the front page and is one of the things
a reader can check in ten seconds. The trade is the maintainer's: a documented
`unsafe` shim in one file, or a window that can be recorded. **Until it is
made, the honest state is written where a user will read it**: VeilVoice does
not hide itself, `veilvoice capture` says so, and roadmap item 33 shipped
without pretending otherwise. Nothing about it is hard except the decision.

Worth noting that the same decision would not buy very much. A window
excluded from capture is still visible to a camera pointed at the screen, and
the thing VeilVoice protects, the recording, is a file rather than a picture of a
window.

**Roadmap item 39 ships the administrator version and reports the difference; it
does not acquire anything.** `veilvoice privilege` says what VeilVoice is
running with, what that level can and cannot see, and prints the command to run
it the other way. It never re-launches itself elevated, installs a service, or
asks for a password: those are changes to somebody's machine and they belong to
the person whose machine it is. A test names every subprocess the crate starts,
so "it only reports" stays true rather than staying a comment.

**The opt-in service is deliberately not shipped**, and the reason is written
where a reader will meet it: a service outlives the window it was started from,
starts itself at boot, and runs whether or not anybody is using the program,
somebody who tried VeilVoice once should not find it still running next month.
Leaving the window open is the honest form of continuous monitoring, because
then what it can see is exactly what it says it can see.

Two details found by measuring rather than reasoning. The Windows probe keys on
the well-known SID `S-1-5-32-544` rather than the group's **name**, which is
translated and would report every non-English machine as unprivileged. And the
"Group used for deny only" attribute, which is what an administrator account
looks like when it is *not* running elevated, is on the same 236-character line as the
SID, not the next one; a console wraps it so it looks like two rows, and
reading it that way would report every administrator account as elevated
whether or not it was. Verified on a machine in exactly that state.

**Who is talking is clear in everything VeilVoice writes, and the engine's
settings are not.** The page and the video carry each speaker's name and a
circle that lights on their turn, and the subtitles carry the names as typed.
What none of them carry is the destination voice's register, vocal tract or
frequencies. Those are shown in the application, where somebody choosing
between voices needs them, and a test renders a page and fails the build if any
of that vocabulary appears in it. It describes the *destination* rather than
the speaker, so it leaks nothing either way; it is simply noise to a viewer,
and it invites a reader to think the numbers say something about the people.

**In a live session, who is talking is a different question and an honest one
to refuse.** One microphone carries one signal, and telling two voices apart
inside it is diarisation, which is roadmap items 43 and 64 and is blocked for
the reason recorded there. The path that does work is one microphone per
person, which is roadmap item 63's other half.

**Roadmap item 63 is split in two, because one half shipped and the other cannot
start.** The maintainer confirmed the live output is what was wanted and that
showing it is right, so the levels are marked done under their own number and
the diarisation half is roadmap item 63b, which stays blocked for the reason
below. Carrying both under one number meant a finished feature reading as
blocked.

The *levels* are done and have been for some time:
`veilvoice live` draws them in the terminal and the desktop application draws
them beside the devices, both with peak-hold. The **wave per speaker** is a
different thing entirely: it needs the live input separated by who is talking,
which is diarisation, which is roadmap items 43 and 64 and is blocked for the
reason recorded there: real speaker separation means shipping a trained model,
and locked decision 5 says this project does not.

Leaving it marked *planned* would imply an estimate exists for work that cannot
start, which is the same overstatement in the other direction. What could be
built without diarisation, a wave per speaker in a *rendered* conversation
where the plan already says who speaks when, exists, and is what the video
output and the HTML player draw.

**Roadmap item 29 moves to blocked, because it is a decision rather than a
task.** One executable that opens a window when double-clicked and takes
subcommands when given them needs `AttachConsole` and `FreeConsole` on Windows:
a PE declares exactly one subsystem, so a console binary that opened a window
would flash a console every time, and a windowed one would send its output
nowhere when run from a terminal. Switching at run time is FFI, and every crate
here carries `#![forbid(unsafe_code)]`. Relaxing that for one convenience is
the maintainer's call and not something to slip in, so it waits for one.

**Roadmap items 81 to 85 are two encryption tools and one honest sentence about
what stacking them buys.**

The request is that VeilVoice notice an installed Cryptomator or VeraCrypt,
offer to put every exported file inside one, support VeraCrypt's hidden
volumes, guide the user by hand when it cannot manage the integration itself,
and say plainly that the disk underneath should be encrypted too. Each of those
is a separate roadmap item because each can be finished, shipped and judged on
its own, and because the first one being impossible on some platform must not
stop the last one being written.

*Detection is reading, never driving.* Roadmap item 81 finds what is installed
and what is currently mounted, and does nothing else. It does not launch either
program, does not ask either to mount or unlock anything, and never handles a
volume passphrase. VeilVoice already refuses to acquire privilege (roadmap item
39) and this is the same rule in a new place: mounting somebody's encrypted
volume is their act, taken in the tool they chose, not something a voice
de-identifier does on their behalf. A mounted Cryptomator vault and a mounted
VeraCrypt volume are both just directories by the time VeilVoice sees them,
which is exactly why this can be honest and small.

*Writing into one is a destination, not a mode.* Roadmap item 82 is a remembered
output directory with a label saying what kind of volume it is. The encryption
is entirely the other tool's, and calling it "VeilVoice encryption" would be
the overclaim this project refuses. What VeilVoice adds is that the export
lands there by default rather than in a Downloads folder somebody meant to
clear out.

*The hidden-volume question is the one that must not be guessed.* VeraCrypt's
hidden volumes exist so that a person under compulsion can hand over one
passphrase and reveal an outer volume. Writing to the outer volume of a
container that has a hidden one can destroy the hidden data, because the outer
filesystem does not know the hidden one is there. VeilVoice cannot tell the two
apart by looking, and no amount of cleverness will change that: it is the
design of the feature that they are indistinguishable. So roadmap item 83 asks,
once, before the first write, and stores the answer with the destination. It
never infers, never defaults to "probably fine", and refuses to write until it
has an answer. A tool that quietly guessed wrong here would destroy exactly the
data its user was most careful about.

*Roadmap item 84 exists because detection will fail.* Portable installs, custom
paths, a distribution that packages either tool somewhere unexpected, a
platform neither supports. The answer is not a silent fallback to writing
somewhere unencrypted: it is instructions, a directory the user picks by hand,
and a confirmation step that will not continue until they have said which
volume they mean and what kind it is. The failure mode to avoid is a user who
believes their exports are in a vault and finds them beside it.

*Roadmap item 85 is a sentence, and it is the most important one in the group.*
Cryptomator and VeraCrypt protect files at rest inside a container. They do not
protect the temporary files an operating system writes, the swap or hibernation
image the kernel writes, the thumbnails a file manager writes, or the recently-
opened list a desktop keeps. A veiled recording that lives inside a vault can
still have left traces outside it, and full-volume encryption is what covers
those: BitLocker on Windows, FileVault on macOS, LUKS or LUKS2 on Linux,
`softraid -C` on OpenBSD, GELI on FreeBSD.

So the honest framing, and the one the documentation and the application will
both use, is that this is **defence in depth and not a second lock on the same
door**: the volume protects the file, the disk protects everything the system
wrote about the file without being asked. Describing the pair as "dual layer
encryption" without that sentence would leave somebody thinking a vault alone
is enough, and it is not.

*What none of it changes*: VeilVoice's own `.veil` containers are already
encrypted with its own cryptography, and nothing here replaces or weakens that.
A veiled recording written into a Cryptomator vault is encrypted twice, by two
independent tools, and the useful property of that is not extra strength but
independence: a defect in one is not a defect in both.

**Roadmap items 87, 88, 89 and 93 turned out to be one thing: an interview,
start to finish, and most of it already existed.**

Roadmap item 89 asked for the interviewee to be veiled in post through the
group plan. `veilvoice conversation render` has done exactly that for several
releases: a voice per speaker, every voiceprint destroyed, subtitles and a
player beside it. Nothing needed building. What was missing was that nobody
could find it, which is roadmap item 93, and the two are answered by the same
page rather than by two.

So `USER_GUIDE.md` section 5.10 is the whole sequence in the order it happens:
take the sound out of the OBS recording, write a plan, check the plan, render
it, make a video of it. Each step names the one before it. A person who has
just finished recording an interview now has a path to follow instead of five
commands to discover separately.

*Roadmap items 87 and 88 are two ffmpeg commands, and the shape is the one this
project already settled on for video.* VeilVoice ships no codec and no demuxer,
for the reason `veilvoice-video` has always given, so both prepare the exact
command and run it when ffmpeg is there, print it when it is not, and never
offer to install anything.

The video is a synthesised black source rather than a rendered frame sequence,
so there is no temporary directory holding thousands of images and no wait
beyond the encode. That has one trap, held by a test: a synthesised colour
source never ends, so without `-shortest` ffmpeg encodes black until the disk
fills.

*Not verified on this machine.* Both commands are correct by construction and
tested against what they emit, and no video has been produced here, because
`ffmpeg` will not install in this environment. The no-ffmpeg path was exercised
and reports honestly. Somebody with ffmpeg should run both once before the next
release.

**Roadmap item 90 puts the GnuPG commands where the question is already being
asked.** The verify tab is where somebody is working out whether a download is
genuine, and the honest answer to that question includes "and here is how to
ask something other than me". The commands are copyable and they are not run:
this project checks signatures with a key compiled into itself, which is a
convenience with an obvious circularity, and a window that shelled out to `gpg`
and reported what it said would not have escaped it.

The body of the recipe moved into `veilvoice_verify::check`, which the portable verifier
and the window already share for the checking itself, so the two cannot drift
into printing different commands. A test holds that.

**Roadmap item 91 reports the archive and the extracted folder separately, and
that separation is the whole of the thinking.**

`auto` already found the release and checked the archive. What was asked for on
top is that it check what came out of the archive, and that GnuPG be available
for anybody who wants it.

The second is easy. The first has a limit that must not be papered over:
`SHA256SUMS` is signed and it covers **archives**. Nothing signs the contents of
a directory somebody unzipped last week, and nothing on disk records which
archive a folder was extracted from. So verifying `veilvoice-0.1.14-linux-x86_64.zip`
proves that archive is the signed one, and proves nothing whatever about the
folder beside it, which may predate the download or have been edited since.

Rolling both into one green result would tell somebody their installed copy is
verified when it is not, which is the most expensive kind of wrong this project
can be. The two are reported separately, the limit is stated in the output in
those words, and the one thing that resolves it is given: extract the archive
that was just checked, now, and use that.

What can honestly be said about the extracted folder is whether the programs are
there and whether the system will run them, and that is a real thing to get
wrong: an unpacking tool that drops the execute bit leaves somebody with files
that look right and will not start. A failed archive stops before any of this,
held by a test, because "the archive is bad, and here are the programs beside
it" reads as reassurance and there is none to give.

*GnuPG commands are printed, never run.* A verifier that shells out to `gpg` and
reports what it said has not escaped the circularity it exists to escape: the
thing running `gpg` is the binary under suspicion. `veilvoice-verify gnupg` is
its own subcommand rather than a footnote under `auto`, because somebody who
wants the independent answer should not have to be told the answer by this
binary first.

**Roadmap items 81 to 85 are built, and two things were learned in the
building.**

The first is that the hidden-volume question is worth more than the feature
around it. Everything else here is a remembered output directory; that question
is the only part where getting it wrong destroys data that cannot be recovered.
So it is not a checkbox: `Hidden` starts `Unanswered`, an unanswered
destination refuses to place a file, the outer volume of a declared pair is
refused outright, and a settings file edited into nonsense reads as unanswered
rather than as "fine". A job with an unanswered destination is **blocked**
rather than redirected back beside the source, because the silent fallback puts
a recording outside a vault while its owner believes it is inside one.

The second was found by writing it. The panel called `still_there`, a stat
syscall, once per frame, for an answer that changes when somebody unlocks a
volume. That is precisely what roadmap item 79 taught the draw path to refuse,
and it went straight into a new module where that guard test does not look. The
answer is cached at refresh now and a second guard test lives beside the panel.

Detection stayed read-only throughout, as roadmap item 39 requires, and a test
refuses `Command::new` in the shipped half of the module. Verified on this
machine end to end: a real binary on `PATH` is found, a mount table produces
the two volumes and none of the ordinary mounts, and a VeraCrypt volume is
refused until answered.

**Roadmap item 86 reverses a decision this project has documented and defended,
and it is written down that way rather than quietly.**

The request is that the app lock stop being only a password check and become a
key, so that every file VeilVoice veils is encrypted automatically without
anybody choosing a second passphrase.

**Built, and the construction is simpler than the one this paragraph first
proposed.** The plan was a third HKDF label producing a file key from the lock's
own derivation. That would have worked and it had a defect worth catching before
it shipped: a key tied to the lock file's salt means deleting the lock destroys
every recording sealed under it, and deleting the lock is the documented remedy
for forgetting the passphrase. So the recordings are sealed under the
*passphrase* instead, through the ordinary container path, with a fresh salt per
file. Nothing about opening them later depends on the lock existing, and
`veilvoice decrypt` opens them on any machine.

What has to be stated, because the current code states the opposite in as many
words, is the property that is being given up. `lock.rs` says today that the
lock *deliberately* does not derive a key that encrypts recordings, and
`USER_GUIDE.md` says to use two different passwords, both for one reason: if a
single passphrase did both, then opening the application would be the same act
as unsealing everything it had ever written. Somebody who is compelled to
unlock VeilVoice in front of another person currently reveals the session; with
roadmap item 86 they reveal the archive as well.

So this is a genuine trade, not a free improvement, and it goes in with three
things attached or it does not go in:

- **The container passphrase stays.** App-lock sealing is a third choice beside
  *passphrase* and *public key*, not a replacement for either. A user who chose
  a separate recording passphrase keeps it.
- **It is opt-in, and the interface says what it costs**, in the same place and
  the same plain words the app lock already uses to say what it is worth. It is
  offered only where a lock exists, because there is nothing to seal with
  otherwise.
- **Losing the app-lock passphrase then loses the files.** Without it,
  forgetting the passphrase costs a session and the fix is deleting the lock.
  With it, deleting the lock does not help, and there is no recovery. Said in
  the interface and in `USER_GUIDE.md` section 5.4 before it can be switched
  on, rather than discovered afterwards.

One thing fell out of building it that the plan had not anticipated. The
passphrase has to be kept for the session to seal with, and keeping it is a
real cost, so it is kept *only when the mode is already chosen*: a user who has
not asked for this keeps the previous behaviour exactly, where the passphrase
is wiped the instant it has been checked. A test holds that, because the lazy
version of this change is one line and holds the passphrase for everybody.

**Roadmap item 80 is the work a roadmap item does not describe, and it
found a defect.** Every roadmap item above being finished is not the same as a
tree being ready to release, and the difference is the list `docs/AUDIT.md`
keeps under "Still open": things nobody had run rather than things nobody had
written.

Four of them were runnable and were run. The RPM builds, which turns a spec
file from a draft into a package and proves the one thing a parse cannot, that
`%files` and `%install` agree. `lintian` reports no errors over the Debian
packages, and the three warnings it did have are fixed rather than recorded.
The 32-bit targets were re-run over the new lock, vault and integrity code,
which had never run anywhere but x86-64. The parser campaign ran over all six
targets rather than one, at twice the length, and now starts from a committed
seed corpus for the two that would otherwise spend their budget rediscovering
a magic string.

The defect came out of the last of those, and not from a crash. The campaign
reported a slow unit, which is the least interesting thing it can report, since
a deliberately slow key derivation taking a second is what a deliberately slow
key derivation is for. Reading the cost out of it and asking which callers
reach that path without a person choosing the file produced F-92: two more
places using the ceiling meant for a file somebody was sent, one of which this
cycle had itself made automatic.

**Roadmap item 75 seals the record with the only secret the program ever has,
and that decides when it can run.** Sealing needs a passphrase, and a window
that has just opened has none. The app-lock passphrase is the one secret this
program is ever given, so that is what the record is sealed with, and the
unlock is therefore when the check runs. With no app lock set there is nothing
to seal with, so the record is written in the clear and the tab says so in
those words. Sealing it under a key kept beside it would have looked like the
sealed case and been worth nothing, which is the failure this project keeps
refusing.

*Taken at first launch rather than at install*, and that is a correction rather
than a shortcut. Installing a package runs as an administrator; the record
belongs to the user account that will run the program, and lives in that
account's configuration directory. A postinstall hook would have written a
record into the administrator's directory describing a check nobody performs.
There is no per-user moment during a package install, so the first launch is
that moment.

**Roadmap item 78 was already built and was not findable, which is a different
fault.** Every one of the website's nine palettes has been in the application
since roadmap item 26, with the swatches and the contrast measured rather than
assumed, and the picker was on a page inside Settings. Somebody looks there
only if they already believe there is something to find. The website puts its
picker in the header of every page; so does this now, and Settings keeps the
fuller panel. Nothing was added to the engine and one control was moved into
sight.

**Roadmap item 79 is done as far as a machine with no screen can take it.** The
draw path was read for the calls that wait, and there are none: everything that
can block already runs on its own thread and reports back through a channel,
which a test now holds rather than a comment. The repaint cadence was one
number, 50 ms, for a live session and a download alike, and twenty frames a
second is fine for a progress line and is not fine for a meter following a
voice: at that rate it steps rather than sweeps, and a window whose only moving
part is stepping reads as one that is struggling. A live session asks for 16 ms
now and everything else keeps 50.

*Compilation was asked about and was already at the ceiling.* The release
profile builds at `opt-level = 3` with fat link-time optimisation, one codegen
unit, `panic = "abort"` and the symbols stripped, which is every setting that
makes a difference. The one thing deliberately not set is `target-cpu=native`,
and `.cargo/config.toml` says why: it would produce a binary that runs on the
machine that built it and crashes on an older one, and it would break the
reproducible builds this project publishes. So there was nothing to change here
and the honest report is that there was nothing to change, not a commit that
moved a number.

*The draw path was read for per-frame filesystem calls and has none.* An
`exists()` or an `is_file()` in a frame is a stat syscall sixty times a second
for an answer that changed when a file was dropped, and it is the shape of
stutter that only appears on a network share or a drive that has spun down.
There were none to remove. The guard test now refuses them along with the calls
it already refused, so this stays true rather than being true today.

What is *not* claimed is that this fixes anything anybody has reported. The
machine this was written on has no display and cannot measure a frame. So the
About tab shows the frame time, smoothed, because a number from the person with
the problem is worth more than a change made blind, and 16 ms and 120 ms are
different problems with different causes. Flicker in particular has causes this
machine cannot reach: a compositor, a driver, a scaling factor. The window
clear colour was checked against the panel fill, which is the one flicker cause
that lives in this code, and they already match.

**Roadmap items 74 to 79, and the two places they meet a rule this project
already has.**

*Storing the lock where only an administrator can write it* is worth having and
it runs into roadmap item 39's decision, which is that VeilVoice **never
acquires privilege**: it does not re-launch itself elevated, install a service,
or ask for a password, because those are changes to somebody's machine and they
belong to the person whose machine it is. The shape that keeps both, and the
shape that shipped: the *second* copy goes to an administrator-owned directory
when VeilVoice is already running with enough privilege to make one, and stays
in the user's own directory when it is not. Putting the *first* copy there
would have broken the rate limit, because an unelevated run has to be able to
write down a failed attempt. The test for privilege is the attempt itself,
which avoids a platform call in each case and asks the only question that
matters. On Windows the equivalent needs an access-control list this project
does not link the API to set, so there the second copy is a second copy and is
described as one.

*The authentication tag is the part of roadmap item 76 that is not obscurity,
and it is smaller than it sounds.* One Argon2id run is split by HKDF into the
verifier that goes on disk and a tag key that never does, so an edit made by
somebody without the passphrase cannot be made to look authentic. That catches
the swapped password and the weakened cost. It does not catch deletion, which
is what the second copy answers, and it does not catch a lock replaced
wholesale with the attacker's own, which nothing here answers. The
failed-attempt counter had to be left outside the tag entirely: it is written
at the one moment the tag key does not exist, so covering it would have meant
reporting every honest typo as tampering. The rate limit is therefore exactly
as editable as it was before, and the documentation says so in as many words.

*Hiding the file's name and contents* is obscurity, and obscurity is not a
security property. Randomising where the lock lives and what it looks like
raises the cost for somebody poking around and stops nothing that a determined
local attacker with a debugger will do. The names come from an index file at a
fixed, obvious path, because something has to be findable or the program could
never open its own lock again, so anybody who reads that index recomputes both
names at once. It is worth doing for the first case and it must not be
described as protection against the second. Roadmap item 77 is that sentence,
written where a user reads it, and roadmap item 74 is the decision that the
*lock screen* is not the place for it: telling somebody standing at a locked
window what the lock cannot do is helping the one person who should not be
told. The interference report follows the same rule and is drawn on the
security tab, not on the lock screen, because telling whoever is holding the
machine that their edit was noticed tells them to try a different one.

**Roadmap item 71 is an animation rather than an encoded file, and that is a
decision.** A video was asked for and a video is the right shape for it:
something to watch rather than a picture with a long dead pause in it. What it
is not is a reason to put an H.264 file in this repository. This project ships
no codec and does not bundle `ffmpeg`, and the rule already settled for video
output applies here too: render here, and always produce something that needs
nothing else installed. An encoded file would also be a committed binary whose
bytes depend on which build of which encoder made it, so it could not be
regenerated and compared the way every other picture here is. The result plays
in any browser with no plugin and no download, weighs a few kilobytes, takes
the reader's colour scheme, and is generated from this file so it cannot show a
roadmap item as finished that is not. The command to turn it into a file is
printed under it for anybody who wants one.

**Roadmap items 67 to 73 are one request in seven parts, and the order
matters.** The demonstration and the questions page come first because they are
what somebody meets before they have installed anything, and the roadmap page
and its video come next because "what is finished" is a question this project
keeps being asked and keeps answering in a file only a developer reads. The
pictures and the animation follow, because they are polish on something that
already works rather than a claim about what it does.

**Roadmap item 73 is deliberately last, and it is last for a reason rather than
by accident.** An audit run before the code stops moving is an audit of code
that no longer exists. Nine rounds have each found real defects in code a
previous round called clean, and the two most recent found them in code that
three rounds had read: the fuzzing campaign turned up an unbounded Argon2 time
cost and a tamper report that could be made to lie. So the audit goes at the
end, after the last feature and before the deploy, and the estimate is the
widest on this page because the audit's estimate is the number that has
historically been wrong.

**Roadmap item 66 is shipped, and the honest part is what it does not tell
you.** The monitor shows the level going in and the level coming out, on every
tab, so the question "is it still hearing me" is answered without navigating
anywhere. What a level cannot answer is whether the voice has been changed: a
working meter and a bypassed engine draw exactly the same bar. That sentence is
printed beside the meters in both front ends rather than left to be worked out,
and the answer to the question it raises is the preview, which sends the veiled
voice to your own headphones and to nothing else so you can hear that it is not
your voice.

**Roadmap item 27 opens the source here rather than sending the reader away, and
what it does not do is guess.** Every box in every flowchart was a link to a
blob on GitHub: correct for a README, which is read on GitHub, and wrong for a
reference page where somebody has chosen a theme and is halfway through a call
graph. There is now a page per file on this site carrying the file, coloured
with the classes the site already uses for code, and a box opens it at the
function it names with the whole function marked.

Three things worth recording. The mark is `:target` in the stylesheet, so it
needs no script and survives a bookmark; a version of this that ran JavaScript
would have been shorter to write and would have marked nothing for a reader
with scripts off, on a site whose no-JavaScript edition is a feature. The mark
covers the function's documentation and attributes as well as its body, because
that is where this project puts its reasons and a reader who clicked a box
labelled `still_named` wants them. And the syntax colouring reads the comments
and literals out of the *same scanner the call graph counts braces with*, so a
keyword inside a comment and a brace inside a comment are one fact read twice
rather than two guesses that can disagree.

It costs 128 pages and about 6.5 MB under `website/reference/`, which the
search index already excludes. That is stated rather than absorbed, because it
is a third of the site again.

**The test count this project states is a number about one machine, and now
says so.** F-77. The same commit measures 996 tests on Windows and 988 on
Linux: nine tests are compiled only on Windows. The number has been generated
rather than typed since F-71, which is what stopped two hand-typed copies
agreeing with each other, and it was still being presented as a fact about the
tree. `docs/MEASURED.md` now records the host it was taken on. What is left is
the wording on the front page, which states one platform's total with nothing
beside it, and that is a change to the page's own voice rather than to a
generator.

**Roadmap item 53 is done for the engine it can be tested on, and says which.**
The mobile half was measured: twelve pages at five widths, with and without
scripts, eight separate causes of horizontal scrolling found and fixed. The
deployed site was checked again at 375 across and the page itself does not
scroll sideways at all; the wide things inside it, tables and code blocks,
scroll within their own boxes, which is the intended design rather than an
accident.

That was Chromium, which is what is available here. **Firefox and WebKit are
still unverified by anybody sitting in front of them.** The stylesheet carries
fallbacks written for both and the suite refuses several constructs that break
on older engines, which is reasoning rather than evidence. This page will not
say those two work until somebody has looked.

**Roadmap item 54's audit rounds are done and its deploy has been happening all
along.** Ten rounds, eighty-four defects, and releases published from tags
with reproducibility checked per platform. There was never a single production
deploy to save up for.

**Roadmap item 65, Failsafe, is the one feature here that is on by default**,
and the reason is the shape of the accident it guards against. You are talking
through VeilVoice, veiled. You plug in a headset. The operating system offers
the new microphone, the calling program takes it, and from that moment your
**real voice** is going out, with the veiled window still open in front of you,
meters still moving, looking exactly as it did a second earlier. Nobody notices
that, because there is nothing to notice. It is not carelessness; it is a
decision the operating system makes on somebody's behalf.

So the default is on, and the default also **closes** the offending program,
because a warning nobody has read yet does not stop a voice going out.

**It notices; it does not prevent, and the difference is printed every time.**
Stopping the operating system handing over a microphone needs exclusive-mode
capture of every input device or a driver, and this project ships neither.
What Failsafe does is see it within about a second and act. That moment is
short and it is not zero, and `CANNOT_PREVENT` says so wherever the feature
appears.

Closing somebody's program is bounded rather than general: never VeilVoice
itself, never a system process and never by name, only the specific process
the watch feed named, and the check is made twice, once when deciding and
again in the only function that acts. Every close is written down, because a
program that vanishes with nothing to explain it is indistinguishable from a
crash.

**Roadmap item 37 is a baseline, and it is named honestly everywhere but its own
title.** `veilvoice_watch::appctl` learns what normally runs here, then tells you when
something runs that was not in that picture. **It does not block anything and
cannot.** Real enforcement needs a kernel driver or a signed system policy and
an application identity to sign it with, and this project is published under a
pseudonym on purpose. Shipping something called "app control" that quietly only
watches would be the exact failure rule 2 exists to prevent, so the scope note
is printed by **every** subcommand, not once at setup and not behind a flag, and
the *unknown* verdict says in so many words that the program is still running.

Three decisions worth recording. **Learning has an end**: a baseline that is
always learning has learned nothing, because whatever an attacker starts joins
the picture the moment it starts. **Grants expire**, and an expired grant is
left on record rather than swept, because "this was allowed until Tuesday" is
worth more to a reader than a row that vanished; permanent is spelled
`forever` rather than a distant date, so choosing it is something somebody
typed. And **only the decisions worth reading are logged**: a line for every
ordinary program every time it is seen is a log nobody reads, and a log nobody
reads is not a control.

Measured on this machine: 111 programs learned from 313 sightings, baseline
closed, and a `check` while a stray process ran named `timeout.exe` and
`smartscreen.exe`, the second one started by Windows itself, which is exactly
the case this is for.

**Roadmap item 41's contrast is computed against the colour actually on
screen.** A translucent card is a colour laid *over* the panel behind it, so
measuring the card's own tint answers a question nobody asked. The blend is
computed, the WCAG ratio is taken against that, the text colour is chosen by
measuring every candidate in the palette rather than assuming black or white,
and if nothing reaches 4.5:1, the card is drawn **opaque** instead of shipped
illegible. Translucency is a nicety; reading a warning is not. The preferences
panel shows the measured ratio and says when it had to give translucency up,
rather than letting a quietly solid card look like a design choice.

The third mode is *off*, and it is offered for a reason: a monitor that
interrupts somebody every thirty seconds is one they switch off at the
operating system, and then it is watching for nothing at all. Better a reader
who chose silence knowingly. What none of the three do is leave VeilVoice's own
window, because a system notification needs a registered application identity on two
of the three platforms, and this project is published under a pseudonym on
purpose. That limit is printed beside the setting.

**Roadmap items 28 and 48 were finished by finding out the engine already did it
and nothing asked.** The randomised ratchet range was written, documented and
tested inside `veilvoice-core`, and the doc comment on it said *"the front ends
call this at launch"*. Neither front end did. It was reached by nothing but its
own test for two releases, so every shipped copy rolled the modulation seed on
the same fixed two-second period, a number compiled into the binary,
which is exactly what that sentence said was not the case. Recorded as F-73.

Both front ends now draw a range from the operating system's random source at
launch, and a test reads their source and fails the build if either stops. The
interval is user-configurable through `--reseed-range 250,1800` and a checkbox
in the application, and **anything that is not a usable range is refused with
the reason**, never adjusted to fit, which is roadmap item 28's wording and
the reason the parser returns six distinct refusals rather than a clamp. What
is displayed is the *effective* range, quantised to whole frames, because the
ratchet can only fire on a frame boundary and showing the request would
describe a spread that does not exist.

Measured: three consecutive runs reported 16-69 ms, 773-1963 ms and
1088-1120 ms.

**Roadmap item 35 detects what *can* watch, and says so; it does not claim to
detect keyloggers.** Nothing can. The mechanisms a logger uses are the
mechanisms accessibility software, password managers and remote-support tools
use, and software written to hide is written to hide from a process list too.
So `veilvoice input` names the programs running that are **able** to see
keyboard and mouse, says what each is for, and prints -- with every result,
found or not -- that a clean answer proves nothing. Somebody who reads "nothing
found" as "nothing there" has been made less safe by running it, and that
sentence is the most important thing the crate outputs.

It also does not hook the keyboard to find out. Detecting input monitoring by
monitoring input would make it the thing it warns about, and on Windows it
would need exactly the call `#![forbid(unsafe_code)]` rules out. A test reads
the crate's own source and fails the build if any of those mechanisms appear
in it.

The process listing that both this and screen-capture detection need was
extracted into what is now `veilvoice_watch::proc` rather than copied or
borrowed. Depending on the screen-recorder code for it would have meant a
keyboard feature pulling in a
table of screen recorders, which is what the note at the top of this section
says these crates must not do.

**Roadmap item 42 shipped half of what it asked for, and the other half is
refused.** This was described here as the most dangerous thing on the list,
with three conditions before anything shipped: what happens when it is typed by
mistake, what "securely erased" is really worth on flash, and what an attacker
who learns the trigger can make it do. Working through those is what decided
the shape.

**The decoy is shipped.** A second passphrase opens VeilVoice with nothing in
it: a way to comply with somebody standing over you without handing over your
recordings. A decoy too close to the real passphrase is refused, because
somebody watching a keyboard would learn both at once and somebody typing
under pressure would give away the wrong one. Both passphrases are derived
with the same Argon2id cost and compared in constant time, and **both are
always derived** even when the first matches: an early return would make the
real one measurably faster and tell an observer with a stopwatch which had
been typed. A copy with no decoy set does the second derivation anyway, so
that having one is not itself detectable.

**The destructive duress passphrase is not shipped, and will not be.** On
flash storage a write does not overwrite: the controller puts the new data in
a fresh physical page and leaves the old one holding the original until it is
collected, which may be never, and no program running as a user can reach it.
This project already refuses to overstate that about its own secure-erase
feature. A destructive passphrase would be believed at exactly the moment
being wrong costs the most: somebody types it, assumes the recordings are
gone, and acts accordingly while the ciphertext is still on the disk. **A
control people rely on and that does not work is worse than no control at
all.** That also answers the first condition: because nothing is destroyed,
typing the decoy by mistake costs a relaunch and nothing else.

**And the decoy does not provide deniability, which is said wherever it
appears.** VeilVoice is open source and this feature is documented, so an
adversary who recognises the program knows it exists and can ask for the other
passphrase. It buys a way to hand something over; it does not buy an argument
that there is nothing more. Anybody who takes it for deniability is worse off
than somebody who never had it, which is why that sentence is the first thing
the feature prints.

---

## Notes on a few of these

**The installer and the portable build are the same binary.** One executable
that opens a window when it is double-clicked and takes subcommands when it is
given them, and which does not care whether it was installed or unzipped. An
installer that produces a *different* program from the portable download is two
things to test, two things to sign, and two things to get subtly out of step.

**The companion setup asks, every time, and never assumes.** VB-CABLE is
proprietary donationware, Audacity is somebody else's software, and PipeWire is
part of the user's operating system. So each is: detect whether it is already
there, say what it is and who makes it, and install only on an explicit yes.
Never silently, never ticked by default. That rule predates this roadmap -- it
is the same one the existing install scripts follow -- and it does not relax
because the interface got prettier.

**"Documented in the wiki" is a build step, not a promise.** Every page of the
reference is generated from the source by `tools/docs/generate.py`, and CI
fails if the tree and the documentation disagree. Installer documentation goes
through the same route, so it cannot drift from what the installer does.

---

## What was dropped, and when

A roadmap that quietly loses items is a roadmap nobody can trust, so removals
are recorded here rather than edited out of history.

- **USB device allowlisting, and BadUSB keystroke-timing defence.** Removed
  2026-08-19 at the maintainer's request, before any code was written. Nothing
  in the tree depended on them.

- **The four items that were blocked.** Removed 2026-09-02 at the maintainer's
  request. Each had been sitting on a decision rather than on effort, in some
  cases for months, and a roadmap where a quarter of the open items cannot move
  is a roadmap that reads as stalled when it is not. They were:

  - *One single binary*, the same executable running as either front end. The
    desktop application links a window toolkit, an OpenGL stack and a font;
    the command line links none of it, and the archives ship a command-line
    build for the platforms where the window cannot be built at all. One
    binary means every command-line user carrying a graphics stack they never
    open.

  - *Hiding VeilVoice's own window from screen capture*. Windows offers this
    and it is honest only there. On Linux and the BSDs a compositor decides,
    and on macOS the interface for it does not exist, so shipping it would
    have meant a switch that protects you on one platform and lies on three.

  - *Transcription through your own API key*. The reasoning is written above
    and stands: it needs a decision about which providers actually accept
    audio, taken from a machine that can check, and nobody has taken it.

  - *Speaker detection through software you already have*. Measured and
    reported above: the named candidate turned out to host no speech models
    at all, and starting it opened a port and made a network request nobody
    asked for. Which program to detect instead is an open question, not a
    task.

  - *A wave per speaker while recording*, which was waiting on that same
    speaker detection and could not have moved without it. This one was
    numbered `63b`, and the roadmap's own generator silently skipped it
    because a row's number has to be a plain integer to be parsed, so it had
    never appeared on the website, in the picture, or in any count. That is
    fixed below whether or not this row exists: the generator now refuses a
    row it cannot read instead of dropping it.

  Nothing in the tree depended on any of them, and the honest alternatives
  they were meant to improve on, one microphone per person or a turn list,
  remain and remain the default. The paragraphs explaining what each was
  waiting for are kept above rather than deleted, because that reasoning is
  the useful part and it is what a future decision would start from.

---

## The order the rest is being done in, and when a version is cut

Thirty items are planned. They are not independent, and doing them in
roadmap-number order would be wrong: some are plumbing everything else rides
on, two families have to be built bottom-up, and two cannot be finished on this
side of the maintainer's own machine at all. So the order is written down.

**A version is cut when a group below is finished and audited**, not on a date.
That means the items in the group are done, `tools/verify.py` passes whole
rather than `--quick`, the screenshots and the recorded sessions have been
retaken if the interface moved, `CHANGELOG.md` has the notes, and an audit
round has read what changed and written itself up in `docs/AUDIT.md`. Then
the `promote` workflow checks the tip of `main` from a fresh checkout and
starts the release workflow, which builds that commit and makes the tag there.

### Next: v0.1.23, the window that never freezes

Fifteen items arrived at once after v0.1.22, and most of them are about the
same thing from different sides: the window should feel finished. They are
taken in an order that puts the ones a reader feels first, and the ones the
rest are built on before the rest.

1. **181**, an hour: the headings in Settings are titles and are written as
   ones. **Done.**
2. **167**, and it is the largest of the group for a reason: every button that
   does its work on the thread that draws is a button that makes the window
   look broken. Nothing else in this list can be polished while that is true,
   and the workers it creates are what 169, 176, 184 and 179 all hang off.
   **Done**, over five findings, F-212 and F-216 to F-221.
3. **169**, immediately after. 167 left the indicator behind it, one function
   with the honest-estimate rule built in, so this was the sweep rather than the
   invention. **Done**: twelve panels drew a bare spinner of their own and now
   none does, the resolved motion setting reaches every panel that draws, and a
   guard refuses the next spinner rather than trusting the sweep to have been
   thorough.
4. 184, which is the first thing those two are good for: the two panels
   that still wait to be asked can only look by themselves once there is a
   worker to look on and an indicator to say so. The Verify tab's half is done
   and ships here; the companion probe and the volume scan **move to v0.1.24**,
   so this release is not held for them.
5. **168**, the alignment pass, with the guard that keeps it. Roadmap item 160 did this
   for two buttons and the method is now known. **Done**, and the guard was
   written before the fix rather than after it, which is why the pass took one
   change instead of thirty: the measurement said the thirty rows had one cause.
6. **170** and 176, which are the same decision made twice: what should
   already be true on a first run. **170 is done**. 176 has the worker it was
   waiting for, since 167 is done, and **moves to v0.1.24** with 184.
7. **171**, the tour as an overlay. **Done.** It went ahead of 169 rather than
   after it: the one stop that waits on anything, the app lock, says so in a
   line of its own and moves on by itself when the worker answers, so a shared
   indicator improves it rather than being what it needs to exist. Then
   **172**, the reset. **Done.** It is in Settings, under Storage, which is the
   page titled for where things are kept and how to reset them and until now
   only offered the half of that which resets the palette. The walkthrough
   reaches it the way it reaches everything else in Settings: its walk through
   the headings is read from the menu's own list, so Storage is named there
   without anybody adding it.

**182 and 186 have landed already**, and are therefore in this release:
both were broken or absent machinery rather than features, nothing in the list
above was waiting on either, and neither is a thing to leave standing for the
length of a release. A wiki that has never once published is one. The other is
a release procedure nothing checks, which this release is itself the first to
be cut by.

Then cut v0.1.23 once the audit round over everything since v0.1.22 is written
up. That release is the one that carries the alignment work, the channels and
the documentation pair already committed.

### After that: v0.1.24, the parts that touch a file

**176** and **184** come first, moved from v0.1.23 when it was cut: the key
pair offered on a first run, and the last two panels that wait to be asked.

**173**, **185**, **174** and **175**: the decoy passphrase and convincing
decoys, the vault under the integrity record, the stealth toggles, and the
Browser's export with its thumbnails, its quality settings and its lossless
audio. Each writes to disk or changes what is on screen at a level the audit
has to read carefully, which is why they are one release and not spread across
four. **185** follows **173** immediately and by the same argument the entry
makes: the decoys' startup check and the vault's integrity check walk the same
folder asking two questions, and written apart they walk it twice.

### Then: v0.1.25, verification and the update

**164**, **179**, **163** and **155**, in that order. Verifying anything in one
step comes first because the updater is built on it: an update that replaces
your installation has to check what it fetched with the same code that checks a
download, and building the updater first would mean writing that check twice.
**163** and **155** follow, in that order and for the reason already written
below: they are the same mechanism.

### Then: v0.1.26, the documentation and the demonstration

**178**, **177**, **190**, **180** and **183**: the wiki as the whole manual,
and the real window and the command line running on the website, compiled to
WebAssembly from the same commit. The wiki first, because it is the thing a reader needs and the
demonstration is the thing that makes them want it. **180** goes with them,
since a release page rewritten for a reader belongs beside a manual written for
one.

**183** follows **180** rather than accompanying it: the card is drawn from the
same `CHANGELOG.md` sections that rewrite reads, so drawing it first would mean
drawing from a layout about to be replaced.

**178, 180 and 183 have landed early**, and are therefore in v0.1.23. All
three are prose and generators rather than window work, so none was waiting on
anything ahead of it, and holding them back would have left the manual
incomplete and the release notes unreadable for a release longer. **183**
followed **180** within the day rather than within the release, for the reason
above: the layout it draws from was already the new one. **177** and **190**
are what remains of this group, and they are the two pieces of it that need the
programs themselves running in a browser. **190** follows **177**, because the
bundling step, the staleness check and the page are shared, and the command
line's own argument parsing has to compile for the browser first.

**177 has started from the bottom.** Every crate but `veilvoice-gui` now
compiles for `wasm32-unknown-unknown`, and CI checks that it still does, so the
browser build cannot rot between the day it starts working and the day somebody
tries it. Two third-party dependencies decided it and neither needed a change to
this project's own code: `getrandom` takes its `js` feature in the workspace
table, and `region`, which locks pages out of the swap file, is declared under
`cfg(not(target_arch = "wasm32"))` because a WebAssembly module has no swap file
to be locked out of. That last one gives up a stated security property on that
target, so it is written down in `docs/WHITEPAPER.md` and at length in
`veilvoice-crypto`'s `amnesia` module note rather than left to the `cfg`.

**The bundling step and its staleness check are next, and are done.**
`tools/site/window.py` builds the window for the browser and records what it
built it from: the workspace version, the `wasm-bindgen` version, and a hash
over every source file of every crate the window is built from, closed over the
manifests rather than listed. `--check` compares that against the tree, in
`tools/verify.py` and in CI. It is a stronger check than the one over the
window's photographs, which can only be a version stamp, because a bundle's
input is text and a hash of text is exact.

That check is right about three states rather than two, and the third is the
point: no bundle and no page asking for one passes, because the absence is this
roadmap item rather than a drift; a page asking for a bundle that is not there
fails, because that is a blank rectangle where the interface should be; and a
bundle built from a window this tree no longer has fails. A running old window
is worse than a photograph of one, since there is nothing about it to notice.

`wasm-bindgen` is a crate and a tool that must agree, and a mismatch between
them is not a build failure but a bundle that fails in somebody's browser. So
the version is read out of `Cargo.lock`, never written down twice, and a tool
that disagrees is refused with the line that installs the right one.

**What is left is the window itself**, and it is window work rather than
website work. Measured on 2026-09-26, `veilvoice-gui` needs three things:
`crate-type = ["cdylib", "rlib"]`, which it has no `[lib]` section to carry, so
`wasm-bindgen` has no bundle to make; an `eframe::WebRunner` entry point under
`#[wasm_bindgen]`, with `wasm-bindgen`, `wasm-bindgen-futures` and `web-sys`
under a `wasm32` target table; and a browser path through the two modules that
reach for what a browser does not have, `graphics.rs` for
`eframe::NativeOptions` and an `egui_glow` hardware-acceleration hint, and
`dialog.rs` for `rfd::FileDialog`. Those are the eleven compile errors and
there are no others: every *dependency* of the crate already resolves for that
target.

Everything after that point is proven rather than hoped for. An `eframe` window
of the same version was built for `wasm32-unknown-unknown` with this
repository's pinned toolchain and bundled with this pinned `wasm-bindgen`: 5.2
MB, 1.9 MB compressed, nearly all of it `egui`'s own drawing code and its
default fonts. That is the floor for the real window and a fair size for a
page. The fonts are worth dropping, since this window ships JetBrains Mono and
draws in nothing else.

The page and the no-JavaScript fallback follow the bundle, not the other way
round: a page is written against a bundle that exists.

### Originally: v0.1.23, the documentation and the two buttons

Roadmap item 165 first, because it is plumbing rather than a feature and everything
after it wants to be testable by somebody who is not waiting for a release: the
same reproducible signed archives from `dev` under a prerelease tag. The first
such build is the proof that it works.

Then roadmap item 142's shape of thing, the small corrections that have been waiting:
the integrity record taken at first run, and the last of the functions with no
doc comment. Cut v0.1.23 when the audit round over everything since v0.1.22
is written up.

**The doc comments are done.** `tools/audit/documented.py` found eighty-two items
appearing on a published page with nothing written under them, spread across
every crate. All eighty-two now say what they are for, and the guard became a
build step in `tools/verify.py` and in `ci.yml` in the same commit as the last of
them, which is what its own module note had promised. It had only reported until
then, deliberately, because a guard that fails a build for eighty-one known
things is a guard somebody turns off. The cost of that decision is worth naming:
while it only reported, nothing ran it, so the number grew from eighty-one to
eighty-two without anybody being told.

### Then: v0.1.24, verification for anybody

Roadmap items 164, then 163, then 155, in that order and for one reason: **163 and 155
are the same mechanism**. Fetching a named build of somebody else's software
and checking it against a published hash before running it is what 163 does at
launch for ffmpeg and GnuPG, and what 155 does per platform for every companion.
Building 163 as the front end of that mechanism means 155 is the rest of the
table rather than a second implementation. 164 comes first because it needs
nothing from either and is the one a reader feels immediately.

### Then: v0.1.25, the window everywhere, and less of it

Roadmap items 162 and 149. The first gives `veilvoice-gui` the `live` feature the
command line already has, so the window builds where `cpal` has no backend, and
adds the FreeBSD job. The second takes a whole OpenPGP implementation out of
the dependency graph for the sake of one signature check. Both are build-level
changes that want one audit round between them and a release.

### Then: v0.2.0, memory

Roadmap items 113, 114, 115, 118, 119 and 120, bottom-up and in that order, because each
is built on the one before it: state sealed in memory, then a layout that
differs per build, then noticing a process that reads it, then reporting every
attempt rather than every success, then a verdict the person decides on, then
an allowlist that a name alone cannot satisfy. Six items and a family of
platform-specific code is a minor version rather than a patch, and it deserves
an audit round of its own.

### Waiting on something other than effort

Roadmap item 107, VeilVoice on a phone, needs an NDK in the release build and a signing
key; roadmap item 146 is the audited release itself, which is the process above rather
than a separate piece of work. Both are named in *The things that are not just
work* below.

Roadmap item 189, sharing a call, waits on a choice put to the maintainer, and
so does the consent notice in roadmap item 188; both are set out in *Calls,
and sharing them* above. The rest of roadmap item 188 is being built.

## How to read the estimates

They assume one person, working days, and no interruptions, so the calendar
will be longer than the sum. They also assume the work is done the way the rest
of this project is: tests that can express the bug, documentation generated
from the source rather than written beside it, and a claim in a document only
after the thing it describes actually works.

The number that has historically been wrong is the audit. Four rounds have each
found real defects in code a previous round called clean, and each round was
larger than the one before. The audit's estimate is what the work is expected
to take. It is not a promise that it will find nothing.
