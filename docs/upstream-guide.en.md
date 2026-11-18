# Upstream guide

Upstream: https://github.com/arogozhnikov/einops @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d` (v0.8.2).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `support/upstream-suites.json` records runnable test selections (currently empty — no
  run has been registered);
- Failures are recorded as upstream defects here, never worked around.
