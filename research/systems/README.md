# System inventory: data files

The inventory is kept as data, one YAML file per sector. `make` turns it into the two generated tables, [../inventory.sr.md](../inventory.sr.md) and [../inventory.en.md](../inventory.en.md). Never edit those two by hand.

## Files

- `NN-sector-name.yaml`: one sector. `NN` orders the files; `order:` inside each file orders the sections.
- `../institutions.yaml`: every owner institution, referenced by id.
- Tiers:
  - `1`: shared platforms
  - `2`: sector systems
  - `3`: judiciary, elections and independent oversight. The department hosts and supports these; it does not own them.
  - `out`: independent bodies and state-owned companies

## File header

```yaml
tier: 2                     # 1 | 2 | 3 | out
order: 24                   # section order in the generated document
as_of: 2026-12-22           # date the research in this file was last checked
sector:
  sr: Здравство             # Cyrillic master
  en: Health
note:                       # optional sentence shown under the section heading
  sr: ...
  en: ...
systems: [...]
```

## One system

```yaml
- id: ekarton                    # unique, lowercase ASCII, stable (other files may refer to it)
  name: {sr: еКартон, en: eKarton}
  url: https://...               # optional, the system's own address
  owners: [moh]                  # ids from ../institutions.yaml
  owner_note: {sr: ..., en: ...} # optional, shown in brackets after the owners
  audience: [G2G, G2C, G2B]      # optional
  does:     {sr: ..., en: ...}   # what it does
  built_by: {sr: ..., en: ...}   # who built or runs it, with amounts and years where known
  vendors: [NITES Group]         # optional; feeds the "vendors that recur" table
  vendors_unconfirmed: [...]     # optional; shown with ⚠
  status:   {sr: ..., en: ...}   # state as of the file's as_of date
  confidence: partial            # optional; default confirmed. partial puts ⚠ after the name
  sources:                       # at least one; a URL, or plain text such as an ITE file path
    - https://...
```

An `out` entry has `note` (why it stays out) instead of `built_by` and `status`.

## Writing rules

- **Language.** Write `sr` in Cyrillic. Names of foreign companies and products stay as their owners spell them (Comtrade, Oracle, ConsentID). Serbian state bodies and domestic companies are written in Cyrillic (Телеком Србија, НАЛЕД).
- **Uncertainty.** Put ⚠ inside a text field when one claim is uncertain. Use `confidence: partial` when the whole entry is.
- **Quoting.** A plain YAML value cannot contain `: ` or ` #`. After editing, run `python3 tools/fix_yaml_quotes.py research/systems/*.yaml`, then `make`. If `make` fails on invalid YAML, it says which file to fix.
- **New owners.** A new owner needs an entry in `../institutions.yaml` first.
- **Sources.** Keep the original source URL when you update an entry, and add the new one after it.
