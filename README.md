# OpenSTARLab（个人开发仓库）

[OpenSTARLab](https://github.com/open-starlab) 是名古屋大学藤井研究室开发的开源体育数据分析框架（论文：[arXiv:2502.02785](https://arxiv.org/abs/2502.02785)）。
这个仓库把它的 5 个核心包的**源码**放在 `packages/` 下，以可编辑模式（editable）安装，可以直接修改源码、在这里继续开发。

上游版本、commit 和许可证见 [UPSTREAM.md](UPSTREAM.md)。

## 目录结构

```
OpenSTARLab/
├── packages/            OpenSTARLab 源码（可直接修改）
│   ├── PreProcessing/   数据预处理：事件数据、跟踪数据 → 统一格式（UIED / SAR 等）
│   ├── Event/           事件预测模型（深度学习）
│   ├── RLearn/          强化学习
│   ├── spaceEval/       空间评价（热力图）
│   └── PhaseLearn/      比赛阶段（phase）学习
├── examples/            示例脚本
├── scripts/             环境搭建、下载样本数据
└── outputs/             运行结果（不提交到 git）
```

## 环境搭建（Windows）

**注意：必须用 Python 3.10。** PreProcessing 和 RLearn 固定了 `scipy==1.10.1`，它只支持 Python 3.8–3.11；RLearn 要求 3.10 以上。
脚本会用 [uv](https://docs.astral.sh/uv/) 自动下载 Python 3.10，不影响你电脑上其他版本的 Python。

在项目根目录（`C:\Users\27357\OpenSTARLab`）打开 PowerShell：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
# 有 NVIDIA 显卡、想用 GPU 训练的话：
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1 -Gpu
```

脚本会：安装 uv（如果没有）→ 创建 `.venv`（Python 3.10）→ 安装 PyTorch → 以可编辑模式安装 5 个包 → 运行安装检查。

之后每次使用前激活环境：

```powershell
.venv\Scripts\Activate.ps1
```

## 示例

| 脚本 | 内容 |
|---|---|
| `examples/00_check_install.py` | 检查 5 个包是否都能正常导入 |
| `examples/01_statsbomb_event_data.py` | 读取 StatsBomb 免费数据（2022 世界杯），转换成 UIED 格式，保存 CSV，画出双方动作起点分布图 |

```powershell
python examples\01_statsbomb_event_data.py
```

结果保存在 `outputs/`：原始事件 CSV、UIED 格式 CSV、动作分布图（PNG）。

## 样本数据

上游仓库里的样本数据和测试数据（合计约 380 MB）没有放进本仓库。需要时运行：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\fetch_sample_data.ps1
```

数据会下载到 `upstream_data/`（不提交到 git）。

## 已知问题

- `preprocessing.plot_row_soccer` 需要带 `home_side` 列的数据（来自跟踪数据），对纯 StatsBomb 事件数据会报 `KeyError: 'home_side'`。示例 01 改用自己写的 matplotlib 绘图。

## 参考

- 文档：https://openstarlab.readthedocs.io/
- 上游 GitHub：https://github.com/open-starlab
