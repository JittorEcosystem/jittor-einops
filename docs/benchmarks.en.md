# Performance and numerical checks

[中文](benchmarks.md) · [English](benchmarks.en.md)

Jittor and jittor-compat at `5683a577147d` were paired with native PyTorch `2.11.0+cu128` in a separate environment. Both used Python 3.11, einops 0.8.2 and FP32 with TF32 disabled. Runs were sequential within each Slurm allocation. Jittor forbade backend fallbacks and recorded zero attempts.

Each iteration cleared gradients, ran forward and backward with fixed upstream gradients, and synchronized. Times are median wall-clock microseconds over 101 samples after 20 warmups. Cold compilation, input preparation and host readback were excluded. The ratio is Jittor time divided by the faster PyTorch time. Values above 1 indicate slower Jittor execution.

## AMD EPYC 7763 × 1

| Operation | Jittor | PyTorch eager | torch.compile | Time ratio |
|---|---:|---:|---:|---:|
| rearrange | 2598.636 | 162.929 | 251.016 | 15.95× |
| reduce | 511.179 | 160.494 | 219.135 | 3.19× |
| repeat | 393.326 | 153.170 | 219.577 | 2.57× |
| einsum | 639.833 | 495.399 | 597.312 | 1.29× |
| pack + unpack | 1028.830 | 266.565 | 381.593 | 3.86× |
| EinMix | 902.921 | 687.593 | 616.288 | 1.47× |

Against eager, L2 passed 16/17 comparisons with a maximum absolute difference of 9.54e-06. L3 passed 33/33 with a maximum difference of 1.49e-08.

Against torch.compile, L2 passed 17/17 comparisons with a maximum absolute difference of 8.94e-07. L3 passed 33/33 with a maximum difference of 2.98e-08.

One of the 96 EinMix bias gradients exceeded tolerance against eager. Jittor and compiled PyTorch produced bitwise identical bias gradients. Summing the 1024 rows of upstream gradients in FP64 gave a reference within tolerance of all three results.

## NVIDIA GeForce RTX 4090 × 1

| Operation | Jittor | PyTorch eager | torch.compile | Time ratio |
|---|---:|---:|---:|---:|
| rearrange | 405.827 | 88.637 | 151.546 | 4.58× |
| reduce | 218.533 | 102.815 | 241.306 | 2.13× |
| repeat | 349.892 | 130.207 | 248.700 | 2.69× |
| einsum | 410.295 | 218.573 | 319.655 | 1.88× |
| pack + unpack | 731.723 | 236.487 | 377.393 | 3.09× |
| EinMix | 658.855 | 318.722 | 395.248 | 2.07× |

Against eager, L2 passed 17/17 comparisons with a maximum absolute difference of 1.91e-06. L3 passed 33/33 with a maximum difference of 1.49e-08.

Against torch.compile, L2 passed 17/17 comparisons with a maximum absolute difference of 2.86e-06. L3 passed 33/33 with a maximum difference of 1.49e-08.

## Workloads

L2 compares outputs and input and parameter gradients. Inputs, parameters and upstream gradients use NumPy `default_rng(4027 + i)`, with zero-based indices in table order. Standard normal samples are multiplied by 0.125 and cast to FP32. Starting arrays must be bitwise identical. Checks cover finiteness, shape, dtype and elementwise agreement with `atol=1e-6, rtol=1e-5`. Native compilation uses `torch.compile(fullgraph=True, dynamic=False)`.

- `rearrange` / `reduce` — `[8,64,32,32]`, `b c h w -> b (h w) c` / `b c h w -> b c` (mean).
- `repeat` — `[8,128,128]`, `b t c -> b (t r) c`, `r=4`.
- `einsum` / `EinMix` — `[8,128,128]` × `[128,96]`, `b t c, c d -> b t d`. EinMix also adds a bias.
- `pack` / `unpack` — `[8,128,128]` + `[8,8,16,128]`, `b * c`.

L3 uses seed 4033. A batch of `[8,3,32,32]` images is split into 4×4 patches. EinMix (48→32), GELU, a token mean and a linear layer (32→8) precede mean squared error. Three SGD steps use a learning rate of 0.05. Each step compares predictions, loss, input gradients, four parameter gradients and four updated parameters.

The microbenchmarks are separate from [official notebook validation](validation.en.md).
