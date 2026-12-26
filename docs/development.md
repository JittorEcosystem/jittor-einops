# 开发与维护

[English](development.en.md) · [文档目录](index.md)

## 升级适配

1. 同步 `origin/main`，保留本地改动，记录 `git rev-parse HEAD`，从同步后的基线建分支。运行 `python tools/upstream_inventory.py` 查看当前提交、所需框架能力和示例清单。
2. 同步修改 [compatibility.json](../compatibility.json)、[jittor_einops/pins.py](../jittor_einops/pins.py) 和 [upstream/lock.json](../upstream/lock.json)。核对框架版本、完整提交、分支与所需能力。同步检查 [pyproject.toml](../pyproject.toml) 的 einops 版本和两条归档 URL，Jittor 与 jittor-compat 必须来自同一提交，后者使用 `#subdirectory=compat`。
3. 分别核对[运行包和源码](upstream-guide.md)。当前 `version` 为 `v0.8.2`，测试与教程提交 `1f2268c5` 的 `source_version` 为 `0.9.0`。对照上游原件检查 `upstream/snapshot/` 中的测试、许可证及其 SHA-256，保持快照原样。锁中的 `test_suites` 必须与 [套件选择](../support/upstream-suites.json) 一致。

## 新增官方任务

在锁的 `examples` 中登记上游路径及类型，在 [tasks.json](../support/tasks.json) 中以该路径为键添加中英文标题。在 [scope.json](../support/scope.json) 添加唯一 `id`，让 `example` 指向同一路径，分别声明 `cpu`、`cuda`、`rocm` 和 `ascend` 的状态。尚未验证的配置填 `unverified`，范围外的填 `not_applicable`。示例在上游检出目录执行。`examples/minimal.py` 只检查本仓集成。

## 复测与证据

- 按[测试与验收](testing.md)在固定版本上实跑。升级框架后若上游提交和验证范围不变，缺少复测本身不撤销已有的通过结论。保留实测提交、硬件和原始出处，明确区分历史记录和当前版本的结果。
- Ascend 的历史套件和教程保存在 `historical_ascend`。教程用 `historical: true` 和 `run_id` 关联。新套件记录优先，教程复测后去掉历史标记并按实测结果更新状态与说明，不能用旧记录掩盖失败。
- 审查 `tools/run_upstream_tests.py` 的 JSON、JUnit 和 [device_checks.py](../tools/device_checks.py) 的设备审计。核实两个提交、硬件型号、设备数量、输入输出、回退次数、失败节点和跳过原因。原始文件留在仓库外，提交前去除本地路径、设备编号和其他机器信息。
- 将审查后的选定套件用 `python tools/support_matrix.py --record-suite "$STATE/cpu-smoke.json" --device cpu` 导入。完整套件和最小示例分别记录在 [results.json](../support/results.json) 的 `broader_tests` 与 `minimal`，两者不走套件导入命令。
- 对于状态为 `unverified`、`partial` 或沿用历史通过记录的教程，若复测完整通过选定范围，可用 `python tools/support_matrix.py --record-example FILE --case ID --device DEVICE` 导入。该操作会将状态提升为 `bounded_pass`。只有部分覆盖时，保留 `partial`，在 `example_runs` 中记录实测结果，并在 `scope.json` 中用 `run_id` 关联，写明中英文限制。教程定义单元执行成功本身不能证明反向传播通过。

## 生成页面并提交 PR

按[主机检查](testing.md)安装工具。支持表与验证记录的两种语言版本都由脚本生成，勿手改。无参数运行 `support_matrix.py` 也会写入页面，只有 `--check` 用于只读比对。

```bash
python tools/support_matrix.py --update
python tools/support_matrix.py --check
python -m pytest -q tests/test_evidence.py
python tools/run_host_tests.py
python -m build
python tools/check_package.py
```

[证据测试](../tests/test_evidence.py)检查记录一致性。设备支持仍须有实测依据。检查 `git diff --check`，按明确路径暂存，在 PR 中列出基线、复现命令、实测范围和遗留失败。等待 CI 通过后合并。

## 跨仓修复与新适配

通用计算问题提交给 [Jittor](https://github.com/Jittor/jittor)，Torch 公共语义问题提交给同仓的 `compat/`，官方示例或算法问题提交给 [einops](https://github.com/arogozhnikov/einops)。上游 PR 附最小复现和对照结果，在适配 PR 中互链。依赖上游修复时，待其合并后固定包含修复的提交并重新验证。未合并补丁的结果单独记录。

为其他库建立独立仓库，替换包名、模块、依赖、锁和契约测试，按该库的许可证与官方来源建立自己的任务、测试选择和验证记录。从未验证状态开始，保留中英文文档和打包检查流程。
