# 安装与使用

在独立的 Python 3.11 环境中从仓库根目录安装。使用 Jittor 的 Torch 前端时，将原生 PyTorch 放在另一环境。安装会固定 einops 0.8.2 及同一提交的 Jittor 和 jittor-compat。

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
JITTOR_DEVICE=cpu python examples/minimal.py
```

在已分配的 CUDA 设备上可安装 CUDA 12.8 依赖并重跑示例。

```bash
python -m pip install 'jittor[cu128] @ https://codeload.github.com/Jittor/jittor/tar.gz/5683a577147dfe23ddb0fe9a6a414d165d97fb59'
JITTOR_DEVICE=cuda python examples/minimal.py
```

示例检查重排、均值和重复操作的形状与设备，输出和依次为 7140、357、14280。运行[官方教程](upstream-guide.md)前先阅读[验证范围](validation.md)。
