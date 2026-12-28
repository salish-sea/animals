#!/usr/bin/env python3
"""Validate the register, and build its distributable artefacts.

The constraints live in `schema.sql`, not here. This script loads `data/*.tsv` into a
SQLite database built from that schema — so **the build is the validation**: a row that
violates a foreign key, a CHECK, or a uniqueness rule is rejected by the database.

What remains here is the part SQL cannot state declaratively (graph reachability,
cycles, name folding)
and the part a curator needs that a constraint engine does not give: which file, which
line, and what to do about it. See ADR-0013.

Usage:
    python3 bin/validate.py [--strict] [--write-dist]

    --strict      treat warnings as errors (release tags, not pull requests)
    --write-dist  regenerate dist/ — the derived views, as TSV
"""

import csv
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DIST = ROOT / "dist"

# (table, tsv stem, renames) — `start`/`end` are SQL keywords, so the columns are renamed
# on the way in rather than the data being made awkward to read.
TABLES = [
    ("source", "sources", {}),
    ("rank", "ranks", {}),
    # Before entities: entity.taxon_id references it (ADR-0022).
    ("taxonomic_parent", "taxonomic_parent", {}),
    ("entity", "entities", {}),
    ("name", "names", {}),
    ("membership", "membership", {"start": "starts", "end": "ends"}),
    ("parentage", "parentage", {}),
    ("matriarch", "matriarchs", {}),
    ("status", "status", {}),
    ("mapping", "mappings", {}),
    ("deprecation", "deprecations", {}),
]

# Views exported to dist/ so no consumer reimplements them. Each answers a competency
# question; see docs/competency-questions.md.
DIST_VIEWS = ["ancestor", "current_status", "searchable_name", "retired",
              "taxon_ancestor", "classification"]

# GitHub renders Mermaid in Markdown; it does not render Graphviz.
MERMAID_ID = str.maketrans({":": "_", "-": "_", " ": "_", "'": ""})

# ADR-0019: names are matched by comparing folded forms; nothing stored is ever
# rewritten. The cases are published as dist/fold_test.tsv — a conforming consumer
# reproduces the `folded` column exactly.
FOLD_STRIP = str.maketrans("", "", "'’-")

FOLD_CASES = [
    ("T090", "t90"),
    ("T090s", "t90s"),  # the trailing s survives: it names the matriline, not T090
    ("T065A5", "t65a5"),
    ("T65A5", "t65a5"),
    ("T000", "t0"),
    ("J-35", "j35"),
    ("J35", "j35"),
    ("J17s", "j17s"),
    ("Bigg's", "biggs"),
    ("Bigg’s", "biggs"),
    ("Biggs", "biggs"),
    ("SRKW", "srkw"),
    ("  Southern   Resident ", "southern resident"),
]


def fold(name: str) -> str:
    """The comparison form of a name (ADR-0019). Four steps, in order."""
    s = name.lower().translate(FOLD_STRIP)
    s = " ".join(s.split())
    return re.sub(r"\d+", lambda m: str(int(m.group())), s)

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def read_tsv(stem: str) -> list[dict]:
    """Read a TSV, rejecting ragged rows in both directions.

    A short row is an error, not something to pad: a row with an embedded tab AND an
    omitted trailing column would otherwise parse cleanly with every field shifted.
    """
    path = DATA / f"{stem}.tsv"
    if not path.exists():
        err(f"{stem}.tsv:0: file is missing")
        return []
    raw = path.read_text(encoding="utf-8")
    if not raw.endswith("\n"):
        err(f"{stem}.tsv:0: file does not end with a newline")
    lines = raw.splitlines()
    header = lines[0].split("\t")
    width = len(header)
    rows = []
    for i, line in enumerate(lines[1:], start=2):
        if not line.strip():
            err(f"{stem}.tsv:{i}: blank line")
            continue
        cells = line.split("\t")
        if len(cells) != width:
            hint = "embedded tab?" if len(cells) > width else "pad the row with tabs"
            err(f"{stem}.tsv:{i}: {len(cells)} fields, header has {width}; {hint}")
            continue
        row = {k: (v if v != "" else None) for k, v in zip(header, cells)}
        row["__line"] = i
        rows.append(row)
    return rows


