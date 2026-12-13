#!/usr/bin/env python3
"""Hash identifier.

Guess the likely hash algorithm of a given hash string from its length
and character set. Useful before choosing a cracking mode.

    python3 hash_identifier.py 5f4dcc3b5aa765d61d8327deb882cf99
    python3 hash_identifier.py -f hashes.txt

For authorized testing and learning only.
"""
import argparse
import re

# (length, is_hex) -> list of likely algorithms
HASH_TYPES = {
    (32, True): ["MD5", "NTLM", "MD4"],
    (40, True): ["SHA-1"],
    (56, True): ["SHA-224"],
    (64, True): ["SHA-256"],
    (96, True): ["SHA-384"],
    (128, True): ["SHA-512"],
}

HEX_RE = re.compile(r"^[a-fA-F0-9]+$")


def identify(h):
    h = h.strip()
    if h.startswith("$2") and len(h) >= 59:
        return ["bcrypt"]
    if h.startswith("$6$"):
        return ["sha512crypt ($6$)"]
    if h.startswith("$5$"):
        return ["sha256crypt ($5$)"]
    if h.startswith("$1$"):
        return ["md5crypt ($1$)"]
    if h.startswith("$y$") or h.startswith("$7$"):
        return ["yescrypt / scrypt"]
    if h.startswith("$argon2"):
        return ["Argon2"]
    is_hex = bool(HEX_RE.match(h))
    return HASH_TYPES.get((len(h), is_hex), ["Unknown"])


def report(h):
    guesses = identify(h)
    print(f"{h[:40]}{'...' if len(h) > 40 else ''}")
    print(f"  length: {len(h)}  ->  likely: {', '.join(guesses)}")


def main():
    parser = argparse.ArgumentParser(description="Identify likely hash type")
    parser.add_argument("hash", nargs="?", help="A single hash string")
    parser.add_argument("-f", "--file", help="File with one hash per line")
    args = parser.parse_args()
    if args.file:
        with open(args.file) as f:
            for line in f:
                if line.strip():
                    report(line.strip())
    elif args.hash:
        report(args.hash)
    else:
        parser.error("Provide a hash or -f FILE")


if __name__ == "__main__":
    main()
