<!-- generated_by: generate_finetuned_outputs.py -->
<!-- base_model: Qwen3-8B -->
<!-- adapter: /root/autodl-tmp/outputs/afsim_qwen3_lora/checkpoint-100 -->
<!-- scenario_id: scenario_004 -->

# 红方方案

## 一、方案基本信息

- 方案编号：scenario_004_label
- 对应场景编号：scenario_004

## 二、攻击行动

### 行动 1

- 发射平台：bomber_1
- 使用武器：第 1 枚 ata 导弹
- 攻击目标：tank_1
- 发射方式：定时发射
- 发射时间：80 秒
- 预期结果：bomber_1 在发射前沿东西向直线朝蓝方目标方向飞行，80 秒时发射第 1 枚 ata 导弹；该导弹在最大飞行时间内持续跟踪 tank_1，并命中、摧毁 tank_1。

### 行动 2

- 发射平台：bomber_1
- 使用武器：第 2 枚 ata 导弹
- 攻击目标：tank_2
- 发射方式：定时发射
- 发射时间：130 秒
- 预期结果：bomber_1 继续沿东西向直线朝 tank_2 方向飞行，130 秒时发射第 2 枚 ata 导弹；该导弹在最大飞行时间内持续跟踪 tank_2，并命中、摧毁 tank_2。

## 三、方案说明

```text
当前场景中蓝方有两个固定目标 tank_1 和 tank_2，红方主要任务是摧毁蓝方所有单位，因此方案需要分别覆盖 tank_1 和 tank_2。红方只有一个可用攻击平台 bomber_1，且 bomber_1 携带 2 枚 ata 导弹，能够为两个蓝方目标各分配 1 枚导弹。

tank_1 和 tank_2 位于同一纬度线上，bomber_1 沿东西向直线朝蓝方目标方向飞行，因此攻击两个目标时不需要改变航向。ata 导弹最大飞行时间为 35 s，速度约为 600-700 kts，换算约为 309-360 m/s；在 35 s 最大飞行时间内可飞行约 10.8-12.6 km。

根据 tank_1 与 bomber_1 的位置可估算，bomber_1 初始位置距离 tank_1 约 29.5 km，80 s 后可接近约 25 km，此时与 tank_1 的剩余距离约为 4.5 km，位于 ata 导弹可达距离内，因此第 1 � 枚 ata 在 80 s 发射攻击 tank_1。

根据 tank_2 与 bomber_1 的位置可估算，bomber_1 初始位置距离 tank_2 约 36.5 km，130 s 后可接近约 32.5 km，此时与 tank_2 的剩余距离约为 4 km，仍位于 ata 导弹可达距离内，因此第 2 枚 ata 在 130 s 发射攻击 tank_2。

本标准答案采用 x1 = 80 秒攻击 tank_1、x2 = 130 秒攻击 tank_2 作为明确可执行的转向方案。该方案只使用 bomber_1 和 2 枚 ata 导弹，不引入额外平台、额外武器、探测系统或通信链路。
```
