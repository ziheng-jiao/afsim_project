<!-- generated_by: generate_finetuned_outputs.py -->
<!-- base_model: Qwen3-8B -->
<!-- adapter: /root/autodl-tmp/outputs/afsim_qwen3_lora/checkpoint-100 -->
<!-- scenario_id: scenario_005 -->

# 红方方案

## 一、方案基本信息

- 方案编号：scenario_005_label
- 对应场景编号：scenario_005

## 二、攻击行动

### 行动 1

- 发射平台：bomber_1
- 使用武器：第 1 枚 ata 导弹
- 攻击目标：tank_1
- 发射方式：定时发射
- 发射时间：80 秒
- 预期结果：bomber_1 在第一段航路上接近 tank_1，80 秒时发射第 1 枚 ata 导弹；该导弹在最大飞行时间内持续跟踪 tank_1，并命中、摧毁 tank_1。

### 行动 2

- 发射平台：bomber_1
- 使用武器：第 2 枚 ata 导弹
- 攻击目标：tank_2
- 发射方式：定时发射
- 发射时间：135 秒
- 预期结果：bomber_1 在发射第 1 枚 ata 导弹后转向，转向后的航迹方向由 route_point_1 指向 route_point_2，用于接近 tank_2；135 秒时发射第 2 枚 ata 导弹，该导弹在最大飞行时间内持续跟踪 tank_2，并命中、摧毁 tank_2。

## 三、方案说明

```text
当前场景中蓝方有两个固定目标 tank_1 和 tank_2，红方主要任务是摧毁蓝方所有单位，因此方案需要分别覆盖 tank_1 和 tank_2。红方只有一个可用攻击平台 bomber_1，且 bomber_1 携带 2 枚 ata 导弹，能够为两个蓝方目标各分配 1 枚导弹。

ata 导弹最大飞行时间为 35 s，速度约为 600-700 kts，换算约为 309-360 m/s；在 35 s 最大飞行时间内可飞行约 10.8-12.6 km。

根据 tank_1 与 bomber_1 初始位置可估算，bomber_1 初始位置距离 tank_1 约 29.5 km。bomber_1 以 250 m/s 飞行，80 s 后可接近约 20 km，此时与 tank_1 的剩余距离约为 9.5 km，位于 ata 导弹可达距离内，因此第 1 枚 ata 在 80 s 发射攻击 tank_1。

发射第 1 枚 ata 后，bomber_1 的标准做法是转向接近 tank_2。转向方向可由 route_point_1 指向 route_point_2 表示，该方向与 tank_2 所在方向一致，用于继续缩短 bomber_1 与 tank_2 的距离。

根据 route_point_1 与 tank_2 的坐标可估算，两者纬度差约 12.3 km，经度差约 20.1 km，平面近似距离约 sqrt(12.3^2 + 20.1^2) = 23.6 km。bomber_1 从 80 s 继续飞行到 135 s，共飞行 55 s，可接近约 13.75 km，此时与 tank_2 的剩余距离约为 23.6 - 13.75 = 9.85 km，位于 ata 导弹可达距离内，因此第 2 枚 ata 在 135 s 发射攻击 tank_2。

本标准答案采用 x1 = 80 秒攻击 tank_1、x2 = 135 秒攻击 tank_2 作为明确可执行的转向后顺序打击方案。该方案只使用 bomber_1 和 2 枚 ata 导弹，不引入额外平台、额外武器、探测系统或通信链路。
```
