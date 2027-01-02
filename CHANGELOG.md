# Changelog

Started at the first commit rather than at the first release: a changelog begun late has
to be reconstructed, and this is what consumers read to find out what changed.

Entries that affect consumers — new, deprecated, or renamed identifiers — belong under
**Register**. Everything else is **Design**.

## Unreleased

### Register
- **J55's mother is no longer recorded as J37, and J55 moves from `J37s` up to `J14s`** ([#78](https://github.com/salish-sea/animals/issues/78)). J55 was first documented on 18 January 2016 and missing the next day. NOAA's census file names J37, but Orca Network says the calf was born "to either J14, J37 or J40", and [Ogilvie (2019)](https://wild4whalesfoundation.org/wp-content/uploads/2022/02/Mika-Ogilvie-Thesis-2019.pdf) says the mother "was not identified with certainty". J37 and J40 are J14's daughters, so `J14s` is right whichever of the three it was. The register has no way to record a mother who is one of several, so the three are named in the note on J55's membership row.
- **L129 moves from L pod itself into `L55s`, because the calf's mother is L55 or her daughter L103.** L129 was seen on a single encounter, in February 2026, and is presumed dead. The Center for Whale Research's [2026 census](https://pugetsoundinstitute.org/wp-content/uploads/2026/10/2026-Orca-Survey-Narrative-Report67.pdf#page=5) names the two from the whales the calf was with, and says that the calf's maternity "was never established". The Orca Behavior Institute's [page about each whale](https://www.orcabehaviorinstitute.org/meet-the-southern-resident-orcas) thinks L103 the more likely. `L55s` is right whichever of the two it was. As with J55, the register can't record a mother who is one of several, so both are named in the note on L129's membership row.
- **L90 stays inside `L26s`, her mother's line.** Edition 2026.11.1 left this open, because the Orca Behavior Institute's [roster](https://www.orcabehaviorinstitute.org/meet-the-southern-resident-orcas) lists her in the L4s and no source settled it. The institute's own [account of L90 and her calf L128](https://www.orcabehaviorinstitute.org/notable-encounters/l90-ballena-with-new-calf-l128) calls her "the only living member of the L26 matriline". Only the note on her membership row changes.
- **Seven Southern Residents are now alive from the birth year the register gives them** ([#75](https://github.com/salish-sea/animals/issues/75)). Since 2026.11.1 their birth years have come from Orca Network, but their `alive` rows still started in NOAA's year, so K37 was alive the year before he was born. K3, K12, K37, L5, L10, L60 and L105 each get a new `alive` row. K3, L5 and L10 also get their `presumed_dead` row again, with the same year as before, because the newest entry decides a whale's current status.
- **Eight Southern Residents are now `dead`, not `presumed_dead`.** For seven, Orca Network gives the date the body was found: L51 (September 1999), J18 (March 2000), L60 (May 2002), L112 (11 February 2012), J32 (4 December 2014), L95 (30 March 2016) and J34 (20 December 2016). The eighth is L98 (Luna), struck by a tug's propeller on 10 March 2006; officers recovered fragments of an orca. These are the first Southern Residents recorded as `dead`. The death years are unchanged.
- **K37's and L105's births now give the month**, from Orca Network: January 2004 and October 2004.
- **J55 was born in January 2016, not 2015, and two death years move**: L2's from 2013 to 2012 and L101's from 2007 to 2008. All three follow Orca Network, and the Center for Whale Research's own data, as tabulated in [Ogilvie (2019)](https://wild4whalesfoundation.org/wp-content/uploads/2022/02/Mika-Ogilvie-Thesis-2019.pdf), agree.
- **Five death years stay as NOAA gives them, although Orca Network's page gives the next year**: K31 (2005), K32 (2000), L58 (2002), L99 (2000) and L104 (2006). The Center for Whale Research's data agree with NOAA on all five.
- **The Center for Whale Research may now be cited for individual facts from anything it has made public**, such as an encounter report or a press release. Since 2026.12.2 it was only its census releases. Its ID guide, photographs and roster as a whole are still not taken. No other row changes.

### Design
- **`bin/validate.py` now refuses an animal whose `alive` rows all start in a different year from its birth.** Correcting a birth year without adding an `alive` row is what caused [#75](https://github.com/salish-sea/animals/issues/75).
- **The NOAA import leaves J55's mother out.** `bin/import_srkw.py` adds any mother that the census file names and the register lacks, so it would have put J37 back. It now has a list of calves whose mother is not settled, and says so when it runs.
- **On a pull request, `bin/check_crosswalks.py` now asks only about the identifiers the change adds.** It used to ask about all of them, so a slow Ontology Lookup Service failed [#82](https://github.com/salish-sea/animals/pull/82), which had only edited a note. The weekly run still asks about every one. `--added-since` takes a folder that holds the base revision's `mappings.tsv` and `entities.tsv`, where it took one file.

## 2026.12.2 — 2026-12-14

K47's and L130's mothers are corrected from the Center for Whale Research's 2026 census. One matriline is added (`K43s`, `SSA:0003067`) and one is retired (`K36s`, `SSA:0003032`).

### Register
- **K47's mother is K43, not K36, and K47 is female** ([#60](https://github.com/salish-sea/animals/issues/60)). The Center for Whale Research (CWR) first thought the mother was K36 and revised to K43 in its 2026 census, which also gives the calf's sex. NOAA's census file dates from before the revision. The row's note keeps NOAA's value and says that the attribution rests on which female the calf stays closest to.
- **A new matriline, `K43s` (`SSA:0003067`), inside `K12s`**, holds K43 and K47.
- **`K36s` (`SSA:0003032`) is retired as erroneous.** It existed only because NOAA named K36 as K47's mother. K36 is now a member of her mother's line, `K14s`, which the retirement tells a reader to consider. A consumer must not substitute it automatically.
- **L130's mother is L91**, from the same census, which says the attribution relied on seeing the calf nurse. L130 had no recorded mother and sat directly in L pod; it is now in `L91s`. Orca Network still gives the mother as unknown.
- **CWR is a new cleared source**, for individual facts from its public census releases only. Its ID guide, photographs and roster as a whole are not taken.

### Design
- **An identifier's permanent address now leads to that animal's or group's page**, since 2026-12-12 ([perma-id/w3id.org#7509](https://github.com/perma-id/w3id.org/pull/7509)). `https://w3id.org/salish-sea/animals/0020105` redirects to <https://salish-sea.github.io/animals/0020105/>. Before, every such address led to the README's section on identifiers.
- **The scope now says outright that individuals of any in-scope species belong**, wherever a source identifies them: a tagged seal, a branded sea lion, a catalogued gray whale. `docs/scope.md` had named only killer whale and humpback individuals and listed the other species as taxa, which read as a limit. Named groups of those species, such as the gray whales' Pacific Coast Feeding Group, are not ruled out either. None is entered yet; issues [#66](https://github.com/salish-sea/animals/issues/66) to [#71](https://github.com/salish-sea/animals/issues/71) describe the sources.
- **Q13 answered: the plural is the canonical written form for a matriline** ([#9](https://github.com/salish-sea/animals/issues/9)). `J17s` and `T090s` stay the preferred names, as the Orca Behavior Institute writes them. No row changes.
- **Q15 answered: when a roster groups a whale with those it travels with, the curator enters the placement by descent and leaves the association out** ([#11](https://github.com/salish-sea/animals/issues/11)). The Center for Whale Research's census lists L87 under L pod, so the conflict the question feared did not turn up. No row changes.
- The maintainer closed both on public sources. No scientific reviewer has answered either.
- **Q2 answered: the Southern Residents are one acoustic clan, J clan, and the clan rank is kept** ([#2](https://github.com/salish-sea/animals/issues/2)). Ford (1991) found that J, K and L pods share calls. The maintainer closed the question on the literature; no scientific reviewer has answered it, and the definition of a clan stays `working`. No row changes.
- **`main` is a protected branch, and releases are immutable**, both since 2026-12-11. GitHub refuses to force-push or delete `main`, which [ADR-0006](decisions/0006-valid-time-in-data-assertion-time-in-git.md) has always forbidden, and refuses to change a published release's files or move its tag. A pull request must pass validation before it merges.
- **The register's DOI is [10.5281/zenodo.25101890](https://doi.org/10.5281/zenodo.25101890).** It always resolves to the newest edition archived on Zenodo. Edition 2026.12.1 was the first, and its own DOI is 10.5281/zenodo.25101891. `CITATION.cff` and the README now give the DOI, and the pages will show it from the next release.

## 2026.12.1 — 2026-12-11

The data is licensed CC BY 4.0, every identifier gets a public page, and each release is archived on Zenodo with a DOI. No identifier is added or retired.

### Register
- **The data is licensed CC BY 4.0** ([ADR-0029](decisions/0029-the-data-is-cc-by-and-the-register-is-published.md)). Until now `data/` was unlicensed, and LICENSE said not to redistribute it as a dataset. The licence covers the register's own identifiers, arrangement, derived groups and notes. It claims nothing over the facts and grants no rights in any source's catalogue. Please keep each fact's source with it when you show it.
- **Q24 is answered: releasing the register does not republish the Bigg's sheet** ([#15](https://github.com/salish-sea/animals/issues/15)). The register takes the sheet's facts, arranges them itself and credits the sheet on every row.
- **Bay Cetology's `license_status` is now `cleared`, for three designations only**: T419, T420 and T421. `bin/validate.py` now refuses any row that cites a source whose status is not `cleared` or `n/a`.

### Design
- **Every identifier has a public page** at <https://salish-sea.github.io/animals/>, deployed on each release. The index page describes the register as a schema.org `Dataset`, and the site has a sitemap, so search engines can find an animal by its designation. The w3id.org address of each identifier will redirect to its page once the pages are live.
- **Each release is archived on Zenodo and gets a DOI.** [`.zenodo.json`](.zenodo.json) and [`CITATION.cff`](CITATION.cff) hold the citation. The DOI is added after the first archived release.

## 2026.11.2 — 2026-11-25

The Bigg's get mothers, 375 of them, read off their designations. The definitions of community, pod, matriline, clan and ecotype cite their published sources, and Q27 is answered. No identifier is added or retired.

### Register
- **The Bigg's have mothers: 375 of them, read off their designations** ([ADR-0028](decisions/0028-biggs-mothers-are-read-off-designations.md)). T065A5's mother is T065A, because a calf's designation is its mother's with one letter or number added. No source states Bigg's mothers, so each row's source is the sheet whose designations it reads, and its note says the mother was read off the designation. A whale whose mother has no row gets none, so founders and the calves of the seven missing founders have no mother. T122, once designated T46A, gets none either, because her current designation names no mother. The Bigg's import writes the rows, and they are exactly the 375 that SalishSea.io's catalogue holds. No identifier is added or retired.

### Design
- **The definitions of community, pod, matriline, clan and ecotype now cite published sources**, with the exact wording quoted. Community, pod and matriline come from Bigg et al. (1990), clan from Ford (1991), and ecotype from de Bruyn et al. (2013), with the Marine Mammal Protection Act for what a population, or stock, is. Where the published definition differs from the register's, the definition says so: a pod is defined by who travels together and the register places whales by descent (Q15), and the register's nested matrilines are finer than the published family groups (Q22). The clan definition now says the Southern Residents are one clan, as Ford found. All the definitions stay `working` until a scientist confirms them.
- **Q27 answered: an ecotype is made up of populations, not one population** ([#22](https://github.com/salish-sea/animals/issues/22)). Q1 put two populations, the Northern and Southern Residents, in one resident ecotype, so the old definition contradicted the register. [ecotype.md](definitions/ecotype.md) and the glossary now say an ecotype holds one or more populations. T419, T420 and T421, Bigg's whales from the separate Alaskan population, stay in Bigg's, and the notes on their membership no longer say it is in doubt. No level for such populations is added between ecotype and matriline. No scientific reviewer has reviewed this answer.

## 2026.11.1 — 2026-11-04

Southern Residents are checked against two more rosters, Orca Network's and the Orca Behavior Institute's, which are new sources. Four whales are added (`SSA:0020222`–`SSA:0020225`) and fifteen are corrected, and 23 Bigg's nicknames lose a stray asterisk. No identifier is retired.

### Register
- **Where Orca Network and NOAA's census file disagree about a Southern Resident's birth year, sex or life status, the register now follows [Orca Network's births and deaths page](https://orcanetwork.org/resources/srkw-births-and-deaths/)**, under a new source, `ORCANETWORK`. Each corrected row now carries that source, and its note gives NOAA's value. The NOAA import treats these rows as a curator's and leaves them alone.
  - Birth years: K12 1972 (NOAA 1971), K37 2004 (2003), L105 2004 (2005), L60 1972 (1971), K3 1954 (1956), L5 1964 (1958), L10 1959 (1954). K12, K3, L5 and L10 are estimates.
  - Sex: K42 is male (NOAA: female). K36 is female; the register had left K36's sex blank, because NOAA codes K36 male but also names K36 as a mother. J64 and L120, calves that went missing within weeks of their first sighting, are `U` (NOAA: female).
  - Sex: K47 is `U`. Orca Network and the Orca Behavior Institute both record it as unknown; NOAA codes it 0, which the import left blank.
  - L85 is `presumed_dead`, last seen November 2023. NOAA's file records no death.
- **Four whales NOAA's file does not have:** J65 (`SSA:0020222`), male, born 2026 to J35 and placed in `J35s`; L130 (`SSA:0020223`), sex unknown, first seen June 2026; J60 (`SSA:0020224`), male, born December 2023, presumed dead January 2024; L129 (`SSA:0020225`), sex unknown, first seen February 2026, presumed dead. The three with no known mother are placed directly in their pod.
- **Mothers are not covered by this rule yet.** K47's mother is still NOAA's K36, although Orca Network names K43. Following Orca Network there would also change which matrilines are derived, so it is left for its own change. The Orca Behavior Institute names K36, as NOAA does, so two of the three sources agree on K36.
- **The [Orca Behavior Institute's roster](https://www.orcabehaviorinstitute.org/meet-the-southern-resident-orcas) is a new source, `OBI`, and serves as an independent check on the derived matrilines** ([ADR-0023](decisions/0023-southern-residents-from-noaas-census-file.md) says the register lost such a check when it began deriving matrilines from mothers). For 68 of its 76 whales, OBI's matriline is one of the register's nested lines.
  - Two whales move into their mother's line, as OBI places them: L117 from L pod into `L54s`, and L121 from L pod into `L94s`, which is inside `L11s`. The import had put both directly in the pod because NOAA's founding-lineage column disagreed with their mother's. OBI shows the column was wrong. That makes 70 of 76.
  - Kept as they are: L22 and L25, which OBI puts in an "L12 sub-group", and L88, which OBI puts with the L54s. These are travelling groups, not lines of descent, and membership in the register is genealogical ([ADR-0005](decisions/0005-membership-is-genealogical.md)). L90 (OBI: `L4s`, register: inside `L26s`) has no source to settle it. L87 and L129 have no OBI matriline.
- **23 Bigg's nicknames lose a trailing asterisk** ([#36](https://github.com/salish-sea/animals/issues/36)). T038B1 (`SSA:0010099`) is now called `Cook`, not `Cook*`, so searching for "Cook" finds him. In the Bigg's sheet, the asterisk marks a nickname as provisional; it is not part of the name. Each of the 23 rows now says so in its note. The Bigg's import now strips the asterisk itself, and the schema refuses a name ending in `*` or `?`, as it already refused such a label.

### Design
- **[ADR-0027](decisions/0027-darwin-core-organisms-not-a-checklist.md), Accepted: in Darwin Core the register's animals and groups are Organisms, not a checklist.** A GBIF checklist is a list of names, and J35 and J17s are not names. Each identifier's address will land on a page about its entity, which [`bin/build_pages.py`](bin/build_pages.py) now writes, with what Darwin Core can say about each organism embedded for programs that follow an `organismID`. The pages are not deployed until Q24 says whether publishing them republishes the Bigg's sheet. A Darwin Core Data Package for GBIF waits until GBIF accepts one and the data is licensed.
- **[ADR-0025](decisions/0025-the-maintainer-accepts-a-record.md) changes how a decision record becomes Accepted.** The maintainer now accepts a record once its content agrees with the data and with the other records. A record addressed to scientific reviewers says in its Status line whether one has reviewed it, and anyone's objection reopens it. Before, a record stayed Proposed until its reviewers had been asked and had two weeks to object, and in eleven weeks only ADR-0023 got there.
- **ADR-0001 to ADR-0022 and ADR-0024 are Accepted by the maintainer**, after an audit on 2026-10-12 corrected facts that had gone out of date, each as a dated amendment. The main corrections: the `SSA` prefix is requested in the Bioregistry, not registered, and ADR-0021's title now says so; SalishSea.io follows the newest release rather than pinning one, and has retired Postgres; Orcasound's tags now cite register identifiers; `main` is not protected, so the no-rewrite and no-removal rules hold by practice; and examples and counts that the Southern Resident import changed (J50 is no longer placed directly in J pod, 184 mothers rather than one, 56 taxon entities rather than five). None of those addressed to scientific reviewers has been reviewed by one. [ADR-0023](decisions/0023-southern-residents-from-noaas-census-file.md) also records that the import answered its second open question, and that this answer has not been put to a scientific reviewer.

## 2026.10.1 — 2026-10-06

The Southern Residents arrive: 289 identifiers minted (222 whales, 67 matrilines), the seven `SEED` Southern Resident entities rewritten in place, 184 mothers, and a new file, `matriarchs.tsv`, naming which whale each matriline is named for. No identifier retired.

### Register
- **The Southern Residents are imported from NOAA NWFSC's census file** ([ADR-0023](decisions/0023-southern-residents-from-noaas-census-file.md)), by [`bin/import_srkw.py`](bin/import_srkw.py) at a pinned commit. 227 whales, 76 of them alive in the file, with birth and death years, sex and pod. 184 mothers go into `parentage.tsv`, and that is the first time it holds more than one row. The new identifiers are 222 individuals at `SSA:0020000`–`SSA:0020221` and 67 matrilines at `SSA:0003000`–`SSA:0003066`.
- **Matrilines are derived from mothers, and they nest.** Every female with a recorded calf heads a matriline, inside her mother's where her mother is recorded: J35 and J57 are in `J35s`, which is in `J17s`, which is in `J5s`. J5 has no recorded mother, so `J5s` sits directly in J pod, as do 25 other top-level lines. This is the Bigg's sub-lineage rule applied to parentage, and it is as unconfirmed as they are (Q22). Six calves that NOAA files under a different founding lineage from their mother's are placed in their pod instead, with a note.
- **The seven `SEED` Southern Resident entities keep their identifiers, and their facts change in place.** J17 (`SSA:0000105`) is now `presumed_dead` from 2019. `J17s` (`SSA:0000030`) is now inside `J5s` rather than directly in J pod. J50 and J57 lose the months the seed gave them (2014-12, 2020-09) because NOAA gives years only. Their nicknames are unchanged and still `SEED`.
- **Two things a consumer may trip on.** K36's sex is blank: NOAA codes K36 male and also names K36 as K47's mother, so one of the two is wrong. K47's mother is K36 per NOAA, and the note on that row cites the Puget Sound Institute's tentative K43. Three calves that died before being designated are registered under NOAA's placeholders, `J28-neonate`, `J31-neonate` and `J35-neonate`.
- **`data/matriarchs.tsv`, a new file: which whale each matriline is named for** ([ADR-0024](decisions/0024-a-matriline-names-its-matriarch.md)). 231 rows: all 69 Southern Resident lines and 162 Bigg's lines. `J17s` (`SSA:0000030`) → `J17` (`SSA:0000105`), without parsing a label. `entities.tsv` is unchanged, so a loader that checks headers keeps working. A consumer that wants the link reads the new file. No row for seven Bigg's lineages whose founder the sheet has no row for, or for the 36 Bigg's "lineages" that are a single male.

### Design
- [ADR-0024](decisions/0024-a-matriline-names-its-matriarch.md): the matriarch link is a table rather than a column, for the reasons ADR-0016 gave for parentage, and because a new column would break SalishSea.io's loader. The validator now checks that a matriarch is a female (or not known to be male) inside her own line. It also checks the nesting rule both importers state, as a warning: a recorded mother heads a line, and her daughter's line sits inside it.
- **[ADR-0023](decisions/0023-southern-residents-from-noaas-census-file.md) is Accepted, the first record to be.** Southern Residents will come from NOAA NWFSC's census file. Their matrilines are derived from their mothers, which amends ADR-0016 for this population only. Disagreements with other accounts go in notes rather than being settled, and the five `SEED` whales keep their identifiers. The scientific reviewer and the informatics reviewer each approved it explicitly. salishsea-io's rights determination D-22, which reads the file as public domain, was adopted at the same time, so the import ([#44](https://github.com/salish-sea/animals/issues/44)) is no longer blocked. Its import is the Register entry above.

## 2026.09.6 — 2026-09-22

Eight search names, and no identifier added, moved or retired. The register's first names in a language other than English.

### Register
- **Four French and Spanish common names**, the labels Whale Alert uses in those languages: `Baleine grise` (fr, *Eschrichtius robustus*), `Ballena jorobada` (es, *Megaptera novaeangliae*), `Ballena azul` (es, *Balaenoptera musculus*), `Marsouin commun` (fr, *Phocoena phocoena*). They are the first non-English rows, added as [ADR-0020](decisions/0020-localised-preferred-names-are-name-rows.md) says localised names should be — as `names.tsv` rows, once they exist. A consumer choosing a display name by language (English first) is unaffected.
- **The two killer-whale subspecies names as `hidden` aliases of the ecotypes they close-match**: `Orcinus orca rectipinnus` on Bigg's (`SSA:0000002`) and `Orcinus orca ater` on Resident (`SSA:0000003`). 2026.09.2 already asserts those crosswalks; the aliases let a record *identified* by the subspecies name reach the ecotype.
- **Two `hidden` spellings the fold cannot reach**: `Short finned pilot whale` (*Globicephala macrorhynchus*) and `Northern right-whale dolphin` (*Lissodelphis borealis*). [ADR-0019](decisions/0019-names-are-compared-by-folding.md)'s fold deletes a hyphen without inserting a space, so "short finned" and "Short-finned" do not meet under it.

These six complete what SalishSea.io's retired Maplify dictionary covered: with them, every label that dictionary translated resolves through the register instead.

## 2026.09.5 — 2026-09-22

Names a consumer's feed actually uses, and three animals it has actually reported. Three taxa minted; no identifier moved or retired.

### Register
- **Three taxa, `SSA:0000953`–`SSA:0000955`**: *Delphinapterus leucas* ("Beluga"), and the genera *Eubalaena* ("Right whale") and *Hyperoodon* ("Bottlenose whale"). Each is crosswalked to iNaturalist, and NCBI's lineage for them is added to `taxonomic_parent.tsv`. They are vagrants here, not residents — SalishSea.io holds 9 Whale Alert reports of them inside the Salish Sea, and those were the only identified records in its Maplify feed that reached no register entity. The two genera take a genus-level name that claims no species, as the 2026.09.4 genera do.
- **Four search names** so that SalishSea.io can resolve its Maplify feed through the register instead of through iNaturalist's taxonomy: `Gray` and `Grey` (`hidden`, on *Eschrichtius robustus*) — Whale Alert's bare category label, 141 records; `Finback whale` (`hidden`, on *Balaenoptera physalus*) — an older common name and Whale Alert's label; and `Delphinus capensis` (`historical`, on *Delphinus delphis*) — the long-beaked form's former species name, consistent with that entity's note that NCBI and iNaturalist place it within *D. delphis*. None is displayable; `hidden` and `historical` names match and are never shown.

## 2026.09.4 — 2026-09-21

One kind of thing the register could not identify, and now can: an animal reported at a rank coarser than species. Thirteen genus entities, no identifier moved or retired.

### Register
- **13 genus entities, `SSA:0000940`–`SSA:0000952`**, each a genus over a species the register already held: *Balaenoptera*, *Callorhinus*, *Delphinus*, *Enhydra*, *Eumetopias*, *Lontra*, *Megaptera*, *Mirounga*, *Orcinus*, *Phoca*, *Phocoena*, *Tursiops*, *Zalophus*. All crosswalked to iNaturalist and to NCBI.

  These exist because an observer often reports a **rank coarser than species** — "a sea lion", without separating Steller from California. Such a record reached no register entity at all, and for a consumer that is not a cosmetic gap: SalishSea.io keeps iNaturalist taxon ids on its own data purely as a fallback for records the register cannot identify, and a fallback has to exist for every record or none. Measured there, these 13 close **124 of the 182** unidentified records and take coverage from 99.71% to **99.91%**.

  **A monotypic genus shares its only species' common name** — *Orcinus* is "Killer whale", as *O. orca* is — because they denote the same animal. Five are monotypic: *Callorhinus*, *Enhydra*, *Eumetopias*, *Megaptera*, *Orcinus*. **The other eight take a genus-level name that names no species**: *Phoca* is "Seal" and not "Harbour seal", *Zalophus* is "Sea lion" and not "California sea lion", *Phocoena* is "Porpoise" and not "Harbour porpoise". A genus-level record does not support naming the species, and the register should not let a consumer imply one.
- Two `hidden` search aliases are recapitalised, `SSA:0000917` "elephant seal" and `SSA:0000927` "bottlenose dolphin", to match the new genus names exactly. Sharing an identical string is a fact about the vocabulary and [C2](docs/competency-questions.md) answers with both candidates; meeting only under the fold is the accident [ADR-0019](decisions/0019-names-are-compared-by-folding.md) forbids, and the validator caught it.

## 2026.09.3 — 2026-09-21

One name, and no identifier added, moved or retired. The *Resident* ecotype had only its label; it now has a `common` name, so a consumer that reached it through 2026.09.2's crosswalk has something to display.

### Register
- **The *Resident* ecotype has a common name: "Resident killer whale"** (`SSA:0000003`).
  It had only its label, `Resident`, which is the ecotype's designation and not a name for
  an animal. That gap was load-bearing rather than cosmetic: 2026.09.2 crosswalked
  `SSA:0000003` to *Orcinus orca ater* so a consumer could reach the entity, but a consumer
  displaying the register's `common` name reached it and found nothing to show. SalishSea.io
  had been composing the string "Resident killer whale" in a table of its own for want of
  this row — the second opinion [ADR-0012](decisions/0012-relationship-to-the-salishsea-io-catalogue.md)
  exists to prevent — and deletes that table now. The string is unchanged for a reader; what
  changes is who asserts it. Symmetric with `SSA:0000002` *Bigg's killer whale* and
  `SSA:0000010` *Southern Resident killer whale*, both of which already had theirs.

## 2026.09.2 — 2026-09-20

Two things a consumer can now ask the register that it could not before, and no identifier
added, moved or retired. **What a taxon is descended from**: NCBI's lineage for every taxon
the register points at, with `kingdom` … `genus` worked out per taxon entity — excerpted by
script, not curated, and in NCBI's own words (its kingdom is `Metazoa`). **Which entity an
iNaturalist "Resident" or "Bigg's Killer Whale" record belongs to**: the two ecotypes are
now close matches of iNaturalist's two killer-whale subspecies. A consumer that matches on
`skos:exactMatch` alone gains nothing from the second until it also admits
`skos:closeMatch`.

### Register
- **Resident and Bigg's are crosswalked to iNaturalist's two killer-whale subspecies**:
  `SSA:0000003` `skos:closeMatch` `inaturalist.taxon:1602531` (*Orcinus orca ater*), and
  `SSA:0000002` to `1602533` (*O. o. rectipinnus*). A consumer holding an iNaturalist
  record identified to subspecies could not reach either entity before, because neither
  had any iNaturalist mapping — for SalishSea.io that was about one occurrence in twelve.
  `closeMatch` and not `exactMatch`: an ecotype and a subspecies are different kinds of
  thing with the same extension, and the equation is the Society for Marine Mammalogy's.
  **A consumer that uses only `exactMatch` gains nothing until it also admits
  `closeMatch`**, and should keep excluding `broadMatch`.
- The validator now refuses an external identifier that is an exact or close match of
  more than one entity, since a consumer could not tell which to use.
- **`data/taxonomic_parent.tsv` — NCBI's lineage for every taxon the register points at**,
  126 nodes for 40 taxa, in NCBI's own identifiers, ranks and names. Until now the taxon
  entities were flat, and a consumer wanting to know that a harbour seal is a pinniped, or
  what family a killer whale is in, had to get it from somewhere the register does not
  treat as an authority. Fetched by `bin/import_taxonomy.py` and never edited; no `SSA:`
  identifier is minted for anything in it
  ([ADR-0022](decisions/0022-taxonomic-hierarchy-is-ncbis-excerpted.md)).
- **Two new views in `dist/`.** `taxon_ancestor.tsv` is the closure, with each taxon its own
  ancestor at depth 0. `classification.tsv` gives each taxon entity `kingdom`, `phylum`,
  `class`, `order`, `family` and `genus`. **NCBI's kingdom for animals is `Metazoa`, not
  `Animalia`**, and a whale's order is `Artiodactyla`; both are reported verbatim.
- `entities.taxon_id` is now a foreign key into that table. No existing row changes; a
  *new* `taxon_id` fails validation until the importer has fetched its lineage.

### Design
- **Glossary states the prefix-case rule**, which turns out to be one rule and not the two
  it looks like. `mappings.tsv` writes `NCBITaxon:` capitalised beside 40 rows of
  lowercase `inaturalist.taxon:`, which reads as a drift worth fixing. It is not: both are
  the *preferred prefix* Bioregistry publishes for that registry, as `SSA` is ours —
  exactly the distinction [ADR-0021](decisions/0021-ssa-is-a-registered-prefix.md) drew
  when it registered the lowercase key `ssa` with the preferred form `SSA`. Nothing in
  `data/` changes; the rule is written down so the apparent inconsistency stops being
  rediscovered and half-fixed.
- Glossary entry for **catalogue**, marked ⚖️. It was the last load-bearing term both
  communities use differently with no entry, and the divergence is wide: in the whale
  world "the catalogue" means CWR's photo-ID catalogue, an enumeration kept so a new
  sighting can be matched to a known animal. The register is not one and the word is
  never used for it — the catalogues sit upstream (CWR, MERS, Bay Cetology) and
  downstream (SalishSea.io) of the register, which is the relationship
  [ADR-0012](decisions/0012-relationship-to-the-salishsea-io-catalogue.md) depends on.
  *Register* is also sharpened to say what distinguishes it — the identity assignment
  rather than the description — and to note it is not a *registry*: a registry
  is the office that keeps a register, and this is a publication rather than a service
  ([ADR-0014](decisions/0014-a-publication-not-a-service.md)).
- [ADR-0022](decisions/0022-taxonomic-hierarchy-is-ncbis-excerpted.md) amends ADR-0008:
  species identity is still delegated and nothing is curated, but the register now reports
  what the authority it delegated to says about ancestry. Subsumption stays a separate
  relation from membership, so `dist/ancestor.tsv` is unchanged.

## 2026.09.1 — 2026-09-20

The second release. Two changes a consumer will notice, neither of which moves or reuses an
identifier. **The register's first deprecation**: `SSA:0000001` is merged into
`SSA:0000010`, and a consumer holding it may follow `replaced_by` without asking anyone.
**73 new groups**: the Bigg's sub-lineages, so an observer can record "the T073As" rather
than the whole T073 lineage. They are minted ahead of
[Q22](https://github.com/salish-sea/animals/issues/13) and may yet be merged away, by the
same automatic route.

### Register
- **73 Bigg's sub-lineages, `SSA:0002131`–`SSA:0002203`**, nested inside the top-level
  lineages: `T073As` (`SSA:0002172`) is T073A and her descendants, and is a member of
  `T073s`. Until now an observer who saw the T073As could only record the whole T073
  lineage. They are minted ahead of
  [Q22](https://github.com/salish-sea/animals/issues/13), which asks whether they are real
  groups; if the answer is no, each is deprecated as `merged` into its enclosing lineage
  and a consumer may follow `replaced_by` automatically. Each carries its bare designation
  as a `hidden` name, so `T073A` now resolves to two candidates — the whale and her
  lineage — as `T073` already did ([ADR-0019](decisions/0019-names-are-compared-by-folding.md)).
- 269 animals gain a membership edge to their narrowest sub-lineage and **keep** the one
  to their top-level lineage. `dist/ancestor.tsv` reports each pair once, at the shortest
  path.
- **`SSA:0000003` — the *Resident* ecotype**, which the hierarchy was missing. The
  Southern Residents now roll up through it to *Orcinus orca*.
- **`SSA:0000001` is deprecated**, `merged` into **`SSA:0000010`**. Both identifiers
  always denoted the same animals — one thing entered at two ranks — so substitution is
  automatic and a consumer may follow `replaced_by` without asking a human. This is the
  register's first deprecation, and the first row `deprecations.tsv` has ever carried.
- **`SSA:0000010` is relabelled** from *Southern Resident community* to **Southern
  Resident**, and takes over the names that were on `SSA:0000001` (*Southern Resident
  killer whale*, and the hidden *SRKW*). Its rank stays `community`; repeating the rank in
  the label was the [ADR-0011](decisions/0011-label-is-a-preferred-name.md) error of
  writing display into a name.
- Twelve entities that were unreachable from any taxon — the whole Southern Resident
  branch, J clan through J35 — now roll up to a species. `bin/validate.py` reported twelve
  before this change and none after.
- **`dist/searchable_name.tsv` gains two columns, `retired` and `replaced_by`.** Existing
  columns and their order are unchanged, so a consumer reading by name keeps working; one
  reading by position does not. The deprecation above is why they exist: a retired
  identifier keeps its names, so *Southern Resident* now matches both the withdrawn
  `SSA:0000001` and the live `SSA:0000010`, and until now nothing in the view said which.
  **A picker must filter on `retired`**; a consumer resolving old free text can follow
  `replaced_by` on the same row instead of joining to `retired.tsv`. A null `replaced_by`
  on a retired row means the substitution needs a human — never that the identifier is
  live.

### Design
- **[Q1](docs/open-questions.md#answered) is answered**: Southern Resident is a *community*
  of the *Resident* ecotype, not an ecotype itself. `definitions/ecotype.md` and
  `definitions/community.md` are updated, and `ecotype.md` now records what the Society for
  Marine Mammalogy's 2024 taxonomy review actually decided about *Orcinus ater* and
  *O. rectipinnus* — it declined species rank and adopted the names as subspecies,
  provisionally.
- `dist/structure.md`'s subtree diagram is keyed on an identifier rather than on
  `label`. It said `WHERE label = 'Southern Resident community'`, so the relabel above
  emptied the diagram without failing anything — the exact breakage
  [ADR-0011](decisions/0011-label-is-a-preferred-name.md) forbids a label lookup for. It
  is now rooted at the resident ecotype, so the rollup this change restored is visible.
- `bin/validate.py` rejects a membership edge whose container is deprecated. A merged
  entity holds no members, and enforcing that is what makes the filter below safe:
  filtering out an entity that could still have descendants would report those
  descendants with nothing named as the cause.
- `bin/validate.py` no longer reports a deprecated entity as unreachable. Being
  unreachable is the correct state for something that has been merged away, and reporting
  it would train the reader to ignore the one warning that catches a whole branch dropping
  out of the rollup.
- `bin/validate.py` pins *Southern Resident* as a C2 acceptance test, alongside the
  existing `T090s` / `J-35` / `Biggs` trio: it must return both identifiers, not one. And
  `searchable_name`'s `retired` / `replaced_by` are checked against `deprecations.tsv`
  rather than assumed, for every deprecation and not just this one — a view that lost the
  join would leave a plausible-looking pair and no way to choose between them. The check
  that two candidates describe themselves distinguishably now counts `retired` as part of
  that description.
- `dist/structure.md`'s rank counts leave out deprecated entities, as its unreachable
  count already did. It reported **three** ecotypes where two are live — on the diagram
  the README points at.
- C5 and C6 are answerable in full, and the competency-question table says so rather than
  **Partly**. The rest of the branch's stale references to Q1 are swept up with them:
  `README.md`'s outline still drew the old hierarchy (no species at the top, the community
  under an ecotype of the same name); `docs/walkthrough.md` rolled J pod up through
  `SSA:0000001` to reach a species, which is now a walk to `SSA:0000900` and not a mapping
  lookup at all; [ADR-0008](decisions/0008-species-identity-is-delegated.md) illustrated
  ecotype crosswalks with the identifier whose mapping moved; and
  [ADR-0021](decisions/0021-ssa-is-a-registered-prefix.md) offered `SSA:0000001` as the
  example on a Bioregistry submission that will outlive it. Also
  [ADR-0013](decisions/0013-distribution.md), which recorded an objection to gating
  releases on `--strict` that Q1 has retired: the warning count no longer mixes provenance
  debt with a modelling gap.
- `docs/walkthrough.md`'s traced annotation has aged into the thing it was illustrating.
  The moderator's `SSA:0000001` pick, made against edition `2026.07.1`, is now the
  register's first real C9 case — `merged`, with `replaced_by` populated, so the
  substitution is automatic. Step 4's hypothetical `split` is the contrasting case.

## 2026.08.1 — 2026-08-28

The first release. Everything below has accumulated since the first commit; from here a
consumer can pin a tag rather than a commit ([ADR-0013](decisions/0013-distribution.md)).

**Nothing in `data/` has been verified by a curator.** Every row is `SEED` or sourced but
unratified, and `bin/validate.py` reports 157 unverified rows. The register is still
proposed, and this tag is a way to consume a moving thing reproducibly, not a claim that
it is settled.

### Register
- **Twenty-one taxon entities**, `SSA:0000919`–`SSA:0000939`: fifteen species (blue, sei,
  sperm, pygmy and dwarf sperm, Baird's and Cuvier's beaked, Risso's, common bottlenose,
  common, northern right whale, striped, short-finned pilot, Guadalupe fur seal, northern
  fur seal) and six stand-ins for "sighted, but not resolvable further" — the role *Aves*
  and *Laridae* already played for audio. Coverage of the SalishSea.io corpus goes from
  97.5% to 99.6% of 61,411 occurrences.
- **`SSA:0000938` is `Pinnipedia`, not `Phocoidea`.** iNaturalist's `372843` is labelled
  "Pinnipeds" and used that way, but the name denotes the true-seal superfamily, and NCBI
  has no `Phocoidea` at all — so [ADR-0008](decisions/0008-species-identity-is-delegated.md)'s
  requirement that a taxon entity carry a `taxon_id` cannot be met by that concept.
  `Pinnipedia` is the clade meant and NCBI has it. The mapping is `skos:closeMatch`, not
  `exactMatch`: the two overlap in practice and differ in principle, which is what
  `closeMatch` says. salishsea-io decision 027 records the same misnomer from the GBIF
  side.
- **"Otter" now names two entities on purpose.** `SSA:0000939` *Lutrinae* is added because
  river otter and sea otter are both present, so a bare "otter" is genuinely ambiguous
  rather than shorthand. `validate.py` rejected the first attempt under
  [ADR-0019](decisions/0019-names-are-compared-by-folding.md) — `SSA:0000906` already
  carried a hidden `otter`, and two entities meeting *only* under the fold is an accident.
  The spelling is now declared on **both**, which is the difference between an accidental
  collision and C2's honest two-candidate answer.
- **Deliberately still uncovered:** 26 genus- and family-level stubs, 195 SalishSea.io
  occurrences. Most resolve to a single local species the register already holds, which
  raises a question rather than a gap — whether "Megaptera, species undetermined" wants an
  entity, or whether [ADR-0009](decisions/0009-uncertainty-on-the-annotation.md) means the
  consumer tags the species and carries the uncertainty on the annotation. A few
  (`Delphinidae`, `Delphinoidea`, `Phocoenidae`) are genuinely multi-species and are a
  straightforward gap.
- **Three birder alpha codes added**, all `hidden`: `UNBI` on `SSA:0000907` *Aves*,
  `OSPR` on `SSA:0000910` *Pandion haliaetus*, `HOSP` on `SSA:0000911` *Passer
  domesticus*. `UNBI` is the interesting one: the list carries group-level entries for
  exactly the case this register's *Aves* covers, and the scientific-name entry reads
  *Aves (gen, sp)* — the rank the entity already sits at. `PIGU` is unchanged but
  re-sourced from `SEED` to `IBP`, which is what actually assigns it.
- **`SSA:0000908` *Laridae* deliberately has no code**, and the `Gull` row now says so.
  The nearest entry is `UNLG`, "Unidentified Larus Gull" — *Larus*, a genus — while this
  entity is the family, which also holds terns, kittiwakes, noddies and skimmers. Adding
  it would narrow the entity through a name, and validation would not catch it, because
  nothing else in the data contradicts a name. This is the failure ADR-0019's guarantee
  is written against, arriving by a route that guarantee does not cover: not a fold
  collision, but a curator adding a name at the wrong rank. Written down so the gap is
  not "fixed" later by someone noticing it.
- **One new source, `IBP`.** Unlike `ORCASOUND`, it is an authority: an alpha code is the
  code the Institute for Bird Populations assigns to a taxon — a species, or one of the
  141 non-species entries the list also carries, which is what `UNBI` is — true whether
  or not a moderator ever types it. That is why these are `IBP` rows and not
  use-evidence rows. Not a departure from ADR-0019, which rejected variant-rows for
  *typographic* variation — `OSPR` does not fold to `osprey`; it is a name from a
  separate naming system that denotes the same animal, so a row is the right mechanism,
  and the burden is bounded at one row per bird entity the list actually covers.
- **`dist/searchable_name.tsv` gained three columns** — `entity_label`, `entity_kind`,
  `entity_rank` — closing the half of the designation-matching question that was actually
  still open. Zero-padding was already answered: ADR-0019's fold resolves `T34s`, `T38C`
  and `T65A5` against the padded labels, verified against all 94 live Orcasound tags. What
  was missing was the other half of the same promise. C2 says the honest answer is
  sometimes two candidates and a consumer should "show both", and ADR-0019 says they are
  distinguished by rank — but the file holding every name carried no rank, so a picker
  could not describe the choice it was offering. Worse for hidden names, which match in
  search and must never be displayed: a consumer matching `J` had an identifier and
  nothing to show. Same denormalisation, and the same reason, as `ancestor.tsv`. Additive,
  so existing readers keep working. C2's acceptance test grew to match: `T090` is pinned
  to *both* `SSA:0000040` and `SSA:0010290`, so a regression that quietly resolved the
  ambiguity to one candidate fails the build instead of reading as an improvement, and
  every folded form naming more than one entity is checked to describe its candidates
  distinguishably.
- **Three new individuals: `SSA:0010510` T419, `SSA:0010511` T420, `SSA:0010512` T421.**
  Designated by Bay Cetology in March 2026 after an unrecognised trio appeared in
  Vancouver Harbour and travelled into Puget Sound, and tagged on Orcasound bouts since.
  They are Bigg's by ecotype but not West Coast Transients — attributed to the Gulf of
  Alaska / Aleutian / Bering stock — which is why the Bigg's sheet does not reach them.
  Membership is recorded at the ecotype, because their matriline is not established and
  `definitions/membership.md` says not to invent an intermediate group. Sex and birth
  years are left blank: the press reports them, no citable record does yet.
- **Five names added**, all `hidden`, all sourced to use rather than to an authority:
  bare `J` / `K` / `L` on the three pods, `KW` on `SSA:0000900` *Orcinus orca*, and
  `seagull` on `SSA:0000908` *Laridae*. Every one is a tag a moderator has actually
  applied — `J` to 29 bouts — that previously resolved to nothing. `Gull` stays the
  common name for Laridae; `seagull` is hidden because it is colloquial, not because it
  is unused.
- **Two new sources.** `BAYCETOLOGY` — the body that mints T designations, maintaining
  the catalogue Michael Bigg started, which `FINWAVE` turns out to be the platform for;
  relevant to Q3. And `ORCASOUND`, which is not an authority on animals at all but
  evidence that a name is *in use* — the only claim a hidden name makes.

### Design
- **Crosswalks are checked against the authorities they point at.**
  `bin/check_crosswalks.py`, run weekly and on any pull request touching `mappings.tsv` or
  `entities.tsv`. ADR-0008 buys us out of curating taxonomy at the price of pointing at
  identifiers we do not control, and nothing here ever asked whether they still resolved.
  An audit of SalishSea.io's taxon mirror found **nine iNaturalist taxa deactivated
  upstream**, four from one genus split (*Sagmatias* → *Aethalodelphis*); every mapping in
  this register was correct throughout, but there was no way to know that without asking.
  Drift — deactivated, merged or renamed — reports and never fails, because upstream is
  allowed to change and we are only obliged to notice; each finding names the replacement
  identifier. What *does* fail is an identifier that never resolved, or a mapping added in
  a pull request that was already dead when written. A single `crosswalk-drift` issue
  holds the worklist and closes when nothing drifts.
- **Scope gained two boundaries that were being rediscovered.** `WCT01`–`WCT08` look like
  West Coast Transient catalogue designations and are Bigg's **call types** — the bout
  `Short rising WCT07 call x2` settles it — so they belong to `signals-srkw` and the
  register mints nothing for them. A consumer therefore cannot classify a tag by its
  shape: `T090s` is an animal, `WCT07` is a sound. And `fish` is deliberately outside the
  taxonomic bound, so the tag is meant to end up with no identifier.
- Q12 retired by declining it: this register never references the signals vocabulary,
  so there is no mutual convention to design. The register's half was already
  discharged — identifiers stable enough to reference (ADR-0002, ADR-0010) and editions
  to pin (ADR-0013) — and whether `signals-srkw` replaces its copied ecotype and pod
  labels with identifier references is that repository's decision, when that work is
  planned.
- **Localised preferred names are `names.tsv` rows, added when they exist** (ADR-0020),
  closing Q14 largely by rejecting its premise: `label` is not "implicitly English" but
  notation for ~650 of 668 entities, so it stays language-neutral and gains no language
  dimension. A genuinely language-bound preferred name becomes a sparse
  `type = preferred` row beside the existing `language` column, with `label` as the
  fallback; implementation is additive and deferred until the first real row. Coast
  Salish names can be recorded today as `common` + language.
- **Names are compared by folding, never rewritten** (ADR-0019), closing Q17. The
  register publishes the matching rule C2 needs — lowercase, drop apostrophes and
  hyphens, collapse whitespace, strip leading zeros per digit run — with executable test
  cases in `dist/fold_test.tsv`, so no two consumers can implement it differently. A
  trailing `s` deliberately never folds: `T090s` names the matriline and `T090` its
  matriarch, 126 such pairs exist, and merging them resolves a name to the wrong animal.
  The validator now enforces the guarantee that makes the rule safe to publish — folding
  may not merge entities that exact spelling keeps apart — and pins the C2 trio
  (`T090s` / `J-35` / `Biggs`) to permanent identifiers as an acceptance test.
- **Annotation semantics belong to the consuming systems** (ADR-0018), closing Q18 by
  relocating it. This repository had disclaimed owning the annotation shape four times
  while remaining the only place it was written down at length — a five-column table in
  ADR-0009, four rendered rows in the walkthrough, and an open question filed against this
  author. It has a home: SalishSea.io's decision 013 and the `public.identifications` table
  under it, which already ships the confidence/verification split Q18 asked for, plus an
  `is_present` flag answering the absence question ADR-0009 left open. ADR-0009 keeps its
  negative half — no hedge terms in the vocabulary — and its table is now marked
  illustrative. The register's whole claim on an annotation is two requirements: cite an
  identifier rather than a name, and record the edition anything *derived* was derived from.
- **Narrowed the edition requirement**, which several records had over-claimed. ADR-0006,
  ADR-0014, ADR-0009's sketch and the walkthrough all said or implied that an annotation
  records `register_edition` so it stays interpretable later. It does not need to: ADR-0010
  already guarantees an identifier's meaning never changes, so a stored pick is
  self-sufficient and asking for the edition beside it double-counts that guarantee. What is
  edition-dependent is a *derived* fact — an ancestor, a closure, an index — so the edition
  belongs on the materialization. ADR-0014's publication-not-a-service decision is
  unaffected; a live service offers no citable state to derive from at all.
- Dropped the walkthrough's second bout. It was carried as a hard case, and once Q7
  dissolved there was nothing left in it that the first bout does not already show.
- **The register publishes no counts of animals** (ADR-0017), resolving Q6 as "no". A
  count would read the roster's silence as data while it is knowingly incomplete, and the
  derivable count is one of descent rather than of a travelling group. Consumers may
  derive one and own the claim. Entity counts in `dist/structure.md` are unaffected —
  they describe the register, not the world.
- **The register records parentage** (ADR-0016), resolving Q16. `data/parentage.tsv`
  holds one row per child and role, as edges rather than `mother_id` columns, so a
  paternity from a genetic study and an existence from a census keep separate
  provenance. It passes ADR-0007's own test — the claim needs neither a date nor a
  place — which is the first time that rule has admitted something rather than refused
  it. Matrilines are *not* derived from parentage; the two are asserted independently
  and cross-checked, because a mother and calf share a matriline except after a fission.
- Added `docs/start-here.md` — a short entry point covering what is proposed, how it
  departs from the original service proposal in orcasound/orcasite#1001, and the domain
  questions ordered by how much they block.
- ADR-0014 records the publication-not-a-service redirect explicitly, rather than leaving
  a reviewer to infer it.
- Q18 corrected: it attributed to ADR-0009 a claim that ADR-0009 explicitly disclaims —
  that this repository owns annotation semantics — and quoted words it does not contain.
  The two documents agree; Q18 is now the work of carrying the confidence/verification
  split into the sketch, not a dispute to settle.
- Swept the repo for places where it prescribed to systems it does not own. ADR-0009 no
  longer designs Orcasound's certainty control (it states the risk and leaves the
  interface to them) and no longer reads as banning `signals-srkw`'s compound labels;
  `scope.md` and `definitions/pod.md` state the drift risk and the "J pod" ambiguity as
  facts rather than instructions; ADR-0011 keeps label non-uniqueness and drops the
  picker.
- ADR-0013 and ADR-0014 no longer disagree about release cadence. It is demand-driven —
  several a day under active development, a few times a year in steady state — and
  ADR-0014 depends only on there being editions to be stale between.
- Q5 retired by declining it: whether a consumer stores redundant ancestors or derives
  them is that consumer's annotation design. The register's part — publishing the closure
  so deriving is cheap — is already done. `dist/README.md` now warns that derived facts
  are edition-specific.
- Q7 retired by declining it: the `Humpback mimics Bigg's?` bout was never a register
  problem. A call type characteristic of Bigg's is a regularity about who produces it, not
  a property of the sound, and the walkthrough had promoted "characteristic of" to
  "belongs to". The one real finding — a signal must be taggable with no animal tag — moves
  to Q18, where the annotation schema lives.
- `schema.sql` now states the constraints declaratively and the build is the validation;
  `bin/validate.py` keeps only what SQL can't express, plus curator-facing diagnostics.
- `dist/` carries the derived views as TSV — closure, current status, searchable names,
  deprecations — so consumers don't reimplement them.
- Releases carry `register.db`, the TSVs, `schema.sql` and `SHA256SUMS`.
- ADR-0013 now states release cadence — a tag push, on demand, possibly several a day —
  and ADR-0012 states how SalishSea.io consumes the register: a released artefact at a
  pinned tag, the same way Orcasound does. Its tight coupling is about the model, not the
  transport. Who besides the author may cut a release is Q25.
- Initial scaffold: scope, competency questions, walkthrough, glossary, background,
  open questions, twelve decision records, six definitions, and a validator.
- All decision records are `Proposed`. No definition is `agreed`.

### Register
- **The marine-mammal taxon list is now PSEMP's committee list.** Seven new
  `kind = taxon` entities, `SSA:0000912`–`SSA:0000918`: harbour porpoise, Dall's
  porpoise, Pacific white-sided dolphin, minke whale, fin whale, northern elephant seal
  and sea otter. With those, the register holds all sixteen species listed by committee
  on the PSEMP
  [Marine Mammals Work Group](https://psemp-marinemammalsworkgroup-wa-psp.hub.arcgis.com/)
  site as retrieved 2026-08-13. That is a *bound*, not a guarantee of completeness: the
  work group's stated remit is "all marine mammals that inhabit or migrate through Puget
  Sound", and the committee list is the "most-common species" within it, so an animal
  they monitor may still be missing here. Adopting somebody else's published list beats
  inventing one anyway, and `docs/scope.md` now says which list and as of when. The
  dolphin's genus is contested — WoRMS says *Sagmatias*,
  NCBI and iNaturalist say *Aethalodelphis*, everyone else still says *Lagenorhynchus* —
  so the label follows WoRMS as a holding position, the other two are `names.tsv` rows,
  and a curator arbitrates in Q26.
- **An iNaturalist crosswalk**, the first new namespace in `mappings.tsv` since the
  register began: every `kind = taxon` entity now carries a `skos:exactMatch` to an
  `inaturalist.taxon:` identifier, 19 rows under a new `INAT` source. SalishSea.io
  ingests iNaturalist sightings and had no way to resolve an observation's taxon to a
  register entity; it does now. ADR-0008 had reserved this ("if a consumer needs one")
  and is updated to record that one does. `taxon_id` is untouched and stays on NCBI —
  the crosswalk records where iNaturalist puts a concept, not what the register believes.
- **Gray whale and river otter** (`SSA:0000905`, `SSA:0000906`) as `kind = taxon`
  entities, alongside the pinnipeds already there.
- **Birds enter the register at taxon level**, `SSA:0000907`–`SSA:0000911`: pigeon
  guillemot, osprey, house sparrow, `Laridae` for "gull", and `Aves` for "a bird, not
  resolved further" — the acoustic analogue of the unplaceable orca. A shore-mounted
  hydrophone hears birds and OrcaHello moderators were already tagging them
  (orcahello#550). The level follows what a moderator can actually hear; no individuals
  and no groups. *(Both entries backfilled — these shipped in 334134c without one.)*
- `parentage.tsv` added, with one row: J57's mother is J35. That fact was previously
  carried in a free-text note on `entities.tsv` that the validator ignored.
- **Imported the Bigg's designation sheet**: 510 individuals and 132 derived matrilines,
  with nicknames, Alaska/California designations, birth years, sex and deceased status.
  The register goes from 20 entities to 661. Imported, not curated — see ADR-0015, and
  Q22 for the grouping, which is the least confident part.
- Added `kind = taxon` entities for *Orcinus orca*, humpback, Steller sea lion, California
  sea lion and harbour seal, plus ecotype→species membership edges. These are what a
  moderator tags when an orca is heard too faintly to place in an ecotype — roughly 30% of
  the biophony corpus previously had nothing to tag.
- `status.tsv` gains a `recorded` column and a stated precedence rule, so a retracted
  life-status claim is resolvable. Consumers must order by `(recorded, effective)`.
- Reviewed by two independent passes (consistency, gaps); corrections applied and the
  remaining design questions filed as Q15–Q21 rather than resolved silently.
- Seed data only. Every row carries `source_id = SEED`, meaning **unverified** — the
  seed exists to make the schema concrete and to give the walkthrough something to
  point at. It must be replaced or confirmed by a curator before any consumer relies
  on it.
