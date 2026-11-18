# Upstream guide

Upstream: https://github.com/arogozhnikov/einops @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d` (v0.8.2).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
