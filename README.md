# Jittor einops

[English](README.en.md) · [使用文档](docs/index.md)

为固定版本的 **einops** 提供 **Jittor + jittor-compat** 集成。安装并启用 Jittor 前端后，
可在声明的范围内使用官方 API。本仓维护版本约束和验证记录，上游代码保持原样。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| einops 运行包 | 0.8.2 |
| 测试与教程源码 | `1f2268c5` (0.9.0) |
| Jittor core | 2.0.0 / `5683a577147d` |
| jittor-compat | 2.0.0 / `5683a577147d` |
| 本适配器 | 2.0.0.dev1（开发版） |

[支持表](docs/support.md)列出四本官方教程和上游单测。在当前固定的 Jittor master 提交上，
CPU 和 CUDA 的上游单测均为**部分验证**。ROCm 不在范围内。
Ascend 910B3 的 21 个 `smoke` 节点和四本官方教程在 Jittor `f0e8625527aa` 上均**通过**。
当前集群没有 Ascend 910B，尚未在 `5683a577147d` 上复测。
[验证记录](docs/validation.md)说明了 `torch.compile(fullgraph=True)` 限制和 TokenMixer 轴名问题。

## 开始使用

1. 按[安装与使用](docs/quickstart.md)建立独立环境，启用 Jittor 的 Torch 前端，运行最小示例。
2. 按[上游指南](docs/upstream-guide.md)检出教程源码。上表中的运行包和教程源码版本不同。
3. 对照[测试与验收](docs/testing.md)复测，或查看[性能与数值验证](docs/benchmarks.md)。

## 文档

| 我要做什么 | 入口 |
|---|---|
| 安装并尝试运行 | [安装与使用](docs/quickstart.md) |
| 查询某功能、某芯片是否支持 | [功能与芯片支持](docs/support.md) |
| 查看选定配置与执行证据 | [验证记录](docs/validation.md) |
| 运行测试、查看当前验收 | [测试与验收](docs/testing.md) |
| 比较延迟与估算吞吐 | [性能与数值验证](docs/benchmarks.md) |
| 升级适配或为其他库创建适配器 | [开发与维护](docs/development.md) |

## 仓库结构

```text
jittor_einops/        版本约束和运行环境检查
upstream/             源码锁、示例清单与官方测试快照
tests/                适配器自身测试
examples/             本仓最小接入示例（任务指向上游官方示例）
support/              支持声明、任务表与验证记录
tools/                测试、支持页生成、打包检查
docs/                 面向使用者与维护者的文档
```

官方示例在上游检出目录中运行。通用计算问题和 Torch 公共语义问题的提交方式见[开发与维护](docs/development.md)。

[许可证](LICENSE.txt) · [官方 einops](https://github.com/arogozhnikov/einops)
