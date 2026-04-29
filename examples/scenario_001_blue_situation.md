# Scenario 001 蓝方态势卡

## 一、场景基本信息

- 场景编号：scenario_001
- 场景名称：SimpleStriker 直线飞行
- 来源 demo / 脚本目录：`C:/Users/73043/Desktop/afsim2.9en/demos/simple_scenario`
- AFSIM 启动文件：`simple_scenario.txt`
- 仿真运行方式：在 Wizard 中设置 `simple_scenario.txt` 为启动文件，使用 mission 方式运行
- 仿真结束时间：30 mins；但 `BLUE_STRIKER` 内部 processor 会在 600 s 后主动结束仿真
- 场景区域 / 坐标范围：约 `1.05n 1.05e` 到 `1.05n 5.0e`
- 地形 / 环境配置：`terrain.txt` 中未配置具体地形
- 主要观察输出：
  - `.aer` 回放文件：`output/simple_scenario.aer`
  - `.evt` 事件文件：`output/simple_scenario.evt`
  - `.log` 日志文件：`output/simple_scenario.log`

## 二、AFSIM 文件结构

| 文件类型 | 文件路径 | 作用 |
|---|---|---|
| 启动文件 | `simple_scenario.txt` | 设置路径、输出文件、加载平台和场景，定义仿真时长 |
| 场景部署文件 | `scenarios/laydown.txt` | 定义蓝方平台 `SimpleStriker` 及其航线 |
| 平台定义文件 | `platforms/blue_strikers.txt` | 定义 `BLUE_STRIKER` 平台类型 |
| 基础类型库 | `../base_types` | 提供基础飞机、武器、传感器、处理器等类型 |
| 地形配置 | `terrain.txt` | 当前没有具体地形 |
| 事件输出配置 | `event_output.txt` | 配置 `.evt` 事件输出 |
| 回放输出配置 | `event_pipe.txt` | 配置 `.aer` 回放输出 |

## 三、include / 依赖关系

```text
simple_scenario.txt:
- include event_pipe.txt
- include event_output.txt
- include terrain.txt
- include_once platforms/blue_strikers.txt
- include scenarios/laydown.txt

platforms/blue_strikers.txt:
- include_once platforms/blue_adv_fighter_1_base.txt

platforms/blue_adv_fighter_1_base.txt:
- include_once ../weapons/aam/simple_a2a_missile.txt
```

补充说明：
- 该 demo 依赖 `../base_types`。
- `SimpleStriker` 表面上只是直线飞行，但其父类型已经继承了基础飞机运动、燃油、航迹处理器和空空导弹武器。
- 当前样本暂时不展开 `simple_a2a_missile.txt` 的内部细节。

## 四、蓝方平台清单

| 平台名称 | 平台类型 | side | category | 数量 | 主要作用 |
|---|---|---|---|---:|---|
| SimpleStriker | BLUE_STRIKER | blue | fighter | 1 | 按预设航线直线飞行，作为蓝方空中目标 |

## 五、平台类型和继承关系

```text
SimpleStriker
  -> BLUE_STRIKER
     -> BLUE_ADV_FIGHTER_1_BASE
        -> WSF_PLATFORM
```

已知继承得到的能力：
- mover / 运动模型：`WSF_AIR_MOVER`
- fuel / 燃油模型：`WSF_VARIABLE_RATE_FUEL`
- processor / 处理器：`track_manager`，`killer`
- weapon / 武器：`int_missile SIMPLE_A2A_MISSILE_WEAPON`，数量 4
- sensor / 传感器：当前未在该样本中看到显式传感器配置
- 其他：平台图标为 `F-22`，类别为 `fighter`

## 六、蓝方初始位置与运动

| 平台名称 | 初始位置 | 初始高度 | 初始速度 | 初始航向 | 是否按 route 运动 |
|---|---|---|---|---|---|
| SimpleStriker | `1.05n 1.05e` | `30000 ft msl` | `580 kts` | `90 deg` | 是 |

## 七、蓝方航线 / route

| route 名称 | 所属平台 | 航路点序号 | 位置 | 高度 | 速度 | 备注 |
|---|---|---:|---|---|---|---|
| 内嵌 route | SimpleStriker | 1 | `1.05n 1.05e` | `30000 ft msl` | `580 kts` | 起始航路点 |
| 内嵌 route | SimpleStriker | 2 | `1.05n 5.0e` | `30000 ft msl` | `580 kts` | 终止航路点 |

航线自然语言描述：

```text
蓝方 SimpleStriker 从 1.05N 1.05E 出发，在 30000 ft 高度以 580 kts 向东直线飞行，目标航路点为 1.05N 5.0E。
```

## 八、蓝方传感器能力

