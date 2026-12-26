"""Place upstream Torch fixtures on the requested device and audit the results."""

import json
import os
from pathlib import Path

import einops
from einops._backends import TorchBackend
import jittor as jt
from jittor._runtime.fallback import forbid_backend_fallbacks
import torch


def pytest_sessionstart(session):
    device = os.environ["JITTOR_DEVICE"]
    torch.set_default_device(device)
    if device == "cuda":
        jt.flags.cuda_allow_tf32 = jt.flags.cuda_allow_cudnn_tf32 = 0
    session.guard = forbid_backend_fallbacks()
    session.guard.__enter__()
    session.audit = {"einops": einops.__version__, "device": device, "inputs": 0, "outputs": 0}
    session.before = jt.core.backend_fallback_count()
    session.from_numpy = TorchBackend.from_numpy
    session.to_numpy = TorchBackend.to_numpy

    def place(backend, array):
        value = session.from_numpy(backend, array)
        # NumPy imports ignore the default device. Retain leaf semantics for backward.
        if device == "cuda":
            value = value.to(device).detach().requires_grad_(value.requires_grad)
        assert value.device.type == device
        session.audit["inputs"] += 1
        return value

    def check(backend, value):
        assert value.device.type == device
        session.audit["outputs"] += 1
        return session.to_numpy(backend, value)

    TorchBackend.from_numpy = place
    TorchBackend.to_numpy = check


def pytest_sessionfinish(session, exitstatus):
    TorchBackend.from_numpy = session.from_numpy
    TorchBackend.to_numpy = session.to_numpy
    jt.sync_all(True)
    session.audit["fallback_attempts"] = jt.core.backend_fallback_count() - session.before
    session.guard.__exit__(None, None, None)
    if not session.audit["inputs"] or not session.audit["outputs"]:
        raise RuntimeError("No Torch fixture round trip was observed")
    Path(os.environ["EINOPS_AUDIT"]).write_text(json.dumps(session.audit) + "\n")
