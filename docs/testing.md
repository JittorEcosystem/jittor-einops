# 测试与验证

## 主机契约

主机检查涵盖版本、任务、快照、证据和打包。设备结论见[验证记录](validation.md)。

```bash
python -m pip install pytest==7.4.4 build
python tools/run_host_tests.py
python tools/support_matrix.py --check
python -m build
python tools/check_package.py
```

## 官方测试

按[上游指南](upstream-guide.md)准备源码。在[独立环境](quickstart.md)运行以下命令。GPU 复测时在计算节点将 `JITTOR_DEVICE` 改为 `cuda`。快照和完整套件包含相同测试，分别报告。保留每条命令的退出状态，遇到已知失败仍应单独执行其余命令。

```bash
export JITTOR_DEVICE=cpu JITTOR_TORCH_SHIM=1
python tools/run_upstream_tests.py --suite smoke --evidence "$STATE/$JITTOR_DEVICE-smoke.json"
python tools/run_upstream_tests.py --suite einsum --evidence "$STATE/$JITTOR_DEVICE-einsum.json"
export EINOPS_TEST_BACKENDS=numpy,torch
export EINOPS_AUDIT="$STATE/$JITTOR_DEVICE-broad.audit.json"
export PYTHONPATH="$PWD/tools:$STATE/einops"
(cd "$STATE/einops" && python -m pytest -p no:cacheprovider -p device_checks -rs einops/tests)
unset PYTHONPATH
```

`device_checks` 在 pytest 进程中选择默认设备，把 Torch 后端从 NumPy 创建的输入移至指定设备并保留叶子梯度，核验导出张量的设备并禁止后端回退。原始断言不变。快照中的动态形状测试和完整套件另两项编译测试要求 `fullgraph=True`。Jittor 明确拒绝这一选项，测试会以非零状态退出。

## 教程

安装 `nbclient`、`ipykernel` 和 Pillow，按[上游指南](upstream-guide.md)执行四本教程。CUDA 复测只在内存中放置第 2 本的 `torch.from_numpy(x)` 和第 4 本的 `model_output`，并检查梯度及两套输出的设备。第 1 本只用 NumPy。第 3 本只定义层，实例化和反向传播另测。
