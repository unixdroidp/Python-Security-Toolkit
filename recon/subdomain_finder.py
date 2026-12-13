#!/usr/bin/env python3
"""Subdomain finder (DNS brute force).

Resolve candidate subdomains from a wordlist against a target domain.
Passive and safe: it only performs DNS lookups.

    python3 subdomain_finder.py example.com -w subdomains.txt
    python3 subdomain_finder.py example.com -w subdomains.txt -t 50

For authorized testing and learning only.
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def resolve(subdomain, domain):
    host = f"{subdomain}.{domain}"
    try:
        ip = socket.gethostbyname(host)
        return host, ip
    except socket.gaierror:
        return None


def find(domain, words, threads=50):
    print(f"[*] Enumerating subdomains of {domain} — {len(words)} candidates")
    found = []
    with ThreadPoolExecutor(max_workers=threads) as pool:
        for result in pool.map(lambda w: resolve(w, domain), words):
            if result:
                host, ip = result
                found.append(result)
                print(f"[+] {host:<40} {ip}")
    print(f"[*] Done. {len(found)} subdomain(s) found.")
    return found


def load_words(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def main():
    parser = argparse.ArgumentParser(description="Subdomain finder via DNS brute force")
    parser.add_argument("domain", help="Target domain, e.g. example.com")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to subdomain wordlist")
    parser.add_argument("-t", "--threads", type=int, default=50)
    parser.add_argument("-o", "--output", help="Save found subdomains to a file")
    args = parser.parse_args()
    found = find(args.domain, load_words(args.wordlist), args.threads)
    if args.output and found:
        with open(args.output, "w") as f:
            for host, ip in found:
                f.write(f"{host},{ip}\n")
        print(f"[*] Saved to {args.output}")


if __name__ == "__main__":
    main()
