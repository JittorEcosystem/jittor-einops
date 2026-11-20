# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / Ascend**

- `smoke`：采集 21、通过 21、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `1f2268c55a25`

<a id="1-einops-basics"></a>

## einops 基础

上游示例: [`docs_src/1-einops-basics.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite docs_src/1-einops-basics.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/1-einops-basics.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `1-einops-basics:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:1-einops-basics:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="2-einops-for-deep-learning"></a>

## 深度学习的 einops 用法

上游示例: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite docs_src/2-einops-for-deep-learning.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/2-einops-for-deep-learning.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `2-einops-for-deep-learning:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="3-einmix-layer"></a>

## einmix 层

上游示例: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite docs_src/3-einmix-layer.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/3-einmix-layer.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `3-einmix-layer:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:3-einmix-layer:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="4-pack-and-unpack"></a>

## 打包与解包

上游示例: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite docs_src/4-pack-and-unpack.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/4-pack-and-unpack.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `4-pack-and-unpack:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:ascend`（`python tools/run_upstream_tests.py` 生成）。
