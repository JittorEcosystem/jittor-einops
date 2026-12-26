# Jittor einops

[中文](README.md) · [Documentation](docs/index.en.md)

A **Jittor + jittor-compat** integration for the pinned **einops**. After installing
and enabling the Jittor front end, keep using the official API within the declared
support boundary; this repository owns the integration boundary and the evidence, and
modifies no upstream code.

## Versions and status

| Component | Pinned version |
|---|---|
| einops | 0.8.2 |
| Test and tutorial source | `1f2268c5` (0.9.0) |
| Jittor core | 2.0.0 / `5683a577147d` |
| jittor-compat | 2.0.0 / `5683a577147d` |
| This adapter | 2.0.0.dev1 (development) |

The [support matrix](docs/support.en.md) covers four official notebooks and two
selected test suites. See [validation](docs/validation.en.md) for device placement,
the unsupported `torch.compile(fullgraph=True)` option and the TokenMixer axis typo.
Ascend evidence is historical. The 15 host checks cover the integration contracts.

## Getting started

1. Build a standalone Jittor environment and enable compat as in [Quickstart](docs/quickstart.en.md).
2. Run the official examples in an upstream checkout at the pinned commit `1f2268c5`;
   the task list and links are on the [support page](docs/support.en.md).
3. Once the boundary is clear, measure the common tasks as in [Benchmarks](docs/benchmarks.en.md).

## Documentation

| I want to | Entry |
|---|---|
| install and run it once | [Quickstart](docs/quickstart.en.md) |
| check whether a feature or chip is supported | [Support](docs/support.en.md) |
| see the selected configuration and its evidence | [Validation](docs/validation.en.md) |
| run the tests and see the current acceptance | [Testing](docs/testing.en.md) |
| compare latency and throughput | [Benchmarks](docs/benchmarks.en.md) |
| upgrade the adapter or create another library's | [Development](docs/development.en.md) |

## Layout

```text
jittor_einops/   the einops adapter code and the pin
upstream/             the pinned source, example inventory, official test snapshot and selections
tests/                adapter tests
examples/             the repository's minimal integration example
support/              the support declaration, task map and current evidence
tools/                tests, support-page rendering, packaging check
docs/                 user and maintainer documentation
```

Tasks point at official upstream examples; no example code is copied into this
repository. The integration code and its tests stay here. Every downstream project
keeps its own repository; general compute fixes go back to Jittor and Torch semantics
go back to compat.

[License](LICENSE.txt) · [Official einops](https://github.com/arogozhnikov/einops)
