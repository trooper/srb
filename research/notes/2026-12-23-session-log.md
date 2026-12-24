# Session log, 2026-12-23

This continues [2026-12-22-session-log.md](2026-12-22-session-log.md). Read that log for the repository's layout, the language decisions and the open questions about official systems.

## What the user asked

They asked to expand the inventory with unofficial projects and contributions from citizens, kept in a separate file such as `inventory-unofficial`. They gave seven seeds and said to find more:
- Bravo's Prijavi problem app
- problem-lokator.rs
- IT Blokada
- Javni uvid's "osnova"
- NALED's "eUprava za sve"
- ubavic/bas-celik
- UNDP's Digital Service Design Hub

## What was done

1. **Two research subagents ran in parallel.** Their reports are kept verbatim:
   - [civic participation, reporting, protest-era tools, elections, transparency, digital rights, petitions and crisis tools](2026-12-23-agent-report-unofficial-civic.md);
   - [open-source tools built on state infrastructure, data reuse, and donor and partner programmes](2026-12-23-agent-report-unofficial-opensource.md).
2. **The main session ran one web search**, [2026-12-23-web-searches.md](2026-12-23-web-searches.md), to find sources for the UNDP Support Centre. The other agent had found none, because undp.org blocks automated fetches.
3. **New data in `research/unofficial/`:**
   - 12 YAML files, one per category, with 66 entries. Some entries group several related projects, such as the SEF clients or the price-comparison apps.
   - A schema in [../unofficial/README.md](../unofficial/README.md).
   - Each entry links to official system ids through `relates_to`. The build tool rejects unknown ids.
4. **Tooling.** `tools/build_inventory.py` now also generates `research/inventory-unofficial.{sr,en}.md`, and `make check` covers them. The documents end with a table of official systems and the unofficial projects around them, with donor programmes in a separate column.
5. **Challenges.** [../challenges.sr.md](../challenges.sr.md) has a new section 13, "Шта грађани граде сами", that draws on the patterns the two agents found.
6. **Links to the new files** were added to AGENTS.md, README.md and README.sr.md.

## How the agents' findings were used

- **What the YAML holds.** Only facts the agents reported with a source. Where a source was a site name and date with no URL (for example "n1info.rs, 28. 12. 2023."), it is kept as plain text and renders as code.
- **Rows marked ⚠ by the agents** carry `confidence: partial`, or a ⚠ in the text.
- **KRIK's property database.** The civic agent said it filled the data sources from memory, so the YAML drops the link to official systems and says the sources are not confirmed.
- **Corrections during the session:**
  - Two Cyber District source links that were not in the agent's report were replaced with the URL the agent gave.
  - Values that mixed both languages were split into `{sr, en}`.
- **Individuals** appear only by the handle their own repository publishes, such as ubavic, peregond or vladbabic.

## Patterns worth carrying into the proposal

These are summarised in Cyrillic in challenges section 13, and come from the two agent reports.

1. **Reverse engineering is how outsiders connect.**
   - The ID-card chip, PURS SmartBox, the RFZO insurance service, the transit back-ends and the fiscal-receipt page have no public specs.
   - More than ten eID readers re-derive the same protocols.
2. **Official tooling assumes Windows.**
   - Volunteers supply Linux, macOS and mobile support.
   - LibreSCRS got a Serbian eID driver into OpenSC (merged 13 Apr 2026, not yet in a numbered release).
3. **Data is reused fast where publishing is mandated, and scraped elsewhere.**
   - Retailer price lists produced 11+ apps in five months.
   - The procurement portal, RIK, the Assembly, laws and fiscal receipts are all scraped.
4. **The same app gets rebuilt.** There is no national intake service for local problem reports, so four reporting apps rebuild the same flow.
5. **The state copies citizen tools late and weaker.** For the voter roll by address: CRTA asked in 2022, Istinomer published in 2023, the state followed in May 2026.
6. **Donors pay for capacity, not upkeep.** No programme found funds the open-source tools citizens rely on. Tools die with their grants.
7. **The 2024–26 movement is a talent pool.**
   - IT Blokada and IT Srbija built working infrastructure.
   - IT Srbija's [Javni sistemi pod lupom](https://it-srbija-org.github.io/it-izazovi) is a sourced list of 72 public-IT failures. It is worth cross-checking against challenges section 1.

## Decisions made by the user

None new in this session. The earlier decisions still stand: Cyrillic master, the repository structure, raw material in `research/notes/`, and challenges in `research/challenges.sr.md`.

## State of the repository

- **Still uncommitted**, in the worktree `/Users/trooper/dev/srb/.claude/worktrees/system-inventory` on the orphan branch `research/system-inventory`. I have asked the user twice whether to commit and merge into `main`, with no answer yet.
- **Agent scratch.** The civic agent left files in `/tmp/civ_out` and `/tmp/civ_dl`, outside the repo. They are not needed: the final report is saved here, and `/tmp/civ_out` holds an earlier draft.

## Open questions (to verify)

From the agents' "could not confirm" lists:

