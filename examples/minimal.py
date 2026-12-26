"""Run the three integration operations through the Jittor Torch frontend."""

import os

import torch
from einops import rearrange, reduce, repeat
from jittor._runtime.fallback import forbid_backend_fallbacks

device = os.environ.get("JITTOR_DEVICE", "cpu")
with forbid_backend_fallbacks():
    x = torch.arange(120, dtype=torch.float32, device=device).reshape(2, 3, 4, 5)
    results = (
        rearrange(x, "b c h w -> b (h w) c"),
        reduce(x, "b c h w -> b c", "mean"),
        repeat(x, "b c h w -> b c h w r", r=2),
    )
    for result, shape in zip(results, [(2, 20, 3), (2, 3), (2, 3, 4, 5, 2)], strict=True):
        assert tuple(result.shape) == shape and result.device.type == device
        print(device, shape, result.sum().item())
