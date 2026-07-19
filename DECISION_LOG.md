# Decision Log

This log is append-only. Corrections and reversals must be recorded as new entries that reference the decision they supersede.

## 2026-07-15 — Separate the five papers into five repositories

### Decision

Maintain each paper in a separate repository, with this repository dedicated only to Paper 3.

### Reason

Separate repositories enforce scientific scope, provenance, gate ownership, review history, and reproducibility boundaries for each paper.

### Evidence

The Principal Investigator supplied the five-repository mapping during infrastructure initialization.

### Consequences

Do not import, merge, or develop material assigned to another paper repository here. Cross-paper dependencies must be referenced explicitly rather than copied silently.

### Supersedes

None.

### Related gate

None; administrative infrastructure decision.

### Related branch and files

`main`; repository governance files.

## 2026-07-15 — Migrate Paper 3 vector authority from kappa-c2a

### Decision

Migrate scoped Fierz, C6, vector-health, and omega records to Paper 3; keep the mixed legacy repository archive-only.

### Reason

The ownership inventory identifies exact Paper 3 gate commits while preserving Paper 5 C2a/topological authority and Paper 1 SPARC ownership.

### Evidence

`migration/PAPER3_LEGACY_INVENTORY.md`.

### Consequences

The original positive-`G_V` stabilization route is recorded failed; the distinct omega route remains supported pending review.

### Supersedes

None.

### Related gate

P3-FIERZ-01, P3-C6-01, P3-VEC-O1/O2/O3, P3-OMEGA-01.

### Related branch and files

`sync/legacy-vector-sector-migration`; migrated derivations, scripts, tests, and results.

## 2026-07-16 — Assign omega claims by kill-criterion ownership

### Decision

Paper 3 owns omega existence, health, and repulsive-kernel claims; `P5-OMEGA-01` owns quantitative topological stabilization. The omega induced-gravity contribution remains a Paper 3/Paper 2 dependency.

### Reason

A claim's home is the paper that owns its kill criterion.

### Evidence

PI-approved scope decision.

### Consequences

P3-C-006 is supported as an input claim; P3-C-007 remains proposed.

### Supersedes

None.

### Related gate

P3-OMEGA-01; P5-OMEGA-01.

### Related branch and files

`fix/audit-p3-2026-07-16`; `CLAIMS.md`, `MIGRATION.md`.

## 2026-07-16 — Correct the Fierz zero-vector inference

### Decision

Record that the chirally invariant scalar plus `(i gamma5)` pair has nonzero vector and axial Fierz coefficients, `|c_V|=1/2`; the earlier zero used `gamma5` without `i` and was not the chirally invariant operator.

### Reason

The migrated gate and independent reviewer both reproduce the standard Fierz table.

### Evidence

P3-FIERZ-01 and reviewer confirmation.

### Consequences

Supersedes the earlier zero inference and undermines the claim that cross-channel ratios cannot be Fierz-inherited and require a single-coupling economy postulate. Papers 2, 4, and 5 require PI-directed follow-up only.

### Supersedes

Earlier identically-zero V/A Fierz entry.

### Related gate

P3-FIERZ-01.

### Related branch and files

`fix/audit-p3-2026-07-16`; `MIGRATION.md`, Paper 3 v3.11 source.

## 2026-07-16 — Accept the vector-sector review verdict

### Decision

Accept the vector-sector review verdict and promote `P3-C-001`, `P3-C-002`,
`P3-C-004`, and `P3-C-005` to `VERIFIED`.

### Reason

Independent reproduction, mutation-tested anchors, portable archive
verification, and an immutable `raw/` satisfy the repository's `VERIFIED` bar
(a closed gate, reproducible artifacts, and reviewer acceptance).

### Evidence

`reviews/claude/2026-07-16-vector-sector.md`; branch `fix/audit-p3-2026-07-16`.

### Consequences

These four claims may be cited as verified in paper text. `P3-C-006` may be
cited only as an input claim and `P3-C-007` only as a proposal — neither may
be stated as establishing stabilization or the Newton constant. `P3-C-003`
remains `FAILED`.

### Supersedes

None.

### Related gate

`P3-FIERZ-01`, `P3-C6-01`, `P3-VEC-O1/O2/O3`, `P3-OMEGA-01`.

