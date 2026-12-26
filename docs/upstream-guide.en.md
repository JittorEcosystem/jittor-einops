# Upstream sources and runtime

[中文](upstream-guide.md) · [Documentation](index.en.md)

The runtime requires `einops==0.8.2`. The upstream [v0.8.2 tag](https://github.com/arogozhnikov/einops/tree/v0.8.2) points to `8e911db7`. The [test and tutorial revision](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d) in the lock reports 0.9.0. Both pins are preserved. The commands below create a temporary working directory outside the repository. Keep the same shell for the tests so `STATE` stays set.

```bash
export STATE="$(mktemp -d)"
git clone https://github.com/arogozhnikov/einops.git "$STATE/einops"
git -C "$STATE/einops" checkout --detach 1f2268c55a25e1d422680a2f22a4c71f4faa7f3d
```

`upstream/lock.json` records the source, notebook inventory and snapshot hashes. `support/tasks.json` pairs each tutorial with its Chinese and English titles. `upstream/snapshot/` contains the selected tests and license verbatim. `support/upstream-suites.json` selects files for the [test runner](testing.en.md).

Open the notebooks under `$STATE/einops/docs_src/` and run each in a fresh kernel with the resolved `$STATE/einops/docs/` directory as its working directory for the image assets and display utilities. Keep the source root off the import path when testing the installed 0.8.2 runtime.
