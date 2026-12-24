# Session log: 2026-12-22

The first working session. Start here when resuming.

## What the user asked

1. **Name and inventory.** The user is starting a proposal to the Serbian government to fund an internal department that develops the software needed to run the country, including public services like euprava.gov.rs. They asked for a good name, and for every government software service that would make sense to fold under it.
2. **Language.** Serbian or English, given that the pitch goes to the Serbian government but code is English-native. How should the repo be laid out?
3. **Build-out.** Use a Cyrillic master and convert the inventory to YAML. Keep all raw material in `research/notes/` so a later session can resume, and keep current challenges in `research/challenges.sr.md`.

## What was done

- **Research.** Three research subagents covered:
  - cross-government platforms
  - finance and economy
  - health, education and justice

  The main session ran its own web searches. Everything is saved verbatim in this folder (see [README.md](README.md)).
- **Names.** Name options were given, with a recommendation ([naming options](2026-12-22-naming-options.md)).
- **First inventory.** It was written as one English Markdown file and kept as [2026-12-22-inventory-v1.en.md](2026-12-22-inventory-v1.en.md).
- **Repo structure.** It was proposed and accepted, and recorded in `decisions/0001-language-and-script.md`.
- **Inventory as data.**
  - 115 entries in `research/systems/*.yaml`, with Cyrillic Serbian and English.
  - 55 owner institutions in `research/institutions.yaml`.
  - Generated `research/inventory.sr.md` and `research/inventory.en.md`.
- **Glossary.** `glossary.yaml` was created, and `glossary.md` is generated from it.
- **Tools.**
  - `tools/build_inventory.py`
  - `tools/cyr2lat.py`
  - `tools/check_translations.py`
  - `tools/fix_yaml_quotes.py`
  - a `Makefile`
- **Challenges.** `research/challenges.sr.md` (Cyrillic) covers:
  - the December outage
  - vendor lock-in
  - vendor concentration
  - security
  - transparency
  - donor dependence
  - legacy systems and delayed projects
  - January 2027 go-lives
  - fragmentation
  - the relationship with ITE
  - pay
  - constitutional limits
- **Repo guidance.** `AGENTS.md`, `README.md`, `README.sr.md` and `proposal/README.md` were written.

## Decisions made by the user

- Serbian master documents are written in **Cyrillic**; Latin is generated.
- The inventory is kept as **YAML** and the documents are generated from it.
- Raw material lives in `research/notes/`; current challenges go in `research/challenges.sr.md`.

## Recommendations given, not yet decided

- **Name.** **Државна дигитална служба** (State Digital Service) was recommended. The alternatives are in the naming note.
- **Legal form.** A government service (služba Vlade) can be created by decree, as ITE was, but it is bound by civil-service pay. A state-owned company or public agency may pay market salaries. Not researched yet.
- **Relationship to ITE.** The department could expand ITE into an engineering arm, or sit beside it, with ITE keeping standards, infrastructure and security.
- **Tier 3 systems** (courts, prosecution, elections, the anti-corruption agency): host and support them, but do not own them.
- **Funders.** An English version of the proposal for funders (World Bank, EU, UNDP) was suggested, to come later.

## State of the repository

- **Location.** Work happens in the git worktree `/Users/trooper/dev/srb/.claude/worktrees/system-inventory` on branch `research/system-inventory`. A hook blocks edits to the main checkout.
- **Nothing is committed yet.** The branch is an orphan, because the repository had no commits. If this worktree is removed without committing, the work is lost.
- **Main checkout.** It shows an untracked `.claude/` folder because of the worktree.

## Material that was not kept

- The ITE contract-award notices (EDGE project) that the cross-government agent downloaded were in a temporary session folder that no longer exists. Their paths (`ite.gov.rs/extfile/en/NNN`) are cited in the agent report and in the YAML sources.
- The subagents' full transcripts were not saved. Only their final reports were.

## Open questions (to verify)

Many of these are marked ⚠ in the inventory.

- **The December outage:**
  - the vulnerability's CVE (the press name is "NemesIIS")
  - whether AXIAN and the remaining systems are back after 19 Dec
  - an official date for full restoration
- **Earlier attacks** on the Ministry of Justice and RGZ: sources are needed.
- **Unconfirmed vendor links:**
  - whether the Rasa licences power the eUprava assistant
  - whether the Comtrade interoperability contract is the Service Bus itself
  - whether ISKRA is the 2021 Telekom/Wireless Media payroll contract
  - whether Saga built Socijalna karta (one source)
  - the SAPO award (Comtrade + Prozone)
- **Unknown builders:**
  - Centralni registar stanovništva, the civil registers, the voter roll
  - the MUP e-services, SEF, eOtpremnica, the ePorezi core
  - eAgrar, JISP, CROSO, SOZIS, PIS, NSZ
  - the RIK and ACAS systems
- **Status unclear:**
  - eCarina AIS/AES go-live
  - the SAPS, SAPO and eSud rollouts
  - eNotar, Moja škola, vakcinacija.gov.rs, Safe City
  - whether the Treasury FMIS (HP) is still in use
  - who owns CISTEP
- **Counts and locations:** where the second government data centre is, and the official count of eUprava services (150, 340 and 400+ have all been quoted).
- **ITE leadership:** the acting appointments expired in Dec 2026; check the current line-up.
- **Not researched yet:**
  - Uprava za sprečavanje pranja novca (anti-money-laundering administration)
  - Uprava za igre na sreću (games of chance)
  - Uprava za zaštitu bilja (plant protection)
  - AERS (energy regulator)
  - Centralni registar hartija od vrednosti (securities depository)
  - Uprava za javni dug (public debt)
  - local governments' own systems
- **For the pitch:**
  - the pay gap between the civil service and the IT sector
  - which Serbian legal forms allow market salaries
  - foreign models: UK GDS, Poland's COI, Germany's DigitalService, Estonia's RIA, Ukraine's Diia. These came from general knowledge and must be verified before citing.

## Suggested next steps

1. **Commit the work.** Then decide whether to merge `research/system-inventory` into `main`.
2. **Choose the name, the legal form and the framing relative to ITE.** These shape everything else.
3. **Outline the proposal.** Draft `proposal/proposal.sr.md`: problem (from challenges), scope (tiers 1–2), model, legal form, budget, phasing, risks.
4. **Close the ⚠ items** most likely to be quoted in the pitch: the outage timeline, the DRI audit findings and the vendor amounts.
