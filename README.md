# EVO CRM 图表库

用 `$evo-crm-charts` 在 Codex 中选图、复用 Figma 卡片或设计销售看板。库内有 **4 张 KPI 卡、22 张图表及报表、3 种状态和 2 张设计规范卡**，附 35 个变量的 Figma、Web 和 iOS 对照。

[下载技能包](evo-crm-charts.zip) · [离线选图目录](EVO-CRM-Charts.html) · [按场景选图](evo-crm-charts/references/index.md) · [Figma 原稿](https://www.figma.com/design/RMNHODwNkzRvyObMX3RyR4/EVO-Crm?node-id=2560-6378)

![销售漏斗与追问条](evo-crm-charts/assets/previews/funnel.png)

## 安装

1. 打开 [evo-crm-charts.zip](evo-crm-charts.zip)，在 GitHub 文件页选择 **Download raw file** 下载。
2. 把压缩包交给 Codex，输入「请检查并安装这个压缩包中的 evo-crm-charts 技能到我的个人技能目录，安装后确认能找到它。」也可以手动解压，把包含 `SKILL.md` 的整个 `evo-crm-charts` 目录放入个人 `~/.agents/skills/` 或项目 `.agents/skills/`。同一环境选择一种方式即可。
3. 新建对话，输入 `$evo-crm-charts` 试用。若列表未刷新，重启 Codex。

也可以在已获此私有仓库读取权限的环境里发送以下请求。

```text
用 $skill-installer 安装 https://github.com/DANDAN-123-DOT/evo-crm-charts/tree/main/evo-crm-charts 里的技能。
```

## 选卡并调用

将 [EVO-CRM-Charts.html](EVO-CRM-Charts.html) 下载后用浏览器打开。它包含所有预览，不需要启动服务。搜索图名、业务关键词或节点 ID，点击查看所需字段和设计细节。勾选多张卡后点「生成调用语句」，复制到 Codex，附上数据和目标画板。

**试试下面的请求**

> 用 $evo-crm-charts 排一个净宽 1856 px 的 PC 销售看板。第一行放签约额、赢单率、目标达成和高危停滞。第二行放销售漏斗和回款趋势。先输出每张卡的原稿链接、宽高和所需数据。

> 用 $evo-crm-charts 做一张销售管道瀑布图。期初 680 万，新增 320 万，扩容 95 万，流失 165 万，延期移出本季 110 万。请校验期末余额和净变化，再按原稿配色排版。

> 用 $evo-crm-charts 比较五个区域的目标达成率。时间进度为 76%，各区完成率为 108%、96%、88%、64% 和 52%。给出前端实现，并区分低于时间进度和未达全年目标。

| 回款趋势与预测 | 区域业绩对比 |
| --- | --- |
| ![回款趋势与预测](evo-crm-charts/assets/previews/forecast.png) | ![区域业绩对比](evo-crm-charts/assets/previews/bullet.png) |

## 复用边界

- [技能入口](evo-crm-charts/SKILL.md)和[设计规范](evo-crm-charts/references/design.md)提供选图、64 栏排版、色彩和数据核对规则。提取自 2026-12-26 的图表汇总快照。示例中的客户、人员与数据为虚构。
- 选图、查看预览、检索图层和查变量可以离线完成。辅助命令仅使用 Python 3 标准库。线上复用需有对应 Figma 文件权限和可用的 Figma 连接，GitHub 权限与 Figma 权限彼此独立。
- 原卡为可编辑的 Frame。默认在目标位置复制，保留源库。预览中的筛选、AI 追问或预测状态是设计示例，使用真实业务数据时需要单独绑定交互、口径与权限。

## 本地查询

在仓库根目录执行。下列命令只读取随包文件。

```sh
python3 evo-crm-charts/scripts/evo.py find 各区域目标达成率
python3 evo-crm-charts/scripts/evo.py show waterfall
python3 evo-crm-charts/scripts/evo.py grid 1856 48 16
python3 evo-crm-charts/scripts/evo.py layers funnel --node 6745 --depth 1
python3 evo-crm-charts/scripts/evo.py tokens series
```

有关安装位置与技能发现机制，见 [OpenAI 技能文档](https://learn.chatgpt.com/docs/build-skills)。
