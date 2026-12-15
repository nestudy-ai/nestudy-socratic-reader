# 生成可分享的论文地图

先核实 map.md 遵循[四段结构](reading-map.md)。生成前提示读者，图片将包括各条要点，分享前请检查私人批注。不要将私人笔记合并进导读。

在读者工作目录执行 `python -B "<skill>/scripts/render_map.py" "<slug>"`。参数只传目录短名。脚本读取 socratic-notes 下该目录的 map.md，写到同目录 paper-map.svg。只替换此前生成的图片，保留 Markdown。检查四块、页码、换行和右下角署名，长公式改用短句并保留定位。不要上传图片。
