# Quickstart

[中文](quickstart.md) · [Documentation](index.en.md)

Start at the repository root. These commands use Python 3.11 as in the verification run. Keep native PyTorch in a separate environment to avoid installing two providers of `torch`.

```bash
python3.11 -m venv "$HOME/.venvs/jittor-einops"
source "$HOME/.venvs/jittor-einops/bin/activate"
python -m pip install .
export JITTOR_TORCH_SHIM=1 JITTOR_TORCH_ALLOW_STUB=0
JITTOR_DEVICE=cpu python examples/minimal.py
```

The [package dependencies](../pyproject.toml) pin einops 0.8.2 and both Jittor 2.0.0 and jittor-compat 2.0.0 from the same [Jittor master commit](https://github.com/Jittor/jittor/tree/5683a577147dfe23ddb0fe9a6a414d165d97fb59) (`5683a577147d`). Set the variables before starting Python so `import torch` uses the Jittor frontend with stubs disabled. In a new shell, reactivate the environment and repeat the `export` command.

## Run on CUDA

Install the CUDA 12.8 dependencies from the pinned commit in the same environment and run the example on an allocated GPU.

```bash
python -m pip install 'jittor[cu128] @ https://codeload.github.com/Jittor/jittor/tar.gz/5683a577147dfe23ddb0fe9a6a414d165d97fb59'
JITTOR_DEVICE=cuda python examples/minimal.py
```

## Check the output

The [minimal example](../examples/minimal.py) forbids backend fallbacks, checks shapes and placement, then prints the device type, shape and sum for each result. The `minimal` entries in the [CPU and CUDA records](../support/results.json) report the same three sums.

| Operation | Shape | Sum |
|---|---|---:|
| `rearrange` | `(2, 20, 3)` | 7140 |
| `reduce` (mean) | `(2, 3)` | 357 |
| `repeat` | `(2, 3, 4, 5, 2)` | 14280 |

Review the [validation scope](validation.en.md) before running the [official tutorials](upstream-guide.en.md).
