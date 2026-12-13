#!/usr/bin/env python3
"""Password strength checker.

Rate a password's strength from length, character variety and common
patterns, and estimate its entropy in bits. Purely local — nothing is sent
anywhere.

    python3 password_strength.py 'MyP@ssw0rd!'
    python3 password_strength.py          # prompts without echoing

For education and awareness.
"""
import argparse
import getpass
import math
import re

COMMON = {
    "password", "123456", "123456789", "qwerty", "admin", "letmein",
    "welcome", "monkey", "iloveyou", "abc123", "password1", "000000",
}


def charset_size(pw):
    size = 0
    if re.search(r"[a-z]", pw):
        size += 26
    if re.search(r"[A-Z]", pw):
        size += 26
    if re.search(r"[0-9]", pw):
        size += 10
    if re.search(r"[^a-zA-Z0-9]", pw):
        size += 33
    return size


def entropy_bits(pw):
    size = charset_size(pw)
    return round(len(pw) * math.log2(size), 1) if size else 0.0


def assess(pw):
    issues = []
    if len(pw) < 12:
        issues.append("shorter than 12 characters")
    if not re.search(r"[a-z]", pw):
        issues.append("no lowercase letters")
    if not re.search(r"[A-Z]", pw):
        issues.append("no uppercase letters")
    if not re.search(r"[0-9]", pw):
        issues.append("no digits")
    if not re.search(r"[^a-zA-Z0-9]", pw):
        issues.append("no symbols")
    if pw.lower() in COMMON:
        issues.append("appears in common-password lists")
    if re.search(r"(.)\1\1", pw):
        issues.append("has 3+ repeated characters")

    bits = entropy_bits(pw)
    levels = ["VERY WEAK", "WEAK", "REASONABLE", "STRONG", "VERY STRONG"]
    if bits < 28:
        idx = 0
    elif bits < 36:
        idx = 1
    elif bits < 60:
        idx = 2
    elif bits < 128:
        idx = 3
    else:
        idx = 4
    # A known-common password is never anything but the lowest rating.
    if pw.lower() in COMMON:
        idx = 0
    # Each remaining weakness drags the rating down a notch.
    idx = max(0, idx - max(0, len(issues) - 1))
    return levels[idx], bits, issues


def main():
    parser = argparse.ArgumentParser(description="Password strength checker")
    parser.add_argument("password", nargs="?", help="Password (omit to be prompted hidden)")
    args = parser.parse_args()
    pw = args.password or getpass.getpass("Password (hidden): ")
    label, bits, issues = assess(pw)
    print(f"Length : {len(pw)}")
    print(f"Entropy: ~{bits} bits")
    print(f"Rating : {label}")
    if issues:
        print("Suggestions:")
        for i in issues:
            print(f"  - {i}")
    else:
        print("No obvious weaknesses found.")


if __name__ == "__main__":
    main()
