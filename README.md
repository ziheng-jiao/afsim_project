# AFSIM Red-Blue Planning Dataset Framework

这个项目用于沉淀 AFSIM 红蓝对抗场景中的训练样本和模型评估记录。

当前阶段的核心目标是先建立稳定的数据流程：

```text
自建 AFSIM 场景 -> 场景输入卡 -> 人工标准答案 label -> processed 训练样本
```

模型 baseline 输出和评分记录用于评估模型表现，不是生成训练样本的必要步骤。

## 目录结构

```text
.
├── README.md
├── config/
│   └── model_api.example.json
├── templates/
│   ├── scenario_input_template.md
│   ├── red_plan_output_template.md
│   └── scoring_template.md
├── prompts/
│   └── generate_red_plan_prompt.md
├── scripts/
│   ├── generate_red_plan.py
│   └── build_processed_sample.py
└── data/
    ├── README.md
    ├── raw/
    │   └── scenario_001/
    │       ├── input.md
    │       ├── red_plan_label.md
    │       ├── red_plan_model.md
    │       └── review.md
    └── processed/
        └── scenario_001.json
```

## 数据流程

训练数据线不需要云端模型：

```text
data/raw/scenario_XXX/input.md
data/raw/scenario_XXX/red_plan_label.md
-> scripts/build_processed_sample.py
-> data/processed/scenario_XXX.json
```

模型 baseline 线需要云端模型 API：

```text
data/raw/scenario_XXX/input.md
-> scripts/generate_red_plan.py
-> data/raw/scenario_XXX/red_plan_model.md
-> data/raw/scenario_XXX/review.md
```

## 新增一条样本

建议每条样本使用一个独立 raw 目录：

```text
data/raw/scenario_002/
  input.md
  red_plan_label.md
  red_plan_model.md
  review.md
```

其中训练必需文件是：

```text
input.md
red_plan_label.md
```

`red_plan_model.md` 和 `review.md` 用于 baseline 对比和模型评估。

## 构建 processed 样本

```powershell
python .\scripts\build_processed_sample.py scenario_001
```

默认读取：

```text
prompts/generate_red_plan_prompt.md
data/raw/scenario_001/input.md
data/raw/scenario_001/red_plan_label.md
```

默认输出：

```text
data/processed/scenario_001.json
```

## 调用模型生成 baseline

当前项目按 OpenAI-compatible API 方式调用云端模型。真实配置文件为：

```text
config/model_api.json
```

该文件被 `.gitignore` 忽略，避免提交私有服务地址或 API key。可参考：

```text
config/model_api.example.json
```

生成当前默认样本的 baseline：

```powershell
python .\scripts\generate_red_plan.py
```

默认读取：

```text
prompts/generate_red_plan_prompt.md
data/raw/scenario_001/input.md
```

默认输出：

```text
data/raw/scenario_001/red_plan_model.md
```

只检查输入拼接、不调用模型：

```powershell
python .\scripts\generate_red_plan.py --dry-run
```
