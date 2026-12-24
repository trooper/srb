# Unofficial projects: data files

This folder holds projects the state does not run, built by citizens, communities, NGOs, media, companies and international organisations, that fill gaps in state services, watch over them or build on them. There is one YAML file per category. `make` generates [../inventory-unofficial.sr.md](../inventory-unofficial.sr.md) and [../inventory-unofficial.en.md](../inventory-unofficial.en.md) from them; never edit those by hand.

Each project can point at official systems by id (`relates_to`). The generated document then lists which official systems have unofficial counterparts. A high count there signals a gap in the official service.

## File header

```yaml
order: 10                  # section order in the generated document
as_of: 2026-12-23          # date the research in this file was last checked
category:
  sr: Пријава проблема и учешће грађана   # Cyrillic master
  en: Problem reporting and participation
note: {sr: ..., en: ...}   # optional
projects: [...]
```

## One project

```yaml
- id: bas-celik                     # unique across systems and projects, lowercase ASCII
  name: {sr: Баш Челик, en: Baš Čelik}
  url: https://...                  # the project's own address
  made_by: ubavic                   # as the project itself publishes it; never more about a person than that
  maker_kind: individual            # individual | community | ngo | media | company | academic | intl | movement
  kind: tool                        # app | platform | database | dataset | library | tool | community | programme | device
  does:   {sr: ..., en: ...}
  relation: alternative             # complements | alternative | watchdog | uses-data | builds-capacity | precedes | fills-gap
  relates_to: [eid-card]            # optional, ids from research/systems/*.yaml
  open_source:                      # optional: {repo, license}, or false; leave out if unknown
    repo: https://github.com/...
    license: MIT
  active: true                      # true | false | unknown
  status: {sr: ..., en: ...}        # latest activity you found, with a date
  funding: {sr: ..., en: ...}       # optional
  confidence: partial               # optional; default confirmed
  sources:
    - https://...
```

## Relations

| Value             | Meaning                                                                          |
|-------------------|----------------------------------------------------------------------------------|
| `complements`     | Adds to an official service without replacing it                                 |
| `alternative`     | Does the same job as an official tool, usually better or on more platforms       |
| `watchdog`        | Monitors or exposes what the state does                                          |
| `uses-data`       | Built on official data or registers                                              |
| `builds-capacity` | Donor or partner programme that builds state capacity (training, design, pilots) |
| `precedes`        | Citizens built it first; the state later built its own                           |
| `fills-gap`       | Offers something the state does not offer at all                                 |

The writing rules are the same as in [../systems/README.md](../systems/README.md): `sr` in Cyrillic, ⚠ for uncertain claims, and run `tools/fix_yaml_quotes.py` after editing.
