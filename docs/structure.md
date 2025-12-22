# 目录结构方案

该结构以 VBench 为底座，支持插件式评测模块与统一报告生成。

```
AuteurVerse/
├── datasets/                 # 评测任务定义（prompt、输入视频、元数据）
├── docs/                     # 设计与架构说明
├── framework/                # 评测调度与模块实现
│   ├── modules/              # 各评测模块（VBench/FCB/CameraCtrl/...）
│   └── dispatcher.py         # 调度入口（加载、执行、汇总）
├── results/                  # 输出结果（JSON/CSV/报告）
├── schemas/                  # 输入/输出接口协议（JSON schema）
├── run_all.py                # 一键评测入口
├── README.md
└── design.md
```

## 目录说明
- `datasets/`：统一输入，支持多模型、任务批次对齐。
- `framework/modules/`：每个评测集一个模块，遵循统一接口。
- `schemas/`：接口协议，保障模块间数据一致性。
- `results/`：运行产物，方便对比与归档。
