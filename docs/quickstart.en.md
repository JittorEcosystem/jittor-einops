# Quickstart

Install from the repository root in a separate Python 3.11 environment. Keep native PyTorch in its own environment. Installation pins einops 0.8.2 and matching Jittor and jittor-compat revisions.

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
JITTOR_DEVICE=cpu python examples/minimal.py
```

On an allocated CUDA device, install the CUDA 12.8 dependencies and rerun the example.

```bash
python -m pip install 'jittor[cu128] @ https://codeload.github.com/Jittor/jittor/tar.gz/5683a577147dfe23ddb0fe9a6a414d165d97fb59'
JITTOR_DEVICE=cuda python examples/minimal.py
```

The example checks shapes and placement for rearrangement, mean reduction and repetition. The sums are 7140, 357 and 14280. Review the [validation scope](validation.en.md) before running the [official tutorials](upstream-guide.en.md).
