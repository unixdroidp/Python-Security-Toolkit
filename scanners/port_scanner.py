#!/usr/bin/env python3
"""Threaded TCP port scanner.

Scan a host for open TCP ports using a thread pool.

    python3 port_scanner.py 127.0.0.1
    python3 port_scanner.py 192.168.1.10 -p 1-1024 -t 200
    python3 port_scanner.py example.com -p 22,80,443

For authorized testing and learning only. Scan systems you own or
have written permission to test.
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def parse_ports(spec):
    """Turn '22,80,443' or '1-1024' into a list of ints."""
    ports = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.update(range(int(start), int(end) + 1))
        elif part:
            ports.add(int(part))
    return sorted(p for p in ports if 0 < p < 65536)


def check_port(ip, port, timeout):
    """Return the port number if open, else None."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        # connect_ex returns 0 on success (port open)
        if sock.connect_ex((ip, port)) == 0:
            return port
    except socket.error:
        return None
    finally:
        sock.close()
    return None


def scan(host, ports, threads=100, timeout=0.5):
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[!] Could not resolve host: {host}")
        return []
    print(f"[*] Scanning {host} ({ip}) — {len(ports)} ports, {threads} threads")
    with ThreadPoolExecutor(max_workers=threads) as pool:
        results = pool.map(lambda p: check_port(ip, p, timeout), ports)
    open_ports = sorted(p for p in results if p)
    for port in open_ports:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "unknown"
        print(f"[+] {port:>5}/tcp open   {service}")
    print(f"[*] Done. {len(open_ports)} open port(s).")
    return open_ports


def main():
    parser = argparse.ArgumentParser(description="Threaded TCP port scanner")
    parser.add_argument("host", help="Target host or IP")
    parser.add_argument("-p", "--ports", default="1-1024",
                        help="Ports, e.g. '22,80,443' or '1-1024' (default 1-1024)")
    parser.add_argument("-t", "--threads", type=int, default=100,
                        help="Thread count (default 100)")
    parser.add_argument("--timeout", type=float, default=0.5,
                        help="Socket timeout in seconds (default 0.5)")
    args = parser.parse_args()
    scan(args.host, parse_ports(args.ports), args.threads, args.timeout)


if __name__ == "__main__":
    main()
