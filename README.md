# ai-short-drama-kit · AI短剧制作包生成器

把一篇故事文本，一条命令变成竖屏AI短剧制作包：**分集分镜表 + 每集SRT字幕 + 发布标题/简介/话题**。纯Python标准库，不用装任何依赖。

## 一条命令跑通
```bash
git clone https://github.com/Ruhr7707/ai-short-drama-kit.git
cd ai-short-drama-kit
python3 drama_kit.py examples/示例故事.txt
```
跑完在 `output/` 里得到：
- `分镜表.md` — 每集镜号、台词、画面提示、结尾钩子
- `ep01.srt` / `ep02.srt` … — 每集字幕（按语速自动排时间）
- `发布文案.md` — 每集标题、简介、话题、AI声明提醒

## 用自己的故事
把故事存成 txt（正常写标点就行），然后：
```bash
python3 drama_kit.py 我的故事.txt -o output --per-ep 8
```
- `--per-ep` 每集句数，默认8句约60-90秒；想更短用6，想更长用10。
- 标题会自动抓冲突词（离婚/秘密/真相/逆袭等）做钩子。

## 之后怎么拍
1. 按分镜表逐镜用AI视频工具生成竖屏9:16动态镜头——**人物要真走动、有表情，不要静态图片推镜**，观众一眼能看出来。
2. 配音念台词，导入SRT字幕，大字白字黑描边放底部安全区。
3. 按发布文案填标题简介话题，**如实勾选「AI生成」声明**，晚19:00-21:00发，置顶评论留个争议问题。

## 给AI Agent用
本仓库含 `SKILL.md`，把整个文件夹放进你的agent技能目录，agent就能按说明调用脚本把故事转成制作包。

## License
MIT
