# srb: a software department for the Serbian state

Српски: [README.sr.md](README.sr.md)

This repository holds a proposal for the Serbian government to found an in-house department that builds and runs the software the state needs, from euprava.gov.rs down. It contains the research behind the proposal and, later, the proposal and prototype code.

## Where to look

| What                                           | File                                                                                                                                                    |
|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Every known state system, by tier              | [research/inventory.en.md](research/inventory.en.md) (Serbian: [inventory.sr.md](research/inventory.sr.md))                                             |
| Unofficial projects (citizens, NGOs, partners) | [research/inventory-unofficial.en.md](research/inventory-unofficial.en.md) (Serbian: [inventory-unofficial.sr.md](research/inventory-unofficial.sr.md)) |
| Examples from other countries                  | [research/other-countries.en.md](research/other-countries.en.md)                                                                                        |
| Current problems the proposal answers          | [research/challenges.sr.md](research/challenges.sr.md) (Serbian)                                                                                        |
| Raw research and session logs                  | [research/notes/](research/notes/)                                                                                                                      |
| Bilingual terms                                | [glossary.md](glossary.md)                                                                                                                              |
| Language and script rules                      | [decisions/0001-language-and-script.md](decisions/0001-language-and-script.md)                                                                          |
| How to work in this repo                       | [AGENTS.md](AGENTS.md)                                                                                                                                  |

## Build

```sh
make         # regenerate the inventory tables and the glossary from YAML (needs uv)
make check   # verify that generated files and translations are up to date
make latin   # Latin-script copies of the Serbian documents, in build/
```