def build(db: sqlite3.Connection) -> None:
    """Load every TSV. The schema rejects what is malformed; we report where."""
    db.executescript((ROOT / "schema.sql").read_text())

    # `membership.group_kind` and `parentage.{child,parent}_kind` are denormalised so a
    # composite foreign key can constrain what sort of thing may appear where. Curators
    # never maintain them; the build does.
    kinds: dict = {}

    for table, stem, rename in TABLES:
        cols = [r[1] for r in db.execute(f"PRAGMA table_info({table})")]
        for row in read_tsv(stem):
            line = row.pop("__line")
            for src, dst in rename.items():
                row[dst] = row.pop(src, None)
            if table == "entity":
                kinds[row.get("entity_id")] = row.get("kind")
            elif table == "membership":
                row["group_kind"] = kinds.get(row.get("group_id"))
            elif table == "parentage":
                row["child_kind"] = kinds.get(row.get("child_id"))
                row["parent_kind"] = kinds.get(row.get("parent_id"))
            elif table == "source" and not row.get("license_status"):
                row["license_status"] = "n/a"

            unknown = set(row) - set(cols)
            if unknown:
                err(f"{stem}.tsv:{line}: column(s) {sorted(unknown)} are not in schema.sql")
                continue
            try:
                db.execute(
                    f"INSERT INTO {table} ({','.join(cols)}) "
                    f"VALUES ({','.join('?' * len(cols))})",
                    [row.get(c) for c in cols],
                )
            except sqlite3.IntegrityError as e:
                err(f"{stem}.tsv:{line}: {row.get(cols[0]) or '?'}: {e}")
            if row.get("source_id") == "SEED":
                warn(f"{stem}.tsv:{line}: unverified SEED row")
    db.commit()
    licence_checks(db)


def licence_checks(db: sqlite3.Connection) -> None:
    """No row may cite a source whose data we are not cleared to redistribute (ADR-0029).

    The data is published under CC BY 4.0, so a row taken from a source that has not
    cleared redistribution would republish it. Every table with a `source_id` column is
    checked, found from the schema so a new table is covered without editing this list.
    The source table itself is exempt: it records the status, it does not rely on it.
    """
    for table, _, _ in TABLES:
        if table == "source":
            continue
        cols = [r[1] for r in db.execute(f"PRAGMA table_info({table})")]
        if "source_id" not in cols:
            continue
        key = cols[0]
        for source, status, n, first in db.execute(
            f"""SELECT s.source_id, s.license_status, count(*),
                        group_concat({key}, ', ')
                 FROM {table} t JOIN source s ON s.source_id = t.source_id
                 WHERE s.license_status NOT IN ('cleared', 'n/a')
                 GROUP BY s.source_id"""
        ):
            shown = ", ".join(first.split(", ")[:3]) + (", ..." if n > 3 else "")
            err(f"{table}: {n} row(s) cite source {source}, whose license_status is "
                f"'{status}'; only 'cleared' or 'n/a' may be published as CC BY "
                f"(ADR-0029). First rows by {key}: {shown}")


def _year(edtf: str | None) -> int | None:
    """The year of an EDTF date, when it opens with one. None when it does not."""
    m = re.match(r"^(\d{4})", edtf or "")
    return int(m.group(1)) if m else None


