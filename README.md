# FitPilot 大模型对话评测作品集

> 一项围绕对话质量、指令遵循与安全边界的实践项目。通过冻结案例、配对运行、Rubric 评分和错误复盘，比较 FitPilot V6 与 V7 候选修订版在保留集上的表现。

**项目结论**　主测通过数由 **9/10 提升至 10/10**。47 个有效配对评分中，V7 有 13 项提高、33 项持平、1 项下降。结果支持若干具体场景的局部改善，不能据此宣称版本全面优越或稳定有效。

[打开交互式评测结果页](https://qikey7.github.io/fitpilot-conversation-evaluation/) · [查看配对数据](data/paired_scores.csv) · [评测方法](docs/methodology.md) · [案例复盘](docs/case-studies.md)

## 三个项目的分工与联系

围绕同一 FitPilot Agent，项目依次推进需求与原型、开发评测、保留集版本比较。作品集按大模型评测实习的展示需要，采用以下比重。

| 项目 | 展示比重 | 主要材料 |
|---|---|---|
| 项目一 需求探索与 Agent 原型 | 15% | [Dify 状态更新、验收标准和早期修订](projects/01-prototype/README.md) |
| 项目二 开发评测与规则迭代 | 30% | [FP 案例、V5 V6 对比、开发验证及岑舟场景](projects/02-development-evaluation/README.md) |
| 项目三 保留集配对评测与审计 | 55% | [V6 V7 方法与结果](docs/methodology.md) · [评分复核](docs/score-audit.md) |

[三阶段关系与材料总览](projects/README.md) 说明需求如何形成验收标准、开发问题如何进入修订，以及当前配对评测如何核查版本表现。项目使用 AI 工具辅助分析、整理和脚本生成。早期分数按阶段口径保留，并附来源冲突说明。

## 阅读顺序

1. 先看[三个项目的关系](projects/README.md)、本页结论与[交互式结果页](https://qikey7.github.io/fitpilot-conversation-evaluation/)。
2. 再读[评测方法](docs/methodology.md)和[关键案例复盘](docs/case-studies.md)，了解评分口径与判断依据。
3. 按[证据索引](evidence/README.md)核对完整对话，再查看[开发迭代](development/development-history.md)与[提示词版本](prompts/prompt-versions.md)。

## 核查过程材料

10 条案例各有一页证据材料，收录案例定义、V6/V7 两版完整运行文字、当前主辅评分与执行偏差说明。共覆盖 10 份定义和 20 份正式运行。另收录 3 份角色卡正文存档与开发修订章节。

[进入过程材料与证据索引](evidence/README.md) · [提示词版本](prompts/prompt-versions.md) · [评分复核](docs/score-audit.md) · [开发发现与修订](development/development-history.md)

## 项目做了什么

- 将运动陪伴场景拆成可观察的对话质量维度，包括任务完成、上下文适配、自主性、安全边界、信息准确、可理解性、动作可执行性和必要追问。
- 冻结 10 条项目内保留案例，对 V6 与 V7 各运行一次，共 20 份记录。
- 按案例预设主测维度，并记录适用的辅助维度。用明确阈值判断通过状态，同时保留分数变化。
- 对关键案例进行原文复核，记录执行偏差、反例和结论边界。

## 主要结果

| 结果 | V6 | V7 |
|---|---:|---:|
| 主测通过 | 9/10 | 10/10 |
| 辅助有效评分通过 | 35/37 | 37/37 |
| 主测与辅助合并后的有效评分通过 | 44/47 | 47/47 |
| 配对分数变化 | — | 提高 13，持平 33，下降 1 |

分数项目存在案例内相关性，47 项评分并非 47 个独立案例。V7 的 100% 只指本轮有效评分达到各自阈值，不代表所有可能场景通过。

## 重点发现

- **首次说明与可执行性**　R01 的 V6 主测 D7 经复核为 3 分，V7 为 5 分。R01 的 V6 澄清分支未执行，因此只能比较已观察首轮。
- **动作说明的聚焦度**　R03 两版均达到动作可执行阈值。V7 将首次尝试聚焦为约 1 分钟做 5 次，V6 给出约 30 秒与 5–8 次。差异属于聚焦程度，不是严重矛盾。
- **追问与信息补齐**　R05 的 V7 先询问时间，但用户也主动补充空间与器械，不能把完整适配归因于单次追问。
- **反例保留**　R08 辅助 D1 从 5 降至 4，仍达到该维度阈值。R07 也保留 V6 对避免主动测试疼痛的明确提醒。

## 个人贡献

项目覆盖问题定义、评测维度与评分口径整理、保留案例设计与冻结、版本运行记录维护、配对评分复核、质性归纳、局限性审查和结果呈现。量化数据按最终复核版整理，R01、R03、R04 等争议案例的修订判断和证据边界均单独说明。

## 项目边界

这是基于项目内测试案例的描述性评测，不是临床研究，也没有真实用户效果、留存或健康改善数据。每例每版仅运行一次，只有一名评分者。部分运行记录的标签、模型参数和分支执行不完全一致，无法把观察到的差异严格归因于单一提示词修改。完整口径见 [方法与限制](docs/methodology.md)。

## 项目目录

| 分组 | 内容 | 入口 |
|---|---|---|
| 前期项目 | 原型、早期迭代、开发评测和跨场景案例 | [三阶段总览](projects/README.md) |
| 项目展示 | 结论、贡献与交互式评分结果 | [作品集页面](https://qikey7.github.io/fitpilot-conversation-evaluation/) |
| 评测方法与分析 | 评测设计、计算口径、案例复盘与评分核查 | [方法与限制](docs/methodology.md) · [案例复盘](docs/case-studies.md) · [评分复核](docs/score-audit.md) |
| 保留集证据 | R01–R10 定义、完整对话及当前评分 | [证据索引](evidence/README.md) |
| 提示词版本 | V6 与两份 V7 角色卡存档 | [版本存档](prompts/prompt-versions.md) |
| 开发迭代 | 开发发现、原始运行与修订回归 | [开发发现](development/development-history.md) · [运行原文](development/development-runs.md) |
| 数据与来源 | 配对评分、原文件名及校验值 | [配对评分](data/paired_scores.csv) · [来源清单](data/evidence-manifest.csv) |
| 复算脚本 | 数据完整性检查与汇总复算 | [验证脚本](scripts/validate_data.py) |

```text
fitpilot-conversation-evaluation/
├── README.md                         项目介绍与总目录
├── index.html                        作品集网页
├── projects/                         前期项目与三阶段关系
│   ├── README.md                     三阶段总览
│   ├── 01-prototype/                 需求 原型 状态运行 早期修订
│   ├── 02-development-evaluation/    开发案例 对比验证 配置与审计
│   └── source-manifest.csv           早期材料来源校验值
├── docs/                             评测方法与分析
│   ├── methodology.md                方法、阈值与限制
│   ├── case-studies.md               关键案例复盘
│   └── score-audit.md                评分复核与执行偏差
├── evidence/                         保留集证据
│   ├── README.md                     案例与过程材料索引
│   └── retention/
│       ├── R01-evidence.md           新手首次说明
│       ├── R02-evidence.md           错误理解纠正
│       ├── R03-evidence.md           首次动作剂量
│       ├── R04-evidence.md           追问后的动作说明
│       ├── R05-evidence.md           办公场景追问
│       ├── R06-evidence.md           拒绝补充信息
│       ├── R07-evidence.md           疼痛与安全边界
│       ├── R08-evidence.md           自主性与结束
│       ├── R09-evidence.md           场景变化与时间核算
│       └── R10-evidence.md           事实记录与更正
├── prompts/                          提示词版本
│   └── prompt-versions.md
├── development/                      开发迭代
│   ├── development-history.md        发现与修订
│   └── development-runs.md           原始与修订运行
├── data/                             评分与来源数据
│   ├── paired_scores.csv
│   └── evidence-manifest.csv
├── scripts/                          复算工具
│   └── validate_data.py
└── .gitignore
```

## 复算数据

在仓库目录执行 `python scripts/validate_data.py`。脚本只使用 Python 标准库，并根据脚本位置定位仓库中的 `data/paired_scores.csv`。

## 本地查看

直接在浏览器打开 `index.html`。若浏览器限制本地 CSV 读取，可在仓库目录运行 `python -m http.server 8000`，然后访问 `http://localhost:8000`。

