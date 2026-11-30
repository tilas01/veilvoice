<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
# shared-assets

Everything that more than one part of VeilVoice shows or depends on, kept once, here, so no copy can drift from another. The README, the documentation and the wiki link to these files directly, so they display in a clone with no network. The [website](https://tilas01.github.io/veilvoice-website/) copies them when it is built from this repository.

Every picture here is generated. Change the generator, not the picture: the checks fail if a picture no longer matches the code that draws it.

## The project's identity

| File | What it is | Used by | Made by |
| --- | --- | --- | --- |
| [`banner.png`](banner.png) | The banner, still | Link previews, the website's no-JavaScript edition | [`assets/generate.py`](../assets/generate.py) |
| [`banner.gif`](banner.gif) | The banner, animated | The top of the [README](../README.md), the website | [`assets/generate.py`](../assets/generate.py) |
| [`banner-animated.png`](banner-animated.png) | The banner as an animated PNG | The website, for browsers that draw APNG | [`assets/generate.py`](../assets/generate.py) |
| [`icon.png`](icon.png), [`icon-32.png`](icon-32.png) | The icon, large and at its true size | The website's favicon and header, the documentation | [`assets/generate.py`](../assets/generate.py) |
| [`veilvoice-signing-key.asc`](veilvoice-signing-key.asc) | The public key every release is signed with | Built into `veilvoice-verify` and the desktop app; fetched by [the install guide](../docs/INSTALL.md) | Written by hand, once |
| [`fingerprint.txt`](fingerprint.txt) | That key's fingerprint | The README, the documentation, the website, and the tests that check the key | Written by hand, checked by the tests |
| [`palette.css`](palette.css) | Every colour scheme, twelve named colours each | The desktop app, the video renderer, every generated picture, the website | Written by hand, read by all of them |

## Pictures in the documentation

| Folder | What is in it | Used by | Made by |
| --- | --- | --- | --- |
| [`banners/`](banners) | A banner for every crate and every source file | The per-crate and per-file pages in [`docs/files/`](../docs/files) and the wiki | [`tools/docs/generate.py`](../tools/docs/generate.py) |
| [`diagrams/`](diagrams) | Which file names which, and which function calls which | The same pages | [`tools/docs/generate.py`](../tools/docs/generate.py) |
| [`graphs/`](graphs) | Every crate's and file's history, and what the roadmap holds for it | [`graphs/README.md`](graphs/README.md), the website's reference | [`tools/graphs/generate.py`](../tools/graphs/generate.py) |
| [`changelog/`](changelog) | A card for every release | [`CHANGELOG.md`](../CHANGELOG.md), the release notes | [`tools/release/card.py`](../tools/release/card.py) |
| [`screenshots/`](screenshots) | The desktop app's windows and the command line's output | The README, [the user guide](../docs/USER_GUIDE.md), the website's gallery | Window captures by [`tools/shots/gui.ps1`](../tools/shots/gui.ps1); terminal drawings by [`tools/shots/terminal.py`](../tools/shots/terminal.py) |
| [`roadmap.svg`](roadmap.svg), [`roadmap-film.svg`](roadmap-film.svg) | The roadmap at a glance, and the moving film of what is finished | [`ROADMAP.md`](../ROADMAP.md), the README, the website's roadmap page | [`tools/docs/roadmap_pictures.py`](../tools/docs/roadmap_pictures.py) |

## What is not here

[`assets/`](../assets) keeps only what builds the program itself: the artwork generator, the Windows and macOS icon files, the raw icon the desktop app embeds and the Linux desktop entries. The website's own pages, styles and scripts live in [tilas01/veilvoice-website](https://github.com/tilas01/veilvoice-website), and [`website/`](../website) here holds only the redirect for the old address.
