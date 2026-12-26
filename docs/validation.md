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
| CPU | 通过 | AMD EPYC CPU 上运行原版 NumPy 基础教程的 52 个代码单元。通过原 notebook 的数组一致性断言。 |
| NVIDIA / CUDA | 不适用 | 上游基础教程使用 NumPy 数组，共 52 个代码单元。固定版本复跑完成，CUDA 分配峰值为 0。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/1-einops-basics.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:1-einops-basics:cpu`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:1-einops-basics:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="2-einops-for-deep-learning"></a>

## 深度学习的 einops 用法

上游示例: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | AMD EPYC CPU 上运行原版教程的 32 个代码单元。Jittor Torch 兼容层执行张量重排、归约和反向传播，后端回退 0 次。 |
| NVIDIA / CUDA | 通过 | RTX 4090 上执行教程的全部代码单元。将 NumPy 派生的原始输入移到 CUDA，完成重排、归约和反向传播。CUDA 梯度总和为 320.0，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/2-einops-for-deep-learning.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:cpu`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="3-einmix-layer"></a>

## einmix 层

上游示例: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 锁定框架上运行了原版 notebook 的 8 个单元。补测时 CPU torch.randn 输入未获得叶子梯度。在 Jittor 8d077bf3 上，修正暂存副本的两处 TokenMixer 关键字后，8 个层的前向和输入梯度均通过，后端回退 0 次。 |
| NVIDIA / CUDA | 阻塞 | 原版教程的 TokenMixer 用 hid 作为轴名，却传入 hidden，锁定 Jittor 和原生 PyTorch 均报相同的 EinopsError。诊断复跑仅修正运行时的两处关键字。单张 RTX 4090 上的 8 个教程层以相同输入、参数和 IEEE FP32 执行，54 个输出、输入梯度及参数梯度数组的最大绝对差为 5.96e-8，后端回退 0 次。作业 195763。 [验证记录](https://github.com/JittorEcosystem/jittor-einops/pull/17#issuecomment-7046539772)  已在固定上游提交准备两处关键字修复补丁。docs_src 的 notebook 为 docs 下文件的软链接。补丁通过 git apply --check，应用后完整执行 8 个代码单元，在锁定框架上重新对拍全部 8 个教程层。54 项输出和梯度的最大差为 5.96e-8，CUDA 回退 0 次。作业 197282。 [补丁及整本指纹](https://github.com/JittorEcosystem/jittor-einops/pull/17#issuecomment-7061818144) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/3-einmix-layer.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:3-einmix-layer:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="4-pack-and-unpack"></a>

## 打包与解包

上游示例: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | AMD EPYC CPU 上运行原版教程的 17 个代码单元。两种检测损失实现通过 notebook 的逐项一致性断言，后端回退 0 次。 |
| NVIDIA / CUDA | 通过 | RTX 4090 上执行教程的全部代码单元。检测样例输入显式放在 CUDA 上，原始和 pack/unpack 实现均返回 7 个 CUDA 张量，通过 notebook 的逐项一致性比较，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official notebook docs_src/4-pack-and-unpack.ipynb executed end-to-end with nbclient on Ascend 910B3 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:cpu`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:ascend`（`python tools/run_upstream_tests.py` 生成）。
