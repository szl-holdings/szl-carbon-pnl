# Absorb LAP175: measured-joules handoff from szl-energy-attest (PROPOSE-ONLY)

Source: OUROBOROS LAP169 Kimi study absorb queue item 3 (szl-carbon-pnl measured-joules handoff from szl-energy-attest).
Owner green light 2026-12-13 (~19:05Z): "open them". Merge only when all checks green + receipt comment.

## Goal
When an szl-energy-attest receipt with MEASURED-NVML joules exists for a compute block, szl-carbon-pnl MUST prefer it over the TDP estimate, and MUST say so in the receipt.

## Spec
- J1 New input: --joules-receipt <path> pointing at a signed szl-energy-attest receipt JSON.
- J2 If the receipt is valid (hash chain intact, signer id present, joules is a number > 0): kWh = joules / 3.6e6; the receipt output field energy_source = MEASURED-NVML and the TDP/PUE constants are marked UNUSED.
- J3 If joules is null/UNAVAILABLE: FAIL CLOSED with MEASURED-UNAVAILABLE, and fall back to the TDP estimate ONLY with energy_source = TDP-ESTIMATE printed in plain text.
- J4 kgCO2e = kWh x grid_factor; grid factor and region always printed.
- J5 Receipt hash covers the joules receipt sha256 so the carbon number is anchored to the measured source.

## Implementation
See szl_carbon_pnl/joules_handoff.py in this PR (skeleton with fail-closed paths J2/J3).

## Tests (tests/)
- test_j2_measured_preferred: valid receipt -> energy_source MEASURED-NVML, kWh from joules.
- test_j3_unavailable_fails_closed: null joules -> nonzero exit OR TDP-ESTIMATE label.
- test_j5_anchor: output receipt contains joules receipt sha256.

Markers: PROPOSE-ONLY; LAP175; ABSORB_CARBON_JOULES; NO_MERGE_UNTIL_GREEN.