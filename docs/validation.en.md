# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / Ascend**

- `smoke`: 21 collected, 21 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `1f2268c55a25`

<a id="1-einops-basics"></a>

## einops basics

Upstream example: [`docs_src/1-einops-basics.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Passed | Ran all 52 code cells of the unchanged NumPy basics tutorial on AMD EPYC CPU. The notebook's array equality assertion passed. |
| NVIDIA / CUDA | Not applicable | The upstream basics notebook uses NumPy arrays. All 52 code cells completed at the pinned revisions, with zero bytes of peak CUDA allocation. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official notebook docs_src/1-einops-basics.ipynb executed end-to-end with nbclient on Ascend 910B3 |

See `example:1-einops-basics:cpu` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:1-einops-basics:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="2-einops-for-deep-learning"></a>

## einops for deep learning

Upstream example: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Passed | Ran all 32 code cells of the unchanged tutorial on AMD EPYC CPU. The Jittor Torch frontend executed tensor rearrangement, reduction, and backward with zero backend fallback attempts. |
| NVIDIA / CUDA | Passed | All tutorial cells ran on one RTX 4090. The original NumPy-derived input was placed on CUDA for rearrangement, reduction and backpropagation. The CUDA gradient sum was 320.0 with zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official notebook docs_src/2-einops-for-deep-learning.ipynb executed end-to-end with nbclient on Ascend 910B3 |

See `example:2-einops-for-deep-learning:cpu` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:2-einops-for-deep-learning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:2-einops-for-deep-learning:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="3-einmix-layer"></a>

## the einmix layer

Upstream example: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All eight stock notebook cells ran on the pinned framework. The supplemental CPU torch.randn input did not receive a leaf gradient. On Jittor 8d077bf3, a scratch copy with the two TokenMixer keywords corrected passed forward and input-gradient checks for all eight layers with zero backend fallback attempts. |
| NVIDIA / CUDA | Blocked | The original TokenMixer used the hid axis with a hidden keyword and raised the same EinopsError on locked Jittor and native PyTorch. With those two keywords corrected in the diagnostic run, all eight tutorial layers ran on one RTX 4090 with identical inputs and parameters and IEEE FP32. The maximum absolute difference across 54 output and input/parameter gradient arrays was 5.96e-8, with zero Jittor fallback. Slurm 195763. [Validation evidence](https://github.com/JittorEcosystem/jittor-einops/pull/17#issuecomment-7046539772)  A two-keyword upstream patch applies to the pinned commit. The docs_src notebook links to the file under docs. The patch passed git apply --check. All eight corrected code cells and all eight layers ran on locked Jittor and native Torch. The maximum delta across 54 output and gradient comparisons was 5.96e-8, with zero CUDA fallbacks. Job 197282. [Patch and complete notebook evidence](https://github.com/JittorEcosystem/jittor-einops/pull/17#issuecomment-7061818144) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official notebook docs_src/3-einmix-layer.ipynb executed end-to-end with nbclient on Ascend 910B3 |

See `example:3-einmix-layer:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="4-pack-and-unpack"></a>

## pack and unpack

Upstream example: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Passed | Ran all 17 code cells of the unchanged tutorial on AMD EPYC CPU. The two detection-loss implementations passed the notebook's elementwise comparisons with zero backend fallback attempts. |
| NVIDIA / CUDA | Passed | All tutorial cells ran in the RTX 4090 environment. The detection example's input was explicitly placed on CUDA. The original and pack/unpack implementations returned seven CUDA tensors and passed the notebook's elementwise comparisons with zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official notebook docs_src/4-pack-and-unpack.ipynb executed end-to-end with nbclient on Ascend 910B3 |

See `example:4-pack-and-unpack:cpu` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:4-pack-and-unpack:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:4-pack-and-unpack:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).
