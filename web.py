# -*- coding: utf-8 -*-
"""
Muse by Meta Register — Pintu Masuk WebUI

Jalankan: python web.py [--host 127.0.0.1] [--port 8799] [--debug]
Buka di browser: http://127.0.0.1:8799
"""
import argparse
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)


def main():
    parser = argparse.ArgumentParser(description="WebUI Muse by Meta Register")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8799)
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    from webui.app import run
    run(host=args.host, port=args.port, debug=args.debug)


if __name__ == "__main__":
    main()
