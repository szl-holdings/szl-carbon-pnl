"""Carbon math. Every number traceable to a disclosed constant or a
supplied measurement. The receipt prints all of them."""
from __future__ import annotations

from .constants import (CONSTANT_PROVENANCE, DEFAULT_PUE, GRID_FACTOR_KGCO2E_PER_KWH,
                        GPU_TDP_WATTS)


def gpu_block(hours: float, gpu: str, utilization: float, region: str,
              pue: float = DEFAULT_PUE) -> dict:
    """Compute kWh and kgCO2e for a GPU-hour block. Receipt-grade honesty:
    every constant used is printed alongside the result."""
    if hours < 0:
        raise ValueError("hours must be >= 0")
    if not 0.0 <= utilization <= 1.0:
        raise ValueError("utilization must be in [0, 1]")
    tdp = GPU_TDP_WATTS[gpu]
    grid = GRID_FACTOR_KGCO2E_PER_KWH[region]
    kwh = hours * utilization * tdp * pue / 1000.0
    kgco2e = kwh * grid
    return {
        "inputs": {"hours": hours, "gpu": gpu, "utilization": utilization,
                   "region": region, "pue": pue},
        "constants_used": {"tdp_watts": tdp, "grid_factor_kgco2e_per_kwh": grid,
                           "pue": pue, "provenance": CONSTANT_PROVENANCE},
        "kwh": round(kwh, 4),
        "kgco2e": round(kgco2e, 4),
        "estimate": True,
        "note": "estimate from TDP; replace with szl-energy-attest measured joules when available",
    }
