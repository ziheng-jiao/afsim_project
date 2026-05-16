# AFSIM Red-Blue Planning Dataset Framework

这个项目用于沉淀 AFSIM 红蓝对抗场景中的第一批样本数据。

当前阶段的目标不是直接训练模型，而是先跑通一个最小闭环：

1. 人工整理场景输入，包括蓝方目标、红方资源、红方已知信息和任务目标。
2. 让模型根据场景输入生成红方攻击方案。
3. 人工把红方方案实现为 AFSIM 脚本。
4. 运行仿真并记录结果。
5. 根据仿真结果评分和复盘。
6. 将高质量样本积累为后续微调数据。

## 目录结构

```text
.
├── README.md
├── docs/
│   ├── scenario_input_template.md
│   ├── red_plan_output_template.md
│   └── scoring_template.md
├── examples/
│   └── scenario_001_input.md
├── prompts/
│   └── generate_red_plan_prompt.md
├── config/
│   └── model_api.example.json
├── scripts/
│   └── generate_red_plan.py
├── schemas/
│   ├── scenario_input_v0.1.json
│   └── red_plan_v0.1.json
└── data/
    ├── README.md
    ├── raw/
    └── processed/
```

## 推荐工作流

第一阶段建议每个场景都按下面方式保存：

```text
场景输入卡 -> 红方方案 -> AFSIM执行脚本 -> 仿真结果 -> 评分复盘
```

其中 AFSIM 脚本可以先不纳入自动生成流程，短期由人工实现。项目重点是先把每次推演过程记录下来，形成可复用的数据。

## 文件命名建议

```text
scenario_001_input.md
scenario_001_red_plan_model.md
scenario_001_red_plan_label.md
scenario_001_afsim_result.md
scenario_001_review.md
```

如果后续一个场景输入对应多个红方方案，可以使用：

```text
scenario_001_plan_a.md
scenario_001_plan_b.md
scenario_001_plan_c.md
```

## 当前最重要的事情

先完成 20 到 50 个完整样本，不急着微调模型。

每个样本至少包含：

- 场景输入描述
- 红方可用资源和约束
- 模型输出的红方方案
- 人工实现后的仿真结果
- 综合评分
- 简短复盘

## 本地模型调用框架

当前项目按 OpenAI-compatible API 方式调用模型。推荐部署方式是：云端 GPU 机器运行 Qwen3-8B，本地项目只保存数据、prompt 和调用脚本。当前云端服务可以由 vLLM 或 transformers + FastAPI 提供，只要接口兼容 `/v1/chat/completions` 即可。

### 配置文件的作用

配置文件用于保存模型服务信息，例如：

- 模型服务地址
- 模型名称
- API key
- 输出长度和温度等生成参数

这样做的好处是：换云服务器、换模型或调整生成参数时，不需要改脚本代码。

真实配置文件建议命名为：

```text
config/model_api.json
```

这个文件已被 `.gitignore` 忽略，避免把私有地址或 API key 提交进仓库。

第一次使用时，可以参考：

```text
config/model_api.example.json
```

### 生成第一条红方方案

在云端 vLLM 服务启动后，先创建 `config/model_api.json`，内容类似：

```json
{
  "base_url": "http://your-cloud-host:8000/v1",
  "api_key": "EMPTY",
  "model": "Qwen/Qwen3-8B",
  "temperature": 0.2,
  "max_tokens": 4096
}
```

然后运行：

```powershell
python .\scripts\generate_red_plan.py
```

默认会读取：

```text
prompts/generate_red_plan_prompt.md
examples/scenario_001_input.md
```

并将模型输出保存到：

```text
data/raw/scenario_001_red_plan_model.md
```

如果只是想检查脚本拼接的输入，不调用模型，可以运行：

```powershell
python .\scripts\generate_red_plan.py --config .\config\model_api.example.json --dry-run
```
