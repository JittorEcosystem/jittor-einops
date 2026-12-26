# Development and maintenance

[中文](development.md) · [Documentation](index.en.md)

## Upgrade the adapter

1. Synchronize with `origin/main`, preserve local changes, record `git rev-parse HEAD` and branch from the synchronized baseline. Run `python tools/upstream_inventory.py` to inspect the current commits, required framework capability and examples.
2. Update [compatibility.json](../compatibility.json), [jittor_einops/pins.py](../jittor_einops/pins.py) and [upstream/lock.json](../upstream/lock.json) together. Check the framework version, full commit, branch and required capability. Review the einops version and both archive URLs in [pyproject.toml](../pyproject.toml). Jittor and jittor-compat must use the same commit, with `#subdirectory=compat` for the latter.
3. Check the [runtime and source](upstream-guide.en.md) separately. Currently `version` is `v0.8.2` and the test and tutorial commit `1f2268c5` has `source_version` set to `0.9.0`. Verify the tests, license and SHA-256 hashes in `upstream/snapshot/` against upstream originals. Leave the snapshot untouched. The lock's `test_suites` must match the [suite selections](../support/upstream-suites.json).

## Add an official task

Register the upstream path and type in the lock's `examples`. Use that path as the key for both titles in [tasks.json](../support/tasks.json). Add a unique `id` in [scope.json](../support/scope.json), set `example` to the same path and declare statuses for `cpu`, `cuda`, `rocm` and `ascend`. Use `unverified` for untested configurations and `not_applicable` for those outside scope. Run examples in the upstream checkout. `examples/minimal.py` checks only this integration.

## Repeat validation and review evidence

- Follow [testing and acceptance](testing.en.md) on the pinned versions. When the framework pin changes but the upstream commit and scope stay the same, keep a recorded pass until a rerun supersedes it. Identify the tested commit, hardware and original source separately from current results.
- The `historical_ascend` archive holds the earlier suite and notebook runs. Notebook claims use `historical: true` and `run_id`. New suite results take precedence. After a notebook rerun, remove the historical flag and update the status and scope to reflect the outcome, including any failure.
- Review the JSON and JUnit reports from `tools/run_upstream_tests.py` and the [device_checks.py](../tools/device_checks.py) audit. Check both commits, hardware model, device count, inputs, outputs, fallbacks, failing nodes and skip reasons. Keep raw files outside the repository. Remove local paths, device indices and other machine identifiers before committing.
- Import a reviewed selection with `python tools/support_matrix.py --record-suite "$STATE/cpu-smoke.json" --device cpu`. Record the full suite and minimal example separately under `broader_tests` and `minimal` in [results.json](../support/results.json).
- If an unverified, partially verified or historically passing tutorial now passes its entire declared scope, use `python tools/support_matrix.py --record-example FILE --case ID --device DEVICE`. This promotes the claim to `bounded_pass`. For incomplete coverage, keep `partial`, record the run in `example_runs` and link it via `run_id` in `scope.json` with limitations in both languages. Executing layer definitions alone gives no evidence of backward execution.

## Generate pages and submit a PR

Install the [host tools](testing.en.md). Generate both languages of the support and validation pages with the script. Never edit them by hand. Running `support_matrix.py` without arguments also writes the pages. Use `--check` for a read-only comparison.

```bash
python tools/support_matrix.py --update
python tools/support_matrix.py --check
python -m pytest -q tests/test_evidence.py
python tools/run_host_tests.py
python -m build
python tools/check_package.py
```

The [evidence tests](../tests/test_evidence.py) check record consistency. Device claims still need real runs. Run `git diff --check`, stage explicit paths and document the baseline, reproduction commands, tested scope and outstanding failures in the PR. Merge after CI passes.

## Cross-repository fixes and new adapters

Send general compute fixes to [Jittor](https://github.com/Jittor/jittor), shared Torch semantics to its `compat/` directory and official example or algorithm fixes to [einops](https://github.com/arogozhnikov/einops). Include a minimal reproduction and control results in the upstream PR and cross-link the adapter PR. For a dependency on an upstream fix, wait for it to merge, pin a commit containing it and repeat validation. Keep results from unmerged patches separate.

For another library, create a separate repository with its own package name, module, dependencies, lock and contract tests. Build the task inventory, test selections and evidence from that library's official sources under its license. Start with unverified claims and retain the bilingual documentation and packaging checks.
