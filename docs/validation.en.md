# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

The runtime uses einops v0.8.2. The official tests and tutorials come from [source 0.9.0](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d). The current pin is [Jittor 2.0.0](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59) (`5683a577147d`). Carried-forward passes show the tested commit.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Host tests recorded 20 passes and 0 skips (`python tools/run_host_tests.py`). They cover pins, tasks, the upstream snapshot and evidence records.

| Device | Result |
| --- | --- |
| CPU | Partially verified |
| NVIDIA / CUDA | Partially verified |
| AMD / ROCm | Unverified |
| Ascend | Pass |

**Official suites / CPU**

- `smoke`: 21 collected, 20 passed, 1 failed, 0 skipped on AMD EPYC 7763 64-Core Processor × 1, Jittor `5683a577147d`
  failing nodes: upstream.snapshot.einops.tests.test_ops::test_torch_compile_with_dynamic_shape
- `einsum`: 4 collected, 4 passed, 0 failed, 0 skipped on AMD EPYC 7763 64-Core Processor × 1, Jittor `5683a577147d`
- `Full upstream suite`: 70 collected, 58 passed, 3 failed, 9 skipped on AMD EPYC 7763 64-Core Processor × 1, Jittor `5683a577147d`
  failing nodes: einops.tests.test_ops::test_torch_compile_with_dynamic_shape, einops.tests.test_other::test_torch_compile_for_functions, einops.tests.test_other::test_torch_compile_for_layers

**Official suites / NVIDIA / CUDA**

- `smoke`: 21 collected, 20 passed, 1 failed, 0 skipped on NVIDIA GeForce RTX 4090 × 1, Jittor `5683a577147d`
  failing nodes: upstream.snapshot.einops.tests.test_ops::test_torch_compile_with_dynamic_shape
- `einsum`: 4 collected, 4 passed, 0 failed, 0 skipped on NVIDIA GeForce RTX 4090 × 1, Jittor `5683a577147d`
- `Full upstream suite`: 70 collected, 58 passed, 3 failed, 9 skipped on NVIDIA GeForce RTX 4090 × 1, Jittor `5683a577147d`
  failing nodes: einops.tests.test_ops::test_torch_compile_with_dynamic_shape, einops.tests.test_other::test_torch_compile_for_functions, einops.tests.test_other::test_torch_compile_for_layers

**Official suites / Ascend**

- `smoke`: 21 collected, 21 passed, 0 failed, 0 skipped on Ascend 910B3, Jittor `f0e8625527aa`

On CPU and CUDA, the snapshot uses einops 0.8.2. The full suite ran in the `1f2268c5` source tree and includes the same files. Counts overlap. Torch fixtures and exported results were checked for placement with zero backend fallbacks. NumPy and parser tests have no device coverage.

All three failures require `torch.compile(fullgraph=True)`, which Jittor rejects. Stubs stayed disabled. Native PyTorch passed 61 tests and skipped nine on CPU and passed all three targeted compilation tests on CUDA. Skips cover NumPy 2 array APIs, Keras, Flax and symbolic backends. See [testing](testing.en.md).

The [original Ascend 910B3 runs](https://github.com/JittorEcosystem/jittor-einops/blob/40ed4c8a72041313ebeeaa8055143fe598b70122/support/results.json) passed `smoke` and all four official notebooks on Jittor `f0e8625527aa`. The records omit the device count and tensor placement audit. At the upgrade to `5683a577147d`, no Ascend 910B was available for a rerun and no new failure was recorded.

CPU and CUDA reruns used nbclient for the applicable notebooks. Controls used the 0.8.2 release, the 0.9.0 source tree and independent PyTorch 2.11.0+cu128. The integration smoke `examples/minimal.py` returned sums of 7140, 357 and 14280. See [performance and numerical checks](benchmarks.en.md).

<a id="1-einops-basics"></a>

## einops basics

Upstream example: [`docs_src/1-einops-basics.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Pass | AMD EPYC 7763 64-Core Processor × 1. All 52 original NumPy cells ran and the array equality assertion passed. |
| NVIDIA / CUDA | Not applicable | The 52 cells use NumPy only. Running them in a CUDA environment gives no GPU coverage. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Pass | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient ran all 52 cells. The notebook uses NumPy only and covers no NPU operations. |

See `example:1-einops-basics:cpu` in [support/results.json](../support/results.json).

See `example:1-einops-basics:ascend` in [support/results.json](../support/results.json).

<a id="2-einops-for-deep-learning"></a>

## einops for deep learning

Upstream example: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Pass | AMD EPYC 7763 64-Core Processor × 1. All 32 cells ran. Rearrangement, reduction and backward gave an input gradient sum of 320 with zero fallbacks. |
| NVIDIA / CUDA | Pass | NVIDIA GeForce RTX 4090 × 1. The NumPy-derived input was moved to CUDA. All 32 cells ran. Rearrangement, reduction and backward gave an input gradient sum of 320 with zero fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Pass | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient ran all 32 cells. |

See `example:2-einops-for-deep-learning:cpu` in [support/results.json](../support/results.json).

See `example:2-einops-for-deep-learning:cuda` in [support/results.json](../support/results.json).

See `example:2-einops-for-deep-learning:ascend` in [support/results.json](../support/results.json).

<a id="3-einmix-layer"></a>

## the einmix layer

Upstream example: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Partially verified | AMD EPYC 7763 64-Core Processor × 1. All eight definition cells ran. Calling the second TokenMixer separately raised EinopsError on both Jittor and native PyTorch. The axis is `hid` but both calls pass `hidden`. After correcting just those two keywords in memory, all 54 output and gradient checks across eight layers passed against native PyTorch (maximum absolute difference 1.19e-07, zero fallbacks). |
| NVIDIA / CUDA | Partially verified | NVIDIA GeForce RTX 4090 × 1. All eight definition cells ran. Calling the second TokenMixer separately raised EinopsError on both Jittor and native PyTorch. The axis is `hid` but both calls pass `hidden`. After correcting just those two keywords in memory, all 54 output and gradient checks across eight layers passed against native PyTorch (maximum absolute difference 1.19e-07, zero fallbacks). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Pass | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient ran all 8 cells. Only layer definitions ran. The run did not separately invoke TokenMixer or check gradients. |

See `example:3-einmix-layer:cpu` in [support/results.json](../support/results.json).

See `example:3-einmix-layer:cuda` in [support/results.json](../support/results.json).

See `example:3-einmix-layer:ascend` in [support/results.json](../support/results.json).

<a id="4-pack-and-unpack"></a>

## pack and unpack

Upstream example: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Pass | AMD EPYC 7763 64-Core Processor × 1. All 17 cells ran. All seven tensor pairs matched across implementations with zero fallbacks. |
| NVIDIA / CUDA | Pass | NVIDIA GeForce RTX 4090 × 1. The detection input was moved to CUDA. All 17 cells ran. All seven tensor pairs matched across implementations with zero fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Pass | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient ran all 17 cells. |

See `example:4-pack-and-unpack:cpu` in [support/results.json](../support/results.json).

See `example:4-pack-and-unpack:cuda` in [support/results.json](../support/results.json).

See `example:4-pack-and-unpack:ascend` in [support/results.json](../support/results.json).
