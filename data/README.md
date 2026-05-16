# 数据目录说明

## raw

`data/raw` 保存每条样本的原始材料和评估记录。

每条样本建议使用独立目录：

```text
data/raw/scenario_001/
  input.md
  red_plan_label.md
  red_plan_model.md
  review.md
```

- `input.md`：场景输入卡。
- `red_plan_label.md`：人工标准答案，用于 SFT 训练。
- `red_plan_model.md`：模型 baseline 输出，用于对比。
- `review.md`：模型输出评分记录。

## processed

`data/processed` 保存可直接用于训练的数据。

当前采用 chat messages 格式：

```json
{
  "scenario_id": "scenario_001",
  "messages": [
    {"role": "system", "content": "...prompt..."},
    {"role": "user", "content": "...scenario input..."},
    {"role": "assistant", "content": "...label..."}
  ]
}
```

构建命令：

```powershell
python .\scripts\build_processed_sample.py scenario_001
```
