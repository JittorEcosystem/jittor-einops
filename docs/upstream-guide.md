# 上游指南

上游仓：https://github.com/arogozhnikov/einops @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`（v0.8.2）。

- 官方测试位于上游 checkout 内（`tests/` 或 `test/`），按上游 README 的方式运行；
- 本仓不内置上游快照：`upstream/lock.json` 固定来源，`support/upstream-suites.json`
  记录可执行的选择，理由见 `upstream/README.md`；
- 任何失败都在本仓的记录里标成上游问题，不在本仓绕过。
