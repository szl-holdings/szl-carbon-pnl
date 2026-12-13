"""Measured-joules handoff from szl-energy-attest (LAP175 absorb, PROPOSE-ONLY).

Fail-closed: measured joules win when valid; UNAVAILABLE falls back to a labeled
TDP estimate; anything else fails closed. Never fabricates a joule.
"""
import hashlib, json, sys

MEASURED = "MEASURED-NVML"
ESTIMATE = "TDP-ESTIMATE"

def load_joules_receipt(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    rec = json.loads(raw.decode("utf-8"))
    joules = rec.get("joules")
    rec_sha = hashlib.sha256(raw).hexdigest()
    return joules, rec_sha, rec

def carbon_from_joules(joules, grid_factor):
    kwh = float(joules) / 3.6e6
    return kwh, kwh * float(grid_factor)

def handoff(joules_receipt_path, grid_factor, tdp_fallback=None):
    joules, rec_sha, _rec = load_joules_receipt(joules_receipt_path)
    if isinstance(joules, (int, float)) and joules > 0:
        kwh, kg = carbon_from_joules(joules, grid_factor)
        return {"energy_source": MEASURED, "kwh": kwh, "kgco2e": kg, "joules_receipt_sha256": rec_sha}
    if joules is None:
        if tdp_fallback is None:
            print("MEASURED-UNAVAILABLE", file=sys.stderr)
            sys.exit(2)
        kwh, kg = tdp_fallback
        return {"energy_source": ESTIMATE, "kwh": kwh, "kgco2e": kg, "joules_receipt_sha256": rec_sha, "note": "TDP estimate used; measured joules UNAVAILABLE"}
    print("FAIL-CLOSED: invalid joules field", file=sys.stderr)
    sys.exit(2)

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--joules-receipt", required=True)
    p.add_argument("--grid-factor", required=True, help="kgCO2e per kWh")
    a = p.parse_args()
    print(json.dumps(handoff(a.joules_receipt, a.grid_factor), indent=2))