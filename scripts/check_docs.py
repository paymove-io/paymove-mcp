#!/usr/bin/env python3
"""Docs check for the Paymove Wallet catalog repository.

Checks that every JSON file parses, that the wallet docs and examples point
to https://ai.paymove.io/mcp, that relative Markdown links resolve, and that
no credential-shaped value is committed.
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
SECRET = re.compile(r"(?:sk_live_|sk_test_|whsec_|ghp_|xox[bp]-)[A-Za-z0-9]{8,}|X-API-KEY:\s*(?!YOUR_)(?=[A-Za-z0-9_]*\d)[A-Za-z0-9_]{16,}")
TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".txt", ".py", ".sh", ".toml", ".svg"}
LINK = re.compile(r"\]\((?![a-z][a-z0-9+.-]*:|#)([^)#\s]+)")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def repo_files():
    for path in sorted(ROOT.rglob("*")):
        if ".git" not in path.parts and path.is_file():
            yield path


def main():
    for path in sorted(ROOT.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(read(path))
        except json.JSONDecodeError as error:
            fail(f"{path.relative_to(ROOT)} is not valid JSON: {error}")

    for relative in REQUIRED:
        path = ROOT / relative
        if not path.is_file():
            fail(f"missing {relative}")
        if WALLET_URL not in read(path):
            fail(f"{relative} does not mention {WALLET_URL}")

    examples = sorted((ROOT / "examples" / "wallet").glob("*.json"))
    if not examples:
        fail("examples/wallet has no JSON examples")
    for path in examples:
        if WALLET_URL not in read(path):
            fail(f"{path.relative_to(ROOT)} does not point to {WALLET_URL}")

    for path in repo_files():
        if path.suffix == ".md":
            for target in LINK.findall(read(path)):
                if not (path.parent / target).exists():
                    fail(f"{path.relative_to(ROOT)} links to missing {target}")
        if path.suffix in TEXT_SUFFIXES or path.name.startswith(".env"):
            if SECRET.search(read(path)):
                fail(f"{path.relative_to(ROOT)} contains a credential-shaped value")

    print("ok: JSON files, wallet URL in docs and examples, relative links, no credential-shaped values")


if __name__ == "__main__":
    main()
