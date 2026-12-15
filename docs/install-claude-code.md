# 在 Claude Code 中使用

在仓库根目录的终端执行，路径中有空格时保留引号。

```sh
claude plugin marketplace add .
claude plugin install nestudy-socratic-reader@nestudy-reader
claude plugin list
```

本地验证使用独立配置目录、市场文件夹的绝对路径和 Claude Code 2.1.347，列表显示启用。若当前版本将点号解释为其他来源，改用绝对路径。安装后保留来源目录，重启会话，在阅读工作目录说“带我读这篇论文”，附上本地 PDF 路径。

插件命令名为 `/nestudy-socratic-reader:socratic-paper-reader`。如果无法处理 PDF，按[首页](../README.md)安装可选依赖。插件市场只用于安装，阅读时无需访问它。

## 移除

```sh
claude plugin uninstall nestudy-socratic-reader@nestudy-reader
claude plugin marketplace remove nestudy-reader
```

移除插件不会自动清空你的阅读笔记。
