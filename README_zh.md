# Write Strict README 技能

<p align="right"><a href="README.md">English</a> | <strong>简体中文</strong></p>

本仓库是严格 README 写作技能的 Git 源镜像。它用于创建、修订、拆分和审计适合 GitHub 展示的 README 双语对：英文 `README.md`、完整简体中文 `README_zh.md`、语言切换链接、可点击证据索引、复现交接章节，以及最终 Markdown 验证检查。

仓库文档保留在这里。精简的安装运行副本只应包含技能本身执行所需文件。

## 目录

- [用途](#用途)
- [仓库地图](#仓库地图)
- [如何使用该技能](#如何使用该技能)
- [核心契约](#核心契约)
- [参考文件索引](#参考文件索引)
- [脚本索引](#脚本索引)
- [预期输出](#预期输出)
- [验证命令](#验证命令)
- [维护说明](#维护说明)

## 用途

当仓库 README 需要成为可长期使用的导航页，而不是松散简介或 changelog 时，使用该技能。它面向需要双语文档、产物链接、验证命令、图件/表格/报告索引、声明边界和 GitHub 安全 Markdown 渲染的科研与代码仓库。

## 仓库地图

| 路径 | 作用 |
|---|---|
| [`SKILL.md`](SKILL.md) | 技能入口、触发描述、必读 reference 路由、工作流、硬规则与验证命令 |
| [`references/strict-readme-contract.md`](references/strict-readme-contract.md) | README 结构、双语拆分、链接、数学、证据、图件与最终审计契约 |
| [`scripts/audit_readme_language_balance.py`](scripts/audit_readme_language_balance.py) | README 双语对生成后的轻量语言平衡 gate |
| [`agents/openai.yaml`](agents/openai.yaml) | 面向界面的技能元数据 |
| [`README.md`](README.md) | 英文仓库导航 |
| [`README_zh.md`](README_zh.md) | 简体中文仓库导航 |

## 如何使用该技能

1. 阅读 [`SKILL.md`](SKILL.md)。
2. 编辑 README 文件前，加载 [`references/strict-readme-contract.md`](references/strict-readme-contract.md)。
3. 同时用 tracked-file 搜索和完整文件系统搜索查找 README 文件。
4. 保留既有证据、命令、图件、报告、风险、缺失产物说明和清理说明。
5. 除非用户指定不同边界，将 `README.md` 写成英文主页面，将 `README_zh.md` 写成完整中文镜像。
6. 声明 README 工作完成前，运行最终检查。

## 核心契约

- README 文件是导航页，不是 changelog 堆积。
- `README_zh.md` 必须与英文 README 在内容实质上对等，不能写成短摘要。
- 两个文件的 H1 下方必须立即放置语言切换链接。
- 重要索引路径必须是可点击的相对 Markdown 链接。
- 既有声明、命令、风险说明和证据路径必须保留，除非用户明确删除。
- 必须修复 GitHub 渲染风险，例如不支持的数学宏。
- 公开 README 不得暴露本机绝对路径、供应商名称、助手品牌名称或特定应用环境细节，除非这些内容本身就是仓库范围。
- 中文 README 可以保留双语科研术语、文件名、命令和产物路径，但不得留下长段纯英文说明或纯英文表格行。
- 当请求边界包含子目录时，子目录 README 也在处理范围内。
- 如果用户要求 push，最终响应必须验证分支状态、提交、推送和远端一致性。

## 参考文件索引

| 参考文件 | 何时加载 |
|---|---|
| [`references/strict-readme-contract.md`](references/strict-readme-contract.md) | 创建、重写、拆分、审计或验证 README 文件时 |

## 脚本索引

| 脚本 | 作用 |
|---|---|
| [`scripts/audit_readme_language_balance.py`](scripts/audit_readme_language_balance.py) | 审计 `README.md` / `README_zh.md` 双语对中的长段错语种文本，不改写正确的双语术语、文件名、命令或路径 |

## 预期输出

对每个被处理的 README 范围：

| 输出 | 要求 |
|---|---|
| `README.md` | 英文 GitHub 主页面，包含导航、证据链接、验证命令和声明边界 |
| `README_zh.md` | 完整简体中文镜像，内容实质、命令和链接与英文版本对等 |
| 可点击索引 | 报告、图件、表格、manifest、验证日志和重要文档使用相对链接 |
| 最终审计证据 | `git diff --check`、README 发现命令、语言切换检查、禁用宏检查、公开 hygiene 检查、语言平衡 gate 和中文 UTF-8 内容检查 |

## 验证命令

```powershell
python <skill-creator>/scripts/quick_validate.py <skill-folder>
git ls-files '*README*.md'
rg --files --no-ignore -g 'README*.md'
git diff --check
$badMath = 'operator' + 'name|' + 'The following macros' + ' are not allowed'
rg -n $badMath (git ls-files '*README*.md')
$publicLeak = 'C:' + '\\\\Users|\\.' + 'co' + 'dex|Cla' + 'ude|Anth' + 'ropic|Chat' + 'GPT|Open' + 'AI|Co' + 'dex'
rg -n $publicLeak (git ls-files '*README*.md')
python <skill-folder>/scripts/audit_readme_language_balance.py README.md README_zh.md
```

最后这些 `rg` 命令如果退出码为 `1` 且没有输出，表示没有命中禁用模式，是干净结果。

## 维护说明

- 保持安装运行副本不含 `.git`、README 文件和 `__pycache__`。
- 仓库文档只保留在这个 Git 镜像中。
- 当 `SKILL.md` 或 [`references/strict-readme-contract.md`](references/strict-readme-contract.md) 发生实质变化时，同时更新 `README.md` 与 `README_zh.md`。
- 运行规范不要使用 `README*` 文件名：干净部署会按规则移除仓库 README 及同名模式。`SKILL.md` 引用的本地文件若未进入运行副本，部署即不完整；每次同步后必须对比 Git 镜像与安装目录的全部允许文件及内容，因为只查污染无法发现附属规范缺失。
- 推送前，以 UTF-8 读回 `README_zh.md`，确认中文是真实文本而不是替换字符。
