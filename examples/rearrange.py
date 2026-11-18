"""Exercise the einops rearrangement surface on Jittor tensors."""
import jittor as jt
from einops import rearrange, reduce, repeat

x = jt.randn((2, 3, 4, 5))
print(tuple(rearrange(x, "b c h w -> b (h w) c").shape))
print(tuple(reduce(x, "b c h w -> b c", "mean").shape))
print(tuple(repeat(x, "b c h w -> b c h w r", r=2).shape))