### Related branch and files

`fix/audit-p3-2026-07-16`; `CLAIMS.md`, `reviews/claude/2026-07-16-vector-sector.md`.

## 2026-07-18 — Import Paper 3 v3.12 syncing the failed topological-stability gate

### Decision

Import `paper/paper3_vector_channel_v3_12.tex` (keeping v3.11). The single
content change updates the topological-stability-gate sentence to reflect that
the gate has since run and `FAILED` (`P5-OMEGA-01` in `5-topological-sector`):
the note records the cutoff-scale soliton collapse and the radius- and
coupling-saturation of the `omega` repulsion, and states explicitly that this
touches no result of the present paper — it removes only one prospective
downstream use of the kernel (continuum topological stabilization), never
claimed here.

### Reason

The gate the v3.11 sentence pointed to has resolved. The paper's tense was
stale; correcting it keeps the cross-paper reference accurate without
implying any Paper 3 result is weakened.

### Evidence

`0-programme/reviews/PROG-SYNC-01.md`; `5-topological-sector` gate
`P5-OMEGA-01` (`FAILED`); `paper/paper3_vector_channel_v3_12.tex`.

### Consequences

No Paper 3 claim status changes. `P3-C-001`, `P3-C-002`, `P3-C-004`, and
`P3-C-005` remain `VERIFIED`; `P3-C-003` remains `FAILED`; `P3-C-006` remains
`SUPPORTED` and `P3-C-007` remains `PROPOSED`. The edit is documentation only;
no script, test, result, or number is touched.

### Supersedes

None. Updates the tense of the topological-stability-gate reference introduced
in v3.11; the omega existence, health, repulsive-kernel, and Proca-type
`beta_V = -3 beta_B` results are unchanged.

### Related gate

`P3-OMEGA-01`; `P5-OMEGA-01` (companion, `FAILED`).

### Related branch and files

`paper/v3.12`; `paper/paper3_vector_channel_v3_12.tex`, `PROGRESS.md`.

## 2026-07-18 — Paper 3 v3.12 rev. b: clear two stale Fierz-zero statements

### Decision

Install `paper/paper3_vector_channel_v3_12.tex` rev. b, clearing two
pre-existing stale statements that contradicted the paper's own corrected
Fierz result `G_omega = -G/N` (`P3-C-001` `VERIFIED`): (1) the live
"generates *exactly zero* vector-channel coupling" premise and its inference
that `G_V` is "an independent element of the microscopic theory" — carried in
the introduction's induced-Newton-budget route and repeated in the closing
summary Fierz item — is rewritten to point at the correction and state the
inherited value `G_omega = -G/N`; (2) the `sec:omega` provenance line
"recorded there as `SUPPORTED`, pending independent review" is restated to
match the ledger — existence/health/repulsive-kernel results `VERIFIED`, the
downstream budget insertion still a proposal.

### Reason

Because v3.12 is the current version, leaving these earlier-draft statements
in place would let the current version hold mutually contradictory Fierz
conclusions. Neither was introduced by the v3.12 import (`d325345`); both are
pre-existing. The genuine historical-correction paragraph ("Correction to an
earlier entry … That entry is withdrawn …") and the v3.12 `P5-OMEGA-01`
synchronization note are correct and were left untouched.

### Evidence

`paper/paper3_vector_channel_v3_12.tex` rev. b; `CLAIMS.md` (`P3-C-001`
`VERIFIED`). The change is prose only: all equation environments and
`\label`s are byte-unchanged, and the historical-correction paragraph is
byte-unchanged.

### Consequences

Prose only. No claim status changed: `P3-C-001` … `P3-C-007` are unchanged
(`P3-C-001/002/004/005` `VERIFIED`, `P3-C-003` `FAILED`, `P3-C-006`
`SUPPORTED`, `P3-C-007` `PROPOSED`). No script, test, result, equation, or
number is touched.

### Supersedes

None. Corrects the tense/consistency of two stale statements within v3.12;
supersedes neither a decision nor a claim.

### Related gate

`P3-FIERZ-01` (`G_omega = -G/N`).

### Related branch and files

`paper/v3.12`; `paper/paper3_vector_channel_v3_12.tex`.
