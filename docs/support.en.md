# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details.

The runtime uses einops v0.8.2. The official tests and tutorials come from [source 0.9.0](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d). The current pin is [Jittor 2.0.0](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59) (`5683a577147d`). Carried-forward passes show the tested commit.

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Partially verified](validation.en.md#unit-tests)<br>25 selected test nodes | [Partially verified](validation.en.md#unit-tests)<br>25 selected test nodes | [Unverified](validation.en.md#unit-tests) | [Pass](validation.en.md#unit-tests)<br>21 selected test nodes<br>Jittor `f0e8625527aa` |
| [einops basics](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb) | [Pass](validation.en.md#1-einops-basics)<br>Official example run | [Not applicable](validation.en.md#1-einops-basics) | [Not applicable](validation.en.md#1-einops-basics) | [Pass](validation.en.md#1-einops-basics)<br>Jittor `f0e8625527aa` |
| [einops for deep learning](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb) | [Pass](validation.en.md#2-einops-for-deep-learning)<br>Official example run | [Pass](validation.en.md#2-einops-for-deep-learning)<br>Official example run | [Not applicable](validation.en.md#2-einops-for-deep-learning) | [Pass](validation.en.md#2-einops-for-deep-learning)<br>Jittor `f0e8625527aa` |
| [the einmix layer](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb) | [Partially verified](validation.en.md#3-einmix-layer)<br>Official example run | [Partially verified](validation.en.md#3-einmix-layer)<br>Official example run | [Not applicable](validation.en.md#3-einmix-layer) | [Pass](validation.en.md#3-einmix-layer)<br>Jittor `f0e8625527aa` |
| [pack and unpack](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb) | [Pass](validation.en.md#4-pack-and-unpack)<br>Official example run | [Pass](validation.en.md#4-pack-and-unpack)<br>Official example run | [Not applicable](validation.en.md#4-pack-and-unpack) | [Pass](validation.en.md#4-pack-and-unpack)<br>Jittor `f0e8625527aa` |

Pass applies to the recorded scope. Partially verified indicates incomplete coverage. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.
