# AFSIM Qwen3-8B LoRA 闭环实验记录

## 一、基本信息

- 实验日期：2026-05-17
- 实验名称：afsim_qwen3_lora_20260517
- 基础模型：Qwen3-8B
- 训练框架：LLaMA-Factory
- 训练方法：LoRA
- 训练任务：SFT
- 训练样本：scenario_001 到 scenario_005，共 5 条

## 二、训练配置

```text
用 Qwen3-8B 作为基础模型，
用 LLaMA-Factory 做 SFT，
采用 LoRA 方法，
LoRA rank=8, alpha=16, dropout=0.05, target=all，
学习率 2e-4，
batch size=1，
在 5 条样本上训练到第 100 step，也就是约第 20 epoch 时保存的 adapter。
```

本次最终采用的微调结果为：

```text
/root/autodl-tmp/outputs/afsim_qwen3_lora/checkpoint-100
```

`checkpoint-100` 表示训练进行到第 100 个参数更新 step 时保存的 LoRA adapter 快照。由于本次训练集中共有 5 条样本，batch size 为 1，gradient accumulation 为 1，因此 1 个 epoch 约等于 5 个 step，`checkpoint-100` 约对应第 20 个 epoch。

## 三、训练过程备注

- 最终 checkpoint 训练到 250 step / 50 epoch 后出现退化，推理时重复输出 `#`。
- 另一次更温和的 v2 配置可以正常输出文本，但没有明显学到关键发射时间。
- `checkpoint-100` 在格式、关键发射时间和部分计算说明上表现最好，因此作为本次闭环实验的 finetuned 输出来源。

## 四、输出文件

每条样本当前保留：

```text
input.md
red_plan_label.md
red_plan_model.md
red_plan_finetuned.md
```

其中：

- `red_plan_model.md`：微调前 baseline 输出
- `red_plan_finetuned.md`：使用 `checkpoint-100` 生成的微调后输出

## 五、finetuned 表现概述

- scenario_001：能够保持正确输出格式，并给出合法的单目标定时发射方案。
- scenario_002：正确输出 80 秒发射，并复现了距离、平台速度、导弹速度和最大飞行时间的计算说明。
- scenario_003：正确区分导弹速度变为 300-400 kts 后的情况，输出 100 秒发射，并给出对应计算说明。
- scenario_004：能够输出两个攻击行动，且 80 秒攻击 tank_1、130 秒攻击 tank_2 的关键动作正确；但方案说明中的部分距离计算存在错误，并混入了“转向方案”表述。
- scenario_005：能够输出两个攻击行动，正确给出 80 秒攻击 tank_1、135 秒攻击 tank_2，并体现 route_point_1 到 route_point_2 的转向后接近逻辑和第二次发射时间计算。

## 六、当前结论

本次实验完成了从样本构建、baseline 生成、LoRA SFT 训练到微调后输出生成的最小闭环。微调后模型在训练样本内明显优于 baseline，能够学习并复现 label 的格式、关键发射时间和部分计算说明。

但当前结果更接近训练样本内的强模仿，尚不能证明模型已经具备稳定泛化的策略推理能力。后续需要扩充样本数量、增加参数扰动样本，并设置未参与训练的留出测试集，用于评估模型是否真正学会距离、速度、时间、目标数量和航路变化下的方案生成规律。
