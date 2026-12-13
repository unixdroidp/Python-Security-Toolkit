<div align="center">

# 🐍 Python Security Toolkit

### A collection of small, readable Python tools for recon, scanning and crypto basics — by [UnixDroid](https://github.com/unixdroidp)

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-ff2b3a?style=for-the-badge)
![Educational](https://img.shields.io/badge/Use-Educational%20%26%20Authorized-0d0d11?style=for-the-badge)

</div>

---

Every script here is **self-contained**, uses only `argparse` + the standard library (one needs `requests`), and is written to be **read and learned from**, not just run. They're the kind of tools you build while learning offensive security — a scanner, a banner grabber, a subdomain finder — kept clean and documented.

## 📦 Tools

| Script | What it does |
|---|---|
| [`scanners/port_scanner.py`](scanners/port_scanner.py) | Threaded TCP port scanner with service names |
| [`scanners/banner_grabber.py`](scanners/banner_grabber.py) | Grab service banners to identify versions |
| [`recon/subdomain_finder.py`](recon/subdomain_finder.py) | DNS brute-force subdomain enumeration |
| [`recon/http_header_analyzer.py`](recon/http_header_analyzer.py) | Check a site for missing security headers |
| [`crypto/hash_identifier.py`](crypto/hash_identifier.py) | Guess a hash's algorithm from its format |
| [`crypto/password_strength.py`](crypto/password_strength.py) | Rate a password and estimate its entropy |

## 🚀 Quick start

```bash
git clone https://github.com/unixdroidp/Python-Security-Toolkit.git
cd Python-Security-Toolkit
pip install -r requirements.txt        # only http_header_analyzer needs this
```

### Examples

```bash
# Scan common ports on a host you own
python3 scanners/port_scanner.py 127.0.0.1 -p 1-1024 -t 200

# Grab a web server banner
python3 scanners/banner_grabber.py example.com -p 80 --http

# Enumerate subdomains
python3 recon/subdomain_finder.py example.com -w recon/wordlists/subdomains-top50.txt

# Check a website's security headers
python3 recon/http_header_analyzer.py https://example.com

# Identify a hash type
python3 crypto/hash_identifier.py 5f4dcc3b5aa765d61d8327deb882cf99

# Check a password's strength (local only)
python3 crypto/password_strength.py 'MyP@ssw0rd!2026'
```

## 🗂️ Structure

```
Python-Security-Toolkit/
├── scanners/
│   ├── port_scanner.py
│   └── banner_grabber.py
├── recon/
│   ├── subdomain_finder.py
│   ├── http_header_analyzer.py
│   └── wordlists/
│       └── subdomains-top50.txt
├── crypto/
│   ├── hash_identifier.py
│   └── password_strength.py
└── requirements.txt
```

## ⚖️ Disclaimer

These tools are for **education and authorized security testing only**. Use them **only on systems you own or have written permission to test**. Unauthorized scanning or access to computer systems is illegal in most countries (e.g. the IT Act 2000 in India, the CFAA in the US). The author accepts no liability for misuse.

## 🤝 Contributing

Issues and pull requests are welcome — add a tool, fix a bug, or improve the docs.

---

<div align="center">

Made by **UnixDroid** · [github.com/unixdroidp](https://github.com/unixdroidp) · [unixdroid.com](https://unixdroid.com)

</div>