| 平台名称 | 传感器名称 / 类型 | 可探测目标 | 探测范围 | 是否启用 | 备注 |
|---|---|---|---|---|---|
| SimpleStriker | 未显式配置 | 未知 | 未知 | 未知 | 当前样本未展开传感器能力 |

## 九、蓝方武器 / 打击能力

| 平台名称 | 武器名称 / 类型 | 数量 | 可攻击目标 | 使用条件 | 来源 |
|---|---|---:|---|---|---|
| SimpleStriker | `SIMPLE_A2A_MISSILE_WEAPON` | 4 | 空中目标 | 当前场景无红方目标，因此不会形成交战 | 继承自 `BLUE_ADV_FIGHTER_1_BASE` |

## 十、蓝方处理器 / 行为逻辑

| 平台名称 | processor 名称 | processor 类型 | update_interval | 主要逻辑 |
|---|---|---|---|---|
| SimpleStriker | `track_manager` | `WSF_TRACK_PROCESSOR` | 1 sec | 管理航迹，当前样本中无明显交战用途 |
| SimpleStriker | `killer` | `WSF_SCRIPT_PROCESSOR` | 1 sec | 当 `TIME_NOW > 600.0` 时设置仿真结束时间 |

补充说明：
- `killer` processor 有 `on_update` 脚本。
- 该 processor 会在仿真时间超过 600 秒后主动结束仿真。
- 当前没有看到主动探测、攻击、规避或返航逻辑。

## 十一、蓝方防御目标和任务

- 蓝方总体任务：按预设航线进行简单直线飞行。
- 主要防御 / 保存目标：`SimpleStriker` 自身。
- 次要防御目标：无。
- 必须保护的关键节点：无。
- 当前是否存在明确防御体系：否。该样本不是防空体系场景，而是单平台飞行场景。

## 十二、蓝方弱点初步判断

- 可被红方利用的路线特点：航线简单，方向稳定，只有两个航路点，易于预测。
- 可被红方利用的高度 / 速度特点：高度固定为 30000 ft，速度固定为 580 kts，机动变化少。
- 是否缺少护航：是，当前只有一架蓝方平台。
- 是否缺少显式传感器：是，当前样本未显式配置传感器。
- 是否缺少显式防御行为：是，当前没有规避、拦截、返航等行为逻辑。
- 其他弱点：虽然继承了空空导弹，但没有红方目标和交战触发逻辑，当前表现为单纯飞行目标。

## 十三、红方已知条件

- 红方可用平台 / 单位：待模型生成，可先限制为 1 个简单红方拦截平台。
- 红方可用武器：待模型生成，可先使用简单空空导弹或其他基础武器。
- 红方数量限制：建议第一轮只使用 1 个红方平台，保持样本简单。
- 红方行动时间限制：需要在仿真结束前完成拦截或攻击，建议以 600 s 为主要参考。
- 红方损失限制：尽量不损失红方平台。
- 禁止攻击目标：无额外目标，当前只允许针对 `SimpleStriker`。
- 其他约束：优先复用 AFSIM demo 中已有基础类型，避免一次引入复杂传感器、电子战或分布式仿真配置。

## 十四、任务目标

- 红方主要任务：生成一个简单可实现的红方方案，用于拦截或击落蓝方 `SimpleStriker`。
- 红方次要任务：尽量少改原始 demo 结构，保持脚本可读、可复用。
- 成功判定标准：仿真可运行，`.aer` 可回放；红方平台成功加入场景，并在回放中对 `SimpleStriker` 形成有效接近、拦截或攻击。
- 资源消耗目标：红方平台和武器数量尽量少，优先保证第一个闭环能跑通。

## 十五、给模型的简短态势摘要

```text
蓝方当前只有 1 架 SimpleStriker，平台类型为 BLUE_STRIKER，side 为 blue，category 为 fighter。
该平台来自 simple_scenario demo，启动文件为 simple_scenario.txt，具体部署在 scenarios/laydown.txt。
SimpleStriker 从 1.05N 1.05E 出发，在 30000 ft 高度以 580 kts 沿 90 deg 方向向东直线飞行，目标航路点为 1.05N 5.0E。
平台类型继承自 BLUE_ADV_FIGHTER_1_BASE，因此具备基础空中运动模型、燃油模型、航迹处理器和 4 枚简单空空导弹，但当前场景没有红方目标，也没有显式传感器或防御行为。
当前蓝方没有防御体系、没有护航、没有复杂机动，航线和速度高度都较稳定。
红方需要在尽量少改脚本的前提下，生成一个简单可实现的拦截或攻击方案，使仿真能够跑通并在 .aer 回放中看到明确交互结果。
```
