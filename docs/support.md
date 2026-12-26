# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。

运行包为 einops v0.8.2，官方测试和教程来自[源码 0.9.0](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d)。当前固定版本为 [Jittor 2.0.0](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59)（`5683a577147d`）。沿用的通过记录标明了实测提交。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 项目 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [上游单测](testing.md) | [部分验证](validation.md#unit-tests)<br>25 个选定测试节点 | [部分验证](validation.md#unit-tests)<br>25 个选定测试节点 | [未验证](validation.md#unit-tests) | [通过](validation.md#unit-tests)<br>21 个选定测试节点<br>Jittor `f0e8625527aa` |
| [einops 基础](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/1-einops-basics.ipynb) | [通过](validation.md#1-einops-basics)<br>官方示例记录 | [不适用](validation.md#1-einops-basics) | [不适用](validation.md#1-einops-basics) | [通过](validation.md#1-einops-basics)<br>Jittor `f0e8625527aa` |
| [深度学习的 einops 用法](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/2-einops-for-deep-learning.ipynb) | [通过](validation.md#2-einops-for-deep-learning)<br>官方示例记录 | [通过](validation.md#2-einops-for-deep-learning)<br>官方示例记录 | [不适用](validation.md#2-einops-for-deep-learning) | [通过](validation.md#2-einops-for-deep-learning)<br>Jittor `f0e8625527aa` |
| [einmix 层](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/3-einmix-layer.ipynb) | [部分验证](validation.md#3-einmix-layer)<br>官方示例记录 | [部分验证](validation.md#3-einmix-layer)<br>官方示例记录 | [不适用](validation.md#3-einmix-layer) | [通过](validation.md#3-einmix-layer)<br>Jittor `f0e8625527aa` |
| [打包与解包](https://github.com/arogozhnikov/einops/blob/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d/docs_src/4-pack-and-unpack.ipynb) | [通过](validation.md#4-pack-and-unpack)<br>官方示例记录 | [通过](validation.md#4-pack-and-unpack)<br>官方示例记录 | [不适用](validation.md#4-pack-and-unpack) | [通过](validation.md#4-pack-and-unpack)<br>Jittor `f0e8625527aa` |

通过指记录中的选定范围已通过。部分验证表示只覆盖了部分范围。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。
