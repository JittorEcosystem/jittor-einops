# Testing and acceptance

[中文](testing.md) · [Documentation](index.en.md)

## Host checks

Run from the repository root. The current [host record](../support/results.json) shows 20 passes and no skips. See [validation](validation.en.md#unit-tests) for separate device results.

```bash
python -m pip install pytest==7.4.4 build setuptools wheel
python tools/upstream_inventory.py
python tools/support_matrix.py --check
python tools/run_host_tests.py
python -m build
python tools/check_package.py
```

`run_host_tests.py` runs all of `tests/`. Run `python -m pytest -q tests/test_evidence.py` alone to check historical provenance, stale commits, device mismatches, fallbacks, missing outputs and suite acceptance rules. The separate package check reads wheels and source distributions from `dist/` by default.

## Reproduce CPU and CUDA results

Activate the Jittor environment from the [quickstart](quickstart.en.md). Follow the [upstream guide](upstream-guide.en.md) to set `STATE` outside the repository and check out the source. Start in this repository's root. Use one device per run, replacing `JITTOR_DEVICE=cpu` with `JITTOR_DEVICE=cuda` for a GPU. Run the commands individually, keep each exit code and continue after known failures.

### Selected snapshot tests · installed 0.8.2

```bash
python -m pip install pytest==7.4.4 numpy==1.26.4
export JITTOR_DEVICE=cpu JITTOR_TORCH_SHIM=1 JITTOR_TORCH_ALLOW_STUB=0
env -u PYTHONPATH python tools/run_upstream_tests.py --suite smoke --device "$JITTOR_DEVICE" --evidence "$STATE/$JITTOR_DEVICE-smoke.json"
env -u PYTHONPATH python tools/run_upstream_tests.py --suite einsum --device "$JITTOR_DEVICE" --evidence "$STATE/$JITTOR_DEVICE-einsum.json"
```

The [snapshot runner](../tools/run_upstream_tests.py) checks installed versions and hardware identity, selects the `numpy,torch` backends and loads the device plugin. Each suite writes a result JSON, `.audit.json` and `.json.junit.xml` under `$STATE`. The framework commit field comes from the repository configuration. Confirm the installation source matches the pin before testing.

### Full suite · 0.9.0 source tree

Add the upstream source to the import path only in the subshell. The full suite includes the snapshot tests, so keep the counts separate.

```bash
(
  export EINOPS_TEST_BACKENDS=numpy,torch
  export EINOPS_AUDIT="$STATE/$JITTOR_DEVICE-broad.audit.json"
  export PYTHONPATH="$PWD/tools:$STATE/einops"
  cd "$STATE/einops" && python -m pytest -p no:cacheprovider -p device_checks -rs \
    --junitxml="$STATE/$JITTOR_DEVICE-broad.xml" einops/tests
)
```

The [device plugin](../tools/device_checks.py) sets the default device, places NumPy-derived Torch inputs there as leaves, checks placement before export and forbids backend fallbacks. It also disables TF32 on CUDA. Check `einops` and `device` in each audit file. Both `inputs` and `outputs` must be nonzero and `fallback_attempts` must be zero. NumPy-only and parser tests provide no device coverage.

## Ascend coverage

The [Ascend 910B3 runs](validation.en.md#unit-tests) used Jittor `f0e8625527aa`. All 21 `smoke` nodes passed and nbclient completed all four official notebooks. The first uses only NumPy and the third only defines layers. The records omit the placement audit and additional gradient comparisons used in the CPU and CUDA reruns.

## Current CPU and CUDA results

The [CPU and CUDA records](validation.en.md#unit-tests) show the following results on each device.

| Scope | Collected | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|
| `smoke` | 21 | 20 | 1 | 0 |
| `einsum` | 4 | 4 | 0 | 0 |
| Full suite | 70 | 58 | 3 | 9 |

A selected suite must execute test nodes, exit successfully and have no failures, errors or skips. Each exclusion needs a reason. The dynamic shape test in `smoke` and two additional compilation tests in the full suite require `torch.compile(fullgraph=True)`, which Jittor rejects. Both commands exit with a nonzero status, leaving unit tests **partially verified**. Compare failing nodes and skip reasons with the validation page when investigating differences.

## Official tutorials

Install dependencies with `python -m pip install nbclient ipykernel Pillow` and follow the [upstream guide](upstream-guide.en.md) for each notebook. The first uses NumPy only. For CUDA, move the second notebook's `torch.from_numpy(x)` and the fourth's `model_output` to CUDA in memory only. Check that the input gradient sums to 320, all seven output pairs agree across implementations, and gradients and outputs are on the requested device.

The third notebook only defines layers. Instantiating the second TokenMixer separately fails on both Jittor and native PyTorch because `hidden` differs from the axis name `hid`. The [output and gradient comparison](validation.en.md#3-einmix-layer) with two keywords corrected in memory is a separate diagnostic. The original tutorial remains partially verified on CPU and CUDA.
