# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

运行包为 einops v0.8.2，官方测试和教程来自[源码 0.9.0](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d)。当前固定版本为 [Jittor 2.0.0](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59)（`5683a577147d`）。沿用的通过记录标明了实测提交。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

主机测试通过 20 项，跳过 0 项（`python tools/run_host_tests.py`），覆盖版本、任务、上游快照和验证记录。

| 设备 | 结果 |
| --- | --- |
| CPU | 部分验证 |
| NVIDIA / CUDA | 部分验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / CPU**

- `smoke`：采集 21、通过 20、失败 1、跳过 0，AMD EPYC 7763 64-Core Processor × 1，Jittor `5683a577147d`
  失败节点：upstream.snapshot.einops.tests.test_ops::test_torch_compile_with_dynamic_shape
- `einsum`：采集 4、通过 4、失败 0、跳过 0，AMD EPYC 7763 64-Core Processor × 1，Jittor `5683a577147d`
- `完整上游测试`：采集 70、通过 58、失败 3、跳过 9，AMD EPYC 7763 64-Core Processor × 1，Jittor `5683a577147d`
  失败节点：einops.tests.test_ops::test_torch_compile_with_dynamic_shape, einops.tests.test_other::test_torch_compile_for_functions, einops.tests.test_other::test_torch_compile_for_layers

**官方套件 / NVIDIA / CUDA**

- `smoke`：采集 21、通过 20、失败 1、跳过 0，NVIDIA GeForce RTX 4090 × 1，Jittor `5683a577147d`
  失败节点：upstream.snapshot.einops.tests.test_ops::test_torch_compile_with_dynamic_shape
- `einsum`：采集 4、通过 4、失败 0、跳过 0，NVIDIA GeForce RTX 4090 × 1，Jittor `5683a577147d`
- `完整上游测试`：采集 70、通过 58、失败 3、跳过 9，NVIDIA GeForce RTX 4090 × 1，Jittor `5683a577147d`
  失败节点：einops.tests.test_ops::test_torch_compile_with_dynamic_shape, einops.tests.test_other::test_torch_compile_for_functions, einops.tests.test_other::test_torch_compile_for_layers

**官方套件 / Ascend**

- `smoke`：采集 21、通过 21、失败 0、跳过 0，Ascend 910B3，Jittor `f0e8625527aa`

CPU 和 CUDA 的快照使用 einops 0.8.2。完整测试直接在 `1f2268c5` 的源码树运行，包含相同的快照文件，两组计数不可相加。Torch 输入和导出结果均核验设备，后端回退 0 次。NumPy 与解析测试不代表设备算子。

3 个失败项均要求 Jittor 尚未支持的 `torch.compile(fullgraph=True)`，未启用空实现。原生 PyTorch 在 CPU 完整测试中通过 61 项、跳过 9 项，在 CUDA 单独复测这 3 项均通过。9 个跳过项覆盖 NumPy 2 的数组接口、Keras、Flax 和符号后端。详见[测试说明](testing.md)。

Ascend 910B3 的[原始记录](https://github.com/JittorEcosystem/jittor-einops/blob/40ed4c8a72041313ebeeaa8055143fe598b70122/support/results.json)显示，Jittor `f0e8625527aa` 上的 `smoke` 和四本官方教程均通过。原记录未注明用卡数量或张量所在设备。升级至 `5683a577147d` 时，集群没有 Ascend 910B，未能复测，也没有新的失败记录。

CPU 和 CUDA 复测使用 nbclient 执行适用的官方教程，分别核对 0.8.2 发行包、0.9.0 源码与独立 PyTorch 2.11.0+cu128 对照。集成示例 `examples/minimal.py` 的三项求和为 7140、357、14280。详见[性能与数值验证](benchmarks.md)。

<a id="1-einops-basics"></a>

## einops 基础

上游示例: [`docs_src/1-einops-basics.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | AMD EPYC 7763 64-Core Processor × 1. 原版 52 个单元使用 NumPy，数组相等断言通过。 |
| NVIDIA / CUDA | 不适用 | 52 个单元只使用 NumPy，在 CUDA 环境中重跑也不计作 GPU 验证。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient 执行完全部 52 个单元。仅使用 NumPy，不涉及 NPU 算子。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:1-einops-basics:cpu`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:1-einops-basics:ascend`。

<a id="2-einops-for-deep-learning"></a>

## 深度学习的 einops 用法

上游示例: [`docs_src/2-einops-for-deep-learning.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | AMD EPYC 7763 64-Core Processor × 1. 32 个单元完成重排、归约和反向传播，输入梯度和为 320，回退 0 次。 |
| NVIDIA / CUDA | 通过 | NVIDIA GeForce RTX 4090 × 1. 将 NumPy 转换后的输入移至 CUDA。32 个单元完成重排、归约和反向传播，输入梯度和为 320，回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient 执行完全部 32 个单元。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:cpu`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:cuda`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:2-einops-for-deep-learning:ascend`。

<a id="3-einmix-layer"></a>

## einmix 层

上游示例: [`docs_src/3-einmix-layer.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 部分验证 | AMD EPYC 7763 64-Core Processor × 1. 原版 8 个定义单元执行完毕。另行调用第二个 TokenMixer 时，轴名为 `hid`，两处传参为 `hidden`，Jittor 与原生 PyTorch 均报 EinopsError。 仅在内存中修正这两处关键字后，8 个层的输出与输入、参数梯度全部通过原生对拍（54 项，最大绝对差 1.19e-07，回退 0 次）。 |
| NVIDIA / CUDA | 部分验证 | NVIDIA GeForce RTX 4090 × 1. 原版 8 个定义单元执行完毕。另行调用第二个 TokenMixer 时，轴名为 `hid`，两处传参为 `hidden`，Jittor 与原生 PyTorch 均报 EinopsError。 仅在内存中修正这两处关键字后，8 个层的输出与输入、参数梯度全部通过原生对拍（54 项，最大绝对差 1.19e-07，回退 0 次）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient 执行完全部 8 个单元。仅覆盖层定义，未另行调用 TokenMixer 或验证梯度。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:3-einmix-layer:cpu`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:3-einmix-layer:cuda`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:3-einmix-layer:ascend`。

<a id="4-pack-and-unpack"></a>

## 打包与解包

上游示例: [`docs_src/4-pack-and-unpack.ipynb`](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | AMD EPYC 7763 64-Core Processor × 1. 17 个单元执行完毕，两种实现返回的 7 对张量逐项一致，回退 0 次。 |
| NVIDIA / CUDA | 通过 | NVIDIA GeForce RTX 4090 × 1. 将检测输入移至 CUDA。17 个单元执行完毕，两种实现返回的 7 对张量逐项一致，回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 · Jittor `f0e8625527aa` · nbclient 执行完全部 17 个单元。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:cpu`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:cuda`。

运行记录见 [support/results.json](../support/results.json) 中的 `example:4-pack-and-unpack:ascend`。
