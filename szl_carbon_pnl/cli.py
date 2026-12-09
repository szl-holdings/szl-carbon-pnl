"""szl-cpnl: Cross-Repo Carbon P&L CLI (gpu / census / report)."""
from __future__ import annotations

import argparse
import json
import sys

from .census import census_tree
from .core import gpu_block


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="szl-cpnl", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    pg = sub.add_parser("gpu", help="carbon of a GPU-hour block")
    pg.add_argument("--hours", type=float, required=True)
    pg.add_argument("--gpu", required=True, choices=["h100", "b200", "a100", "rtx4090"])
    pg.add_argument("--utilization", type=float, default=1.0)
    pg.add_argument("--region", default="us", choices=["us", "eu", "world"])
    pc = sub.add_parser("census", help="dependency-manifest census over repo clones")
    pc.add_argument("--dir", required=True)
    pr = sub.add_parser("report", help="one receipt: census + measured GPU block")
    pr.add_argument("--census", required=True, help="census JSON file from szl-cpnl census")
    pr.add_argument("--hours", type=float, required=True)
    pr.add_argument("--gpu", required=True, choices=["h100", "b200", "a100", "rtx4090"])
    pr.add_argument("--utilization", type=float, default=1.0)
    pr.add_argument("--region", default="us", choices=["us", "eu", "world"])
    args = p.parse_args(argv)
    if args.cmd == "gpu":
        print(json.dumps(gpu_block(args.hours, args.gpu, args.utilization, args.region), indent=1))
        return 0
    if args.cmd == "census":
        print(json.dumps(census_tree(args.dir), indent=1))
        return 0
    with open(args.census, "r", encoding="utf-8") as fh:
        cens = json.load(fh)
    receipt = {
        "census": {"repos_scanned": cens["repos_scanned"],
                   "repos_with_manifests": cens["repos_with_manifests"],
                   "kind_totals": cens["kind_totals"]},
        "gpu_block": gpu_block(args.hours, args.gpu, args.utilization, args.region),
        "allocation_note": "GPU hours above are ONE shared block, not per-repo; per-repo allocation requires per-repo telemetry (szl-energy-attest), stated honestly",
    }
    print(json.dumps(receipt, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
