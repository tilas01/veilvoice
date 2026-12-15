#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""
The published signing key names the address the commits are made from.

# Why

Commits to this repository are signed as `tilas01 <maintainer@veilvoice.dev>`.
`shared-assets/veilvoice-signing-key.asc` still carried the key as it was
before that address was added, with the single user ID `tilas01`, while the
copy in the integrity protection service's repository had three user IDs, the
GitHub noreply address among them. Someone checking a commit against the copy
published here could not match the address on it, and nothing noticed the two
copies drift apart (F-353).

This reads the user IDs straight out of the key's packets, so it needs no
GnuPG, and fails unless they are exactly `tilas01` and the address commits are
made from. That is the pseudonym rule: one project address, no other address
and no other name. The verify crate and the window compile this file in, so a
key that breaks the rule fails here before it can be built into a release.
The armour's CRC-24 line is skipped rather than checked; base64 decoding and
the packet walk are what refuse a damaged file.

Pure standard library. `--self-test` builds small keys in both packet formats
and with one-, two- and four-octet lengths, and proves the reader finds what is
there and refuses what is malformed.
"""

from __future__ import annotations

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
KEY = os.path.join(ROOT, "shared-assets", "veilvoice-signing-key.asc")
REQUIRED = "tilas01 <maintainer@veilvoice.dev>"
ALLOWED = {"tilas01", REQUIRED}
USER_ID = 13


def dearmour(text: str) -> bytes:
    """The bytes inside an ASCII-armoured public key block."""
    lines = text.splitlines()
    try:
        start = lines.index("-----BEGIN PGP PUBLIC KEY BLOCK-----")
        end = lines.index("-----END PGP PUBLIC KEY BLOCK-----", start)
    except ValueError:
        raise ValueError("not an armoured public key block") from None
    body = lines[start + 1:end]
    # Armour headers run to the first blank line, if there are any.
    if "" in body:
        body = body[body.index("") + 1:]
    data = "".join(line for line in body if not line.startswith("="))
    return base64.b64decode(data, validate=True)


def packets(data: bytes):
    """(tag, body) for each packet, in either header format."""
    at = 0
    while at < len(data):
        first = data[at]
        if not first & 0x80:
            raise ValueError("byte %d is not a packet header" % at)
        if first & 0x40:
            tag = first & 0x3F
            length_octet = data[at + 1]
            if length_octet < 192:
                length, header = length_octet, 2
            elif length_octet < 224:
                length = ((length_octet - 192) << 8) + data[at + 2] + 192
                header = 3
            elif length_octet == 255:
                length = int.from_bytes(data[at + 2:at + 6], "big")
                header = 6
            else:
                raise ValueError("a key never uses partial body lengths")
        else:
            tag = (first >> 2) & 0x0F
            kind = first & 0x03
            if kind == 3:
                raise ValueError("a key never uses an indeterminate length")
            size = (1, 2, 4)[kind]
            length = int.from_bytes(data[at + 1:at + 1 + size], "big")
            header = 1 + size
        # A slice past the end is short rather than an error, so a header cut
        # off part-way would otherwise read as a smaller length.
        if at + header > len(data):
            raise ValueError("a packet header runs past the end of the key")
        body = data[at + header:at + header + length]
        if len(body) != length:
            raise ValueError("a packet runs past the end of the key")
        yield tag, body
        at += header + length


def user_ids(text: str) -> list[str]:
    try:
        return [body.decode("utf-8") for tag, body in packets(dearmour(text))
                if tag == USER_ID]
    except IndexError:
        # A header cut short reads past the end of the bytes.
        raise ValueError("a packet header runs past the end of the key") from None


def check() -> int:
    with open(KEY, encoding="ascii") as handle:
        found = user_ids(handle.read())
    wrong = faults(found)
    for line in wrong:
        print("shared-assets/veilvoice-signing-key.asc " + line)
    if wrong:
        print("its user IDs: %s" % (", ".join(found) or "none"))
        print("Export it again keeping only tilas01 and %s:" % REQUIRED)
        print("  gpg --armor --export-filter 'keep-uid=uid = tilas01 || "
              "mbox = maintainer@veilvoice.dev' --export <fingerprint>")
        return 1
    print("the published key names tilas01 and %s, and nothing else" % REQUIRED)
    return 0


def faults(found: list[str]) -> list[str]:
    """The pseudonym rule: exactly these user IDs, the project address among them."""
    wrong = []
    if REQUIRED not in found:
        wrong.append("does not name %s" % REQUIRED)
    wrong += ["carries a user ID the pseudonym rule does not allow: %s" % uid
              for uid in found if uid not in ALLOWED]
    return wrong


def self_test() -> int:
    def new_format(tag: int, body: bytes) -> bytes:
        return bytes([0xC0 | tag, len(body)]) + body

    def old_format(tag: int, body: bytes) -> bytes:
        return bytes([0x80 | (tag << 2) | 1]) + len(body).to_bytes(2, "big") + body

    def armour(data: bytes) -> str:
        return ("-----BEGIN PGP PUBLIC KEY BLOCK-----\nComment: test\n\n"
                + base64.b64encode(data).decode() + "\n=AAAA\n"
                + "-----END PGP PUBLIC KEY BLOCK-----\n")

    fake_key = new_format(6, b"\x04" + b"\x00" * 100)
    both = fake_key + new_format(USER_ID, b"tilas01") + old_format(USER_ID, REQUIRED.encode())
    failures = []
    if user_ids(armour(both)) != ["tilas01", REQUIRED]:
        failures.append("did not read user IDs in both header formats")
    if REQUIRED in user_ids(armour(fake_key + new_format(USER_ID, b"tilas01"))):
        failures.append("found an address that is not there")
    if faults(["tilas01", REQUIRED]):
        failures.append("refused the key as it should be")
    if not faults(["tilas01"]):
        failures.append("accepted a key without the project address")
    if not faults([REQUIRED, "tilas01 <tilas01@users.noreply.github.com>"]):
        failures.append("accepted a second address")
    if not faults([REQUIRED, "A Real Name"]):
        failures.append("accepted a name other than tilas01")
    long_uid = b"x" * 200
    two_octet = bytes([0xC0 | USER_ID, 192 + ((200 - 192) >> 8), (200 - 192) & 0xFF]) + long_uid
    four_octet = bytes([0xC0 | USER_ID, 255]) + (200).to_bytes(4, "big") + long_uid
    for name, data in [("a two-octet length", two_octet), ("a four-octet length", four_octet)]:
        if user_ids(armour(fake_key + data)) != [long_uid.decode()]:
            failures.append("did not read %s" % name)
    for name, broken in [
        ("a cut-off packet", armour(new_format(USER_ID, b"tilas01")[:-2])),
        ("a cut-off old-format header", armour(fake_key + b"\x85\x00")),
        ("a cut-off four-octet header", armour(fake_key + bytes([0xC0 | USER_ID, 255, 0]))),
        ("a byte that is not a header", armour(b"\x00" + fake_key)),
        ("no armour at all", "tilas01 <maintainer@veilvoice.dev>"),
    ]:
        try:
            user_ids(broken)
            failures.append("accepted %s" % name)
        except ValueError:
            pass
    for line in failures:
        print("self-test: " + line)
    if failures:
        return 1
    print("the key reader finds user IDs in every header form and refuses broken keys")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        print("usage: tools/audit/published_key.py [--self-test]", file=sys.stderr)
        sys.exit(2)
    sys.exit(self_test() if sys.argv[1:] else check())
