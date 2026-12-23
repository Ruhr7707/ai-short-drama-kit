#!/usr/bin/env python3
"""AI短剧制作包生成器：故事文本 -> 分集分镜表 + SRT字幕 + 发布文案。纯标准库。"""
import argparse, re, sys
from pathlib import Path

HOOK_WORDS = ["离婚","五百万","背叛","秘密","真相","复仇","怀孕","破产","失踪","重生","逆袭","白月光","协议","债"]

def split_sentences(text):
    text = re.sub(r"\s+", "", text.strip())
    parts = re.split(r"(?<=[。！？!?…])", text)
    return [p for p in parts if len(p) >= 4]

def chunk_episodes(sentences, per_ep):
    eps = []
    for i in range(0, len(sentences), per_ep):
        eps.append(sentences[i:i+per_ep])
    return eps

def make_title(first_sentences, ep_no):
    hook = next((w for w in HOOK_WORDS for s in first_sentences if w in s), None)
    base = first_sentences[0][:18].rstrip("，。！？") if first_sentences else "短剧"
    return f"{base}（第{ep_no}集）" + (f" #{hook}" if hook else "")

def srt_time(sec):
    ms = int((sec - int(sec)) * 1000); s = int(sec)
    return f"{s//3600:02d}:{s%3600//60:02d}:{s%60:02d},{ms:03d}"

def build_srt(lines, chars_per_sec=4.5):
    out, t = [], 0.0
    for i, line in enumerate(lines, 1):
        dur = max(1.6, len(line) / chars_per_sec)
        out.append(f"{i}\n{srt_time(t)} --> {srt_time(t+dur)}\n{line}\n")
        t += dur + 0.15
    return "\n".join(out), t

def main():
    ap = argparse.ArgumentParser(description="故事文本转竖屏AI短剧制作包")
    ap.add_argument("story", help="故事txt文件路径")
    ap.add_argument("-o", "--out", default="output", help="输出目录（默认 output）")
    ap.add_argument("--per-ep", type=int, default=8, help="每集句数（默认8，约60-90秒）")
    args = ap.parse_args()

    text = Path(args.story).read_text(encoding="utf-8")
    sentences = split_sentences(text)
    if not sentences:
        sys.exit("故事文本太短，至少写几句话。")
    episodes = chunk_episodes(sentences, args.per_ep)
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)

    board = ["# 分集分镜表\n"]
    publish = ["# 发布文案\n"]
    for n, ep in enumerate(episodes, 1):
        srt, dur = build_srt(ep)
        (out / f"ep{n:02d}.srt").write_text(srt, encoding="utf-8")
        title = make_title(ep, n)
        board.append(f"\n## 第{n}集（约{dur:.0f}秒）{title}\n")
        board.append("| 镜号 | 台词/旁白 | 画面提示 |\n|---|---|---|")
        for i, line in enumerate(ep, 1):
            board.append(f"| {i} | {line} | 竖屏9:16，人物真走动有表情，贴合台词情绪，不要静态推镜 |")
        board.append(f"\n结尾钩子：{ep[-1]} —— 下一集见。")
        publish.append(f"\n## 第{n}集\n**标题**：{title}\n\n**简介**：{''.join(ep[:2])}……\n\n**话题**：#AI短剧 #短剧 #故事\n\n**提醒**：发布时如实勾选「AI生成」声明；建议晚19:00-21:00发；置顶评论留一个争议问题引讨论。")

    (out / "分镜表.md").write_text("\n".join(board), encoding="utf-8")
    (out / "发布文案.md").write_text("\n".join(publish), encoding="utf-8")
    print(f"完成：{len(sentences)}句 -> {len(episodes)}集，输出在 {out}/（分镜表.md、发布文案.md、每集SRT字幕）")

if __name__ == "__main__":
    main()
