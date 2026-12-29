# Travel Archive · 旅行归档

把散落的游记、行程单、账单和途中追问整理成一趟旅行的 Markdown 档案。每趟旅行有自己的首页，既能按天回看经历，也能从一个问题读起。支持本地文件夹与 Git 仓库，可沿用已有命名和目录结构。

A portable Agent Skill for turning travel notes, conversations and receipts into a linked Markdown archive. Choose your own data location and layout. No service account is required for local use.

## 安装

将本仓库克隆到支持 Agent Skills 的宿主技能目录，文件夹名用 `travel-archive`。也可以下载 ZIP，解压后将包含 [SKILL.md](SKILL.md) 的目录改为该名称。保留 `references/`，按宿主说明启用。仅使用文档无需运行脚本。安装不会读取你的相册、聊天或账单。

## 第一次使用

给助手一份已确认的游记，试试这些请求。

> 用 travel-archive 把这份游记整理到我指定的旅行笔记文件夹。保留原文，按当地日期拆分，先给我预览。
>
> 把这张退款凭证补到上次海岛行，列出个人负担的变化。
>
> 把潮汐、船运和老渡口的变迁串成一篇地方史，讲清涨落潮怎样影响沿岸生活，附上依据。

以下为虚构示例。每个链接都从单次旅行首页出发。只有游记时，可以只保留首页、原文和逐日实录。

```text
海岛周末/
├── README.md
├── 足迹/
│   ├── 自述.md
│   └── 逐日.md
├── 见闻/潮汐与渡口.md
└── 费用/结算.md
```

## 数据与验证

将个人资料与技能源码分开存放。请勿将真实行程、凭证或私人对话上传到公开仓库或问题区。技能不提供后台同步服务，远端操作依赖宿主权限。参阅[首次使用](references/onboarding.md)、[存储规则](references/storage.md)和[检查范围](references/verification.md)。

可选的只读检查器使用 Python 3.10+ 标准库。在仓库根目录运行以下命令。

```sh
python3 -m unittest discover -s tests
python3 scripts/check_trip.py "/path/to/one trip"
```

检查器不访问网络，不能代替事实核查或隐私审阅。报告问题时请用虚构材料复现。