def graph_checks(db: sqlite3.Connection) -> None:
    """The checks a constraint engine cannot state. Queries, not nested loops."""
    for member, _ in db.execute(
        """WITH RECURSIVE walk(a, b) AS (
             SELECT member_id, group_id FROM membership
             UNION SELECT w.a, m.group_id FROM walk w
                   JOIN membership m ON m.member_id = w.b)
           SELECT a, b FROM walk WHERE a = b"""
    ):
        err(f"membership.tsv: {member} is transitively a member of itself")

    # One external taxon, one entity. A consumer joins its own records to the register
    # through these crosswalks, and SalishSea.io's view is unique per iNaturalist taxon
    # only because no two entities claim the same one: a second claim would silently
    # DOUBLE every occurrence of that animal on its map. exactMatch and closeMatch are
    # checked together because both say "use this entity for that taxon"; broadMatch
    # says something weaker and many entities may share a broader target.
    for obj, subjects in db.execute(
        """SELECT object_id, group_concat(subject_id, ', ') FROM mapping
           WHERE predicate_id IN ('skos:exactMatch', 'skos:closeMatch')
           GROUP BY object_id HAVING count(DISTINCT subject_id) > 1"""
    ):
        err(f"mappings.tsv: {obj} is an exact or close match of more than one entity "
            f"({subjects}); a consumer cannot tell which to use")

    # taxonomic_parent is an excerpt of someone else's tree (ADR-0022), so these are
    # checks that the excerpt is WHOLE, not that the taxonomy is right. parent_id is not
    # a foreign key -- rows load in identifier order -- so existence is checked here.
    for taxon, parent in db.execute(
        """SELECT t.taxon_id, t.parent_id FROM taxonomic_parent t
           LEFT JOIN taxonomic_parent p ON p.taxon_id = t.parent_id
           WHERE t.parent_id IS NOT NULL AND p.taxon_id IS NULL"""
    ):
        err(f"taxonomic_parent.tsv: {taxon} has parent {parent}, which has no row -- "
            "re-run bin/import_taxonomy.py --apply")

    roots = [r[0] for r in db.execute(
        "SELECT taxon_id FROM taxonomic_parent WHERE parent_id IS NULL")]
    if db.execute("SELECT 1 FROM taxonomic_parent").fetchone() and len(roots) != 1:
        err(f"taxonomic_parent.tsv: expected exactly one root, found {sorted(roots)}")

    for (taxon,) in db.execute(
        """WITH RECURSIVE walk(a, b) AS (
             SELECT taxon_id, parent_id FROM taxonomic_parent WHERE parent_id IS NOT NULL
             UNION SELECT w.a, t.parent_id FROM walk w
                   JOIN taxonomic_parent t ON t.taxon_id = w.b
                   WHERE t.parent_id IS NOT NULL)
           SELECT DISTINCT a FROM walk WHERE a = b"""
    ):
        err(f"taxonomic_parent.tsv: {taxon} is its own ancestor")

    # (Reads taxon_ancestor, which is bounded, so this ends even if a loop was just found.)
    # A node nothing descends to is a leftover from a taxon the register no longer
    # points at. Harmless to consumers, but the file is generated, so drift from what
    # the generator would write means someone edited it by hand or forgot to re-run it.
    for (taxon,) in db.execute(
        """SELECT t.taxon_id FROM taxonomic_parent t
           WHERE NOT EXISTS (SELECT 1 FROM entity e JOIN taxon_ancestor a
                             ON a.taxon_id = e.taxon_id WHERE a.ancestor_id = t.taxon_id)"""
    ):
        err(f"taxonomic_parent.tsv: {taxon} is on no entity's lineage -- "
            "re-run bin/import_taxonomy.py --apply")

    # A deprecated entity has been merged or withdrawn, so nothing may still be a member
    # of it. This is worth enforcing rather than reporting, and it is what makes the
    # deprecation filter in the reachability query below safe: filtering out an entity
    # that could still hold descendants would hide the break root and report the
    # descendants with nowhere named as the cause.
    for member, group in db.execute(
        """SELECT m.member_id, m.group_id
           FROM membership m JOIN deprecation d ON d.entity_id = m.group_id
           ORDER BY m.member_id"""
    ):
        err(f"membership.tsv: {member} is a member of {group}, which is deprecated. "
            "Move the edge to the replacement before deprecating a container "
            "(deprecations.tsv, ADR-0010).")

    # Reachability, not just orphanhood. Foreign keys guarantee an edge points at
    # something real; they say nothing about whether the graph has a root. A single
    # missing edge disconnects everything beneath it, so report the consequence — the
    # entities that fall out of every rollup — not only the node where the break is.
    unreachable = db.execute(
        """WITH RECURSIVE reach(id) AS (
             SELECT entity_id FROM entity WHERE kind = 'taxon'
             UNION SELECT m.member_id FROM membership m JOIN reach r
                   ON m.group_id = r.id)
           SELECT entity_id, label, kind, coalesce(rank, '') FROM entity
           WHERE entity_id NOT IN (SELECT id FROM reach)
             -- A deprecated entity is SUPPOSED to be unreachable: it has been merged
             -- away, so it asserts no membership and rolls up to nothing. Reporting it
             -- would train the reader to ignore this warning, which is the one warning
             -- that catches a whole branch falling out of the rollup.
             AND entity_id NOT IN (SELECT entity_id FROM deprecation)
           ORDER BY kind, rank, label"""
    ).fetchall()
    if unreachable:
        roots = [u for u in unreachable
                 if not db.execute("SELECT 1 FROM membership WHERE member_id = ?",
                                   (u[0],)).fetchone()]
        warn(f"membership.tsv: {len(unreachable)} entities are unreachable from any "
             f"taxon, so nothing rolls them up to a species. "
             f"Break{'s' if len(roots) != 1 else ''} at: "
             + ", ".join(f"{r[1]} ({r[3] or r[2]})" for r in roots))
        for eid, label, kind, rank in unreachable:
            warn(f"entities.tsv: {eid} ({label}, {rank or kind}) is unreachable")

    for (child,) in db.execute(
        """WITH RECURSIVE ancestor_of(a, b) AS (
             SELECT child_id, parent_id FROM parentage
             UNION SELECT n.a, p.parent_id FROM ancestor_of n
                   JOIN parentage p ON p.child_id = n.b)
           SELECT a FROM ancestor_of WHERE a = b"""
    ):
        err(f"parentage.tsv: {child} is transitively its own ancestor")

    for child, parent, role, sex in db.execute(
        """SELECT p.child_id, p.parent_id, p.role, e.sex
           FROM parentage p JOIN entity e ON e.entity_id = p.parent_id
           WHERE (p.role = 'mother' AND e.sex = 'M')
              OR (p.role = 'father' AND e.sex = 'F')"""
    ):
        err(f"parentage.tsv: {child}: {parent} is recorded as {role} but sexed {sex}")

    # A mother and her calf share a matriline, because a calf is born into its mother's
    # (ADR-0005). Not an error: a matriline that grows large is eventually split, and
    # after a fission the two can legitimately differ. Worth a curator's eye either way,
    # since the alternative explanation is that one of the two claims is wrong.
    # Matrilines nest (a daughter who has calves heads a line inside her mother's), so
    # "the same" means the mother's matriline is one the calf is in at any depth.
    for child, mother, cg, mg in db.execute(
        """WITH matriline AS (
             SELECT m.member_id AS id, m.group_id AS grp FROM membership m
             JOIN entity g ON g.entity_id = m.group_id WHERE g.rank = 'matriline')
           SELECT p.child_id, p.parent_id, c.grp, m.grp
           FROM parentage p
           JOIN matriline c ON c.id = p.child_id
           JOIN matriline m ON m.id = p.parent_id
           WHERE p.role = 'mother'
             AND NOT EXISTS (SELECT 1 FROM ancestor a
                             WHERE a.entity_id = p.child_id
                               AND a.ancestor_id = m.grp)"""
    ):
        warn(f"parentage.tsv: {child} ({cg}) and its mother {mother} ({mg}) are in "
             "different matrilines; expected the same unless the matriline has split")

    # ADR-0024: a matriarch is a female (or one not known to be male) who belongs to the
    # line named for her. Each is a hard rule; a row breaking one is a wrong row.
    for line, head, problem in db.execute(
        """SELECT m.matriline_id, m.matriarch_id,
                  CASE WHEN g.kind <> 'group' OR coalesce(g.rank, '') <> 'matriline'
                         THEN 'is not a matriline'
                       WHEN h.kind <> 'individual' THEN 'names a matriarch that is not an animal'
                       WHEN h.sex = 'M' THEN 'names a matriarch sexed M'
                       WHEN NOT EXISTS (SELECT 1 FROM ancestor a
                                        WHERE a.entity_id = m.matriarch_id
                                          AND a.ancestor_id = m.matriline_id)
                         THEN 'names a matriarch who is not a member of it'
                  END
           FROM matriarch m
           JOIN entity g ON g.entity_id = m.matriline_id
           JOIN entity h ON h.entity_id = m.matriarch_id"""
    ):
        if problem:
            err(f"matriarchs.tsv: {line} {problem} ({head})")

    # The nesting rule both importers state (ADR-0015, ADR-0023): a mother heads a line,
    # and a daughter's line sits inside her mother's. Warnings, because NOAA files some
    # calves under a different founding lineage from their mother's, and a line headed by
    # one is top-level on purpose; the membership row's note says why.
    for (mother,) in db.execute(
        """SELECT DISTINCT p.parent_id FROM parentage p
           WHERE p.role = 'mother'
             AND p.parent_id NOT IN (SELECT matriarch_id FROM matriarch)"""
    ):
        warn(f"parentage.tsv: {mother} is a recorded mother but heads no matriline "
             "in matriarchs.tsv")
    for line, mline in db.execute(
        """SELECT d.matriline_id, m.matriline_id
           FROM matriarch d
           JOIN parentage p ON p.child_id = d.matriarch_id AND p.role = 'mother'
           JOIN matriarch m ON m.matriarch_id = p.parent_id
           WHERE NOT EXISTS (SELECT 1 FROM ancestor a
                             WHERE a.entity_id = d.matriline_id
                               AND a.ancestor_id = m.matriline_id)"""
    ):
        warn(f"matriarchs.tsv: {line} is not inside {mline}, the line of its matriarch's "
             "mother")

    # EDTF is only compared when both dates start with a plain year, which is what the
    # roster actually carries. '../1966' and a bare qualifier yield nothing to compare,
    # and guessing at them would be worse than staying quiet.
    born = dict(db.execute("SELECT entity_id, born FROM entity WHERE born IS NOT NULL"))
    for child, parent, role in db.execute(
        "SELECT child_id, parent_id, role FROM parentage"
    ):
        cy, py = _year(born.get(child)), _year(born.get(parent))
        if cy and py and py >= cy:
            err(f"parentage.tsv: {child} (born {born[child]}) cannot have {role} "
                f"{parent} (born {born[parent]})")

    # A whale is alive from the year it was born. The birth year is edited in place but
    # status.tsv is append-only (ADR-0006), so correcting one leaves the other behind, as
    # it did for seven Southern Residents (issue #75). One `alive` row starting in the
    # birth year is enough: the superseded row stays in the file, and a whale resighted
    # after being presumed dead has a later `alive` row as well. A whale with no `alive`
    # row, or with one that has no plain year, gives nothing to compare.
    alive: dict[str, list[str]] = {}
    for eid, effective in db.execute(
        "SELECT entity_id, effective FROM status WHERE status = 'alive' ORDER BY effective"
    ):
        alive.setdefault(eid, []).append(effective)
    for eid, starts in alive.items():
        by, years = _year(born.get(eid)), [_year(s) for s in starts]
        if by and None not in years and by not in years:
            err(f"status.tsv: {eid} is born {born[eid]} but alive from "
                f"{', '.join(starts)}. Append an 'alive' row that starts in the birth "
                "year, and if the animal has died, append its death again with the same "
                "'recorded' date, or it will count as alive (ADR-0006)")

    for eid, name in db.execute(
        """SELECT n.entity_id, n.name FROM name n
           JOIN entity e ON e.entity_id = n.entity_id AND e.label = n.name"""
    ):
        err(f"names.tsv: {eid}: {name!r} duplicates the preferred label; names.tsv "
            "holds alternates only (ADR-0011)")

    for (eid,) in db.execute(
        """SELECT entity_id FROM deprecation
           WHERE replaced_by IN (SELECT entity_id FROM deprecation)"""
    ):
        err(f"deprecations.tsv: {eid}: replaced_by points at a deprecated entity, so a "
            "consumer would have to chase a chain (ADR-0010)")

    for (f,) in db.execute("SELECT definition_file FROM rank"):
        if not (ROOT / f).exists():
            err(f"ranks.tsv: definition_file {f} does not exist")


