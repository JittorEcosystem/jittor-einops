# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`0a23c2410cf3571e15200466b4caf4019f90d8cf`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 安装上游 `einops` 到这个提交：`https://github.com/arogozhnikov/einops` @ `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d`；
3. 用官方 API 原样使用，先跑 `examples/` 里的最小示例；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：纯 Python、零依赖，却几乎无处不在；是最便宜的 compat 金丝雀（rearrange/reduce/repeat 的形状与步幅语义）。

本 checkout 尚未做过设备验证，命令以上游文档为准。
