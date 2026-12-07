<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
# The website

The VeilVoice website lives in its own repository,
[tilas01/veilvoice-website](https://github.com/tilas01/veilvoice-website), and is
served at [veilvoice.dev](https://veilvoice.dev/).
That repository holds both editions of the site (the full one and the edition
that runs no JavaScript), the tools that build its pages from this repository,
its test suites, a small server for reading it offline and the configuration
for hosting it yourself. Its own documentation explains how each page is made.

What stays here:

- **[`website/`](../website)**, which holds only the redirect for the site's
  first address, this repository's own GitHub Pages site. Released programs,
  package metadata and other people's links name that address, so every page
  there sends the reader to the same page on [veilvoice.dev](https://veilvoice.dev/),
  keeping the query string and the `#` part.
- **[`shared-assets/`](../shared-assets)**: the signing key, its fingerprint and
  the colour palette. The program, the documentation and the website all use
  these, and there is one copy of each.
- **The sources the site describes.** The reference pages are built from the
  Rust doc comments here, the wiki pages from `docs/` and `wiki/`, the releases
  page from `CHANGELOG.md`, the roadmap page from `ROADMAP.md` and the questions
  page from `docs/FAQ.md`. To change what the site says about VeilVoice, change
  it here; the next build of the site picks it up.
