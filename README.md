# szl-carbon-pnl

**Cross-Repo Carbon P&L** - Nemotron-proposed capability C, built operational. Turns estate compute into an honest carbon ledger: kWh and kgCO2e from GPU hours, plus a per-repo dependency census that maps the estate's carbon exposure.

Honesty contract:
- TDP, PUE, and grid factors are **disclosed estimates**, printed in every receipt with their values - never hidden constants.
- Inputs are measurements you supply (hours, utilization) or files we actually counted. Nothing is invented.
- This is the accounting layer; [szl-energy-attest](https://github.com/szl-holdings/szl-energy-attest) is the estate's measurement layer (NVML joules). When available, its measured joules should replace the TDP estimate.

## Install

```bash
pip install .
```

## Use

```bash
# carbon of 10 GPU-hours on an H100 at 80% utilization, US grid
szl-cpnl gpu --hours 10 --gpu h100 --utilization 0.8 --region us

# dependency-manifest census over a tree of repo clones
szl-cpnl census --dir C:/SZL/wire_work

# one receipt combining a census with a measured GPU block
szl-cpnl report --census census.json --hours 10 --gpu h100 --utilization 0.8 --region us
```

## How the math works

`kWh = hours x utilization x TDP x PUE / 1000`, then `kgCO2e = kWh x grid factor`. The receipt carries every constant used, so anyone can re-derive or challenge the number.

## Estate wiring

Registered in szl_router (see szl_router.yaml): assistant route szl-nemotron, governance review by Kimi Pro. Proposed by Nemotron (nemotron-3-ultra:cloud, dt25 lap).

## License

MIT - SZL Holdings
