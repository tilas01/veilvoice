<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
# website

The VeilVoice website has moved to its own repository, [tilas01/veilvoice-website](https://github.com/tilas01/veilvoice-website), and is served at [veilvoice.dev](https://veilvoice.dev/). Its pages, styles, scripts and the tools that build them all live there.

This folder holds the one thing that stays here: the redirect for the site's first GitHub Pages address, which this repository still serves. That address is written into released programs, package metadata and other people's links, so it has to keep working, and every page there now opens the same page on [veilvoice.dev](https://veilvoice.dev/).

| File | What it does |
| --- | --- |
| [`redirect.py`](redirect.py) | Writes a page for every old address that sends the browser to the same page at the new one, keeping the query string and the `#` part. An address that never existed goes to the new home page. The pages show no text. |
| [`old-paths.txt`](old-paths.txt) | Every file the old site served, listed once when the site moved. The redirect reads it, and it never changes. |
| [`redirect.test.js`](redirect.test.js) | Opens the redirect pages the way a browser would, with queries and fragments, and checks each lands in the right place. |

The signing key and its fingerprint are still served as real files at their old addresses, because the install guide fetches the key with `curl`, which does not follow a redirect page. They live in [`shared-assets/`](../shared-assets), which the program, the documentation and the website all use.

The [`pages` workflow](../.github/workflows/pages.yml) publishes the redirect whenever one of these files changes.

```bash
python website/redirect.py _site     # write the redirecting pages into _site
node website/redirect.test.js        # check them
```
