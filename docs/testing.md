# 测试与验收

[English](testing.en.md) · [文档目录](index.md)

## 主机检查

在仓库根目录执行。当前[主机记录](../support/results.json)为 20 项通过、0 项跳过。设备结论来自单独的[验证记录](validation.md#unit-tests)。

```bash
python -m pip install pytest==7.4.4 build setuptools wheel
python tools/upstream_inventory.py
python tools/support_matrix.py --check
python tools/run_host_tests.py
python -m build
python tools/check_package.py
```

`run_host_tests.py` 运行整个 `tests/`。可用 `python -m pytest -q tests/test_evidence.py` 单独检查历史记录的出处、过期提交、设备不符、回退、缺失输出和套件通过条件。打包检查独立执行，默认读取 `dist/` 下的 wheel 和源码包。

## CPU 与 CUDA 复测

切换到[安装与使用](quickstart.md)中的 Jittor 环境，按[上游指南](upstream-guide.md)设置仓库外的 `STATE` 并检出源码。以下命令从本仓根目录运行。每次使用一个设备，复测 GPU 时将 `JITTOR_DEVICE=cpu` 改为 `JITTOR_DEVICE=cuda`。逐条运行并保留退出码，已知失败后继续执行其余命令。

### 选定测试快照 · 运行包 0.8.2

```bash
python -m pip install pytest==7.4.4 numpy==1.26.4
export JITTOR_DEVICE=cpu JITTOR_TORCH_SHIM=1 JITTOR_TORCH_ALLOW_STUB=0
env -u PYTHONPATH python tools/run_upstream_tests.py --suite smoke --device "$JITTOR_DEVICE" --evidence "$STATE/$JITTOR_DEVICE-smoke.json"
env -u PYTHONPATH python tools/run_upstream_tests.py --suite einsum --device "$JITTOR_DEVICE" --evidence "$STATE/$JITTOR_DEVICE-einsum.json"
```

[快照入口](../tools/run_upstream_tests.py)核对安装版本和硬件型号，选择 `numpy,torch` 后端并加载设备检查插件。每个套件在 `$STATE` 下生成结果 JSON、`.audit.json` 和 `.json.junit.xml`。框架提交字段来自仓库配置，复测前还需确认安装来源与固定提交一致。

### 完整套件 · 源码 0.9.0

只在子 shell 中将上游源码加入导入路径。完整套件包含快照中的测试，两组计数不可相加。

```bash
(
  export EINOPS_TEST_BACKENDS=numpy,torch
  export EINOPS_AUDIT="$STATE/$JITTOR_DEVICE-broad.audit.json"
  export PYTHONPATH="$PWD/tools:$STATE/einops"
  cd "$STATE/einops" && python -m pytest -p no:cacheprovider -p device_checks -rs \
    --junitxml="$STATE/$JITTOR_DEVICE-broad.xml" einops/tests
)
```

[设备检查插件](../tools/device_checks.py)设置默认设备，将来自 NumPy 的 Torch 输入放到目标设备并保留叶子梯度，核对导出设备，禁止后端回退。CUDA 下还会关闭 TF32。检查审计文件中的 `einops` 和 `device`，确认 `inputs`、`outputs` 均非零且 `fallback_attempts` 为零。纯 NumPy 和解析测试不计入设备覆盖。

## Ascend 验证范围

[Ascend 910B3 的记录](validation.md#unit-tests)来自 Jittor `f0e8625527aa`。`smoke` 通过 21/21，四本官方教程均由 nbclient 执行完毕。第 1 本只用 NumPy，第 3 本只定义层。记录未包含下述 CPU 和 CUDA 复测中的设备审计和额外梯度对照。

## CPU 与 CUDA 当前验收

[CPU 与 CUDA 的记录](validation.md#unit-tests)在每个设备上均为下表所列结果。

| 范围 | 采集 | 通过 | 失败 | 跳过 |
|---|---:|---:|---:|---:|
| `smoke` | 21 | 20 | 1 | 0 |
| `einsum` | 4 | 4 | 0 | 0 |
| 完整套件 | 70 | 58 | 3 | 9 |

选定套件必须有执行节点、退出码为零、无失败、错误和跳过，排除项须说明原因。`smoke` 的动态形状测试和完整套件另两项编译测试都要求 Jittor 尚未支持的 `torch.compile(fullgraph=True)`。因此 `smoke` 和完整套件的退出码均非零，单测状态为**部分验证**。对照验证页的失败节点和跳过原因排查差异。

## 官方教程

用 `python -m pip install nbclient ipykernel Pillow` 安装依赖，按[上游指南](upstream-guide.md)逐本执行。第 1 本只用 NumPy。CUDA 复测时，仅在内存中将第 2 本的 `torch.from_numpy(x)` 和第 4 本的 `model_output` 移至 CUDA。核对输入梯度和为 320、两种实现的 7 对输出一致，并检查梯度和输出的设备。

第 3 本只定义层。另行实例化第二个 TokenMixer 时，`hidden` 与轴名 `hid` 不符，在 Jittor 和原生 PyTorch 上均报错。仅在内存中改正两处关键字后的[输出与梯度对照](validation.md#3-einmix-layer)单独记录，原教程在 CPU 和 CUDA 上仍为部分验证。
