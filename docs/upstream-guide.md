# 上游指南

上游仓：https://github.com/arogozhnikov/einops @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`（v0.8.2）。

- 官方示例与测试都在上游 checkout 内，按上游 README 的方式运行；本仓不复制示例代码；
- `upstream/lock.json` 固定来源并记录示例清单（路径、类型与入口），
  `support/tasks.json` 就是这份清单的任务视图；
- `support/upstream-suites.json` 记录选定的可执行测试（当前为空，尚未登记运行）；
- 任何失败都在本仓的记录里标成上游问题，不在本仓绕过。
