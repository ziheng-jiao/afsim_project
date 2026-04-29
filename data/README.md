# 数据目录说明

`data/raw` 用于保存原始人工记录。

建议内容包括：

- 蓝方态势原始描述
- 模型原始输出
- 人工修改记录
- AFSIM 原始仿真日志

`data/processed` 用于保存后续可训练的数据。

建议每条训练样本至少包含：

```json
{
  "scenario_id": "scenario_001",
  "input": "蓝方态势、红方资源、约束条件和任务目标",
  "output": "红方方案",
  "score": 85,
  "result_summary": "仿真结果摘要",
  "quality": "A"
}
```

第一阶段不要急着生成训练集，先保证每个场景的记录完整。

