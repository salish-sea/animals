# ADR-0012: This register is authoritative; the SalishSea.io catalogue reconciles toward it

- **Status:** Accepted, 2026-10-12, by Peter Abrahamsen as maintainer. No scientific reviewer has reviewed it.
- **Date:** 2026-07-27
- **Audience:** Scientific and informatics reviewers — the sections below are split, so each can read their half.

*Amended 2026-10-12:* the direction below holds, and much of the work it describes has been done. Several facts in the body are out of date:

- **SalishSea.io no longer runs Postgres.** It retired its database in October 2026. Its read-path build now loads each register edition, and since SalishSea.io decision [070](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/070-southern-residents-are-generated-from-the-register.md) (2026-10-07) the Southern Residents' catalogue rows are generated from that edition rather than kept by hand. The Bigg's rows are still checked in there, and are to follow. Read "loaded into Postgres" and `public.*` below with that in mind.
- **SalishSea.io does not pin a tag.** Its build adopts the newest release, verifies it against `SHA256SUMS`, and records which edition it holds; an operator can hold it at one edition (SalishSea.io decision [064](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/064-what-users-do-not-write-leaves-postgres-first.md)).
- **Orcasound does not fetch releases, and no longer carries only free-text tags.** Its tags now carry a kind and a register identifier ([orcasound/orcasite#1013](https://github.com/orcasound/orcasite/issues/1013)). The 16 identifiers in use were matched by hand against edition 2026.09.6 and set in production on 2026-09-25.
- **Of the five findings,** `normalize_designation()` is gone: SalishSea.io compares designations by this register's fold (its decision [052](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/052-designations-compared-by-the-registers-fold.md)). Rosters that record association ([Q15](https://github.com/salish-sea/animals/issues/11)) and groups that have a name but no rank are still open.
- **Under Implementation,** `sources.tsv` now has rows for the Bigg's sheet (`BIGGS-SHEET`), MERS and finwave. Q19 was answered by [ADR-0015](0015-bulk-import.md), and the Bigg's sheet has been imported.
- **Under Consequences,** SalishSea.io's profile URLs now key on the register identifier, with the designation as a slug that is never read (its decision [034](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/034-profile-urls-key-on-the-register-identifier.md)). Its decision [033](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/033-register-names-the-animals.md) records on that side that its decision 008 does not govern the register, as this record asked.
- **Both open questions are answered on SalishSea.io's side.** The catalogue migrates before the first Orcasound bout is tagged (decision [035](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/035-catalogue-migrates-before-tagging.md)), and SalishSea.io alone makes the recommendation to Orcasound (decision [028](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/028-salishsea-io-speaks-to-orcasound.md)).

*Amended 2026-11-25:* the Bigg's now have mothers, read off their designations ([ADR-0028](0028-biggs-mothers-are-read-off-designations.md)). "Bigg's have none", in the `mother_id` finding below, describes the register before that.

## Context

SalishSea.io already ships a marine-mammal catalogue in production: `individuals`,
`social_groups`, `designations`, `group_memberships`, `nicknames` and `parties`, seeded
from a 649-row Bigg's identification file, with public profile pages for individuals,
matrilines and ecotypes.

**Both are the work of the same author, and they are two interfaces onto one dataset** —
this repository is the data, SalishSea.io is the interactive interface. They are separate
repositories because the processes for maintaining them are so different: curation by pull
request against reviewable text, versus application development. That is a process
boundary, not a system boundary.

This is not two projects negotiating. It is one person's quick first pass at the problem
and their later, more deliberate one. Framing the reconciliation as a negotiation would be
a category error — the only real question is which model is better, one piece at a time.

The two models disagree:

| Concept | This register | SalishSea.io |
|---|---|---|
| Ranks | ecotype, community, clan, pod, matriline | ecotype, clan, pod, matriline, `named_group` |
| Membership | Genealogical only ([ADR-0005](0005-membership-is-genealogical.md)) | `membership_basis` ∈ maternal, **association**, curated |
| Parentage | Out of scope ([ADR-0007](0007-no-observations.md)) | `mother_id` / `father_id`; **matrilines are derived from it** |
| Life status | alive, presumed_dead, dead, unknown | alive, deceased, presumed_deceased, unknown |
| Taxon | `NCBITaxon:9733` | `inaturalist.taxa` 41521 |
| Identity | Opaque `SSA:` identifiers | `primary_designation` (`T065A`), used in public URLs |

## Decision

**This register is the authority for animal identity in the Salish Sea. The SalishSea.io
catalogue stops holding independent identity and becomes a materialization of it.**

Not a crosswalk, and not a mirror-plus-translation: the same identifiers, the same
membership model, the same definitions, loaded into Postgres and presented. The catalogue
keeps everything that is genuinely its own — occurrences, provenance, profile pages, the
map — and gives up having a second opinion about which animals exist.

Recorded so the direction is not rediscovered or reversed by accident. The author holds
both repositories, so nothing external enforces it.

### The two consumers are not alike

| | SalishSea.io | Orcasound |
|---|---|---|
| Relationship | The same data, presented. No translation boundary. | A separate project: distinct audience and purpose, organizationally adjacent. |
| Coupling | Tight, permanently. Separate repos for process reasons only. | Loose: a separate project's own model, referencing ours. |
| How it consumes | ~~A released artefact at a pinned tag.~~ [The newest release; see the 2026-10-12 amendment.] | ~~The same.~~ [It does not fetch releases; see the 2026-10-12 amendment.] |
| Animal identity of its own | None — materialized from here. | None, and that is the ask in [orcasound/orcasite#1001](https://github.com/orcasound/orcasite/issues/1001), not yet agreed. |
| Who decides | The author of both. | In practice S. Veirs, whose initiative the whole effort is, plus this repository's author. See below. |

**Tight coupling is a claim about the model, not about the transport.** SalishSea.io is
tightly coupled in that it holds no animal identity of its own and cannot disagree with
this register. It is not tightly coupled in the sense of reading this working tree: it
fetches a released artefact ~~at a pinned tag~~ [the newest one; see the 2026-10-12 amendment] and records the tag and the digest it
verified~~, exactly as Orcasound does~~ [Orcasound does not fetch releases]
([ADR-0013](0013-distribution.md), [ADR-0006](0006-valid-time-in-data-assertion-time-in-git.md)).

Tracking the repository directly would tie deployments to whatever `main` happened to
hold rather than to a published edition, and would leave the register with two
distribution paths where only one is exercised. Being the same author's other project is
a reason to trust the data, not a reason to skip the front door.

Unifying the two on one roster is the goal of this effort. Orcasound currently carries
~~free-text tags (`tag.ex`, `item_tag.ex` in `server/lib/orcasite/radio/`)~~ [tags that
cite register identifiers since 2026-09-25; see the 2026-10-12 amendment] and no roster;
the intent is that it never acquires one.

"Separate project" describes audience and purpose, not distance. All three efforts are
S. Veirs's initiative over many years, funded partly by volunteer effort and partly
through Beam Reach. The contributors who built and maintained Orcasound's current
architecture have minimal availability this year, so the practical decision path for
adopting the register there is narrow — which makes it *easier* to agree and *more*
important to write down, because there is little standing review capacity to catch a bad
call later.

## What this means for the data

Where the two models differ, **this register's model wins on identity and membership**,
and the catalogue changes. But the differences are not simply errors to be deleted. Each
one exists because real data demanded it, and each is therefore a **finding this register
must answer** before the migration can happen:

- **`membership_basis = association`** exists because published catalogue rosters are
  associational. [ADR-0005](0005-membership-is-genealogical.md) declares membership
  genealogical without telling a curator what to do when the source roster disagrees.
  *(Amended 2026-12-11: [Q15](../docs/open-questions.md#answered) is answered. The curator enters the placement by descent and leaves the association out.)*
- **`mother_id`** exists because matrilines are *derived* from parentage rather than
  asserted by hand. This register used to claim parentage was "implied by matriline
  membership", which is false — a matriline spans generations, and membership implies
  descent from the matriarch, not from a mother. **Answered**: the register now records
  parentage ([ADR-0016](0016-parentage.md)), as edges rather than columns, so per-claim
  provenance survives. It does not yet *derive* matrilines from it — parentage is too
  sparse, and Bigg's have none — so the two are asserted independently and checked
  against each other instead.
- **`normalize_designation()`** exists because 649 T-codes have inconsistent zero-padding
  (`T065A5` vs `T65A5`), hyphenation and plural forms. This register assumed exact string
  matching against hand-enumerated names. **Answered**: the register publishes a
  comparison rule with executable test cases ([ADR-0019](0019-names-are-compared-by-folding.md),
  `dist/fold_test.tsv`) and rewrites nothing. The catalogue's zero-and-case handling
  already agrees with it on every equivalence class; the one clause that must not survive
  reconciliation is folding the trailing `s`, which merges a matriline with its matriarch.
- **`named_group`** exists because real travelling groups have names and no rank
  ("Motley Crew"). This register's validator *requires* a rank on every group.
- **`identification_status` separate from evidence** exists because a moderator's
  confidence and a curator's later verification are different facts.
  [ADR-0009](0009-uncertainty-on-the-annotation.md) conflates them. **Discharged by
  relocation** ([ADR-0018](0018-annotation-semantics-belong-to-consumers.md)): annotation
  semantics are the consuming system's, so this register owes no expressiveness here and
  the catalogue's model stands. Unlike the other four, this one does not migrate.

Treating these as requirements rather than as divergence is the point of this record. A
model that cannot express what the earlier attempt already expresses is not more
considered; it is just younger. Where the earlier pass got something right, the win is to
notice and adopt it — not to defend the newer model.

## Implementation

- `salishsea-io` is **not** a row in `sources.tsv`, because it is not a source of
  authority. The upstream catalogues it derived its data from (the Bigg's nickname
  spreadsheet, and whatever MERS/finwave material fed it) belong there~~, and do not yet appear~~
  [they do now, as `BIGGS-SHEET`, `MERS` and `FINWAVE`; see the 2026-10-12 amendment].
- The 649-row Bigg's file is a **seed candidate**, not a source. Importing it is
  [Q19](../docs/open-questions.md) — ~~bulk import is not currently a supported operation,
  and the reviewable-diff premise of [ADR-0001](0001-tsv-in-git-as-source-of-truth.md)
  does not survive a several-thousand-row pull request without a stated exception~~
  [answered by [ADR-0015](0015-bulk-import.md), under which the Bigg's sheet was imported].
- Migration direction is one-way. Until the catalogue migrates, crosswalk rows in
  `mappings.tsv` are the interim bridge, and they are expected to be temporary.
- The rights analysis in `salishsea-io/docs/rights-policy.md` (and its decision 004) is
  the same author's prior work on the same question, and it already covers the Bigg's
  nickname material specifically. [Q9](../docs/open-questions.md) was written as though
  from scratch; most of it is answered and should be ported, not re-asked.

## Consequences

- SalishSea.io absorbs migration cost — new identifiers, changed URLs (~~its public routes
  key on `primary_designation`, which its own schema marks as changeable via
  `designations.superseded_by`~~ [they now key on the register identifier, with the designation as a slug that is never read: [SalishSea.io decision 034](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/034-profile-urls-key-on-the-register-identifier.md)]), and a rank-vocabulary reconciliation.
- Public URLs keyed on a designation are a live violation of
  [ADR-0011](0011-label-is-a-preferred-name.md)'s "nothing may key on a label". That rule
  is currently stated as a hypothetical risk; ~~it is a present fact and the migration has
  to address it~~ [it was, and the migration has addressed it: [SalishSea.io decision 034](https://github.com/salish-sea/salishsea-io/blob/main/docs/decisions/034-profile-urls-key-on-the-register-identifier.md)].
- This register acquires an obligation it did not have yesterday: it must be at least as
  expressive as the catalogue it is displacing *on identity and membership*. Four of the
  five findings above are the bill; the fifth is void, because on annotation semantics the
  register displaces nothing
  ([ADR-0018](0018-annotation-semantics-belong-to-consumers.md)).
- Being the authority means being maintained. This sharpens
  [Q8](../docs/open-questions.md) rather than answering it.

### Why SalishSea.io's decision 008 does not apply here

That repository's decision 008 establishes an anti-corruption layer: per-source schemas
are verbatim mirrors of external APIs, their semantics must never reach `public.*`, and
native concepts are coined and translated at the boundary.

Read carelessly, it would apply here — and would reproduce exactly the divergence this
record exists to prevent, by having `public.*` coin its own animal concepts beside the
register's.

It does not apply, because **the register is not external to SalishSea.io.** Decision 008
governs sources whose vocabulary that project does not control and cannot stabilize —
`maplify`, `inaturalist`, `happywhale`. This register is the same project's own data tier,
maintained by the same person under a defined change process, with permanent identifiers
and deprecation semantics. There is no foreign vocabulary to be protected from.

So `public.*` carries `SSA:` identifiers directly. No `animals` mirror schema, no
translation layer. Decision 008 stands unchanged for the sources it was written about, and
this should be recorded on that side rather than only here.

## Alternatives considered

- **Reframe this repository as a crosswalk and definitions layer over the SalishSea.io
  catalogue**, leaving identity where it already lives. Coherent, and cheaper in the
  short run. Rejected: the catalogue's modelling was a quick first pass, and the
  considered model should be the one that survives.
- **Two peer authorities with a maintained crosswalk.** Rejected — it is the outcome this
  record exists to prevent, and it is the expensive one.

## Open questions

- What is the migration sequence, and does the catalogue migrate before or after the
  first Orcasound bout is tagged? Tagging against identifiers that later change would
  defeat the purpose.
- **Orcasound is the genuinely external party here** — a separate project with its own
  contributors — and this record says nothing about what it should do. Whether it has
  latent modelling that nobody has read is a live question; discovering one such
  repository is what prompted this ADR.
