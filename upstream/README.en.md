# Upstream source

- Repository: https://github.com/arogozhnikov/einops
- Version: v0.8.2
- Commit: `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`

No upstream snapshot and no example code is vendored in this repository: the official
source, examples, tests and weights are fetched from upstream at the commit above.
`upstream/lock.json` is the machine-readable declaration and records each official
example's path, kind and entry point; `support/tasks.json` is its task view.
`support/upstream-suites.json` records the runnable test selection (currently empty — no
run has been registered). The source check runs in `tools/upstream_inventory.py` and in
the host contracts.
