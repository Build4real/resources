# Build4Real Resources

A source-reviewed catalog of practical build tools, student benefits, hackathons, and learning paths. The JSON is deliberately easy to inspect and contribute to. No account, database, paid API or dependency installation is needed to read or validate it.

## Quick start

The standard-library catalog CLI supports Python 3.12 and newer supported Python releases. CI checks Python 3.12 and 3.15; individual curriculum projects may have different dependency constraints.

```bash
python3 scripts/catalog.py validate
python3 scripts/catalog.py opportunities
python3 scripts/catalog.py problems
python3 scripts/catalog.py curriculum
python3 scripts/catalog.py curriculum --level advanced
python3 -m unittest discover -s tests -v
```

Browse [the catalog](data/catalog.json). Each item includes a source and the date it was checked. When known exactly, opportunity deadlines are stored in UTC and in the organizer's original time zone. A date-only or unconfirmed cutoff uses null UTC, with the source wording retained and manual verification required. Registration and submission times are separate when known. The listing command computes expiry from the timestamp; it is not a live registration checker. Every entry has its own source-check date; the January 1, 2027 update adds the MCP & Agent Skills pathway and deadline-stage handling. Registration status is not a live guarantee. Follow official event pages for changes, eligibility, registration cutoffs and costs. Never assume an event will be free to build for just because entry is free.

## How to use the catalog

- **Open-source** / **public-domain**: you may run the software yourself under its stated terms; hardware and hosting still cost resources. Review each dependency and AI model's license separately.
- **Free tier**: a provider-hosted offering with terms and quotas. Avoid entering payment details or enabling billing until you understand what will be charged.
- **Student benefit**: eligibility and verification required; benefits may be temporary, capped, or discounted instead of entirely free.
- **Opportunities**: official pages provide the current rules; our suggested builds are original examples, not official challenge statements. There is no promised sponsorship, place, partner credit or affiliation.
- **Problem statements**: original Build4Real proposals inspired by UN, India and independent standards sources, or adapted from clearly archived challenges. They are not requests or endorsements by these organizations. Each contains source provenance, date checked, synthetic-data safeguards, measurable acceptance, and an issue link only where an actual Build Lab issue exists.
- **Hackathon challenge provenance**: official problem summaries are paraphrased and linked; themes, unpublished and not-verified statements are separate categories. Suggested builds remain independent ideas. Never claim all events or problem statements are exhaustive.
- **Curriculum**: progressive beginner, intermediate and advanced modules, each with prerequisite IDs, source documentation, a local project artifact and measurable acceptance criteria. Follow prerequisites or demonstrate equivalent knowledge; optional model/hardware/hosted offerings are not required. Agent runtime harnesses (typed tools, replay, permissions, cancellation and evaluation) are distinct from software delivery harnesses and the optional commercial Harness CI/CD product.
- **Roadmaps**: small milestones toward repeatable engineering, complete with a deliverable rather than a stack of courses.

Start with local fixtures and open-source software. Use synthetic data and test permission boundaries before integrating a real service or sensitive information.

## Agent engineering focus

The [MCP & Agent Skills guide](MCP_SKILLS.md) distinguishes repository guidance (AGENTS.md), reusable workflows (SKILL.md), agent–tool connectivity (MCP), agent–agent interoperability (A2A), and the runtime harness that enforces permissions and checks. The canonical catalog includes current protocol references, verified repository licenses and local-first learning paths. Start with the [Build Lab practice skills](https://github.com/Build4real/build-lab/tree/main/skills), not an unreviewed third-party installer.

## Contribute

1. Read the organization contribution guidelines and this repository's license.
2. Open an issue with a verified official link and a proposed improvement. Avoid duplicates.
3. Add one entry or a focused correction via a PR, with an actual check date and specific restrictions. Never add personal data, referral codes, promotional spam, or secrets.
4. Verify deadlines and time zones using official rules and dates. Label unclear eligibility and fees rather than making promises. Recheck listings regularly.
5. Run all validation and tests before proposing the change. Disclose AI assistance and review the facts yourself.

The catalog uses one versioned JSON document, five arrays, and a standard-library Python validator. Do not scrape authenticated portals or bypass limits. A reviewer decides whether an entry belongs; submission does not imply acceptance. Do not automatically publish discovered links.

## License

Build4Real's original code and catalog text are released under the [MIT License](LICENSE). Linked third-party tools and offers have their own terms; this does not relicense their content.

Read the [privacy and safe participation policy](https://github.com/Build4real/.github/blob/main/PRIVACY.md) before submitting community changes. Only adults 18+ should submit public issues/PRs, and only public-safe content. Browsing needs no registration; do not submit personal information or third-party contact data. Follow GitHub and event provider terms.

Track approved resource work on the [Build4Real Pipeline](https://github.com/orgs/Build4real/projects/1).

Browse the [curriculum guide](CURRICULUM.md) for the ordered module index and study workflow.
