# proposal/

The pitch to the government. The main proposal is not drafted yet. One section exists: [alternatives.sr.md](alternatives.sr.md), the alternatives considered.

## Conventions

- **Master.** The master is Serbian Cyrillic, e.g. `proposal.sr.md` or `one-pager.sr.md`.
- **English for funders.** An English translation sits next to its master as `*.en.md` and starts with:

  ```
  <!-- translated-from: proposal.sr.md @ <commit> -->
  ```

  `make check` reports when the master has changed since that commit.
- **Facts.** Take them from `../research/inventory.sr.md` and `../research/challenges.sr.md`, and link the source rather than restating numbers from memory.
- **Formats.** Government recipients will want Word or PDF. Export those from the Markdown when needed. The tool (pandoc) is not set up yet.
