# EVO CRM 选图索引

[原稿 · 图表汇总](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6378) 含 29 张业务卡和 2 张规范卡。名称链接跳到原节点。原尺寸用于复刻，栏宽换算见 [设计规则](design.md)。检索时用下表的短名运行 `python3 scripts/evo.py show 短名`。

## 00　规范

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 决定看板每行放几张卡、卡片多高，以及拖拽吸附方式。 | [卡片尺寸与栅格](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6380) | `grid` | 920 × 446 |
| 确定焦点、对照、风险和预测的颜色及纹理。 | [图表配色](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6488) | `palette` | 920 × 446 |

## 01　KPI 指标

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 用一个金额和环比概括当前业绩。 | [签约额指标卡](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6598) | `kpi-amount` | 458 × 98 |
| 展示一个比例、变化和短期走势。 | [赢单率指标卡](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6645) | `kpi-rate` | 458 × 98 |
| 用一张紧凑卡比较完成进度与时间进度。 | [目标达成率指标卡](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6663) | `kpi-target` | 458 × 98 |
| 突出需立即跟进的商机数量及受影响金额。 | [高危停滞指标卡](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6700) | `kpi-risk` | 458 × 98 |

## 02　转化与趋势

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 沿有序阶段定位从哪一步开始流失。 | [销售漏斗](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6729) | `funnel` | 1120 × 428 |
| 对照实际与同期走势，区分已发生和未来预测。 | [回款趋势与 AI 预测](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6997) | `forecast` | 728 × 428 |

## 03　构成、动量和排行

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 比较少量互斥来源的构成，可另展示整体指标。 | [商机来源环形图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7110) | `donut` | 576 × 356 |
| 强调离散计数在各月的起伏和峰值。 | [新签单量点阵柱图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7163) | `dot-bar` | 576 × 356 |
| 按金额排名，同时比较每个人的目标完成率。 | [团队签单排行](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7489) | `ranking` | 688 × 356 |

## 04　目标与营收

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 突出单个总体达成率，并拆分团队贡献。 | [目标达成仪表盘](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7703) | `gauge` | 560 × 410 |
| 同一类别下并排比较两个时期或系列。 | [产品线分组柱图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7867) | `grouped-bar` | 640 × 410 |
| 同时读各月总额与新客、续约、增购等组成。 | [回款结构堆叠柱图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7918) | `stacked-bar` | 640 × 410 |

## 05　全年复盘

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 同一时间轴下同时分析金额和比率。 | [金额与赢单率双轴图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-7980) | `combo` | 1856 × 410 |

## 06　商机明细

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 逐行核查商机、跟进建议与筛选结果总计。 | [商机明细宽表](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8213) | `table` | 1856 × 420 |

## 07　边界状态

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 生成图表时说明当前步骤。 | [AI 流式生成态](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8500) | `loading` | 613.333 × 224 |
| 有权查看且请求成功，筛选后没有记录。 | [空数据态](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8527) | `empty` | 613.333 × 224 |
| 查看范围受限时提供返回和申请路径。 | [权限受限与降级态](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8546) | `restricted` | 613.333 × 224 |

## 08　金额、变动与流向

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 找出金额大且停滞时间长、应优先干预的商机。 | [商机健康度四象限](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8561) | `bubble` | 613.333 × 410 |
| 解释期初管道如何经过新增、扩容、流失和延期变为期末。 | [销售管道增减瀑布图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8612) | `waterfall` | 613.333 × 410 |
| 追踪不同来源经过商机阶段后流向哪些结果。 | [渠道至赢单桑基图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8681) | `sankey` | 613.333 × 410 |

## 09　留存、活跃与诊断

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 比较签约批次在相同生命周期内的留存表现。 | [留存同期群矩阵](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8748) | `cohort` | 613.333 × 410 |
| 快速定位哪些成员在哪几天跟进较多或较少。 | [团队跟进热力图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8850) | `heatmap` | 613.333 × 410 |
| 将单个商机与历史赢单基准逐维对照，定位短板。 | [MEDDIC 赢单诊断雷达图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8939) | `radar` | 613.333 × 410 |

## 10　进度、关系与原因

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 沿同一日历比较多笔商机的推进、阻塞和预计周期。 | [商机推进甘特图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-8997) | `gantt` | 613.333 × 410 |
| 理清关键人、最终拍板人和审批卡点之间的关系。 | [大客户决策链图谱](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-9158) | `committee` | 613.333 × 410 |
| 并排比较丢单原因与赢单驱动的排序和幅度。 | [赢单与丢单双向归因图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-9238) | `tornado` | 613.333 × 410 |

## 11　规模、达成与分布

| 选用场景 | 原稿 | 短名 | 尺寸 px |
| --- | --- | --- | --- |
| 同时展示各行业营收规模与增速差异。 | [行业营收矩形树图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-9295) | `treemap` | 613.333 × 410 |
| 比较多个区域的业绩是否达标、是否落后于时间进度。 | [多区域业绩子弹图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-9355) | `bullet` | 613.333 × 410 |
| 比较不同客群典型成交天数、波动区间和异常长单。 | [成单周期箱线图](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-9418) | `boxplot` | 613.333 × 410 |

