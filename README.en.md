# Jittor einops

[中文](README.md) · [Documentation](docs/index.en.md)

Use the official **einops** API through the **Jittor + jittor-compat** Torch frontend
within the documented scope. This repository maintains the version pins and validation
records. Upstream code stays unchanged.

## Versions and status

| Component | Pinned version |
|---|---|
| einops runtime | 0.8.2 |
| Test and tutorial source | `1f2268c5` (0.9.0) |
| Jittor core | 2.0.0 / `5683a577147d` |
| jittor-compat | 2.0.0 / `5683a577147d` |
| This adapter | 2.0.0.dev1 (development) |

The [support matrix](docs/support.en.md) covers four official notebooks and upstream unit tests.
On the pinned Jittor master commit, unit tests are **partially verified** on both CPU and CUDA.
ROCm is outside scope. On Ascend 910B3, all 21 `smoke` nodes and four official notebooks
**passed** on Jittor `f0e8625527aa`. No Ascend 910B was available to retest `5683a577147d`.
See [validation](docs/validation.en.md)
for the `torch.compile(fullgraph=True)` limitation and the TokenMixer axis mismatch.

## Getting started

1. Follow the [quickstart](docs/quickstart.en.md) to isolate the environment, enable the Jittor Torch frontend and run the minimal example.
2. Use the [upstream guide](docs/upstream-guide.en.md) to check out the tutorials. The runtime and tutorial source versions differ as shown above.
3. [Reproduce the tests](docs/testing.en.md) or review the [performance and numerical checks](docs/benchmarks.en.md).

## Documentation

| I want to | Entry |
|---|---|
| install and run the minimal example | [Quickstart](docs/quickstart.en.md) |
| check whether a feature or chip is supported | [Feature and hardware support](docs/support.en.md) |
| inspect configurations and run evidence | [Validation](docs/validation.en.md) |
| run tests and check acceptance criteria | [Testing and acceptance](docs/testing.en.md) |
| compare latency and estimated throughput | [Performance and numerical checks](docs/benchmarks.en.md) |
| upgrade this adapter or create one for another library | [Development and maintenance](docs/development.en.md) |

## Layout

```text
jittor_einops/        version pins and runtime checks
upstream/             source lock, example inventory and official test snapshot
tests/                adapter tests
examples/             the repository's minimal integration example
support/              the support declaration, task map and validation records
tools/                tests, support-page rendering, packaging check
docs/                 user and maintainer documentation
```

Run official examples in the upstream checkout. See [development](docs/development.en.md)
for where to submit general compute and shared Torch semantics fixes.

[License](LICENSE.txt) · [Official einops](https://github.com/arogozhnikov/einops)
