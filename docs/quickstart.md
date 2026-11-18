# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`8fc18f076ab0066c0e9bf980a43b5c397eb1d413`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 在 `https://github.com/arogozhnikov/einops` 按固定提交 `1f2268c55a25e1d422680a2f22a4c71f4faa7f3d` 取上游 checkout；
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：纯 Python、零依赖，却几乎无处不在；是最便宜的 compat 金丝雀（rearrange/reduce/repeat 的形状与步幅语义）。

本 checkout 尚未做过设备验证，命令以上游文档为准。
