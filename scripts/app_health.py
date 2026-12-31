#!/usr/bin/env python3
"""Report whether a web application is UP or DOWN from its HTTP status."""
import argparse
import http.client
import logging
import ssl
import sys
import urllib.error
import urllib.request

logging.basicConfig(
    format="%(asctime)s %(message)s",
    level=logging.INFO,
    handlers=[logging.StreamHandler(), logging.FileHandler("app_health.log")],
)


def check(url, timeout, insecure):
    ctx = ssl._create_unverified_context() if insecure else None
    try:
        with urllib.request.urlopen(url, timeout=timeout, context=ctx) as r:
            return True, f"HTTP {r.status}"
    except urllib.error.HTTPError as e:  # 4xx and 5xx
        return False, f"HTTP {e.code}"
    except (OSError, http.client.HTTPException, ValueError) as e:
        return False, str(e)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("--timeout", type=float, default=5)
    p.add_argument("--insecure", action="store_true", help="accept self-signed TLS")
    a = p.parse_args()
    up, detail = check(a.url, a.timeout, a.insecure)
    logging.info("%s %s (%s)", "UP" if up else "DOWN", a.url, detail)
    sys.exit(0 if up else 1)


if __name__ == "__main__":
    main()
