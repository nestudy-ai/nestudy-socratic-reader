# Nestudy Socratic Reader

带我读一篇论文，从一句没看懂的话开始。[English](README.en.md)

<img src="examples/mixtral/paper-map.svg" width="420" alt="Mixtral 论文地图，展示问题、方法、结论和三个卡点">

<!-- 预留真实操作录屏，待作者录制后添加。 -->

## 为什么做这个

读完一页总结，可能还是不清楚“每个词元只用两个专家，为什么不能只存两个专家”。选中卡住的那句话，助手会先问一两个具体问题，等你回应后再带你回到图表或段落。想马上听答案，说“直接讲”就行。

## 能做什么

以下截图来自实际生成的 Markdown 笔记预览，读者对话为模拟示例。

| 功能 | 试着这样说 | 看输出 |
| --- | --- | --- |
| 五分钟导读 | 带我读这篇论文 | [导读截图](docs/images/map.png) |
| 追问 | 这个公式的每个符号是什么意思？ | [追问截图](docs/images/dialogue.png) |
| 追问树 | 我不懂第 3 节的这句话，接着刚才的问题讲 | [树形截图](docs/images/tree.png) |
| 复述检验 | 检查一下我的理解 | [核对截图](docs/images/retell.png) |
| 笔记 | 我还要回去看哪张图？ | [再读位置截图](docs/images/notes.png) |

## 三步上手

1. 在支持插件的 Claude Code 中安装。下行是公开后使用的模板，把 `<github-user>` 换成发布账号再运行。现在可用[本地安装](docs/install-claude-code.md)或[复制到 Codex](docs/install-other-agents.md)。

   ```sh
   claude plugin marketplace add <github-user>/nestudy-socratic-reader && claude plugin install nestudy-socratic-reader@nestudy-reader
   ```

2. 在可写的阅读目录打开助手，提供本地论文 PDF 或 arXiv 编号，例如 `2401.04088v1`。
3. 说“带我读这篇论文”。再试“直接讲，不要问我”，之后会持续直接回答，直到你说“恢复引导”。说“生成论文地图图片”可另存竖版 SVG。

需要提取文字时，在助手使用的 Python 3.10+ 环境里运行 `python -m pip install -r skills/socratic-paper-reader/requirements.txt`（从仓库根目录执行）。自带阅读器可用时无需安装这个依赖。绘图只用 Python 标准库。

## 输出和示例

当前目录下的 `socratic-notes/<论文短名>/` 存放[导读 map.md](examples/mixtral/map.md)、[追问树 questions.md](examples/mixtral/questions.md)、[复述笔记 notes.md](examples/mixtral/notes.md)和按需生成的 [paper-map.svg](examples/mixtral/paper-map.svg)。

另读[统计学里的随机化审计](examples/remote-audit/map.md)和[双黑洞并合观测](examples/gw150914/map.md)。每篇的同目录都有完整输出。示例只链接论文，不附原文件。

## 阅读原则

原文结论附页码或章节，引用保留原语。推不出的内容标明“论文之外的补充”，拿不准就说明。复述时指出偏差和遗漏，不打分，随时能换问题。

## 隐私和局限

技能不收集数据，无需单独的密钥。运行时唯一的联网操作是你提供 arXiv 编号或链接后从 `arxiv.org` 读取论文，临时 PDF 读完即删。本地脚本不上传文件。助手自身仍可能把上下文发给其模型服务，费用和数据处理取决于你的助手。私密材料请先确认授权，分享前检查笔记。

无文字层的扫描版需要先做 OCR。公式、双栏排版可能提取错位，请对照原图。长论文可能超出助手上下文，建议分节阅读。

## 想要更多：Nestudy

Nestudy（[nestudy.com.cn](https://nestudy.com.cn/?utm_source=github&utm_medium=readme)）是我们做的在线学习智能体：网课逐句追问、论文与教材导入、追问树和复习，免费注册即可使用。

## 贡献、许可与致谢

见[贡献指南](CONTRIBUTING.md)、[安全说明](SECURITY.md)与[更新记录](CHANGELOG.md)。项目采用 [Apache-2.0](LICENSE)。唯一可选运行依赖 [pypdf 7.4.0](https://pypi.org/project/pypdf/7.4.0/) 采用 BSD-3-Clause，与本项目许可兼容。

感谢原论文作者。各篇导读注明作者、版本及 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权。兼容性描述不表示任何机构或助手厂商背书。
