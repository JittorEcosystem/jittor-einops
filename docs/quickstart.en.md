# Quickstart

1. Install Jittor `2.0.2` (`0a23c2410cf3571e15200466b4caf4019f90d8cf`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Install upstream `einops` at `https://github.com/arogozhnikov/einops` @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`;
3. Keep using the official API; start from the minimal examples under `examples/`;
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: Pure Python and dependency-free yet nearly everywhere: the cheapest compat canary for rearrange/reduce/repeat shape and stride semantics.

This checkout has not been validated on a device; commands follow the upstream
documentation.
