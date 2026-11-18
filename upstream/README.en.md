# Upstream source

- Repository: https://github.com/arogozhnikov/einops
- Version: v0.8.2
- Commit: `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`

No upstream snapshot is vendored in this repository: the official source, tests and
weights are fetched from upstream at the commit above. `upstream/lock.json` is the
machine-readable copy of that declaration; `support/upstream-suites.json` records the
runnable test selection (currently empty — no run has been registered). The source
check runs in `tools/upstream_inventory.py` and in the host contracts.
