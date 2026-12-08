# OpenSTARLab 开发 TODO

> 目标：熟悉 OpenSTARLab → 掌握 PyTorch 和事件预测模型 → 把它扩展到**羽毛球** → 整理成果，联系藤井老师。
> 每完成一项，把 `[ ]` 改成 `[x]` 并提交（`git commit -m "TODO: ..."`），GitHub 上就能看到进度。
> 时间按"工作日每天 1 小时 + 周末 3–4 小时"估算。

---

## Phase 0：环境搭好（本周）

- [ ] 在项目根目录运行 `powershell -ExecutionPolicy Bypass -File scripts\setup.ps1`
- [ ] `00_check_install.py` 显示 5 个包都是 `[OK]`
- [ ] `git push -u origin main`，在 GitHub 上确认能看到代码
- [ ] VSCode：打开项目文件夹 → 安装 Python 扩展 → 解释器选 `.venv\Scripts\python.exe`
- [ ] 在 VSCode 里运行 `examples\01_statsbomb_event_data.py`，打开 `outputs\` 里的 CSV 和 PNG 看一遍
- [ ] （可选）`uv pip install --python .venv ipykernel`，以后用 Jupyter Notebook 做探索

## Phase 1：熟悉数据和框架（1–2 周）

- [ ] 读论文 [arXiv:2502.02785](https://arxiv.org/abs/2502.02785)，重点看：为什么要统一格式、UIED 和 SAR 是什么
- [ ] 弄懂 UIED 的 22 列分别是什么意思（`action`, `poss_id`, `delta_T`, `dist2goal`…），写到 `docs/notes_uied.md`
- [ ] 读 `packages/PreProcessing/preprocessing/sports/event_data/` 的代码结构：
      `event_class.py`（入口，按 data_provider 分发）→ `soccer/soccer_load_data.py`（读取）→ `soccer/soccer_processing.py`（转换）
- [ ] 改写示例 01：一次处理 2022 世界杯的多场比赛，合并成一个 DataFrame
- [ ] 做一个简单分析：每支球队的传球/带球/射门比例、射门位置分布
- [ ] 运行 `scripts\fetch_sample_data.ps1`，试一下跟踪数据（tracking）和 SAR 数据的样本
- [ ] 跑 `packages/spaceEval/example/` 里的足球或篮球例子，看空间评价热力图
- [ ] **第一个小贡献**：修复 `plot_row_soccer` 在纯事件数据（没有 `home_side` 列）上报错的问题
      → 在自己仓库里改好、写进 commit 说明 → 可以考虑给上游 open-starlab/PreProcessing 提 Issue 或 Pull Request

## Phase 2：PyTorch 基础（2–4 周）

- [ ] PyTorch 官方教程 "Learn the Basics"：Tensor、Dataset/DataLoader、模型、训练循环
- [ ] 自己写一个小模型：用 UIED 数据，根据前 N 个事件预测下一个事件的 `action`（分类问题）
- [ ] 学 RNN/LSTM 和 Transformer 的基本概念（时间序列模型）
- [ ] 学会用 TensorBoard 或 matplotlib 画训练曲线（loss、accuracy）

## Phase 3：跑通 Event 事件预测模型（2–3 周）

- [ ] 读 Event 包的 README 和文档的 Event Modeling 部分
- [ ] 用 UIED 数据训练 LEM 或 NMSTPP 模型（先用 CPU、少量比赛数据跑通）
- [ ] 对比 README 里的结果表（Action Acc、Time-MAE、X/Y-MAE），记录自己的结果和差距
- [ ] 把训练脚本整理到 `experiments/01_event_model/`，参数和结果写进 README
- [ ] （有余力）读 RLearn 的文档，理解强化学习怎么评价球员的动作

## Phase 4：扩展到羽毛球（1–2 个月）★ 最重要

- [ ] 调研现有的羽毛球数据集和研究：
      - 藤井研究室的羽毛球双打论文（MathSport 2023，无人机视频，场地控制区域）
      - 公开的羽毛球击球数据集（搜索 "badminton stroke dataset"、"ShuttleSet" 等），确认能不能下载、许可证是什么
- [ ] 设计**羽毛球版的统一事件格式**（参考 UIED），写到 `docs/badminton_event_format.md`，例如：
      `rally_id, shot_no, player, shot_type（高远/吊/杀/平抽/放网…）, start_x, start_y, end_x, end_y, time, winner/error`
- [ ] 准备数据（二选一或都做）：
      - 公开数据集 → 写转换脚本
      - 自己的比赛视频 → 手动标注几局（可以参考上游的 STE_Label_Tool 标注工具），或和 ShuttleUp 的数据打通
- [ ] 在 `packages/PreProcessing/preprocessing/sports/event_data/` 下新建 `badminton/`，
      参照 `rocket_league/` 的结构写 load / processing，并在 `event_class.py` 里注册 `badminton_data_provider`
- [ ] 可视化：画出一个回合的击球轨迹、球员站位分布
- [ ] 第一个分析课题：比如"哪些击球类型 / 落点更容易得分"，"连续进攻几拍后失误率上升"
- [ ] （进阶）用 Phase 3 学到的模型，预测下一拍的击球类型和落点

## Phase 5：整理成果，联系老师（Phase 4 有初步结果后）

- [ ] 更新仓库的 README：项目目的、做了什么、结果截图
- [ ] 写一页研究兴趣说明（日语）：背景（数学专业、IT 开发、ShuttleUp）、做了什么、想研究什么
- [ ] 确认藤井研究室主页的「研究室志望者へ」页面要求
- [ ] 给藤井老师写邮件（附 GitHub 链接和研究兴趣说明），请求面谈 / 参观研究室
- [ ] 同时：给情報学研究科 教務学生係 发邮件，确认研究生（4 月入学）的招生时间和在职能否申请

---

## 开发规则（备忘）

- **分支**：`main` 保持能运行的状态；新功能开分支，例如 `git switch -c feature/badminton-format`，完成后合并
- **提交**：小步提交，说明写清楚做了什么；**修改 `packages/` 里的上游代码时**，在 commit 说明里写明改了什么（Apache-2.0 许可证的要求）
- **不要提交**：数据文件、`outputs/`、`.venv/`（`.gitignore` 已经设置好）；大数据放 `data_local/`
- **上游更新**：偶尔看一下 open-starlab 各仓库有没有新版本，更新方法见 `UPSTREAM.md`
- **Python 版本**：保持 3.10（scipy 1.10.1 不支持 3.12 以上）
