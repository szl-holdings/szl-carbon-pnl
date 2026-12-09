# LEADERS-STUDY: szl-carbon-pnl (tranche t10, 2026-12-09)

Status: PROPOSE-ONLY research card. This file is a study proposal, not an approved plan and not an implementation. Nothing here authorizes any change to this repository. Merge or close is an owner decision. Scope: public-surface study (GitHub + published standards). Detection rule: every technique carries a source + an applicability test. Unverifiable claims are marked unverified and are not adopted; watch items carry the applicability test showing why they are not adopted.

## Repository under study (measured 2026-12-09)

szl-carbon-pnl: Cross-Repo Carbon P&L for the SZL governed-AI estate. Self-labels (verbatim, requester-supplied from the README): "Nemotron-proposed capability C, built operational. Turns estate compute into an honest carbon ledger: kWh and kgCO2e from GPU hours, plus a per-repo dependency census that maps the estate's carbon exposure. Honesty contract: TDP, PUE, and grid factors are disclosed estimates, printed in every receipt with their values - never hidden constants. Inputs are measurements you supply (hours, utilization) or files we actually counted. Nothing is invented. This is the accounting layer; szl-energy-attest is the estate's measurement layer (NVML joules). When available, its measured joules should replace the TDP estimate." No docs/ existed at qualification time (fresh raw root listing 2026-12-09: .github, .gitignore, LICENSE, README.md, pyproject.toml, szl_carbon_pnl, szl_router.yaml, tests); no study of any name existed; 0 open PRs (raw: {"result":[]}).

## Domain leaders (energy/carbon accounting for AI compute)

L1. HF Model Card Guidebook. Source: https://huggingface.co/docs/hub/model-card-guidebook (estate round-2 pack). Absorb candidate: guidebook-style carbon/energy reporting reported ONLY where MEASURED, with this repo's estimate-disclosure pattern (TDP/PUE/grid constants printed in every receipt) as the complementary ESTIMATE track, MEASURED-vs-ESTIMATE labeled per value. Test: no receipt claims MEASURED for an estimated constant; every receipt prints its constants.
L2. Patterson et al., carbon-footprint methodology for large ML training (BLOOM study) (OUTSIDE-PACK SOURCE, flagged per doctrine: published ML-energy accounting literature, not in the estate round packs). Absorb candidate: per-stage energy attribution (compute vs overhead via PUE) so census receipts decompose energy by workload class, not one lump number. Test: a census receipt attributes energy per workload class with the decomposition formula printed.
W1. (watch only, applicability test unrunnable from this surface) NVML-measured joules from szl-energy-attest replacing TDP estimates: cross-repo integration owned by that lane's seat; this card creates no obligation there. Watch item until the owner routes it.

## UNAPPROVED absorb candidates (none approved by this card)

A1. MEASURED-vs-ESTIMATE labeling alignment with the HF Model Card Guidebook skeleton. A2. Per-workload-class energy decomposition (Patterson-style). A3. (watch) szl-energy-attest measured-joules integration, owner-gated.

## Honest gaps

Grid emission factors are disclosed estimates, not measured local data; region coverage is unverified by this study. Dependency census counts files we actually counted; uncloned terrain is invisible to it. Energy/carbon: this repo is itself the accounting layer, so its own footprint is UNAVAILABLE (not measured) here. This study is UNSIGNED and is not an authorization artifact, not a merge approval. Observations are same-day and can drift; re-verify before any use.

## Doctrine preserves

Fail-closed stays the default. MEASURED-only claims; ESTIMATE always labeled as estimate. NO_RANKING. Research pilot only; this card creates no obligation and no deadline.
