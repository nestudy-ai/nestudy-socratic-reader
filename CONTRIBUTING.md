# 参与改进

从一个可复现的阅读场景开始。说明卡在哪一步、期望的引导方式和可核实的出处。示例只用明确允许再利用的材料，写明作者、版本、许可与改写方式，不提交 PDF、私人对话或完整提取文本。

在独立 Python 3.10+ 环境中运行以下命令，再按[清单](evals/checklist.md)复查。

```sh
python -m pip install pytest -r skills/socratic-paper-reader/requirements.txt
python -m pytest -q tests
npx --yes markdownlint-cli2@0.24.2 "**/*.md"
```

本地预览时把示例 map.md 复制到 socratic-notes/demo/，执行 `python skills/socratic-paper-reader/scripts/render_map.py demo`。修改阅读流程时注明[用例](evals/cases.md)中哪些需要重测。
