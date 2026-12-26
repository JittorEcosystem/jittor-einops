# Testing and validation

## Host checks

These checks cover pins, tasks, snapshots, evidence and packaging. See [validation](validation.en.md) for device results.

```bash
python -m pip install pytest==7.4.4 build
python tools/run_host_tests.py
python tools/support_matrix.py --check
python -m build
python tools/check_package.py
```

## Official tests

Prepare the [upstream checkout](upstream-guide.en.md) and use the [isolated environment](quickstart.en.md). For GPU tests set `JITTOR_DEVICE` to `cuda` on the compute node. Report the snapshot and the overlapping full suite separately. Keep each exit status and run the remaining commands independently after a known failure.

```bash
export JITTOR_DEVICE=cpu JITTOR_TORCH_SHIM=1
python tools/run_upstream_tests.py --suite smoke --evidence "$STATE/$JITTOR_DEVICE-smoke.json"
python tools/run_upstream_tests.py --suite einsum --evidence "$STATE/$JITTOR_DEVICE-einsum.json"
export EINOPS_TEST_BACKENDS=numpy,torch
export EINOPS_AUDIT="$STATE/$JITTOR_DEVICE-broad.audit.json"
export PYTHONPATH="$PWD/tools:$STATE/einops"
(cd "$STATE/einops" && python -m pytest -p no:cacheprovider -p device_checks -rs einops/tests)
unset PYTHONPATH
```

The `device_checks` pytest plugin sets the default device, places NumPy-derived Torch fixtures there as leaves, checks the device before export and forbids backend fallback. The original assertions run unchanged. The dynamic shape test in the snapshot and two additional compilation tests in the full suite require `fullgraph=True`. Jittor explicitly rejects this option and these test commands exit with a failure.

## Tutorials

Install `nbclient`, `ipykernel` and Pillow. Execute the four notebooks as in the [upstream guide](upstream-guide.en.md). In memory, move the second tutorial’s `torch.from_numpy(x)` and the fourth tutorial’s `model_output` to CUDA for GPU checks. Verify placement of the gradient and both sets of outputs. The first tutorial uses only NumPy. The third defines layers, so instantiation and backward need separate probes.