- **UNDP:** undp.org returns 403 to automated fetches. Unconfirmed:
  - the Design Hub's services, UX Lab and ITE role
  - whether the Cyber District ever launched
  - the hackathon details
- **SERVIS (World Bank):** the approval date and the US$59M amount disagree between ITE and a third-party tracker.
- **Other donors:** GIZ has no current digital-services programme found. The status of USAID-funded work after USAID's 2025 shutdown is unknown, for BOS air sensors and Otvorena vrata pravosuđa.
- **Platforms:** which ones MUP's Čelik officially supports. ca.mup.gov.rs was unreachable.
- **Civic projects:**
  - whether Bravo and Problem Lokator share a codebase
  - Integrity Watch's licence and repository
  - KRIK's data sources
  - the software behind #hiljadekamera's map
  - the status of FISI, the Zrenjanin reporting app and the Kavčić teachers' fund
- **Not found:**
  - boycott apps
  - citizen COVID dashboards
  - civic budget-transparency sites
  - a public parallel-vote-tabulation tool
  - a Code for All-style group
  - university labs
  - open-source fiscal (ESIR) software
  - unofficial clients for eUprava, the cadastre or APR beyond those listed
- **Seen but not checked:**
  - the blockade entry-log app at PMF Novi Sad
  - the zbor-gradjana repository
  - the NUNS database of attacks on journalists
- **Coverage gap:** the civic agent searched only in Latin-script Serbian and English. A Cyrillic-only pass may find more.
- **Official inventory gaps these projects revealed:**
  - City transit systems (GSP Beograd, JGSP Novi Sad) are not in the official inventory. They are owned by cities, so they would be a local-government entry.
  - SEPA's air-quality network is not in the inventory either.
  - Neither is the National Assembly's own site and stenogram system.

## Suggested next steps

1. **Commit the work** and decide whether to merge `research/system-inventory` into `main`. This is the most urgent step: two sessions of work are uncommitted.
2. **Run a Cyrillic-only search pass** for unofficial projects, and fetch the UNDP pages from a browser to close the ⚠ items.
3. **Decide whether to add the missing official systems** (city transit, SEPA, the National Assembly) to `research/systems/`.
4. **Then go on with the proposal outline** (see the 22 Dec log).

## Second request: examples from other countries

**Asked.** The user gave six seeds and asked for "a few more", kept in `other-countries.md`:
- Tech4Germany
- the US Digital Corps
- ProZorro
- the Czech e-vignette hackathon
- Slovensko.Digital's annual reports
- Estonia's data tracker

**Done.**
- **Two research subagents ran in parallel.** Their reports are kept verbatim:
  - [in-house teams and talent programmes](2026-12-23-agent-report-other-countries-teams.md)
  - [civic tech, watchdogs and open-source policy](2026-12-23-agent-report-other-countries-civic.md)
- **The synthesis is [../other-countries.en.md](../other-countries.en.md).** The filename adds the `.en` suffix that the repository's path rule asks for. It is in English because the sources are foreign; anything the proposal cites from it is translated into the Serbian master. It covers:
  - 13 in-house bodies
  - 5 talent programmes
  - 7 volunteer projects the state adopted or turned down
  - 5 watchdogs
  - 3 shared reporting platforms
  - 9 open-source rules and funds
  - Serbia's 7 neighbours
  - 10 lessons for Serbia
- **Challenges §11** now cites DigitalService's own reasons for being a company, links to the new file and adds the procurement in-house question.
- **The 22 Dec open question on foreign models is now answered with sources.** It covered GDS, DigitalService, COI, Diia and RIA. A few founding years still come only from memory; the file's §9 lists them.

**Findings that bear on the proposal's design:**
- **Legal form:** market pay comes with a form outside the civil service, such as a GmbH, an S.p.A. or a statutory board. A law must protect that form from being sold, which happened to PagoPA in 2026.
- **Fragility:** bodies created by executive act get renamed or closed in a day (USDS, 18F). ITE rests on a decree.
- **Open source:** publication duties without enforcement produce code dumps (Bulgaria, Slovakia, Poland). Enforce through contract acceptance and payment.
- **Volunteer work:** it is adopted where there is an inside sponsor, a way to transfer IP and a budget for upkeep (ProZorro, Code for Romania). Without these it is ignored (Czech e-vignette).
- **Shared platforms:** one reporting platform shared by cities works (Signalen, FixMyStreet Pro).
- **None of Serbia's neighbours has a confirmed in-house software-building unit.**

**New open questions:**
- Does Serbia's public procurement law have an in-house exception, as German law does?
- Does the 2026 amendment to the e-Government Act (Official Gazette 80/2026) include an open-source rule? The EU's 2025 factsheet found none.
- Who owns Croatia's APIS IT?

**Agent scratch.** Extracted text of three PDFs is in `/tmp/sdpdf_out/`, outside the repo: Slovensko.Digital's 2025 report, the Czech audit K22001 and the EU's Bulgaria report.

**Next steps added:**
1. Answer the two Serbian legal questions above: the procurement in-house exception and the 2026 e-Government Act amendment.
2. When drafting the proposal, choose the legal form with §8 of other-countries in hand.
