# 安装与使用

[English](quickstart.en.md) · [文档目录](index.md)

从仓库根目录开始。以下命令使用验证时的 Python 3.11。请将原生 PyTorch 装在另一环境，避免两个包同时提供 `torch`。

```bash
python3.11 -m venv "$HOME/.venvs/jittor-einops"
source "$HOME/.venvs/jittor-einops/bin/activate"
python -m pip install .
export JITTOR_TORCH_SHIM=1 JITTOR_TORCH_ALLOW_STUB=0
JITTOR_DEVICE=cpu python examples/minimal.py
```

[安装依赖](../pyproject.toml)固定为 einops 0.8.2，以及来自同一 [Jittor master 提交](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59)（`5683a577147d`）的 Jittor 2.0.0 和 jittor-compat 2.0.0。启动 Python 前设置上述环境变量，让 `import torch` 使用 Jittor 前端并禁用空实现。新开终端后需重新激活环境并执行 `export`。

## 在 CUDA 上运行

在同一环境中安装固定提交的 CUDA 12.8 依赖，在已分配的 GPU 上执行示例。

```bash
python -m pip install 'jittor[cu128] @ https://codeload.github.com/Jittor/jittor/tar.gz/5683a577147dfe23ddb0fe9a6a414d165d97fb59'
JITTOR_DEVICE=cuda python examples/minimal.py
```

## 核对输出

[最小示例](../examples/minimal.py)禁止后端回退，检查输出形状和设备，并逐行打印设备类型、形状和元素和。[CPU 和 CUDA 记录](../support/results.json)中的 `minimal` 给出了相同的三项求和。

| 操作 | 形状 | 元素和 |
|---|---|---:|
| `rearrange` | `(2, 20, 3)` | 7140 |
| `reduce`（均值） | `(2, 3)` | 357 |
| `repeat` | `(2, 3, 4, 5, 2)` | 14280 |

运行[官方教程](upstream-guide.md)前，请查看[验证范围](validation.md)。
