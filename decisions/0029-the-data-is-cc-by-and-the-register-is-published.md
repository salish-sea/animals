# ADR-0029: The data is licensed CC BY 4.0, and the register is published as pages and as a citable record on Zenodo

- **Status:** Accepted, 2026-12-11, by Peter Abrahamsen as maintainer. No scientific reviewer has reviewed it.
- **Date:** 2026-12-11
- **Audience:** Scientific reviewers — this says under what terms the register's data can be reused, how to cite it, and that every animal and group now has a public page. Informatics reviewers — it adds a workflow that deploys the pages, the metadata Zenodo reads, and a check on `license_status`.
- **Answers:** [Q24](https://github.com/salish-sea/animals/issues/15), "does releasing the register republish the Bigg's sheet?"
- **Amends:** [ADR-0027](0027-darwin-core-organisms-not-a-checklist.md), which held the pages back until Q24 was answered, and [ADR-0015](0015-bulk-import.md), which called Q24 unresolved.

## Context

The register has been public on GitHub since its first commit, and each release publishes `register.db` and a tarball of the tables ([ADR-0013](0013-distribution.md)). Two things about it were left open.

**The data had no licence.** [LICENSE](../LICENSE) covered the documentation and the code, and said of `data/`: "treat data/ as unlicensed and do not redistribute it as a dataset". The reason was that no source had been asked for permission. That is no longer the state of `data/sources.tsv`. Every row in `data/` now cites a source whose `license_status` is `cleared` or `n/a`, except the three whales Bay Cetology designated in March 2026 (T419, T420 and T421) and their three memberships. From each cleared source the register takes individual facts: a designation, a nickname, a birth year, a sex, a mother, a death. It takes no source's prose, photographs or layout.

**Q24 was open.** SalishSea.io's rights assessment of the community-maintained Bigg's sheet (D-21 in its [rights policy](https://github.com/salish-sea/salishsea-io/blob/main/docs/rights-policy.md)) found that the sheet's facts are free to use, that its selection and arrangement are its maintainer's, and that the sheet is not to be "republished wholesale as a product". 714 of the register's 1,082 entities come from that sheet, counting the matrilines the import derives. Q24 asked whether a release of the register republishes the sheet. [ADR-0027](0027-darwin-core-organisms-not-a-checklist.md) built a page for every identifier and held the pages back until Q24's owner, the maintainer, answered it.

Meanwhile the register is hard to find and hard to cite. A search engine indexes a repository's README and little else, so a search for "T065A5" does not find the register. A paper or a dataset that uses the register has a tag and a digest to record, but nothing a journal or a reference manager recognises as a citation.

## Decision

**Q24 is answered: releasing the register does not republish the Bigg's sheet.** The maintainer decided this on 2026-12-11. The register takes facts from the sheet and arranges them itself. Each whale gets the register's own identifier and is placed in matrilines the import derives from designations, which the sheet does not state. The rows sit in the register's own tables beside rows from NOAA's census, Orca Network and the Orca Behavior Institute. The "Story Behind the Nickname" column, the sheet's creative part, is never read ([ADR-0015](0015-bulk-import.md)). Every row names the sheet as its source, and every page shows that source beside each claim, so the credit D-21 requires travels with the facts.

**The data is licensed CC BY 4.0.** The licence covers what the contributors to this repository made: the identifiers, the selection and arrangement of rows, the derived groups, the notes, and the generated tables in `dist/`. It claims nothing over the facts themselves, which are not copyrightable in the United States, and it grants no rights in any source's own catalogue. CC BY 4.0 was chosen over CC0 because the register's value to its sources depends on credit reaching them, and over CC BY-NC because GBIF and most downstream users handle a non-commercial clause badly. GBIF accepts CC BY 4.0, which removes one of the two things the Darwin Core Data Package in ADR-0027 was waiting for.

**Attribution means citing the register and keeping its sources.** A user credits the register by its DOI and edition. A user who shows a fact also carries its `source_id`, or the source's name, with it. For nicknames from the Bigg's sheet this is the obligation D-21 already places on any consumer. The licence cannot add conditions to CC BY, so [LICENSE](../LICENSE) states this as what attribution reasonably requires and as a request.

**A row may cite only a source whose `license_status` is `cleared` or `n/a`.** `bin/validate.py` refuses any other. The schema has always said that data from a source marked `not-yet-requested` must not be republished, and nothing checked it. The sources with that status that no row cites (the Center for Whale Research, MERS, finwave) stay as they are: they record catalogues the register knows of and does not draw on.

**Bay Cetology's status changes to `cleared`, for three designations only.** The register takes from Bay Cetology the fact that it designated three whales T419, T420 and T421. These are individual facts, the same footing on which Orca Network and the Orca Behavior Institute were cleared. The source row's `license` and note now say so, and say that nothing else may be taken from Bay Cetology's catalogue on this footing.

**The pages are deployed to GitHub Pages**, at `https://salish-sea.github.io/animals/`, by a workflow that runs when a release tag is pushed. Each identifier's w3id.org address then redirects to its page with `303 See Other`, as [ADR-0026](0026-identifiers-resolve-through-w3id.md) and ADR-0027 planned. The index page carries a schema.org `Dataset` description, which is what Google Dataset Search reads, and the site has a sitemap.

**Each release is archived on Zenodo and gets a DOI.** Zenodo's GitHub integration copies the repository at each release tag, assigns that edition a DOI, and keeps a second DOI, which Zenodo calls the concept DOI, that always resolves to the newest edition. [`.zenodo.json`](../.zenodo.json) holds the metadata Zenodo reads and marks the record as a dataset. [`CITATION.cff`](../CITATION.cff) gives GitHub the same citation. An edition's DOI does the job of the tag and digest for a reader outside software: it names exactly one edition. Consumers that verify downloads still record the tag and the digest (ADR-0013).

## What this means for the data

- No animal or group changes. The `BAYCETOLOGY` and `BIGGS-SHEET` rows in `sources.tsv` change, as described above.
- Every entity has a public page that a search engine can find, including retired identifiers.
- The register can now be cited as a dataset. It is still under design, and no row has been verified by a curator. The pages and the Zenodo record say so, because a DOI can make a dataset look more settled than it is.

## Implementation

- `.github/workflows/pages.yml` builds the pages from the tag and deploys them.
- `bin/build_pages.py` writes the `Dataset` description, the sitemap and the licence line in each page's footer. It reads the concept DOI from `CITATION.cff`, so adding the DOI after the first archived release is a one-line change.
- `bin/validate.py` checks `license_status` as described.
- The repository was switched on in Zenodo's GitHub settings on 2026-12-11, under the maintainer's Zenodo account. The first release tagged after that creates the record. Its concept DOI then goes into `CITATION.cff` and the README.
- The repository's GitHub Pages source was set to GitHub Actions on 2026-12-11, and its `github-pages` environment was allowed to deploy from release tags as well as from `main`.
- **After the pages are live:** a pull request to [perma-id/w3id.org](https://github.com/perma-id/w3id.org) that changes the redirect from the README to `https://salish-sea.github.io/animals/<digits>/`. *Done: [perma-id/w3id.org#7509](https://github.com/perma-id/w3id.org/pull/7509) was merged on 2026-12-12, so `https://w3id.org/salish-sea/animals/0020105` now redirects to K47's page.*

## Consequences

- **A Zenodo record is hard to withdraw.** Its owner can delete a record within 30 days of publishing it. After that, Zenodo removes a record only on a justified request, such as a copyright claim, though the owner can still restrict access to its files ([Zenodo's help on managing records](https://help.zenodo.org/docs/deposit/manage-records/)). Copies made in the meantime stay out. If a source later objects, the register can remove rows from later editions and take pages down, and would have to ask Zenodo about the archived ones. Git history and the existing releases are already hard to recall; a DOI makes that deliberate.
- The answer to Q24 does not rest on permission from the Bigg's sheet's maintainer. It rests on the judgement that facts rearranged, re-identified and credited are not the sheet. If the sheet's maintainer disagrees, that reopens this record.
- SalishSea.io's rights policy still words D-21 as it did. Whether D-21 should now say what "wholesale as a product" excludes is SalishSea.io's to decide.
- [Q9](https://github.com/salish-sea/animals/issues/6), whether some animal or name should not be public at all, is still open with its owner. A page reveals nothing the repository does not, but it is easier to find.
- The licence statement becomes something a script checks, where before it was a sentence in the README.

## Alternatives considered

- **Publish pages for everything except the Bigg's whales**, and leave Q24 open. It would have published the Southern Residents now. Rejected because the releases already carry the Bigg's rows, so the pages were never the real question, and because two thirds of the register would have no page.
- **CC0.** Simpler for users and also accepted by GBIF. Rejected because attribution would become a courtesy, and credit to the sources is what the register owes them.
- **Archive only the documentation and schema on Zenodo.** It would have given the design a DOI and left the data uncitable, which is the part people will cite.
- **Prepare the Zenodo metadata and wait to switch it on** until each source has answered in writing. Rejected because the register takes only facts from each of them, and the written answers may never come.
- **Dataverse, or a data-versioning host such as DoltHub.** GitHub already does the versioning and review, and [ADR-0014](0014-a-publication-not-a-service.md) keeps the register a publication. Zenodo adds the one thing GitHub lacks, a permanent citable record, without moving anything.

## Open questions

- **Orca Network's and the Orca Behavior Institute's clearance rests on an assumption**, recorded in their source rows: that taking individual facts needs no permission, and that Orca Network, as a member of Acartia, is willing to share. Neither has confirmed it in writing.
- **Should the register join or start a Zenodo community** for Salish Sea datasets, so that related records are found together? Nothing here depends on it.
- **Who are the record's authors?** `.zenodo.json` names the maintainer. The sources are credited in the data, not as authors, because they have not agreed to be named as authors of this work.
