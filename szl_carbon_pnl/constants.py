"""Disclosed estimate constants. Every receipt prints these; they are
ESTIMATES, labeled as such, and replaceable by measured values
(szl-energy-attest NVML joules) whenever those exist."""
from __future__ import annotations

# Public vendor TDP figures (watts). ESTIMATES of board power, not measurements.
GPU_TDP_WATTS = {
    "h100": 700.0,
    "b200": 1000.0,
    "a100": 400.0,
    "rtx4090": 450.0,
}

# PUE default per public datacenter averages. ESTIMATE.
DEFAULT_PUE = 1.1

# Rough public grid carbon intensity averages (kgCO2e per kWh). ESTIMATES.
GRID_FACTOR_KGCO2E_PER_KWH = {
    "us": 0.37,
    "eu": 0.25,
    "world": 0.44,
}

CONSTANT_PROVENANCE = {
    "gpu_tdp": "vendor board TDP, public spec sheets - estimate, not measurement",
    "pue": "public datacenter PUE average - estimate",
    "grid_factor": "public grid intensity rough averages - estimate",
}
