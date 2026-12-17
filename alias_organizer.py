#!/usr/bin/env python3
"""
Alias Organizer
A 100% local notebook for your email addresses and aliases.

If you use DuckDuckGo Email Protection, SimpleLogin, addy.io or temp-mail
services, you quickly end up with dozens of addresses — and no record of
which one you used where. This tool keeps that record for you, in a plain
JSON file on your own machine. Nothing leaves your device, ever.

Usage:
  python3 alias_organizer.py add quiet-river-42@duck.com --used-for "Some shop" --note "signup 2026-12"
  python3 alias_organizer.py list
  python3 alias_organizer.py search shop
  python3 alias_organizer.py remove quiet-river-42@duck.com
  python3 alias_organizer.py export            # print a Markdown table

Options:
  --file PATH   use a different store file (default: aliases.json here)

Safety: store addresses and notes only — NEVER store passwords here.
"""
import json
import os
import re
import sys
from datetime import date

DEFAULT_STORE = "aliases.json"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def load_store(path: str) -> list:
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_store(path: str, entries: list) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


def add_alias(entries: list, address: str, used_for: str = "", note: str = "") -> dict:
    """Add or update an entry. Pure logic over the entries list."""
    address = address.strip().lower()
    if not EMAIL_RE.match(address):
        raise ValueError(f"That does not look like an email address: {address!r}")
    for entry in entries:
        if entry["address"] == address:
            if used_for:
                entry["used_for"] = used_for
            if note:
                entry["note"] = note
            return entry
    entry = {
        "address": address,
        "used_for": used_for,
        "note": note,
        "added": date.today().isoformat(),
    }
    entries.append(entry)
    return entry


def search_aliases(entries: list, text: str) -> list:
    text = text.lower()
    return [
        e for e in entries
        if text in e["address"] or text in e.get("used_for", "").lower()
        or text in e.get("note", "").lower()
    ]


def remove_alias(entries: list, address: str) -> bool:
    address = address.strip().lower()
    before = len(entries)
    entries[:] = [e for e in entries if e["address"] != address]
    return len(entries) < before


def to_markdown(entries: list) -> str:
    lines = ["| Address | Used for | Note | Added |", "|---|---|---|---|"]
    for e in entries:
        lines.append(f"| {e['address']} | {e.get('used_for','')} | {e.get('note','')} | {e.get('added','')} |")
    return "\n".join(lines)


def print_entries(entries: list) -> None:
    if not entries:
        print("No addresses saved yet. Add one with: add <address> --used-for \"site name\"")
        return
    for e in entries:
        line = e["address"]
        if e.get("used_for"):
            line += f"  ->  {e['used_for']}"
        if e.get("note"):
            line += f"  ({e['note']})"
        print(line)
    print(f"\n{len(entries)} address(es) saved.")


def parse_options(args):
    """Split positional args from --used-for/--note/--file options."""
    positional, options = [], {}
    i = 0
    while i < len(args):
        if args[i] in ("--used-for", "--note", "--file") and i + 1 < len(args):
            options[args[i]] = args[i + 1]
            i += 2
        else:
            positional.append(args[i])
            i += 1
    return positional, options


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    positional, options = parse_options(args)
    store_path = options.get("--file", DEFAULT_STORE)
    cmd = positional[0] if positional else ""
    entries = load_store(store_path)

    if cmd == "add" and len(positional) >= 2:
        try:
            entry = add_alias(entries, positional[1],
                              options.get("--used-for", ""), options.get("--note", ""))
        except ValueError as exc:
            print(f"Error: {exc}")
            return
        save_store(store_path, entries)
        print(f"Saved: {entry['address']}" + (f" -> {entry['used_for']}" if entry["used_for"] else ""))
    elif cmd == "list":
        print_entries(entries)
    elif cmd == "search" and len(positional) >= 2:
        print_entries(search_aliases(entries, positional[1]))
    elif cmd == "remove" and len(positional) >= 2:
        if remove_alias(entries, positional[1]):
            save_store(store_path, entries)
            print(f"Removed: {positional[1].lower()}")
        else:
            print("That address is not in your list.")
    elif cmd == "export":
        print(to_markdown(entries))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
