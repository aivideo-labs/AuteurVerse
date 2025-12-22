# AuteurVerse
面向 AI 视频生成的「导演级」评估框架，聚焦运镜、表演一致性、场面调度与指令执行力等专业维度，帮助构建可量化、可组合的评测体系。

## 项目定位
当前业界尚无一个完整覆盖“导演能力”的统一基准。本项目基于现有顶尖评测方案，按导演视角拆解能力维度，并提供可组合的评估模块映射，便于搭建“虚拟导演评估系统”。

## 核心评估维度与对标模块
- 运镜与视听语言（Camera & Cinematic）：CameraCtrl、VBench (Motion Smoothness)
- 角色表演与稳定性（Acting & Character）：Face Consistency Benchmark (FCB)、VBench-2.0 (Human Fidelity)
- 场面调度与时空逻辑（Continuity & Mise-en-scène）：T2V-CompBench (Compositional)
- 导演意志执行力（Directability）：Meta Movie Gen Editing Evaluation

每个维度对应明确的量化指标（如轨迹误差、ID 保持率、绑定准确率、编辑成功率），并可按需求组合为混合专家评估体系（Mixture-of-Experts Evaluation）。

## 项目功能（当前与规划）
- 明确导演级评估的能力维度与指标体系
- 将业界现有评测集映射为可组合模块
- 提供落地建议与评估流程模板（见 `design.md`）

后续可扩展为：评测脚本、数据集组织规范、自动化基线评测与可视化报告。

## 文档
- 设计与评估映射：`design.md`

## 参考落地建议（摘要）
优先采用 VBench 作为基础框架，结合 FCB 强化角色一致性，再按目标需求挂载运镜与编辑指令评测模块，实现导演视角的精确评估。
