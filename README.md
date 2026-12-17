# Alias Organizer

> **Alias Organizer** is a free, 100% local Python notebook for your email addresses and aliases: record each address, where you used it, and a note — then search the list in seconds. Plain JSON on your own machine, no account, no cloud, no dependencies.

**Topics:** `email-alias` `privacy` `python` `security-tools` `infosec` `organization`

## The problem it solves

Privacy aliases are great — DuckDuckGo Email Protection, SimpleLogin, addy.io and temp-mail services let you give every site a different address. But some of them keep **no list for you**: you generate an address, use it once, and months later you have no idea which address belongs to which site. Most people end up with a messy note on their phone.

Alias Organizer is that note, done properly: one small local file, searchable.

## Usage

You only need Python 3 — no external libraries.

```bash
# Save an address and where you used it
python3 alias_organizer.py add quiet-river-42@duck.com --used-for "Some shop" --note "signup Dec 2026"

# See everything
python3 alias_organizer.py list

# Find an address by site, note or part of the address
python3 alias_organizer.py search shop

# Remove one you no longer use
python3 alias_organizer.py remove quiet-river-42@duck.com

# Export as a Markdown table (for your notes or a private repo)
python3 alias_organizer.py export
```

Addresses are stored in `aliases.json` next to the script (use `--file PATH` for a different location). Adding the same address again updates its site/note instead of duplicating it.

## Testing

```bash
python3 -m unittest -v
```

## Safety

- **Local only:** the tool never connects to the internet; your list never leaves your machine
- Store addresses and notes only — **never store passwords** in the list
- Keep `aliases.json` private: it maps your identities across sites, which is exactly what aliases are meant to hide from others

## License

MIT — use it, modify it and share it freely with attribution.
