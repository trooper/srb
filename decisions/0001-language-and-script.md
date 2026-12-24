# 0001: Language and script

- **Status:** accepted
- **Date:** 2026-12-22

## Context

The project has three audiences:
- the Serbian government, which receives the pitch;
- international funders (World Bank, EU Delegation, UNDP), who pay for most of Serbia's e-government today;
- engineers, who will write code.

Writing everything twice by hand drifts. Writing everything in one language fails at least one audience.

## Decision

1. **Language follows the reader, not the topic.**

   | Content                                                            | Language                                              |
   |--------------------------------------------------------------------|-------------------------------------------------------|
   | Pitch to government (proposal, one-pager, slides, draft decree)    | Serbian master                                        |
   | Material for funders                                               | English, translated from the Serbian master           |
   | Code, comments, commits, issues, technical decisions (this folder) | English                                               |
   | Shared facts (system inventory, glossary)                          | Data with both languages; documents generated from it |
   | Working notes and session logs                                     | Either                                                |

2. **Serbian is written in Cyrillic.** Latin is generated with `tools/cyr2lat.py` when needed and never stored. There are two reasons:
   - The 2021 law on the use of the Serbian language in public life requires state bodies to use Cyrillic, so official documents end up in Cyrillic anyway.
   - Cyrillic to Latin is a lossless conversion. Latin to Cyrillic is not: in "konjunkcija" the "nj" is two letters, so a converter would need a list of exceptions.
3. **Names.** Foreign companies and products keep their own spelling inside Cyrillic text (Comtrade, Oracle, ConsentID). Serbian institutions and domestic companies are written in Cyrillic.
4. **Paths are plain English ASCII.** The language is a suffix on the file name: `name.sr.md`, `name.en.md`.
5. **Each document has one master.** A translation starts with `<!-- translated-from: <path to master> @ <commit> -->`, and `tools/check_translations.py` reports a translation as stale when its master has changed since that commit.
6. **Code is in English**, except for Serbian legal identifiers with no exact English equivalent. These stay Serbian (`jmbg`, `pib`, `maticniBroj`) and are listed in `glossary.yaml`.

## Consequences

- **Inventory.** It lives in `research/systems/*.yaml`. Its Serbian and English tables are generated, so the facts cannot drift apart.
- **New Serbian prose.** Write it in Cyrillic. Anyone who needs Latin runs `make latin`.
- **Translations.** An English translation can lag behind its master, but `make check` shows by how much.
