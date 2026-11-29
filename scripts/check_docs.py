#!/usr/bin/env python3
"""Docs check for the Paymove Wallet catalog repository.

Checks that every JSON file parses, that the wallet docs and examples point
to https://ai.paymove.io/mcp, and that no credential-shaped value is committed.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WALLET_URL = "https://ai.paymove.io/mcp"
REQUIRED = [
    "README.md",
    "README.pl.md",
    "docs/clients.md",
    "docs/clients.pl.md",
    "plugins/paymove/mcp.json",
    "plugins/paymove/README.md",
]
SECRET = re.compile(r"(?:sk_live_|sk_test_|whsec_|ghp_|xox[bp]-)[A-Za-z0-9]{8,}")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    for path in sorted(ROOT.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            fail(f"{path.relative_to(ROOT)} is not valid JSON: {error}")

    for relative in REQUIRED:
        path = ROOT / relative
        if not path.is_file():
            fail(f"missing {relative}")
        if WALLET_URL not in path.read_text(encoding="utf-8"):
            fail(f"{relative} does not mention {WALLET_URL}")

    for path in sorted((ROOT / "examples" / "wallet").glob("*.json")):
        if WALLET_URL not in path.read_text(encoding="utf-8"):
            fail(f"{path.relative_to(ROOT)} does not point to {WALLET_URL}")

    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts or not path.is_file() or path.suffix not in {".md", ".json", ".yml", ".txt"}:
            continue
        if SECRET.search(path.read_text(encoding="utf-8")):
            fail(f"{path.relative_to(ROOT)} contains a credential-shaped value")

    print("ok: JSON files, wallet URL in docs and examples, no credential-shaped values")


if __name__ == "__main__":
    main()
