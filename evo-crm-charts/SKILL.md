---
name: evo-crm-charts
description: "使用 EVO CRM「图表汇总」Figma 组件库选图、复用卡片、搭建或评审销售看板，也可按原稿实现前端图表。适用于提到 EVO Charts、EVO CRM 图表、我的图表组件库、按这套图表规范、图表汇总或来源节点 2560:6378 的请求。普通数据分析或未指定该设计体系的图表任务不默认套用。"
---

# EVO CRM 图表库

以用户指定的交付物为准。选型时直接给出图种、理由和原卡链接。设计、改稿或开发时，完成对应的可编辑设计或实现，并检查结果。原稿在 [EVO Crm · PC端 · 图表汇总](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6378)，含 4 张 KPI、22 张图表及报表、3 种状态和 2 张规范卡。

## 从业务问题找到原卡

按[选图索引](references/index.md)匹配，或用下方离线工具搜索。优先采用用户点名的卡片。检索只提供候选，按字段、粒度和实际要回答的问题做最终选择。

- 看单个完成率用 `kpi-target`，同时展示时间进度和团队贡献用 `gauge`，比较多个区域的达成率用 `bullet`，要看人员名次和金额用 `ranking`。
- 有序阶段转化用 `funnel`，来源占比用 `donut`，有路径流量才用 `sankey`。只有百分比时先画构成，隐藏未知单数和中心指标，说明还需要哪些流量才能画路径。解释期初到期末的金额变化用 `waterfall`。
- 同单位并排比用 `grouped-bar`，总量加构成用 `stacked-bar`，金额加比率用 `combo`。趋势对照用 `forecast`，无预测数据只保留实绩和有依据的对照。
- 先区分权限受限 `restricted`、仍在生成 `loading`、查询成功无记录 `empty`。有记录且数值为零时保留零值。不要在受限卡、提示框或导出内容中泄露未获权数据。

## 取用模板

以下路径相对于本技能目录。在其他工作目录中用脚本的绝对路径运行。脚本仅使用 Python 3 标准库，离线只读。只查看本次需要的卡片和图层。

```sh
python3 scripts/evo.py find 哪个阶段流失最严重
python3 scripts/evo.py show funnel
python3 scripts/evo.py layers funnel --node 6745 --depth 1
python3 scripts/evo.py grid 1856 48 16
```

`show` 接受短名、原卡节点 ID 或链接。查看它返回的 `previewPath` 原稿截图、`parts` 分区、`fields` 数据口径、`visual` 视觉特征和 `check` 核对要点。没有 Python 时按 [catalog.json](references/catalog.json) 中的路径直接读取单卡。图层记录用于查询结构、坐标、样式和路径，不把预览图当作可交付的图表。

## 复用与适配

1. **Figma**　先读 [Figma 复用步骤](references/figma.md)。这批原卡是 Auto Layout Frame，独立卡中有图标实例。默认保留源库，在目标位置复用副本。需要可编辑设计时保留文字、图形与布局。仅要求建议、代码或本地文件时不写画布。
2. **布局与实现**　按[尺寸与视觉规范](references/design.md)区分原卡实测值、64 栏布局和变量。新看板用 8 px 槽、22 px 卡片圆角、蓝色焦点、石墨对照和珊瑚风险。前端优先复用项目图表组件与主题，按需取 [Web 变量和卡片样式](assets/evo-chart.css) 与 [Figma、Web、iOS 名称映射](references/tokens.json)。原卡中的排序、悬浮、追问和流式步骤只示意交互，实现时另行绑定数据和动作。
3. **替换内容**　沿用用户提供的单位、时间窗、分母和筛选范围。原稿数字、联系人、预测、风险阈值和 AI 结论仅作示例。换数据要同步重算图形、轴、焦点、图例、浮层、合计及追问引用。仅做无数据的样稿时标明示例。精确分析缺关键字段时说明缺口，先完成有依据的部分。
4. **交付检查**　比对目标尺寸下的原卡预览，检查上下文的实色与斜纹、数值比例、单位、标签遮挡、溢出及空态。检查原稿未被意外改动。区分设计示意与已工作的交互。说明使用了哪些卡片、对原稿做了哪些必要适配，并提供实际结果链接或路径。
