# 在其他助手中使用

## Codex

把本仓库的 `skills/socratic-paper-reader/` 整个目录复制到阅读项目的 `.agents/skills/`，使入口位于 `.agents/skills/socratic-paper-reader/SKILL.md`。如需用户级安装，复制到 `$CODEX_HOME/skills/` 即可。选择一处，保留 references、scripts 和 requirements.txt。重新打开阅读项目，通过 `$socratic-paper-reader` 指定技能并附论文路径。

使用 Codex CLI 0.178.0-alpha.5 的本地 app-server，在隔离工作目录调用 `skills/list` 并强制刷新。项目级和用户级均返回 `socratic-paper-reader`，启用状态为 true，加载错误为零。此检查证明技能可被发现，不保证每次自然语言请求都会自动触发。三篇[示例](../examples/mixtral/map.md)由 Codex 按技能说明演练，读者回答为模拟。

## 其他环境

不能加载技能目录的聊天界面不支持自动安装。没有本地文件权限时不支持写笔记，没有 Python 时不支持脚本提取和生成 SVG。其余助手未测试。
