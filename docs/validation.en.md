# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 21 collected, 21 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `1f2268c55a25`

<a id="1-einops-basics"></a>

## einops basics

Upstream example: [`docs_src/1-einops-basics.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite docs_src/1-einops-basics.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official notebook docs_src/1-einops-basics.ipynb executed end-to-end with nbclient on Ascend 910B3 |

Evidence: `1-einops-basics:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:1-einops-basics:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="2-einops-for-deep-learning"></a>

## einops for deep learning

Upstream example: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite docs_src/2-einops-for-deep-learning.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official notebook docs_src/2-einops-for-deep-learning.ipynb executed end-to-end with nbclient on Ascend 910B3 |

Evidence: `2-einops-for-deep-learning:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:2-einops-for-deep-learning:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="3-einmix-layer"></a>

## the einmix layer

Upstream example: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite docs_src/3-einmix-layer.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official notebook docs_src/3-einmix-layer.ipynb executed end-to-end with nbclient on Ascend 910B3 |

Evidence: `3-einmix-layer:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:3-einmix-layer:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="4-pack-and-unpack"></a>

## pack and unpack

Upstream example: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite docs_src/4-pack-and-unpack.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official notebook docs_src/4-pack-and-unpack.ipynb executed end-to-end with nbclient on Ascend 910B3 |

Evidence: `4-pack-and-unpack:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:4-pack-and-unpack:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
