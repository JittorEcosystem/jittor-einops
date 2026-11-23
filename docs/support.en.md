# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details.

This integration pins [einops v0.8.2](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d) and [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d).

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Passed](validation.en.md#unit-tests)<br>21 selected test nodes |
| [einops basics](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb) | [Passed](validation.en.md#1-einops-basics)<br>Official example run | [Not applicable](validation.en.md#1-einops-basics) | [Not applicable](validation.en.md#1-einops-basics) | [Passed](validation.en.md#1-einops-basics)<br>Official example run |
| [einops for deep learning](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb) | [Passed](validation.en.md#2-einops-for-deep-learning)<br>Official example run | [Passed](validation.en.md#2-einops-for-deep-learning)<br>Official example run | [Not applicable](validation.en.md#2-einops-for-deep-learning) | [Passed](validation.en.md#2-einops-for-deep-learning)<br>Official example run |
| [the einmix layer](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb) | [Unverified](validation.en.md#3-einmix-layer) | [Blocked](validation.en.md#3-einmix-layer) | [Not applicable](validation.en.md#3-einmix-layer) | [Passed](validation.en.md#3-einmix-layer)<br>Official example run |
| [pack and unpack](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb) | [Passed](validation.en.md#4-pack-and-unpack)<br>Official example run | [Passed](validation.en.md#4-pack-and-unpack)<br>Official example run | [Not applicable](validation.en.md#4-pack-and-unpack) | [Passed](validation.en.md#4-pack-and-unpack)<br>Official example run |

Passed applies to the recorded scope. Partially verified indicates incomplete coverage. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.
