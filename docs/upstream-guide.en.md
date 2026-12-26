# Upstream sources and runtime

The runtime requires `einops==0.8.2`. The upstream [v0.8.2 tag](https://github.com/arogozhnikov/einops/tree/v0.8.2) points to `8e911db7`. The [test and tutorial revision](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d) in the existing lock reports 0.9.0. Both pins are preserved. Set `STATE` to a working directory outside this repository.

```bash
git clone https://github.com/arogozhnikov/einops.git "$STATE/einops"
git -C "$STATE/einops" checkout --detach 1f2268c55a25e1d422680a2f22a4c71f4faa7f3d
```

`upstream/lock.json` records the source, notebook inventory and snapshot hashes. `support/tasks.json` pairs each tutorial with its Chinese and English titles. `upstream/snapshot/` contains the selected tests and license verbatim. `support/upstream-suites.json` selects files for the [test runner](testing.en.md).

Open the notebooks under `docs_src/` and run each in a fresh kernel with the resolved `docs/` directory as its working directory for the image assets and display utilities. Keep the source root off the import path when testing the installed 0.8.2 runtime.
