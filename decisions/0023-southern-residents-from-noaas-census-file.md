# ADR-0023: Southern Residents are imported from NOAA's census file

- **Status:** Accepted, 2026-10-06. Scott Veirs approved it for the scientific reviewers and Peter Abrahamsen for the informatics reviewers, both explicitly, so the two-week window was not needed.
- **Date:** 2026-09-29
- **Audience:** Scientific reviewers — this chooses the source for every Southern Resident animal and their mothers, and it states how its disagreements with other accounts are handled. Informatics reviewers — it adds a source, an import script and a refresh.
- **Amends:** [ADR-0016](0016-parentage.md), for Southern Residents only. It takes up that record's own reconsideration clause: matrilines are derived from parentage where parentage is dense.

*Amended 2026-12-11 ([#60](https://github.com/salish-sea/animals/issues/60)):*

- **The disagreement over K47's mother is settled: she is K43, not K36.** Judgement 6 below kept NOAA's K36 and noted the other claim. The Center for Whale Research (CWR), whose census NOAA's file reproduces, first thought K36 and revised to K43 in its 2026 census. NOAA's row dates from January 2026, before that. The mother row is now a curator's, citing CWR, and its note keeps NOAA's value.
- **K47's founding lineage is corrected with her mother.** NOAA files K47 under K36's lineage, which follows from the mother it names. So K47 is placed in a new line, `K43s` (`SSA:0003067`), inside `K12s`, by curated rows that the import leaves alone. The lineage check in judgement 2 is unchanged and still runs for every other whale.
- **`K36s` (`SSA:0003032`) is retired as erroneous.** K36 has no recorded calf, so she heads no line and is a member of her mother's, `K14s`. The import no longer names a matriarch for a retired matriline.
- **L130, a calf NOAA's file does not have, gets its mother from the same census: L91.** It moves from L pod into `L91s`.
- **CWR is a cleared source for individual facts from its public census releases.** The Context below says the `CWR` row reads `not-yet-requested`. The maintainer cleared it on 2026-12-11 on the footing used for Orca Network and the Orca Behavior Institute. CWR's ID guide, photographs and roster as a whole are still not taken.

*Amended 2026-12-29 ([#78](https://github.com/salish-sea/animals/issues/78)):*

- **J55 has no recorded mother.** NOAA's file names J37, and judgement 6 below would have kept her with a note. Orca Network says J14, J37 or J40, and Ogilvie (2019) says the mother was not identified with certainty, so the register names none. J55 is placed in `J14s`, the smallest line that holds all three, by a curated row that the import leaves alone. The import has a list of calves like this one and does not add the mother that the file names.

*Amended 2027-01-01:*

- **CWR is a cleared source for individual facts from anything it has made public,** not only from its census releases as decided on 2026-12-11. A calf's age, and the first word about its mother, usually come months before the census, in an encounter report, a press release or a newspaper that quotes CWR. Its ID guide, photographs and roster as a whole are still not taken.

## Context

The register's Southern Residents are illustrative. There are five individuals (J17, J35, J50, J57, L87), two matrilines (J17s, L32s) and the three pods, all `SEED`, and `sources.tsv` says every `SEED` row "must be replaced or confirmed by a curator before first release". Some of them are already wrong: J17 is recorded as alive.

Consumers are waiting on this branch. SalishSea.io wants Southern Resident profile pages, and it reads animals only from this register ([its decision 051](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/051-group-hierarchy-is-the-registers.md)). Bout tagging needs the whole tree ([ADR-0012](0012-relationship-to-the-salishsea-io-catalogue.md)).

The authority, the Center for Whale Research (CWR), publishes no open roster. Its ID guide is a paid or members-only PDF, and its site reserves reproduction rights. Our `CWR` source row reads `not-yet-requested`. A search for a public, reusable catalogue on 2026-09-29 found one candidate that is complete and current.

## Decision

**Southern Resident individuals, their mothers, sex and birth and death years are imported from `orca.csv` in NOAA Northwest Fisheries Science Center's [`noaa-nwfsc/srkw-status`](https://github.com/noaa-nwfsc/srkw-status), by a script under [ADR-0015](0015-bulk-import.md).** The first import pins commit `ba0b8c40e422aa9f5afcf845a0697b4d7d15701f` (2026-02-03). A new `sources.tsv` row, `NOAA-NWFSC`, stands behind every row it produces.

The file is the census table behind NOAA's population projections and 5-year status reviews. It has one row per whale catalogued since the census began, with `animal`, `birth`, `death`, `pod`, `matriline`, `mom` and `sexF1M2`. Births run through 2025. Every mother it names is itself a row in the file. Its README says the content is a U.S. government work, in the public domain in the United States (17 U.S.C. §105). It also carries a GPL-3 license, which covers the package's code and cannot attach to public-domain facts. That reading is salishsea-io's rights determination [D-22](https://github.com/salish-sea/salishsea-io/blob/5cb3594c30c339f109abf0076e0bc9201c86e9b4/docs/rights-policy.md#72-noaa-nwfsc-southern-resident-census-file-d-22), adopted 2026-10-06 on the same approval as this record. So the import needs no permission, and the `NOAA-NWFSC` row's `license_status` is `cleared`.

The judgements the script makes, which are what a reviewer should check:

1. **Parentage comes from `mom`**, as `mother` edges in `parentage.tsv` ([ADR-0016](0016-parentage.md)). The file names no fathers.
2. **Southern Resident matrilines are derived from parentage, not read from `matriline`. This amends [ADR-0016](0016-parentage.md) for this population only.** ADR-0016 keeps parentage and membership independent so each can check the other. It rejected deriving one from the other "for now, on data rather than on principle", because parentage was sparse, and said the question was "reconsiderable once parentage is dense". For Southern Residents, this file makes parentage dense: nearly every whale born since 1970 has a recorded mother. NOAA has no independent matriline assertion to set against it. Its `matriline` column names a founding lineage, which is coarser than a matriline here: it files J35 under J9, while the register has her in J17s. What is lost is ADR-0016's independent cross-check. What partly replaces it: the founding lineage is used as a check, and a derived matriline that falls outside it is flagged, not written. An independent matriline source, such as CWR's matriline charts, would restore the full check and is worth adding when one can be used. Everywhere else, including Bigg's, ADR-0016 stands unchanged. Which females anchor a matriline is itself a judgement the script must state. The Bigg's import met the same problem from the other side (Q22).
3. **`pod` becomes membership in the existing pod entities.** In the `pod` column, `J001`, `K001` and `L001` are NOAA's codes for J, K and L pods. They map to `SSA:0000020`–`22`. *(Corrected 2026-10-06, when the import was written: this record first said the three codes were "not animals". They are also whales in the `animal` column, J1 among them, and are imported as whales.)*
4. **`sexF1M2` maps as 1 → `F`, 2 → `M`, and 0 → blank** (not known), not `U`, because the file does not say whether 0 means unknown or unrecorded.
5. **A death year becomes `presumed_dead`**, effective in that year. The file does not separate whales missing from the census from those found dead, and a disappearance is how most Southern Resident deaths are known. A `dead` status needs a second source naming a carcass or necropsy.
6. **Disagreements are kept, not settled.** Where NOAA and a published account differ, NOAA's value is written and the other claim goes in the row's `note` with its source. For example, NOAA gives K47's mother as K36, and the Puget Sound Institute (27 July 2026) gives K43. Settling it is curation, done later as its own change.
7. **The `SEED` identifiers are reused.** J17, J35, J50, J57 and L87 keep `SSA:0000101`–`105`, and J17s and L32s keep `SSA:0000030`–`31`. Their rows are rewritten with `source_id = NOAA-NWFSC`. Identifiers are permanent ([ADR-0010](0010-identifiers-are-never-reused.md)), and consumers already link to them. The Bigg's import reuses an identifier by label. Here the match goes through the fold ([ADR-0019](0019-names-are-compared-by-folding.md)), because NOAA writes `J035` where the `SEED` label is `J35`.

**Not from this file:** names. Nicknames stay `SEED` until a naming source is chosen, most likely The Whale Museum's naming facts on salishsea-io's D-21 terms, with Wikidata (CC0) as a crosswalk. Also missing are calves born after early 2026, which arrive with the next refresh.

## Why

It is the only complete, current and reusable roster found:

| Source | Coverage | Mothers | Current to | Reuse |
|---|---|---|---|---|
| NOAA `srkw-status` | every whale since the census began | nearly all post-1970 births | 2025 births | public domain |
| [Wikidata](https://www.wikidata.org/wiki/Q56143220) | a minority, few born after 2015 | under half | patchy | CC0 |
| [The Whale Museum](https://whalemuseum.org/collections/meet-the-whales) | named whales | in prose | current | all rights reserved |
| [Orca Network](https://orcanetwork.org/resources/srkw-births-and-deaths/) | births and deaths since 1990 | in prose | December 2025 | all rights reserved; misfiles J61, omits J60 |
| CWR ID guide | whole population | yes | 2025 | paid; reproduction needs consent |

Its data are CWR's own census observations, made under NOAA contract. So taking the file takes the authority's facts as the government has already published them. It does not route around CWR. CWR is credited as the observer in the `NOAA-NWFSC` row's note. Asking CWR is still worthwhile for what the file lacks (photos, guide content, confirmation of disputed mothers). It does not gate the import.

## Consequences

- Every Southern Resident becomes `NOAA-NWFSC`-sourced: unverified in ADR-0015's second sense, derived by a script, but from a government census rather than a community spreadsheet.
- The file lags the census by months. Refreshing it is a re-run against a new pinned commit, and it mints identifiers only for new designations. It needs a stated cadence, at least once after each annual census.
- NOAA writes designations zero-padded (`J035`), but the Southern Resident catalogues (CWR, The Whale Museum, Orca Network) write `J35`. A label is the preferred written form as the cited catalogues write it, so labels are unpadded: `J35`, not `J035`. That keeps the `SEED` labels and is the same reason the Bigg's labels keep their zeros (`T090s`). Nothing is rewritten, as [ADR-0019](0019-names-are-compared-by-folding.md) requires, and NOAA's spelling needs no `names.tsv` row, because the fold already matches it.
- Consumers that key on identifiers see the five `SEED` whales' facts change in place, and J17 becomes `presumed_dead`.

## Alternatives considered

- **Wait for CWR's permission and import its guide.** The permission has not been asked for, and the facts are already public.
- **Wikidata as the source.** CC0, but it is missing most recent calves and most mothers. It is the right crosswalk target (`skos:exactMatch` to Q-ids), not the roster.
- **Scraping The Whale Museum or Orca Network.** Both reserve all rights, and neither gives birth years and mothers as data.
- **Reading NOAA's `matriline` column as membership.** It is a founding lineage, not a matriline, so reading it would put J35 in J9s.

## Open questions

- Does NOAA's `death` year include whales presumed dead, or only confirmed deaths? The mapping in (5) is written to be safe either way.
- Which females anchor a derived matriline: every female with a surviving descendant, or only those the census names as matriarchs? *(Amended 2026-10-12: answered in practice by the import in [#47](https://github.com/salish-sea/animals/pull/47). Every female NOAA names as a mother heads a matriline, inside her mother's, so `J35s` sits inside `J17s`, which sits inside `J5s`. A female with no recorded mother, or whom NOAA files under a different founding lineage from her mother's, heads a matriline directly in her pod. [definitions/matriline.md](../definitions/matriline.md) records the rule. This answer has not been put to a scientific reviewer: Scott Veirs's approval of this record came before it. Whether the community would call each of these lines a matriline is the same question as Q22.)*
