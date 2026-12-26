# 上游源码与运行包

[English](upstream-guide.en.md) · [文档目录](index.md)

运行包固定为 `einops==0.8.2`。上游 [v0.8.2 标签](https://github.com/arogozhnikov/einops/tree/v0.8.2) 指向 `8e911db7`。锁文件中的[测试与教程提交](https://github.com/arogozhnikov/einops/tree/1f2268c55a25e1d422680a2f22a4c71f4faa7f3d) 自报 0.9.0。两项固定值各自保留。以下命令在仓库外创建临时工作目录。请在同一终端继续测试，以保留 `STATE`。

```bash
export STATE="$(mktemp -d)"
git clone https://github.com/arogozhnikov/einops.git "$STATE/einops"
git -C "$STATE/einops" checkout --detach 1f2268c55a25e1d422680a2f22a4c71f4faa7f3d
```

`upstream/lock.json` 记录源码、教程清单和快照哈希。`support/tasks.json` 为每本教程提供中英文标题。`upstream/snapshot/` 保留选定测试和许可证的原文。`support/upstream-suites.json` 指定由[测试入口](testing.md)运行的文件。

从 `$STATE/einops/docs_src/` 打开 notebook，工作目录设为软链接实际指向的 `$STATE/einops/docs/`，以便读取上游图像和显示工具。用独立内核运行各教程，避免上游源码目录遮蔽已安装的 0.8.2。
