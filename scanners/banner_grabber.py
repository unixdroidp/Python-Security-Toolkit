#!/usr/bin/env python3
"""Service banner grabber.

Connect to a host:port and print any banner the service returns.
Useful for identifying service versions during authorized recon.

    python3 banner_grabber.py 127.0.0.1 -p 22
    python3 banner_grabber.py example.com -p 80 --http

For authorized testing and learning only.
"""
import argparse
import socket


def grab(host, port, timeout=3.0, http=False):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
        if http:
            request = f"HEAD / HTTP/1.0\r\nHost: {host}\r\n\r\n"
            sock.send(request.encode())
        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner or "(no banner returned)"
    except socket.timeout:
        return "(timed out)"
    except socket.error as e:
        return f"(error: {e})"
    finally:
        sock.close()


def main():
    parser = argparse.ArgumentParser(description="Service banner grabber")
    parser.add_argument("host", help="Target host or IP")
    parser.add_argument("-p", "--port", type=int, required=True, help="Target port")
    parser.add_argument("--http", action="store_true",
                        help="Send an HTTP HEAD request (for web ports)")
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()
    print(f"[*] Grabbing banner from {args.host}:{args.port}")
    print("-" * 50)
    print(grab(args.host, args.port, args.timeout, args.http))


if __name__ == "__main__":
    main()