def fold_checks(db: sqlite3.Connection) -> None:
    """ADR-0019: the fold itself, then the guarantee that makes it safe to publish."""
    for raw, want in FOLD_CASES:
        if fold(raw) != want:
            err(f"fold({raw!r}) = {fold(raw)!r}, but dist/fold_test.tsv "
                f"promises {want!r}")

    # Folding may not merge what exact spelling keeps apart. Two entities sharing the
    # identical string is a fact about the vocabulary — every matriline's bare
    # designation is also its matriarch's label — and C2 honestly answers with both
    # candidates. Two entities meeting only under the fold is an accident, caught here
    # before a consumer resolves a spelling variant to the wrong animal.
    classes: dict[str, dict[str, set[str]]] = {}
    for eid, name in db.execute("SELECT entity_id, name FROM searchable_name"):
        classes.setdefault(fold(name), {}).setdefault(name, set()).add(eid)
    for folded, by_raw in sorted(classes.items()):
        all_ids = set().union(*by_raw.values())
        if len(all_ids) < 2 or any(ids == all_ids for ids in by_raw.values()):
            continue
        spellings = "; ".join(f"{name!r} → {', '.join(sorted(ids))}"
                              for name, ids in sorted(by_raw.items()))
        err(f"names.tsv: {spellings} all fold to {folded!r} yet name different "
            "entities — folding may not merge what exact spelling keeps apart "
            "(ADR-0019)")

    # C2's acceptance test — the trio from docs/competency-questions.md, pinned to
    # permanent identifiers (ADR-0010) so the "answerable" claim cannot silently rot.
    # `T090` pins C2's other half: the honest answer is sometimes *two* candidates, and
    # a regression that quietly resolved it to one would read as an improvement.
    for typed, expect in [("T090s", {"SSA:0000040"}), ("J-35", {"SSA:0000101"}),
                          ("Biggs", {"SSA:0000002"}),
                          ("T090", {"SSA:0000040", "SSA:0010290"}),
                          ("Southern Resident", {"SSA:0000001", "SSA:0000010"})]:
        hits = set().union(set(), *classes.get(fold(typed), {}).values())
        if hits != expect:
            err(f"C2: {typed!r} should resolve to {', '.join(sorted(expect))}, "
                f"got {sorted(hits) or 'nothing'}")

    # The other kind of two-candidate answer, and the one a picker must not treat as a
    # choice: a retired identifier keeps its names, so Q1's tombstone SSA:0000001 still
    # matches "Southern Resident" beside the live SSA:0000010. `retired` is what tells
    # them apart, and it is checked rather than asserted — a view that lost the join
    # would leave a plausible-looking pair and no way to choose between them.
    flagged = {eid: sub for eid, r, sub in db.execute(
        "SELECT DISTINCT entity_id, retired, replaced_by FROM searchable_name") if r}
    deprecated = dict(db.execute("SELECT entity_id, replaced_by FROM deprecation"))
    if flagged != deprecated:
        err("searchable_name: `retired` and `replaced_by` should carry exactly what "
            f"deprecations.tsv says, got {flagged} for {deprecated}")

    # And two candidates are only worth returning if a consumer can tell them apart.
    # `searchable_name` carries each entity's label, kind, rank and retirement for
    # exactly this; candidates that describe themselves identically are an honest answer
    # nobody can act on, so the promise is checked rather than asserted.
    described = {eid: rest for eid, *rest in db.execute(
        "SELECT DISTINCT entity_id, entity_label, entity_kind, "
        "coalesce(entity_rank, ''), retired FROM searchable_name")}
    for folded, by_raw in sorted(classes.items()):
        ids = set().union(*by_raw.values())
        if len(ids) > 1 and len({tuple(described[i]) for i in ids}) < len(ids):
            err(f"searchable_name: the candidates for {folded!r} describe themselves "
                f"identically ({', '.join(sorted(ids))}), so a consumer cannot offer "
                "the choice C2 says to offer")


