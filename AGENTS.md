# Agent Rules

This repository contains Paper 3 only: **Vector Sector and Emergent Interactions**.

## Required reading

Before making changes, read `PROGRESS.md`, `GATES.md`, `DECISION_LOG.md`, `CLAIMS.md`, `HANDOFF.md`, and `CONVENTIONS.md`.

## Role separation

- **ChatGPT:** conceptual discussion, physical interpretation, analytic derivation planning, gate design, preparation of calculation specifications, and identification of assumptions and competing interpretations. ChatGPT does not certify numerical results.
- **Codex:** repository maintenance, symbolic and numerical implementation, tests, regression anchors, reproducibility, result files, and branch and commit discipline. Codex must not promote a result into a paper claim without review.
- **Claude:** independent reviewer/discriminator, review of derivations and results, verdict on whether a gate passes, identification of overclaims, and paper updates only after results are accepted.
- **User / Principal Investigator:** owns the physical programme, approves assumptions, gates, and scope changes, accepts or rejects final verdicts, and decides when paper text may be updated.

## Mandatory rules

1. Never reopen a closed gate unless a concrete inconsistency is documented.
2. Never silently change conventions.
3. Commit the derivation note before production code.
4. Tests and regression anchors are mandatory.
5. Never edit raw outputs manually.
6. Processed results must identify the script and raw input used.
7. Do not update `.tex` paper source before reviewer acceptance.
8. Preserve failed results.
9. Explicitly distinguish the original model, a model extension, a phenomenological EFT, and a numerical proxy.
10. Every result must identify its regulator, cutoff, normalization, seeds, and operating point.
11. A branch must correspond to one scientific gate or one paper-edit task.
12. Follow the standard gate workflow in `docs/RESEARCH_WORKFLOW.md`.
