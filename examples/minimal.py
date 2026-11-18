"""本仓最小接入示例：einops 的重排、规约与重复。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
import jittor as jt
from einops import rearrange, reduce, repeat

x = jt.randn((2, 3, 4, 5))
print(tuple(rearrange(x, "b c h w -> b (h w) c").shape))
print(tuple(reduce(x, "b c h w -> b c", "mean").shape))
print(tuple(repeat(x, "b c h w -> b c h w r", r=2).shape))