def write_dist(db: sqlite3.Connection) -> None:
    """Export the views as TSV, deterministically.

    Rows are sorted here rather than with ORDER BY because these files are committed and
    CI compares them against a fresh build: SQLite versions may order an unordered
    recursive CTE differently, which would make the artefact spuriously dirty on some
    machines. Sorting in Python is engine-independent.
    """
    DIST.mkdir(exist_ok=True)
    for view in DIST_VIEWS:
        cur = db.execute(f"SELECT * FROM {view}")
        cols = [d[0] for d in cur.description]
        rows = sorted(cur, key=lambda r: tuple("" if v is None else str(v) for v in r))
        with open(DIST / f"{view}.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    # ADR-0019: the fold's test cases, as data. Not a view — the promise is about the
    # function, not about any edition's rows.
    with open(DIST / "fold_test.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["input", "folded"])
        w.writerows(FOLD_CASES)


def write_structure(db: sqlite3.Connection) -> None:
    """A renderable picture of the register's shape.

    661 entities will not render as one graph, so this draws the *rank-level* structure:
    which kinds of thing contain which, with counts. That collapses the whole register to
    a handful of nodes, and it makes structural differences between branches obvious —
    including any place the graph is broken.
    """
    # Deprecated entities are left out of both queries, for the same reason the
    # unreachable count below leaves them out: this draws the shape of the register a
    # consumer should build against. Counting Q1's tombstone reported three ecotypes
    # where two are live, on the diagram the README points at.
    #
    # Both, and not just the counts: a node here is a *level*, so an edge whose endpoint
    # is deprecated would silently declare that level in Mermaid with no label and no
    # count — invisible today only because the one deprecation has no membership rows.
    level = "coalesce(rank, kind)"
    live = "NOT IN (SELECT entity_id FROM deprecation)"
    edges = db.execute(
        f"""SELECT {level.replace('rank', 'c.rank').replace('kind', 'c.kind')},
                   {level.replace('rank', 'p.rank').replace('kind', 'p.kind')},
                   count(*)
            FROM membership m
            JOIN entity c ON c.entity_id = m.member_id
            JOIN entity p ON p.entity_id = m.group_id
            WHERE m.member_id {live} AND m.group_id {live}
            GROUP BY 1, 2 ORDER BY 3 DESC"""
    ).fetchall()
    counts = dict(db.execute(
        f"SELECT {level}, count(*) FROM entity WHERE entity_id {live} GROUP BY 1"))

    out = ["# The shape of the register",
           "",
           "Generated by `bin/validate.py --write-dist`. Not hand-edited.",
           "",
           "## Rank structure",
           "",
           "Every membership edge, collapsed to the level of the things it connects.",
           "Edge labels are edge counts; node labels are how many entities exist at that",
           "level. A level with no path upward is a break in the graph.",
           "", "```mermaid", "graph BT"]
    for lvl, n in sorted(counts.items()):
        out.append(f'  {lvl.translate(MERMAID_ID)}["{lvl}<br/>{n}"]')
    for child, parent, n in edges:
        out.append(f"  {child.translate(MERMAID_ID)} -->|{n}| "
                   f"{parent.translate(MERMAID_ID)}")
    out += ["```", ""]

    unreachable = db.execute(
        """WITH RECURSIVE reach(id) AS (
             SELECT entity_id FROM entity WHERE kind = 'taxon'
             UNION SELECT m.member_id FROM membership m JOIN reach r ON m.group_id = r.id)
           SELECT count(*) FROM entity WHERE entity_id NOT IN (SELECT id FROM reach)
             -- Deprecated entities are supposed to be unreachable; excluded here for the
             -- same reason graph_checks() excludes them, so the two never disagree.
             AND entity_id NOT IN (SELECT entity_id FROM deprecation)"""
    ).fetchone()[0]
    if unreachable:
        is_are = "entity is" if unreachable == 1 else "entities are"
        out += [f"> **{unreachable} {is_are} unreachable from any species.** Follow the",
                "> arrows up: a level with no outgoing edge is where the graph breaks, and",
                "> everything below it falls out of every rollup.", ""]

    # One real subtree, small enough to read. Rooted at the RESIDENT ECOTYPE so the
    # rollup Q1 restored is visible: ecotype, community, clan, pods, matrilines, animals.
    #
    # Keyed on the identifier, not the label. This query used to say
    # `WHERE label = 'Southern Resident community'`, and Q1's rename emptied the diagram
    # without failing anything — exactly the breakage ADR-0011 forbids a label lookup for
    # ("Nothing may join, match, or key on `label`"). Caught by eye, not by a test.
    out += ["## Residents", "",
            "The seeded branch in full — small enough to render whole.", "",
            "```mermaid", "graph BT"]
    rows = db.execute(
        """WITH RECURSIVE sub(id) AS (
             SELECT 'SSA:0000003'
             UNION SELECT m.member_id FROM membership m JOIN sub s ON m.group_id = s.id)
           SELECT e.entity_id, e.label, coalesce(e.rank, e.kind) FROM entity e
           JOIN sub ON sub.id = e.entity_id ORDER BY e.entity_id"""
    ).fetchall()
    ids = {r[0] for r in rows}
    for eid, label, lvl in rows:
        out.append(f'  {eid.translate(MERMAID_ID)}["{label}<br/>({lvl})"]')
    for a, b in db.execute("SELECT member_id, group_id FROM membership"):
        if a in ids and b in ids:
            out.append(f"  {a.translate(MERMAID_ID)} --> {b.translate(MERMAID_ID)}")
    out += ["```", ""]
    (DIST / "structure.md").write_text("\n".join(out))


def main() -> int:
    strict = "--strict" in sys.argv
    db = sqlite3.connect(sys.argv[sys.argv.index("--db") + 1]
                         if "--db" in sys.argv else ":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    build(db)
    if not errors:
        graph_checks(db)
        fold_checks(db)
        if "--write-dist" in sys.argv:
            write_dist(db)
            write_structure(db)
            print(f"wrote {len(DIST_VIEWS)} views, fold_test.tsv and structure.md "
                  "to dist/", file=sys.stderr)

    for line in warnings:
        print(f"warning: {line}", file=sys.stderr)
    for line in errors:
        print(f"error: {line}", file=sys.stderr)

    counts = ", ".join(
        f"{db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]} {t}"
        for t, _, _ in TABLES
    )
    seed = sum(1 for w in warnings if "SEED" in w)
    print(f"\n{counts}", file=sys.stderr)
    print(f"{len(errors)} errors, {len(warnings)} warnings ({seed} unverified)",
          file=sys.stderr)
    return 1 if errors or (strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
