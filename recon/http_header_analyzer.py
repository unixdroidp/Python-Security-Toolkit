#!/usr/bin/env python3
"""HTTP security header analyzer.

Check a website for common security headers and report what is missing.
A defensive tool: it makes a single GET request and reads the response headers.

    python3 http_header_analyzer.py https://example.com

Requires: requests  (pip install requests)
For authorized testing and learning only.
"""
import argparse
import sys

try:
    import requests
except ImportError:
    sys.exit("This script needs 'requests'. Install with: pip install requests")

# header -> short description of what it protects against
SECURITY_HEADERS = {
    "Strict-Transport-Security": "Forces HTTPS (protects against SSL stripping)",
    "Content-Security-Policy": "Controls resource loading (mitigates XSS)",
    "X-Frame-Options": "Prevents clickjacking",
    "X-Content-Type-Options": "Stops MIME sniffing",
    "Referrer-Policy": "Controls referrer information leakage",
    "Permissions-Policy": "Restricts browser features",
}


def analyze(url, timeout=10):
    try:
        r = requests.get(url, timeout=timeout, allow_redirects=True)
    except requests.RequestException as e:
        print(f"[!] Request failed: {e}")
        return
    print(f"[*] {url}  ->  HTTP {r.status_code}")
    print(f"[*] Server: {r.headers.get('Server', 'not disclosed')}")
    print("-" * 60)
    present, missing = [], []
    for header, desc in SECURITY_HEADERS.items():
        if header in r.headers:
            present.append(header)
            print(f"[+] {header}")
        else:
            missing.append((header, desc))
    print("-" * 60)
    if missing:
        print(f"[!] Missing {len(missing)} security header(s):")
        for header, desc in missing:
            print(f"    - {header}: {desc}")
    else:
        print("[+] All checked security headers are present. Nice.")
    score = int(len(present) / len(SECURITY_HEADERS) * 100)
    print(f"\n[*] Header score: {score}% ({len(present)}/{len(SECURITY_HEADERS)})")


def main():
    parser = argparse.ArgumentParser(description="HTTP security header analyzer")
    parser.add_argument("url", help="Target URL, e.g. https://example.com")
    parser.add_argument("--timeout", type=float, default=10)
    args = parser.parse_args()
    url = args.url if args.url.startswith("http") else "https://" + args.url
    analyze(url, args.timeout)


if __name__ == "__main__":
    main()
