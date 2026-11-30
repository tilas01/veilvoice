<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# VeilVoice: user guide

For people using VeilVoice, rather than reading its source. If you want the
argument for *why* any of this works, that is
[`WHITEPAPER.md`](WHITEPAPER.md); if you want to know what has and has not been
checked, that is [`AUDIT.md`](AUDIT.md).

There is a web version of this material at
[tilas01.github.io/veilvoice-website/wiki.html](https://tilas01.github.io/veilvoice-website/wiki.html).

---

## 1. What VeilVoice is for, in one paragraph

It destroys the **biometric voiceprint** of a speaker, meaning pitch, formants,
timbre, micro-timing and the melody of an accent, so that neither software nor a human
listener can re-identify them, **while the words stay clean and transcribable**.
The words surviving is the point, not a compromise: a scrambler you cannot
understand is useless. It follows that de-identification alone does not keep the
*message* secret, which is why VeilVoice also encrypts what it writes.

---

## 2. Installing

Download an archive from
[Releases](https://github.com/tilas01/veilvoice/releases), or build it, since a fresh
clone needs no secrets:

```bash
git clone https://github.com/tilas01/veilvoice && cd veilvoice
cargo build --release
```

**Verify the download before running it.** Instructions are in
[`REPRODUCIBLE_BUILDS.md`](REPRODUCIBLE_BUILDS.md) and on the site; there is also
an in-browser hash verifier that uploads nothing.

Nothing installs a service, writes to a registry, or phones home. Delete the
folder and it is gone.

---

## 2.5 The two programs, and which one you want

A release contains two executables. They overlap on purpose, and which one to
reach for depends only on what you have in front of you.

| Program | What it is for |
|---|---|
| `veilvoice` | The command line. Everything the application does, over SSH, in a container, in a script, or on a machine with no graphics toolkit at all. Checking a download is `veilvoice verify`, which was a third binary until 0.1.18. |
| `veilvoice-gui` | The window. The same engine with somewhere to click, plus the things that only make sense with a screen: live level meters, the app lock, the microphone monitor, and a Verify tab that runs the same check as `veilvoice verify`. |

### Which parts are built in, and which are not

Everything VeilVoice does is in these binaries. There is no runtime to install,
no service, no plugin directory, and nothing is downloaded on first run.

That includes the parts people expect to be separate:

- **The signature check.** The signing key is compiled into the programs, and
  the OpenPGP verification is Rust code in this repository. `veilvoice verify`
  needs no GnuPG to do its job.
- **The audio decoders**, the resampler, the encryption, the key exchange, the
  hashing. All of it is in the binary.
- **The at-rest encryption**, including the post-quantum half.

Three things are genuinely outside, and each is optional:

- **GnuPG**, for a second opinion on a release signature. Worth having, and
  explained under §7.
- **A virtual audio cable**, if you want live mode to feed a call. On Linux
  this is usually PipeWire, which is already there.
- **`ffmpeg`**, only if you ask for a video file. VeilVoice draws every picture
  in the video itself and asks `ffmpeg` for the last step only, because a video
  encoder is a large piece of C and carrying one would end the claim that you
  can read the whole of this program. Without it, a render still writes the
  audio, the subtitles, the player page and every picture, then prints exactly
  the command that turns them into the file and exits successfully, because
  nothing failed.

`veilvoice companions` lists all of them, says whether this machine has each,
and prints the one command that would install it. It never runs somebody
else's installer.

### What runs where

Eleven platforms get a signed archive with every release, and the table says what
is in each one. It is not the same everywhere, and where it is not, that is a
limit of what the platform offers rather than something waiting to be written.

| Platform | Command line | Desktop app | Live microphone |
|---|---|---|---|
| Windows 10 and 11, x86-64 | yes | yes | yes, with a virtual cable |
| macOS on Intel | yes | yes | yes, with a virtual cable |
| macOS on Apple Silicon | yes | yes | yes, with a virtual cable |
| Linux, x86-64 and arm64 | yes | yes | yes, through PipeWire |
| Linux, statically linked (musl) | yes | not shipped | no |
| Raspberry Pi and other armv7 | yes | not shipped | no |
| WSL on Windows | yes | yes, with WSLg | through the Windows side |
| FreeBSD, OpenBSD, NetBSD | yes | not shipped | no |

**Any Linux distribution.** The `.deb` and `.rpm` are conveniences, not
requirements: the plain archive is a folder of binaries that needs no package
manager, and the statically linked build needs no system libraries at all,
which is the one to reach for on a distribution nothing else fits.

**One library the desktop app needs, and why it is worth a paragraph.** The
window toolkit opens `libxkbcommon-x11` by name when it starts, rather than
linking against it. Nothing that works out dependencies by reading a binary can
see that, so a minimal or server install can be missing it and the application
will exit at once instead of drawing a window. If that happens, the crash report
VeilVoice writes names the library and the package that carries it; the short
version is `libxkbcommon-x11-0` on Debian and Ubuntu and `libxkbcommon-x11`
elsewhere. The command line needs none of it.

**The first time you open it.** After the two settings questions, VeilVoice
shows one card per tab saying what that tab is for, which takes about twenty
seconds and can be skipped at any point. Two of the nine are worth the card on
their own: Monitor is not a level meter, it watches for another program picking
up a real microphone while you are being veiled; and Lock is a passphrase on
the application rather than on a recording.

The last card says whether this copy is **portable** or **installed**, in those
words. Portable means it runs from wherever you put it and installs nothing:
move the folder and VeilVoice moves with it, delete the folder and it is gone.
Installed means it is on this machine for good, on your menu or path, with its
settings in your account. Both are fine, and the Install tab is where the
decision is made rather than in the tour.

After an upgrade the tour comes back only for tabs that did not exist last
time, and a release that adds no tab shows nothing. What is stored is the list
of tabs you have been shown, which is what "which of these is new to you" is
actually asking.

**When something goes wrong.** VeilVoice writes a report of a crash to a file
beside its settings, and on the next launch it offers it to you above whatever
tab you land on: what happened, where the file is, and a button to read the
whole of it before you decide anything.

Nothing is sent. Nothing here *can* send it, and that is not a policy but a
property of the build: this project contains no network client and the build
fails if one enters the dependency graph. The ordinary shape of this feature is
a reporter that uploads, and that is the wrong shape for a program people use
to protect themselves, because a report from a privacy tool is a report about
somebody who was being careful.

So the panel offers two things instead: copy the report, and open the issue
tracker. What happens next is your decision and your clipboard. If you would
rather it went away, "dismiss and delete it" removes the file.

The report holds the version, your operating system and processor, and the
error with its source location. It holds no file names, no settings, no
passphrase and nothing about any audio. That list is in the panel too, because
"would you like to send this" is only a real question if you can see what
"this" is.

**The BSDs get the command line only, and the reason is specific.** The audio
library VeilVoice uses has no backend for them, so live capture cannot work
there. Everything that operates on a file, meaning de-identification,
encryption, metadata cleaning and verification, is pure Rust and runs exactly
as it does anywhere else. The window can be built there without live audio, and
a build like that says so at the top of the Studio tab before anything is
pressed, leaves out the controls that could only refuse, and greys out
**play** in the Browser with the reason beside it. No release has shipped that
window yet, which is why the table says `not shipped`.

**WSL is Linux**, so the command line runs unchanged. The window needs WSLg,
which recent Windows has by default. A microphone belongs to Windows rather
than to the distribution, so live mode is the Windows build's job.

**Nothing is emulated and nothing is a wrapper.** Every archive is a native
build for that processor, compiled from the same source with the same pinned
compiler, and built twice in separate directories and compared byte for byte
before it ships.

### How anything reaches the network, given that nothing here is a network client

VeilVoice bundles no HTTP client, and this is checked rather than claimed:
nothing in the workspace links one. Two features nonetheless involve the
network, and the way they do it is the point.

**Looking for a newer version** asks the operating system's own transfer tool to
fetch one small file, and reads a version number out of what it printed. It is
the **Check for updates** button on the window's About tab, and it is
`veilvoice update --check` at the command line. Neither is ever automatic:
there is no timer, no check at startup and nothing in the background, and no
setting turns either into a schedule. `veilvoice update` without `--check` goes
on to fetch the release, check its signature against the key compiled into this
program, and put it in place. [Updating](UPDATING.md) is the whole of what that
does and what you see afterwards.

**Fetching a release to check it** is the other one. `veilvoice verify release
<tag>` downloads that release's hash list and signature from the releases page,
through the same transfer tool, so somebody can verify a copy they already have
without opening a browser. It downloads nothing else and replaces nothing.

Those two are the whole list, and `veilvoice --help` says so in its opening
paragraph. Nothing else in either program opens a connection for any reason.

**It looks along the stream this copy came from**, and says which. There are
two, and they are the same program built the same way:

| | Stable | Early |
|---|---|---|
| Version looks like | `0.1.23` | `0.1.23-beta.1` |
| Cut from | `main`, as a release | `main`, between releases |
| On the releases page | a release | marked a prerelease |
| Offered by the download page | yes | no, deliberately |

An early build is the same reproducible archive, signed with the same key, with
the same hash lists and the same contents manifest; it is newer and it has been
used by fewer people. Nothing about it is less checkable. The check never moves
you from one stream to the other: a stable copy is not told about a prerelease,
and an early copy is compared against the newest release of either kind, so the
day `0.1.23` is published somebody running `0.1.23-beta.1` is told about it.

Which stream a copy belongs to is read from the version it carries rather than
compiled in, so the binary stays a pure function of its source and rebuilding
it needs nothing extra. `veilvoice info` prints it, and so does the About tab.

The tool is found by **absolute path**, never through `PATH`. On Windows that
is `%SystemRoot%\System32\curl.exe`, which has shipped with Windows since
2018. Elsewhere it is `curl` at `/usr/bin`, `/bin` or `/usr/local/bin`, and
`wget` at the same three places if there is no `curl`.

That distinction is not fussiness. Windows searches the current directory
before `PATH`, so a file called `curl.exe` sitting beside VeilVoice would
otherwise be the program that ran, and a privacy tool reaching for the network
is the last place to accept a stranger's binary. If none of those paths holds a
tool, the button and the command both say so, and nothing is run.

**Installing a companion** does not fetch anything either. It runs the package
manager already on the machine, which is the thing your system already trusts
to install software, and for anything needing root it prints the command
instead of running it.

The consequence worth stating: there is no code path in VeilVoice that opens a
socket. A firewall rule that blocks it entirely costs you the two things named at
the top of this section, looking for a newer version and fetching a release to
check, and nothing else.

---

## 3. The desktop app

`veilvoice-gui`. One tab for each thing it does, in the strip across the
top. Every one of them has a section below, and `veilvoice-gui --tab <name>`
opens the window on one directly.

### anonymise file

Choose a recording, press **anonymise**.

| Control | Effect |
|---|---|
| **intensity** | How far pitch and formants move from the original, 0.0–1.0. Default 1.0, full normalisation. |
| **neutralise accent and intonation** | On by default. Collapses every speaker onto one canonical register and vocal tract. Turning it off is weaker de-identification. |
| **seed roll (s)** | How often the modulation stream ratchets forward. Default 2 s; 0 keeps one stream for the session. Inaudible by construction. |
| **strip metadata from the result** | On by default. |
| **encrypt the result at rest** | On by default. See below. |

### At-rest encryption

The result is **sealed as it is written**, so a file you name `clean.wav` lands
as `clean.wav.veil`. Two ways to seal it:

- **passphrase**: Argon2id at 256 MiB. Set once and held for the session;
  **change** clears it, and locking the app clears it too.
- **public key**: X25519 + ML-KEM-768 hybrid, to a `.pub` file from
  `veilvoice keygen`. Nothing to type and nothing to forget; only the matching
  private key opens it.

The **anonymise** button stays disabled until there is something to encrypt
with. A tool that quietly wrote plaintext because a field was still empty would
make the default worthless.

Unticking the box opens a dialogue that must be answered first. The result is
still a recording of every word that was said, and on flash storage deleting it
afterwards is not a reliable fix, so the question is asked once, plainly.

### group

Several people in one recording, each given a **different** destination voice,
so a listener can still follow the conversation by ear. Every voiceprint is
destroyed as thoroughly as one speaker's would be; what is kept is that the
speakers are distinguishable, not who they are.

It works on a recording that already exists, not on a live microphone.

| Control | What it is |
|---|---|
| **How you are working** | One person, a group with a voice each, or a group with one voice for everybody. The last is the honest choice when there are more people than there are voices far enough apart to tell apart. |
| **open / save project** | A project holds where your files are, who is in the recording and what you called them. No audio and no passwords, so it is safe to keep beside the recording. It does hold the names you typed. |
| **group mode** | On for this run. Closing the window turns it off again, so a recording of one person is never rendered against a plan describing several. |
| **always start in group mode** | Remembered, for people who are always working this way. |
| **the people** | A name and a colour each. **Names are not veiled by anything**: you type them and they go into the subtitles as typed. |
| **the recording, and the plan** | The plan says when each person speaks. Without one there is nothing to render against, and audio no turn claims is silenced rather than passed through, so a missing plan gives a silent file rather than an unveiled one. `veilvoice conversation inspect` describes a plan you already have. |
| **what a render writes** | Audio, subtitles, a player page, and a video. The first three by default. |
| **video** | An MP4 with the same picture the player page draws: a circle per speaker, whoever is talking lit, the level under each name, the waveform and a playhead. Off unless you ask, because it is the one output needing `ffmpeg`, which VeilVoice does not ship. Without it the pictures are still written and you get the command. |
| **who was speaking** | A score out of a hundred, beside the voice choice, saying how much the finished recording gives away about which person each turn belongs to. It falls as the group grows. See below for what it does and does not mean. |

#### The "who was speaking" score

Beside the voice controls is a percentage. **One hundred means the recording
says nothing about which of the people in it was talking.** It falls as you add
people in "a voice each" mode: two people is 70%, four is 40%, eight is 10%. One
voice for everybody is 100% at any group size.

**What it is not.** It is not a measure of how well anybody's voice is
disguised. That is what the engine does, every speaker is mapped onto a
canonical destination voice, and it does not get weaker because somebody else
joined the call: a recording of eight people hides each of their voiceprints
exactly as well as a recording of one. It is also not cryptography. There is no
key, no work factor and no attacker racing a clock, and nothing here gets better
with a longer password.

**What it is.** A count of one specific thing: how much of the shape of the
conversation a listener gets for free. Give eight people eight tellable-apart
voices and anybody who hears the result can count the participants, follow who
said what, and line two recordings of the same group up against each other by
voice. Give them all one voice and none of that is there to find. A listener who
could not tell the voices apart would have to guess which of them spoke each
turn, and that guess is worth `log2(voices)` bits; the score is those bits
measured against the widest the engine goes.

**The part that runs backwards.** Crowding the table makes the recording give
*less* away, not more, because two people whose voices are too close to separate
count as one to a listener. It also makes the recording harder to follow, which
is the real cost, and it is shown as its own line rather than folded into the
score. That is the whole trade the two voice modes exist to let you choose
between: followable and more revealing, or private and harder to follow.

VeilVoice does not guess who is speaking. Turns come from a plan file or from
one microphone per person, and that is a deliberate limit: guessing wrongly
would put one person's words under another person's name.

**Two bars per person, while the render runs.** As the render walks the file it
draws, for each person, what went into the turn it has just finished and what
the engine produced from it, along with how far through their turns it is. One
bar would answer "is something being written"; two answer "is this person being
veiled", which is the question you are actually asking, and two that move
differently are the only thing on screen showing the engine is between them.

They cannot show that a voice cannot be recovered, and nothing on a screen can.
What they catch is the case that matters in practice: a person whose input bar
moves and whose output bar does not.

### studio

Veiling as it happens, and keeping what was said, in one tab. It used to be
two: live scramble picked the devices and started the engine, and the Studio
recorded through that same engine on another screen, with whichever devices the
other tab happened to be set to. They are one act and they are now in one place.

The tab is in two halves. The top half is **the voice**, and it works with the
vault shut, because veiling a call has never needed a vault and requiring one
would be a worse program. The bottom half is **the take**, and it needs both
passphrases, as it always has.

#### The voice

Pick an input and an output device and press **start veiling**. A virtual audio
cable is preselected as the output when one is installed, because routing there
is what lets other applications hear the veiled voice; if none is found you are
warned rather than silently sent to the speakers. Levels, processing time per
block, engine latency and a glitch counter are shown live.

**The two devices have to be at the same sample rate.** VeilVoice does not
resample a live stream, so it puts both on one rate: the rate they already
share, the output's if the microphone will take it, or the microphone's if the
output will. If neither will move it says so, naming both rates, rather than
running them together: a microphone at 44.1 kHz feeding an output at 48 kHz
gives a voice about a semitone and a half sharp, stuttering, and no way to tell
that from the veiling working. Set both to the same rate in your system's sound
settings, or choose devices that already agree. A room of several microphones is
the same rule over all of them at once, and it matters more there: the others
sound right, so one microphone at the wrong rate reads as that one person's
microphone being bad.

#### Several microphones, a guest each

An interview with everybody in the room needs a microphone each, and ticking
**several microphones, a guest each** turns the input picker into a list of
them: a name and a device per person, up to eight. Press **add a guest** for
another row and **remove** to take one out. Everything else works as it does
with one microphone, including **preview to my headphones**, which previews the
mix.

**Why not one microphone in the middle of the table.** One microphone carrying
four people is one signal. Whatever it is turned into, all four of them are
turned into the same thing, and a listener cannot follow who is speaking. A
microphone each is what lets each person be veiled into a voice of their own,
from the same set a group render hands out.

**Two guests cannot share a device.** It is refused before anything opens, by
name, because nothing here can separate one signal back into two people. Two
guests both left on *system default* is the same refusal: the default is a
device, not an absence.

**Two bars per guest, and the load.** Each person gets what went into their
microphone and what came out of their engine, with the mix under them. The
**load** is the one number that says whether this machine can carry this room:
every guest's engine runs inside one output callback, so they share one deadline
of a few milliseconds and the cost is the sum of them. Below 100 per cent the
machine keeps up; past 80 the tab says so and what to do about it, which is one
guest fewer or a larger frame size. It is a measurement rather than a limit,
because how many voices a machine can carry is a fact about the machine.

**The mix can clip, and nothing quietly fixes it.** Several people talking at
once is several signals added together, which can go past full scale, and a live
path cannot scale the whole conversation afterwards the way a render can. So the
blocks that clipped are counted and shown, and nothing compresses or limits
them: a limiter is a dynamics processor, it changes the voice, and a second
thing changing the voice is exactly what this program is careful about. Turn the
microphones down.

**A take stores everybody separately.** One take name, and under it the mix,
called *(everybody)*, and one recording per guest called after them. The choice
of which side to keep is the same one a single microphone has and applies to
every guest at once, so choosing the unveiled side in a room of four keeps four
recordings of four real voices.

#### Hearing yourself, and what the meters say

**Hear yourself first.** Beside **start veiling** there is **preview to my
headphones**. It runs the same engine and sends the result to this machine's own
output rather than to the cable, so you hear the veiled voice and nobody else
does. Use it before an interview begins rather than during one. Use headphones
while you do: speakers plus a microphone is a feedback loop.

While a preview is running the interface says **preview** in yellow rather than
**live** in green, everywhere it says anything, because somebody who has those
two the wrong way round is either speaking to a call in their own voice or
speaking to nobody.

**The monitor follows you.** While a session is running, a strip along the
bottom of the window shows the level going in and the level coming out, on every
tab. It is on by default, because the moment you want it is the moment you are
setting up an interview on another tab and are not sure the microphone is still
working. Settings, under *the live monitor*, moves it to a floating card in the
corner or switches it off; the Studio keeps its full meters either way.

**The Studio offers it where you start the session.** While the voice is being
veiled there is a **keep the meters on top** button beside the live indicator,
which is the moment you are about to put a call or a stream in front of this
window. Settings has the same choice, under *the live monitor*.

**On a call, or streaming, put it above everything.** The strip and the card
are both inside the VeilVoice window, and on a call the call is in front of
that window, so the only picture of what your microphone is doing is behind the
thing you are talking into. Settings offers **a small window kept above
everything**: its own window, above other windows, off the task bar, which you
can drag wherever it suits and resize. Closing it puts the strip back rather
than turning the meters off, because pressing a close button means "not here"
and not "never show me my microphone again". On a platform that will not give a
second window, it falls back to the floating card.

**What the meters can and cannot tell you.** They say sound is arriving and
sound is leaving, which is the thing that usually goes wrong: a muted
microphone, the wrong device, a cable nothing is listening to. They cannot tell
you the voice has been changed. A working meter and a bypassed engine draw the
same bar. The check for that is listening to the preview and hearing a voice
that is not yours.

**When something interferes with it, it says so.** A device unplugged or
swapped while a session is running, and anything else the platform reports
about either stream, is shown here in red rather than written to a log. A
device that has gone does not come back on its own: choose another and start
again. On the command line the same thing appears as `INTERRUPTED` on the meter
line, and `veilvoice record` repeats it when the take is sealed.

While a take is running, a program **other than VeilVoice** taking the
microphone is named on this tab and again with the stored take. That program
heard your real voice, whatever VeilVoice was sending to the cable.

**The limit, which is stated beside the warning rather than after it.** This is
what VeilVoice's own audio path noticed happening to it. It is not a statement
about the machine: a microphone that was already being intercepted before
VeilVoice opened it is intercepted here too, and nothing in this program can
see that. The Monitor tab is the wider question of who is holding the
microphone, and the honest answer there is also bounded by what each platform
will say.

#### The take

Record straight into a locked vault, veiled on the way in. What reaches the
recorder is the voice the engine produced, and that is what the Studio does
unless you say otherwise before you start.

**Saying otherwise is possible and is asked for.** "What to keep" offers the
veiled voice, both, or the microphone unveiled, and it says what each costs
where it is chosen. Anything that keeps the microphone makes a recording of
somebody's real voice: it is sealed in the vault like everything else, and it
is still a recording that anybody who opens the vault can hear who was speaking
in. The veiled voice is what is selected, the choice is never remembered
between runs, and locking the window puts it back.

Two takes land in the vault when both are kept, and the unveiled one's name
ends in `(unveiled)`. That name is the only thing telling them apart, which is
worth knowing before renaming either.

The recording is assembled in page-locked memory and handed to the vault to be
sealed. It is never a plain file, not even briefly.

**While it runs, it says which voice it is keeping.** The choice is made on a
form that disappears the moment recording starts, and a take of somebody's real
voice would otherwise look exactly like one that is not for the whole of the
recording. The line beside the clock says which, and says it in yellow when the
microphone is being kept.

**If the device goes, the take is stopped and stored.** A microphone unplugged,
switched away by the operating system, or taken by something with more
authority, is a device that will not produce another sample, and a take left
running on one records silence while looking exactly like it is working. So the
Studio stops and seals what it has.

It does not discard what was captured: everything up to that point is a real
recording of something somebody said. It does not retry, and it does not move
the recording onto a different microphone, because you chose that one and a
program that quietly records you through another is a program deciding
something that is not its to decide. Anything else the platform reports is
shown and left alone: an underrun is not a reason to end a recording.

**Starting a take does not interrupt the call, and ending one does not end it.**
A recorder cannot be attached to a stream that has already started, so beginning
a take and ending one each restart the audio, which costs a short gap in what is
going out. Ending a take leaves the veiling running: somebody who has just
stopped recording has not asked to be heard in their own voice again. **stop**,
in the voice half, is what ends the veiling, and it stores a take that is still
running rather than discarding it.

| Control | What it is |
|---|---|
| **input / output** | Which microphone the voice comes from and where the veiled voice goes. Locked while a session is running, because changing the device under a running stream is not a change, it is a restart. |
| **several microphones, a guest each** | Turns the input picker into a guest list: a name and a microphone per person, up to eight, each veiled into a voice of their own and mixed into the output. |
| **start veiling** | Begins, at the engine strength shown below the devices. Nothing is kept unless a take is started. |
| **preview to my headphones** | The same engine to this machine's own output and nowhere else. The chosen output is deliberately ignored, so nothing listening on the cable hears it. If this machine's default output *is* a cable, you are told so rather than reassured. |
| **stop** | Ends the veiling. A take still running is stopped and stored first, never discarded. |
| **app lock / at rest** | The two passphrases that open the vault. Both, every time. Neither on its own opens anything, and an empty one is refused rather than treated as "no second factor". |
| **call it** | What this take will be called. A name is a label and nothing veils a name; it is sealed with the recording, so it is not readable from the disk, and it is still the thing that says who this is. |
| **what to keep** | The veiled voice, both, or the microphone unveiled. Before the button rather than after it, because a recording of somebody's real voice is not a thing to discover having made. Not remembered between runs, for the same reason group mode is not: a mode somebody forgets is on eventually records what they did not mean to record. |
| **start recording** | Begins a take, at the engine strength the rest of the window is set to, keeping the routing you are already hearing. |
| **stop and store** | Ends the take and seals it into the vault, and the veiling carries on. Samples that were dropped are reported rather than passed over, because a recording that is quietly short is the failure this path exists to avoid. |
| **the two bars** | What is going in, and what is coming out, while it happens. Two rather than one on purpose: a single output meter answers "is something being recorded" and not "is it being veiled", which is the question you are actually asking. Seeing the input move and the output move differently is the only thing on screen that shows the engine is between them. |

Locking the window closes the vault and stops the audio. A take that is still
recording when that happens is stopped and **stored** first, rather than
discarded: the vault is still open at that moment, and throwing away a recording
because an idle timer fired would be the worst thing the tab could do.

### recording an interview

Group mode is about a recording that already exists, so the steps for an
interview are:

1. **Set up and check first.** On the Studio tab, choose the microphone,
   press **preview to my headphones**, and listen. This is where you find out that the wrong device
   was selected, or that you are too close to the microphone and clipping.
2. **Start veiling** into the virtual cable, and point whatever is
   recording or calling at that cable rather than at the microphone. If you
   want a copy of the conversation as well, start a take: the vault is on
   the same tab and the take rides the session that is already running.
3. **Watch the strip.** It stays on screen while you work on other tabs. `in`
   moving and `out` flat means the engine has stopped or the cable has gone;
   `CLIPPED` means the input is too loud and is being cut off, which cannot be
   undone afterwards.
4. **Afterwards**, if the recording has several people in it and you want each
   one given a different voice, that is the **Group** tab and it works on the
   file.

### browser

What is in the vault, without opening any of it. The listing comes from a
sealed index, so reading it decrypts one small file rather than every
recording.

| Control | What it is |
|---|---|
| **the list** | Each recording's name, size and the date it was made, beside a small picture of its sound drawn in the look the export is set to. The date and not the time: a listing open on a screen in an office already says enough. The pictures are drawn in the background while the vault is open and are never written anywhere. |
| **rename** | Rewrites the index only. The audio is sealed under an identifier rather than a name, so renaming never re-encrypts anything and cannot lose a recording if it is interrupted. |
| **play** | Plays it straight out of locked memory. **Nothing is written to the disk**, so there is no copy to remember to shred afterwards. Stopping releases the samples, and so does locking the window. |
| **remove** | Asks first, and cannot be undone. |
| **preview page** | Writes the audio, a self-contained player page and its captions into a folder you pick. The page plays the recording, draws its waveform, lights whoever is speaking and moves a level under their name, and needs nothing installed. |
| **export** | Opens a form under the recording that asks what a recording tool asks: the sound, a video of it, or both; a container (MP4, MKV or MOV) and a codec; a quality, from a lossless master down to something small enough to send; the size and the frame rate; and the look of the moving wave, from a template for every theme and seven more. **The look, in detail** opens the typeface, the colours (each one colour or a gradient), how strongly the wave answers the sound, how many seconds of it are shown at once and how quickly it settles. **The sound is lossless whatever the picture is**: FLAC, ALAC or PCM, never a lossy codec. A combination `ffmpeg` would refuse is named in red with one that works, and the button is not offered until it is fixed. While a video is written, a bar counts its frames. Everything but a WAV needs `ffmpeg`, which VeilVoice does not ship and will not install; nothing is ever written over an existing file. |

**The level under each name, and what it means.** A lit circle says whose turn
it is. It says nothing about whether that person is mid-sentence or mid-pause,
and those look identical for as long as the turn lasts, so under each name is a
bar that moves with the sound. It is drawn from the same waveform underneath
it, which is why the two can never disagree.

It is the loudness of the **mix**, given to whoever the plan says is speaking. A
render produces one mixed track, so there is no separate signal per person to
measure. While one person is talking those are the same thing. Where two turns
overlap they are not, and both people show the same bar: that is what a listener
hears, and it is not a claim that each of them was that loud. Somebody whose
turn it is not shows nothing rather than a small amount, because a bar moving
for a person who is not speaking would be the one thing on the picture saying
something untrue.

Playback decrypts the take **whole**, into page-locked memory, rather than in
pieces. That is a property of the container rather than a shortcut: it is
sealed and authenticated as one thing, and an encryption that let you open the
first second without the rest would not be authenticating anything. What it
buys is the part that matters, which is that no plaintext file exists at any
point. What it does not buy is a footprint smaller than the recording, and an
hour of audio is an hour of audio in memory while it plays.

Anything taken out is written **unsealed**, and the tab says so before you
press anything. That is not a defect: a video nobody can open is not a video.
The voice in it is still veiled, because it was veiled before it was ever
stored; what leaves is an ordinary file of a voice that is not anybody's.

The folder is asked for every time rather than remembered. A remembered folder
is how the second export goes somewhere the first one was deliberately kept out
of.

What a vault sitting on a disk gives away is how many recordings there are and
roughly how large each one is. Not their names, not their dates, and not what
any of them is.

#### Decoy vaults

Under the listing is a dropdown that fills the folder with decoys. A decoy is
not a vault with weak contents, or one whose passphrase is written down
somewhere, or one holding harmless recordings. Any of those is a vault that
rewards cracking, and a decoy that rewards cracking teaches an attacker that
cracking works. It is a vault whose contents **never existed**: random bytes
sealed under a key made inside the call that writes it and dropped before that
call returns. Nobody holds it. Cracked, it yields bytes that parse as nothing,
which looks exactly like a wrong passphrase.

| Control | What it is |
|---|---|
| **how many** | Starts on what the free space allows: a twentieth of what is actually free where the vaults live, up to thirty-two. Where the system will not say how much is free, the panel says so and the number is a starting point rather than a measurement. |
| **make them** | Writes them. Each is the size the open vault is, down to the byte, including the size of its index. |

Your vault and its decoys are directories with opaque names, and the real one
is found by trying each until one opens, which only both passphrases do. That
is why there is no directory called `studio` to look for: a real vault at a
fixed name is told from a decoy by reading the name, and the decoys would be
worth nothing.

**What this buys, and what it does not.** It buys the cost of a search.
Somebody who takes the disk sees several vaults, cannot tell which holds
anything, and gets no signal from cracking one. It does **not** hide the real
vault from somebody watching the screen while you open it, from something
already running inside the computer, or from a backup taken before the decoys
were made.

One consequence worth knowing before you press it: decoys cannot be told from
the real vault by looking, which means **you** cannot tell them apart either.
Removing one afterwards is removing a directory you cannot open to check first.

### verify

Check that a download is the one that was published, without leaving the
window. This is the same check `veilvoice verify` does, and §7 walks through
it in full.

Drop the archive on the window and the hash list and signature beside it are
picked up automatically. One press then checks the signature over the hash
list, the archive against that list, every file you extracted out of it, and
all of it again through your own GnuPG if you have one.

The commands are also printed for you to run yourself. That is not decoration:
a program telling you that a download is genuine came out of that download.
Running the commands yourself is the part no program can do for you.

**What a pass proves** is written on the tab, and it is worth reading. A good
signature and a matching hash prove the file is the one the holder of that key
published. They do not prove it is safe, that the source compiles to it, or
that the key belongs to anybody in particular.

### settings

Where every choice the window remembers is made, and where they are kept.

| Page | What is on it |
|---|---|
| **Interface** | The colour scheme, which is every palette the website has. Whether the mark in the header animates, and whether the window icon does. How often the window draws while something is moving, and whether the header carries a live frame-rate readout. Whether the **install** tab is shown at all. |
| **Locking** | The app lock and the idle timer that turns it on. See §5 and §5.6. |
| **At rest** | Whether a result is sealed with the app-lock password as well, and where a vault lives if you keep one. See §5.8. |
| **Notifications** | How the window tells you a job has finished. |

The file itself is plain text, one `key = value` a line, at
`%APPDATA%\veilvoice\settings.conf` on Windows,
`~/Library/Application Support/veilvoice/settings.conf` on macOS and
`${XDG_CONFIG_HOME:-~/.config}/veilvoice/settings.conf` on Linux. Nothing in it
is secret and none of it is a password.

### install

Only there when you are running a portable copy, and it removes itself once
VeilVoice is installed: a program offering to install itself when it already is
tells you something untrue about what you are running. There is a tick under
settings to hide it on a portable copy too.

The install it offers is deliberately small. It copies the VeilVoice programs
beside this one into your own program directory and adds that directory to your
PATH, so that typing `veilvoice` in a terminal works. No administrator rights
are asked for, no service is created, and nothing is written outside your own
account.

**Companion software** is listed on the same tab, and none of it is part of
VeilVoice or required by it. Each entry names one program, says who makes it
and under what licence, says whether it was found, says what still works
without it, and gives the one command that would install it. VeilVoice never
runs somebody else's installer, and anything needing root prints the command for
you to run in a terminal where you can see what you are approving.

The list is `ffmpeg`, a virtual audio cable for your system, GnuPG and Audacity.
Where a render tells you `ffmpeg` is missing, it names this tab, because a
message about something you cannot act on from where you are standing is only
half a message.

**Nothing here is downloaded by VeilVoice.** An install runs the package manager
your machine already has, which is the same arrangement as everywhere else in
this program: no HTTP client is shipped, and three checks in the build say so
on every commit. Stopping one part-way and starting again continues rather than
beginning from nothing, because your package manager keeps what it had already
fetched. That is its behaviour rather than VeilVoice's, and it is said that way
round because VeilVoice does not manage those files and will not promise for
every installer on every system.

**"Look again"** re-runs the search. It looks for each program in turn, which
takes a moment on a machine with several of them, so it says it is working while
it does. It used to do that inside the frame it was drawing, which made the
window look as though it had hung.

### monitor

Which applications are holding your microphone and camera, with a log of starts
and stops, and an indicator in the header on every tab. On a platform that
cannot see this, because macOS exposes no public interface, the tab says so. An empty
list from a blind monitor is a false reassurance and is never shown as good
news.

### lock

Set, change or remove the app lock, and lock immediately. See §5.

### about

Crate versions, licence, the typeface in use, and a plain statement of what
VeilVoice protects and what it does not.

#### How the window is drawn

Two lines: what was asked of the platform, and what the driver actually gave.

VeilVoice asks for a hardware context and accepts a software one. That is why
it opens in a virtual machine, over a remote desktop and on a machine with no
graphics card at all; demanding hardware would turn every one of those into a
program that does not start.

The Settings tab has one tick that turns the asking off. It is there for the
case asking cannot cover: a driver that accepts the request and then draws
badly, which happens on hybrid-graphics laptops that hand over the wrong
adapter and on drivers whose OpenGL path is broken in a way that shows as a
black window. Nothing in the program can detect that, because from inside it
looks like success, so it is a switch rather than something measured. It takes
effect at the next launch, because the choice is made before the window exists.

#### How often it draws

The window draws nothing at all while nothing is happening, which is what keeps
it off a laptop battery. While something *is* moving, it draws at the display's
own rate.

Nothing asks the operating system what that rate is, because neither library
this window is built on will say. It is measured instead: a window that waits
for the display cannot draw faster than the display shows, so the interval
between frames while something is animating *is* the display's rate, and the
middle value of the last thirty-two of them is the figure the About tab
reports. A single slow frame cannot move it.

**Settings can pin it**, under animation, to anything from 30 a second up to
1000 instead of matching the display: the rates panels are sold at, and two
above them for displays ahead of that list. Lowering it is a choice to make
for a battery rather than for smoothness, since the window waits for the
screen either way. Raising it above what the panel does changes nothing you
can see, for the same reason.

Matching the display is the default and needs no help: the measurement covers
every rate in that list, so a 360 Hz or a 500 Hz panel is found and used
without being told. Until the first thirty-two frames have been timed the
window assumes 60.

The About tab shows what it is aiming at, what it measured the display to be,
how many frames it is drawing a second and how many arrived late. A frame that
arrives more than half again later than it should have is counted late. If that
keeps happening for two seconds together the window says so once, with what it
is drawing with, because software rendering and a struggling GPU are different
problems. Turning on the header readout puts the same two numbers where you can
watch them.

#### Where this copy keeps things

The tab lists the exact folders in use on this computer: the program itself,
the settings folder everything else sits in, the settings file, the app lock,
the vaults, the policies, the palettes and the crash report. Each one is worked
out on the machine rather than written down, and each is different on Windows,
macOS and Linux, so a guess in a document would be worse than nothing: somebody
told the wrong directory deletes the wrong directory.

The app lock's own file **names** are not shown, only the folder. They are
derived from an index rather than fixed, which is deliberate and is described
as obscurity in the source: what it buys is that a search of a disk for a known
filename misses, and printing the names in a window would hand that back to
anybody standing behind you.

#### Portable, and how to make it so

A line above the list says which of two arrangements is in force.

By default the state goes in this platform's own configuration directory.
**Put a folder called `veilvoice-data` next to the program and it goes in there
instead**, so a copy on a memory stick keeps its settings, its vaults and its
lock on the stick. Remove that folder and it goes back to the platform
directory.

It is opted into rather than detected. "Beside the program if that is writable"
would move an ordinary installation's state the day somebody unpacked it
somewhere writable, and the symptom would be an empty vault: everything still
on the disk and the program looking in the other place.

Neither switch moves anything. What is already in the other place stays there,
and the About tab is how you see which one is being read.

#### Installing a portable copy

The Install tab asks what should happen to the folder beside the program, and
the install button waits for the answer. There is no sensible default: somebody
moving off a stick onto their own machine wants the settings carried over, and
somebody installing on a shared or borrowed machine wants them left where they
are, because the wrong guess copies their vault onto a computer that is not
theirs.

Carried means **copied**, never moved. Anything already in the configuration
directory is left alone and named in the report, and the folder beside the
program is untouched, so both copies work afterwards and you decide what to do
with the stick.

---

## 4. The command line

`veilvoice`. Everything the app does, over SSH, in a container, or on a machine
with no GUI toolkit at all.

```bash
veilvoice anonymise interview.mp3 -o clean.wav    # writes clean.wav.veil
veilvoice anonymise interview.mp3 --encrypt-to friend.pub
veilvoice anonymise interview.mp3 --encrypt false # warns, then asks
veilvoice decrypt clean.wav.veil -o clean.wav

veilvoice live --output "CABLE Input (VB-Audio Virtual Cable)"
veilvoice devices

veilvoice clean photo.jpg                         # EXIF, GPS, tags
veilvoice encrypt notes.wav
veilvoice keygen
veilvoice lock set
veilvoice watch                                   # who is using the mic/camera
veilvoice shred secret.wav                        # irreversible
veilvoice info
```

Every command takes `--help`.

### Flags worth knowing

| Flag | Effect |
|---|---|
| `--intensity 0.0–1.0` | How far pitch and formants move. Default 1.0. |
| `--keep-accent` | Leaves intonation, accent and vocal tract intact. Weaker; use only if you know why. |
| `--reseed-secs N` | Seed roll interval. 0 keeps one stream for the session. |
| `--preview` | On `live`: sends the veiled voice to this machine's own output rather than to a virtual cable, so you hear it and nothing else does. Use headphones. |
| `--no-monitor` | On `live`: does not draw the level meters. For a terminal that is being logged or read by something other than a person. |
| `--clean-metadata false` | Keeps tags on the written file. On by default. |
| `--encrypt false` | Writes the recording in the clear. On by default; prints what you are giving up and waits for you to type `UNENCRYPTED`. |
| `--encrypt-to key.pub` | Seals to a recipient's hybrid public key instead of a passphrase. |
| `--yes` | Skips that confirmation, for scripts that already mean it. |

### Where did my WAV go?

`anonymise` seals its output, so `-o clean.wav` produces `clean.wav.veil`. Open
it with:

```bash
veilvoice decrypt clean.wav.veil -o clean.wav
```

If you genuinely want a bare WAV, `--encrypt false` still does that. It will tell
you what that costs first.

---

## 5. The app lock

VeilVoice can sit behind a password of its own, so someone who picks up your
unlocked computer cannot open it, see which files you have processed, or start a
live scramble.

```bash
veilvoice lock set        # choose a password
veilvoice lock status     # is one set, and is it rate limited right now?
veilvoice lock change
veilvoice lock remove
```

The desktop app has the same controls under its **lock** tab, plus a **lock**
button in the header that locks immediately and clears the session passphrase.

`--path` puts the lock in one named file instead, somewhere of your choosing.
Without it, the lock goes where §5.2 describes.

### 5.1 Read this part

**The app lock is not tamper-proof, and cannot be.** A program running on your
computer has nowhere to hide a secret from that computer. Anyone holding the
disk can attack the stored password hash offline, and given enough access can
still remove the lock entirely.

What it does buy is real, and it is worth being precise about which parts are
which, because two of the four things below are speed bumps and two are not.

**Real, and the reason the lock exists:**

- It stops **casual access**, meaning the person who sits down at your unlocked
  session. That is a common threat, and a genuine one.
- Three attempts are free, then the wait doubles: 5 s, 10 s, 20 s, up to
  fifteen minutes, and the count is **written to disk**, so killing the app
  does not reset it. Somebody who edits the file directly still defeats this;
  see §5.3.
- Argon2id at 256 MiB makes each offline guess expensive. That helps a good
  passphrase and does not save a bad one.

**Real, and new:**

- Each stored lock carries an **authentication tag** computed with a key that
  exists only while your correct passphrase is in memory. If somebody swaps the
  stored password for one of their own, or weakens the Argon2id cost so a guess
  becomes cheap, the next time you unlock, VeilVoice tells you. The report is
  written down, so it survives a restart, and clearing it asks for your
  passphrase, so the person who caused it cannot dismiss it.
- The lock is kept in **two copies** (where they live is in 5.2). Deleting one
  does not remove the lock: the other puts it back, and you are told it
  happened.
- On Linux and macOS, when VeilVoice is run with administrator rights, the
  second copy is written under `/etc/veilvoice` and is thereafter not writable
  by an ordinary user. Removing the lock then needs `sudo`. VeilVoice never
  asks for that privilege and never elevates itself; it uses what it already
  has. On Windows the equivalent needs an access-control list VeilVoice does
  not set, so there the second copy is a second copy and nothing more.

**Not real, and not counted as security anywhere:**

- The two files have **unguessable names** and their contents are **masked**,
  so a search of your disk for the string `VEILLOK1` finds nothing and a backup
  rule written against `applock.bin` misses. The names come from a value in an
  index file at an obvious path, because something has to be findable or
  VeilVoice could never open its own lock again. Anybody who reads that index,
  or reads the source, recomputes both names in a second. This is obscurity. It
  makes careless deletion and casual searching harder and it stops nobody who
  is paying attention.

If someone taking your disk is the threat, the answers are full-volume
encryption (LUKS, BitLocker, FileVault) and the at-rest encryption above. Not
this.

### 5.2 Where the lock is kept

In your platform's configuration directory: `%APPDATA%\veilvoice` on Windows,
`~/Library/Application Support/veilvoice` on macOS, `$XDG_CONFIG_HOME/veilvoice`
or `~/.config/veilvoice` on Linux.

Inside it you will find `applock.index`, which is sixteen random bytes, and two
files whose names are derived from it. The second copy is in the same directory
unless VeilVoice was run with administrator rights, in which case it is under
`/etc/veilvoice`.

`veilvoice lock status` prints the directory rather than the file names, since
the names carry no meaning for a reader. If you delete `applock.index`, both
copies become unreachable and the lock is gone. Treat that file as part of the
lock rather than as scratch.

### 5.3 What the tag does not cover

The failed-attempt counter and its timestamp sit **outside** the authentication
tag, and the reason is unavoidable rather than an oversight: they are written at
the one moment the tag key does not exist. A wrong passphrase has to be counted,
counting it means writing the file, and that write cannot be authenticated by a
key only a right passphrase produces. Putting them inside would mean either
reporting every honest typo as tampering or not counting failures at all.

So the rate limit is exactly as defeatable by a text editor as it always was.
The tag covers the parts an attacker actually wants to change: the stored
password, the Argon2id cost, and the tamper report itself.

Two other things it does not cover. Replacing the lock wholesale with one the
attacker created is not detected, because their record is authentic under their
own passphrase. The second copy is what stands in the way of that, not the tag.
And restoring an older copy of your own lock file, to wind the report back, is
not detected either.

### 5.4 Two passwords by default, and one if you choose it

The app lock and the recording passphrase are separate secrets by default. If
one password did both, opening the app would be the same act as unsealing
everything it had ever written. VeilVoice keeps the two derivations domain
separated, so typing the same passphrase in both places still does not produce
two copies of one value, though one guess would then open both.

**You can now choose to have one.** On the **Lock** tab, under how recordings
are sealed, there is a third option beside *passphrase* and *public key*: **app
lock**. With it on, every recording VeilVoice writes is sealed with your
app-lock password automatically, with nothing else to set up and nothing else
to remember. The choice is remembered between launches.

Read this before turning it on:

- **One password now opens the application and everything it has ever
  written.** Somebody who makes you unlock VeilVoice in front of them has
  opened the archive, not just the session. That is the entire cost, and it is
  the reason the two are separate by default.
- **Forgetting that password loses the recordings**, not just a session.
  Without this on, forgetting the app-lock password costs you the lock and the
  fix is deleting it. With it on, deleting the lock does not help: the
  recordings are encrypted, and there is no recovery.
- **The recordings do not depend on the lock file.** Each file carries its own
  salt and cost, so `veilvoice decrypt` opens it with the same password on any
  machine, with or without a lock. Removing the lock does not lock you out of
  anything.
- **It takes effect at the next unlock.** The password is taken as the lock
  opens, because that is the only moment it exists. Turning the option on
  mid-session tells you to lock and unlock again, rather than quietly writing
  the next recording unencrypted.

Only offered when an app lock is set, because there is nothing to seal with
otherwise.

### 5.5 If you forget the app-lock password

Delete `applock.index` and the two files beside it, in the directory §5.2 names.
That is not a backdoor: it is the same thing anyone with access to your files
could do, which is exactly why the lock is described as protecting against
casual access rather than as a security boundary.

If the second copy was written under `/etc/veilvoice`, removing it needs `sudo`.

The unlock screen does not show any of this. It says the app is locked and asks
for the passphrase, and nothing else. The person reading a locked window is
either its owner, who does not need the file's location at that moment, or
somebody who picked the machine up, who should not be handed it at all.

Forgetting a **recording** passphrase is different. There is no recovery, by
design.

---

## 5.6 Locking the window when you walk away

Off unless you turn it on, under **Settings, Locking**.

When it is on, choose how long from the list, which runs from five minutes to
two days, or type your own: `90m`, `2h`, `1d`. Typing a value outside the list
widens the list to hold it, so the range is yours rather than ours. There is a
button to put it back.

**Starting a long job does not count as using the window.** That is deliberate,
and it is the case the feature exists for: somebody who starts a render and
leaves the room has left the room, and the recording being produced is the thing
worth locking away.

The countdown runs on the window's own clock, not the system one, so changing
the machine's time neither brings the lock forward nor pushes it back.

## 5.7 VeilVoice checking its own files

The first time VeilVoice runs it writes down what its own program file looks
like: the size and a SHA-256. Every launch after that it checks the file against
that record and shows the answer on the **Lock** tab. Nothing has to be turned
on and there is no command to remember, which was the whole problem with
`veilvoice guard init` being a command.

**With an app lock set**, the record is sealed under your app-lock passphrase,
and the check runs at the moment you unlock, because that is the one moment the
passphrase exists. Somebody who changes the program file then has to change the
record too, and to do that they need your passphrase.

**With no app lock**, there is no passphrase to seal it with, so the record is
written in the clear and the **Lock** tab says so in those words. It still
catches a file that changed by accident, a half-finished update, or a careless
overwrite. It does not catch somebody who thought to rewrite the record as
well, and a record sealed under a key kept beside it would be a decoration
rather than a protection.

Either way this **detects**; it does not prevent. And it cannot tell an update
you installed from a file somebody swapped, because on disk those look
identical. If you have just updated, a report of a change is the update.

The record is taken at first launch rather than at install, because installing a
package runs as an administrator and the record belongs to the user account that
will run the program. A record written into the administrator's own
configuration directory would describe nothing anybody checks.

`veilvoice guard init`, `check` and `status` still work, read the same record,
and can watch more files than the window does. See §4.

## 5.8 Saving into a Cryptomator vault or a VeraCrypt volume

VeilVoice can write every veiled recording straight into an encrypted folder you
already have, instead of leaving it beside the original. The **Lock** tab has a
section called **Where recordings go**.

It looks for a mounted Cryptomator vault or VeraCrypt volume and offers what it
finds. If it finds nothing, point at the folder by hand and say which of the two
it belongs to; a folder you chose yourself is treated exactly like one that was
found, including the question below.

**VeilVoice never opens or closes these for you, and never asks for their
password.** Unlock the volume in its own program first. Mounting your encrypted
storage is your act, taken in the tool you chose, and a voice de-identifier is
not the program to be doing it on your behalf.

### The hidden-volume question

If you choose a **VeraCrypt** volume, VeilVoice asks one question before it will
write anything, and will not start a job until you answer:

> Does this container have a hidden volume inside it?

It asks because it cannot tell, and neither can anything else. A VeraCrypt
container can hold a second volume inside the free space of the first, so that
somebody forced to hand over a password can open the outer one truthfully while
the inner one stays unprovable. That only works because the two are
indistinguishable from outside.

The danger is specific. **Writing into the outer volume of a container that has
a hidden one can destroy the hidden data**, because the outer filesystem does
not know the inner one is there and will allocate over it. VeraCrypt has a
protection mode for this and it needs the hidden volume's password, which
VeilVoice does not have and will not ask for.

So there are three answers and they do different things:

| Answer | What happens |
|---|---|
| No hidden volume | VeilVoice writes there |
| This is the hidden one | VeilVoice writes there; you are already inside the hidden volume, which is safe |
| This is the outer one | VeilVoice refuses, and says why |

Cryptomator is not asked, because it has no such concept and a question with no
meaning only teaches people to click through questions.

A destination you have not answered for **blocks the job**. It does not quietly
fall back to writing beside the original, because a recording sitting outside a
vault while you believe it is inside one is exactly what this is here to
prevent. If the volume is locked when you come to use it, VeilVoice says so
rather than writing into the empty mount point.

### 5.9 Encrypt the disk as well

An encrypted volume protects the files inside it. It does not protect the
temporary files, swap or hibernation image, thumbnails or recently-opened lists
your system writes about them, and any of those can outlive the recording.

Encrypt the whole disk too:

| System | Use |
|---|---|
| Windows | BitLocker |
| macOS | FileVault |
| Linux | LUKS or LUKS2 |
| OpenBSD | `softraid -C` |
| FreeBSD | GELI |

This is defence in depth, not a second lock on the same door. The volume
protects the file; the disk protects everything the system wrote about the file
without being asked. A veiled recording inside a Cryptomator vault on an
encrypted disk is encrypted by two independent tools, and what that buys is not
extra strength so much as independence: a defect in one is not a defect in both.

## 5.10 An interview, start to finish

The commonest thing people ask VeilVoice to do, in the order it happens. This is
also how to veil the person you were interviewing rather than only yourself.

### Step 1: get the sound out of what you recorded

If you recorded in OBS, or anything like it, you have a `.mkv` or `.mp4`
holding a video track and an audio track. VeilVoice reads audio:

```bash
veilvoice import interview.mkv          # writes interview.wav
```

That needs `ffmpeg`. VeilVoice does not ship one and will not install one; when
it is missing you get the exact command printed, to run yourself or after
installing it. `--dry-run` prints it without running anything.

Already have a `.wav`, `.mp3`, `.flac`, `.ogg`, `.m4a`, `.aac` or `.opus`? Skip
this step; those go straight into `anonymise`.

### Step 2: write a plan, so each person gets their own voice

Running an interview through `anonymise` gives **both people the same voice**.
That is private and useless: nobody can tell a question from its answer. A plan
gives each speaker their own destination voice.

**VeilVoice will not work out who is talking.** That is speaker diarisation, it
needs a trained model, this project ships none and asks no server, and a wrong
guess would either merge two people or invent a third with nothing in the output
showing it. So you tell it. A plan is a text file:

```text
VEILCONV1
title    Interview with Sam
speaker  0  Me
speaker  1  Sam
turn  0.000   4.200  0  So, how did it go?
turn  4.100  19.050  1
turn 19.000  22.400  0  And after that?
```

Line by line:

| Line | What it is |
|---|---|
| `VEILCONV1` | The first line of every plan, so the file says what it is |
| `title` | What the recording is called, shown in the player |
| `speaker  <n>  <name>` | One per person. The number is how turns refer to them |
| `turn  <from>  <to>  <speaker>  [words]` | One per stretch of speech, in seconds |

The words on a turn are optional. With them the subtitles carry what was said;
without them they carry the speaker's name, which is still enough to follow a
conversation whose voices have all been replaced.

Overlapping turns are fine. People talk over each other, and VeilVoice mixes
them rather than picking a winner.

**Anything no turn claims is silenced, not passed through.** A gap in a plan
must never put a real voice into the result, and how much was silenced is
printed so you can tell a deliberate pause from a plan that missed a minute.

Check a plan before spending time on a render:

```bash
veilvoice conversation inspect interview.plan
```

It prints who is in it, which voice each gets, and any overlaps.

### Step 3: render it

```bash
veilvoice conversation render interview.plan interview.wav -o veiled.wav
```

Every speaker comes out with their own voice and every voiceprint is destroyed,
including the interviewee's. Subtitles are written beside the audio in both
formats, and a self-contained player page comes with it that needs nothing
installed.

**None of it is encrypted, unlike `anonymise`.** Seal the audio afterwards with
`veilvoice encrypt` if it matters. Everything a render writes is created
readable only by your account, which is a file permission and nothing more: it
does not survive a copy, a backup, or anyone who has the disk.

And read the subtitles before sending them anywhere. They carry the names you
typed and the words you typed, in plain text, and nothing veils a name.

### Step 4: a video, if you need one

Somewhere that will not accept an audio file:

```bash
veilvoice video veiled.wav              # writes veiled.mp4
```

A black picture for the length of the recording. The picture is not the point
and does not pretend to be. Needs `ffmpeg`, same as step 1.

### Recording each person on their own microphone instead

If your recording already has one channel per person, the split is exact and
there is no plan to write. That is the better arrangement whenever you can
manage it: no times to type, and no chance of typing them wrong.

## 5.11 Policies: settings somebody else decided

For a newsroom, a clinic, a legal team: one person writes down what VeilVoice
must do on every machine, and the machines hold to it.

### The one idea worth understanding first

**A policy can only make VeilVoice stricter.** There is no requirement that
turns encryption off, none that lowers the de-identification floor, none that
disables the app lock, and there is nowhere in the file to write one.

That is what makes the whole thing work without a privileged service or a key
hidden in the program. A policy has to be readable at every launch to be
applied at every launch; if reading it needed a password, you would type one
every time. So the file is plain, and the protection is in its *shape*:
somebody who edits it without the passphrase can do exactly one thing, which
is make that machine stricter than its owner asked for. A nuisance, not a
privacy failure.

The sealed copy beside it is what proves the policy in force is the one that
was written.

### Writing one

The file is `policy` in VeilVoice's own folder, and it is plain text:

```
VEILPOLICY1
note  Newsroom standard, agreed 2026-03
require  encrypt-recordings
require  clean-metadata
require  app-lock
require  minimum-intensity  60
```

Two details the file is strict about, because it refuses rather than guesses:

- **`VEILPOLICY1` on the first line.** A file without it is rejected.
- **Two spaces** between a keyword and its value, not one and not an `=`. The
  same between `minimum-intensity` and its number.

`veilvoice policy status` prints the policy in force in exactly this form, so
the quickest way to get the syntax right is to write one requirement, run it,
and copy what it prints back.

The five requirements, and each one only tightens:

| `require` | What it insists on |
| --- | --- |
| `encrypt-recordings` | Every veiled recording is encrypted before it is written. No plaintext output. |
| `clean-metadata` | Metadata is stripped from what VeilVoice writes. |
| `neutralise-accent` | Accent neutralisation is on, not optional. |
| `app-lock` | An app lock must be set. VeilVoice will not run without one. |
| `minimum-intensity  N` | The de-identification floor, as a whole number from 0 to 100. A user may go higher, never lower. |

### Sealing it, so it cannot be quietly rewritten

```bash
veilvoice policy status          # what is in force, and whether it is sealed
veilvoice policy seal            # asks for a passphrase, writes the sealed copy
veilvoice policy verify          # does the plain file still match the seal?
```

`verify` exits non-zero if the two disagree, which is what a scheduled check
should look at. Removing a policy is `veilvoice policy remove`, and it asks.

### What a sealed policy is not

It is **not enforcement**, and the distinction matters:

- Anything that can write VeilVoice's own executable can replace VeilVoice, and
  no file it reads can stop that.
- Anything running as the user can delete the policy outright.

What a seal buys is that a policy cannot be *quietly rewritten into something
weaker*. Deletion is a different question, and it has a different answer: put
the policy files into a tamper manifest with `veilvoice guard`, and their
removal shows up there.

### The honest deployment shape

1. Write the policy on one machine and seal it.
2. Copy both files, the plain one and the sealed one, to each machine.
3. Add them to that machine's tamper manifest.
4. Have something run `veilvoice policy verify` on a schedule and report
   non-zero.

None of that needs a server, and none of it needs VeilVoice to run as anything
but the person using it.

---

## 5.12 A whole session in the desktop app, start to finish

The path most people actually want, in the window rather than the terminal.

**1. Check what you downloaded.** Verify tab. Drop the archive on it, or point
it at the folder. It checks the signature over the hash list first, then the
archive against that list, then every file you extracted. Green all the way
down before anything else. Section 6.5 says what each step proves.

**2. Answer the setup.** On a first run VeilVoice asks four things: how it
should look, a password for the application, a password for your recordings,
and whether the window locks itself when you walk away. Every one can be
skipped and changed later, and the second one is worth reading rather than
clicking past: it is also what encrypts VeilVoice's own files.

A fifth card ends it and asks nothing. It reads this computer and says what it
found: where recordings will go and how much room is free there, put as roughly
how many hours of veiled audio that is; how many devices there are to record
from and play to; and what the window will ask the graphics driver for, with
the tick that turns that off. Nothing on it is a number written into the
program, and where the machine will not answer it says so rather than showing a
figure nobody measured.

**3. Pick where output goes.** Settings, or the Anonymise tab. If you keep a
Cryptomator vault or a VeraCrypt volume, point VeilVoice at it now and answer
the hidden-volume question, because it will not write anything until you have
(section 5.8).

**4. Veil the recording.** Anonymise tab: choose the file, choose an intensity,
render. With a recording password set, what lands on disk is encrypted.

**5. Listen to it.** Not optional. Play the result and satisfy yourself the
voice is not recognisable to somebody who knows the speaker. No measurement
substitutes for this.

**6. Check it back.** Verify tab again if you are sending it somewhere, and
`veilvoice guard` if you want VeilVoice to notice its own files changing.

For several speakers at once, that is the Group tab and section 5.10, which
walks through an interview from the raw file to a finished render.

---

## 5.13 If VeilVoice keeps closing on Windows

A brand-new application that few people have run yet has, in antivirus terms, a
low reputation, and a low-reputation program that reads a microphone and writes
encrypted files is the shape some scanners are built to be wary of. Occasionally
one closes VeilVoice by mistake.

VeilVoice notices this itself. If a run ends without a clean shutdown and it did
not crash on its own, and an antivirus product is installed, the next launch
shows a plain notice: which product was found, that a new app is sometimes
stopped as a precaution, that you would normally have seen an alert from that
product too, and that adding an exclusion is worth doing only if you actually
keep seeing the problem. Nothing is hidden from your antivirus and nothing on
your system is changed; it is one paragraph of context so a vanished window is
not a mystery.

Because VeilVoice is offline, reproducible and signed, you can establish that it
is genuine before excluding anything: the Verify tab, or `veilvoice verify`,
walk through it. An exclusion is your decision to make, and only worth making
once you have checked.

## 6. Things VeilVoice will not do

Read this twice. Misunderstanding it is the only way this software gets someone
hurt.

- **It does not hide what you said.** The words are preserved on purpose and can
  be transcribed. Encrypt the file, which is now the default, if the content
  must stay secret.
- **It does not fully remove a strong accent.** Its melody and colour go; which
  phonemes you actually produced cannot be changed by any filter.
- **It does not sanitise the background.** Room acoustics, other voices, a
  passing siren.
- **It does not hide your speaking rate** or rhythm. A weak biometric, but a
  real one.
- **It does not help against an attacker already running code on your machine.**
- **It does not clean the filename**, the filesystem timestamps, or the channel
  you send the file over.
- **The app lock is not tamper-proof**, as above.
- **Secure erase is not reliable on flash storage.** `shred` overwrites in
  place, which works on a spinning disk; wear levelling on an SSD, SD card or
  USB stick leaves the original blocks where no software can reach them. Full
  volume encryption is the answer that works.

---

## 6.5 The verifier, `veilvoice verify`

One job: deciding whether the download you just made is the one that was
published.

Until 0.1.18 this was a third binary, `veilvoice verify`, shipped beside the
other two so it was usable *before* you trusted them. That argument was always
thinner than it looked -- the separate program came out of the same archive as
everything else, so trusting it was the same act of trust -- and it cost every
user a second file to find and a third name to learn. It is part of `veilvoice`
now. The check is identical: the same code, in `veilvoice-check`, that the
desktop application's Verify tab has always called.

If you would rather not use a terminal at all, the Verify tab does the whole of
this with the same code underneath.

### Just run it

```bash
veilvoice verify
```

With no arguments it looks for a release around it: the folder you are in, the
folder above, the one the program itself is in, and Downloads and Desktop. If
it finds an archive with a `SHA256SUMS` and a signature beside it, it checks
everything without being told anything.

That is the intended way to use it. Unpack the archive, run it inside the
folder, read the verdict.

### What one press actually checks

Four things, in the order that makes each one worth checking:

1. **The signature over the hash list.** Before the hashes, always. Whoever
   could replace your download could replace `SHA256SUMS` beside it, and the
   two would agree perfectly. The signature is what makes the list worth
   comparing against, and the fingerprint is what makes the signature worth
   checking.
2. **The archive against that list.**
3. **Every file you extracted out of it**, against a signed contents list
   published with the release. An archive can be genuine and a file inside your
   extracted copy still be wrong.
4. **All of it again through your own GnuPG**, if you have one. See below.

### Pointing it at something specific

```bash
veilvoice verify auto ~/Downloads          # look here, not wherever I am
veilvoice verify file veilvoice.tar.gz     # this file, against SHA256SUMS
```

A folder you name that does not exist is an error, not an invitation to go and
check somewhere else. That distinction cost a finding: the fallback through
Downloads and Desktop is right when nobody said where to look, and wrong the
moment somebody does.

### The second opinion, and why you want one

VeilVoice checks the signature itself, in Rust, with the signing key compiled
in. That check needs nothing installed and works on every platform.

It also came out of the download it is checking. **A tampered release ships a
tampered verifier.** That is not a bug to be fixed; no program can vouch for
itself.

So the commands are printed for you to run yourself, and the desktop
application will run your GnuPG if you ask it to:

```bash
veilvoice verify                # what to check, and where the files come from
veilvoice verify --script       # a shell script that uses gpg and nothing of ours
```

The script is about sixty lines. Read it before running it: the entire reason
to use it rather than `veilvoice verify` is that it is not this project's code.

#### The same check on every system

`veilvoice verify` on its own is the same command everywhere. It hashes the
files itself, checks the signature itself, needs **no GnuPG, no network and no
hash tool from your system**, and that is why it is the first thing this section
offers rather than the last. A reader on FreeBSD, OpenBSD or NetBSD has nothing
to translate.

The second opinion is where systems differ, because it runs *your* tools rather
than ours, and the hash tool is spelled differently on each. Ask for the one
your system has:

```bash
veilvoice verify --script                  # the one for the machine you are on
veilvoice verify --script --system bsd     # or name it: linux, macos, bsd
```

| Your system | The script it writes | What that script runs to check the hashes |
|---|---|---|
| Linux, and WSL | `verify-veilvoice.sh` | `sha256sum -c SHA256SUMS --ignore-missing` |
| macOS | `verify-veilvoice-macos.sh` | `shasum -a 256 -c SHA256SUMS --ignore-missing` |
| FreeBSD, OpenBSD, NetBSD | `verify-veilvoice-bsd.sh` | `sha256 -c SHA256SUMS` |

Those three rows are checked against the program in this project's own test
suite, so a command here that the program no longer prints fails a build rather
than being read by somebody.

**Installing GnuPG on a BSD**: `sudo pkg install -y gnupg` is FreeBSD's
spelling, and OpenBSD and NetBSD use tools of their own. This project has not
run those, so it does not print them: use your system's package manager. If you
would rather not install anything, `veilvoice verify` with no arguments is the
route that needs nothing, and the website's checker is the other one.

**The website's checker** hashes the file in your browser, with JavaScript, and
uploads nothing. It is the same arithmetic on every system, so a BSD reader with
a browser has a third route that needs no terminal at all.

The reproduce script is per system in the same way, and `veilvoice verify
--build-script --system bsd` writes `reproduce-veilvoice-bsd.sh`.

### The strongest check, which no program here can do for you

Rebuild the release from source and compare:

```bash
veilvoice verify --build-script > reproduce-veilvoice.sh
sh reproduce-veilvoice.sh v0.1.23
```

A hash proves the file is the one whose hash was signed, and says nothing about
what is inside it, because the same person signed both. Rebuilding moves the
question from "do I trust the publisher" to "do I trust the source", and the
source is here to read.

### What a pass proves, and what it does not

A good signature and a matching hash prove the file is the one the holder of
that key published. They do **not** prove it is safe, that the source compiles
to it, or that the key belongs to anybody in particular. Compare the
fingerprint against the website and this README, from somewhere other than the
download you are checking:

```
8101FB3BB28D02FB239E0CDF9CC1C7E7A9B5833A
```


---

## 7. Getting help, and checking for yourself

Nothing here asks for trust. The properties above are asserted by the test
suite:

```bash
cargo test --workspace
cargo run -p veilvoice-core --example spectrum_report
```

The code has been **audited by tilas01**, who wrote it. That is a maintainer
audit and is worth what a maintainer audit is worth: it catches what the author
can see. **No external firm or independent researcher has reviewed this code.**
Until one has, the strongest verification available to you is the source, which
is written to be read.
