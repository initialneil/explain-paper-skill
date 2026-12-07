#!/usr/bin/env python3
"""Example hub diagram (架构 + 流转) drawn with tools/svgkit.py: explain-paper's own architecture.

    python3 examples/hub_example.py   # writes examples/hub-diagram.svg
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from svgkit import C, SVG  # noqa: E402


def hub():
    s = SVG("eh1", 1200, 1256)
    s.text(20, 30, "explain-paper · 架构 + 流转：一切围绕「信息链」", 18, weight="bold")
    # ---- triggers (top): many ways in, one entry arrow labelled with what happens
    s.text(20, 62, "触发 Trigger", 13, fill=C["trigger"], weight="bold")
    trig = [(130, 190, "/explain-paper <论文>"), (355, 200, "“讲讲这篇 / 帮我总结”"),
            (565, 160, "report-progress"), (765, 180, "report-framework"), (1000, 220, "review-progress-report")]
    for cx, w, t in trig:
        s.pill(cx, 84, w, t, "trigger", h=30)
    s.path("M130 99 V118 H1000 V99", "p", end=False)
    for cx, _, _ in trig[1:-1]:
        s.path(f"M{cx} 99 V118", "p", end=False)
    s.path("M175 118 V148", "p")
    s.text(186, 138, "一个请求 → 先定要讲的那条链，再动笔", 11, fill=C["trigger"])
    # ---- left: what the chain stands on, stacked and merged into one result
    s.box(20, 152, 310, 96, "论文 / 方法", ["PDF · arXiv · 代码仓库",
                                         "倒金字塔略读：摘要 → 结论 → 图表", "需要时再按 IMRAD 精读"], "store")
    s.box(20, 266, 310, 96, "我们自己的工作", ["实验结果 · 日志 · issue · PR",
                                            "每个数字都能指回一次运行", "系统：代码 · 设计稿 · 现状"], "store")
    s.box(20, 380, 310, 80, "读者", ["他已经懂什么（delta 的锚点）", "拿去做什么：组会 · 评审 · 决策"], "surface")
    s.box(20, 478, 310, 58, "= 能站住的事实", ["每条主张有出处；没出处 = 标 missing"], "runner")
    for y1, y2 in ((248, 266), (362, 380), (460, 478)):
        s.path(f"M175 {y1} V{y2}", "m")
    s.path("M330 507 H378", "a")
    # ---- center: the hub — the one idea, numbered steps, and the rule people get wrong
    s.rect(380, 152, 410, 384, C["runner"], sw=2.5, rx=12)
    s.text(400, 180, "信息链 构建（每次写之前）", 16, weight="bold", fill=C["runner"])
    steps = ["① 选结构：论文 → 六段 · 进度 → 链 · 系统 → 全景",
             "② 每段一条主张，下一条由上一条推出",
             "③ 对照事实：每条有出处，否则补跑或标 missing",
             "④ 先把链给用户看，纠正后再动笔",
             "⑤ 每一项按右侧规则落笔（▸ = 默认）"]
    for i, t in enumerate(steps):
        s.text(400, 212 + i * 26, t, 13)
    s.rect(398, 350, 374, 168, C["red"], fill="var(--background-primary, #fff)", rx=10, dash="4 3")
    s.text(414, 374, "图和字 ≠ 堆内容：只为这条链服务", 13.5, weight="bold", fill=C["red"])
    for i, t in enumerate(["一张图只证明一条主张", "文字不重复图已经说清的", "术语首现即定义，记号不替代文字",
                           "结果永远带对照，局限和成绩一样大", "读者读一遍就能复述这条链"]):
        s.text(414, 398 + i * 23, "· " + t, 12.5)
    # ---- right: the items the hub fills, each with its options (chosen one filled)
    s.text(830, 146, "每一项 × 写法（▸ 默认）", 13, fill=C["runner"], weight="bold")
    items = [("structure", ["六段 ▸", "信息链", "全景 frame"]), ("pitch", ["零术语 ▸", "1–2 句"]),
             ("problem", ["背景 + 要么A要么B ▸"]), ("method", ["保留细节 ▸", "首现即定义"]),
             ("results", ["带对照 ▸", "2–3 个数"]), ("delta", ["读者已知为锚 ▸", "通用可省"]),
             ("diagram", ["内联 SVG ▸", "PNG"]), ("language", ["跟随用户 ▸", "zh", "en"]),
             ("landing", ["笔记文件夹 ▸", "文档内条目"]), ("index", ["三行纲 ▸"])]
    for i, (name, cands) in enumerate(items):
        y = 160 + i * 46
        s.rect(830, y, 350, 38, "var(--background-modifier-border, #d0d0d0)", rx=8, sw=1)
        s.text(842, y + 24, name, 12.5, weight="bold", mono=True)
        x = 950
        for c in cands:
            x = s.chip(x, y + 8, c, on=c.endswith("▸"))
    s.path("M828 340 H792", "a")
    # ---- below the hub: the work loop
    s.path("M585 536 V586", "a")
    s.text(595, 566, "定好的链 + 每项写法", 11, fill=C["runner"])
    s.rect(380, 590, 410, 258, C["runner"], fill="none", rx=12, dash="6 4")
    s.text(396, 612, "写 · 画 · 看：循环到读者一遍能懂", 13.5, weight="bold", fill=C["runner"])
    s.pill(480, 668, 140, "写 文字段", "runner")
    s.pill(690, 668, 140, "画 SVG 图", "runner")
    s.pill(585, 790, 170, "渲染后看一眼", "runner")
    s.path("M550 668 H618", "a")
    s.path("M680 685 L620 772", "a")
    s.path("M550 772 L490 685", "a")
    s.text(585, 732, "每块一轮", 11, "middle", fill="var(--text-muted, #6b6b6b)")
    s.text(396, 826, "亮 / 暗主题都看；图被截断 = SVG 里有空行", 11, fill="var(--text-muted, #6b6b6b)")
    s.text(396, 842, "数字、术语、出处逐条自检", 11, fill="var(--text-muted, #6b6b6b)")
    s.path("M585 848 V870", "r")
    s.box(380, 872, 380, 92, "反压缩铁律（违反即劣质输出）",
          ["记号不替代文字 · 定语和背景句不删 · 一句一个动作",
           "问题段 = 背景一句 + 此前要么 A（失败），要么 B（失败）",
           "卡点机制化：写清为什么失败，不写“效果不好”",
           "升级版论文：相对前作改了哪两件事、各为什么"], "red", ssize=11, step=14)
    # ---- right bottom: the rules that feed the items, and the outputs the loop writes
    s.box(830, 628, 350, 84, "画图规则 diagrams.md", ["无空行 · viewBox · 主题变量 + 兜底色",
                                                   "一种含义一种颜色 · 箭头标出传什么",
                                                   "hub 图：触发在上 · 核心居中 · 反馈绕外圈"], "eval")
    s.path("M1005 628 V614", "y")
    s.text(1015, 624, "定画法", 10.5, fill=C["eval"], weight="bold")
    s.box(830, 728, 350, 78, "生成器 tools/svgkit.py", ["box · pill · chip · path，固定坐标网格",
                                                     "写进笔记 BEGIN / END 标记之间",
                                                     "预览 HTML：在浏览器里看亮 / 暗"], "cyan", ssize=11)
    s.path("M1005 712 V726", "y")
    s.text(1015, 723, "用它画", 10.5, fill=C["eval"], weight="bold")
    s.path("M1005 806 V828", "c")
    s.text(1015, 821, "产出", 10.5, fill=C["cyan"], weight="bold")
    outs = [("论文笔记 paper-<slug>.md", "六段 + 内联 SVG 图 · 存到笔记文件夹", "surface"),
            ("索引 index.md", "每篇三行纲：要点 · 新在哪 · insight", "store"),
            ("汇报页 report", "TL;DR + 每条主张一块 · 编号图 · 负责人表", "surface")]
    for i, (t, sub, cat) in enumerate(outs):
        s.box(830, 830 + i * 62, 340, 54, t, [sub], cat)
        s.path(f"M760 {672 + i * 4} C 790 {672 + i * 4}, 800 {857 + i * 62}, 830 {857 + i * 62}", "a")
    # ---- left bottom: the reader checks, the user corrects, the guide learns
    s.box(20, 556, 310, 84, "干净读者 review（subagent）", ["只给报告，不给我们的笔记和结论",
                                                         "复述读到的链 + 按阅读顺序提问",
                                                         "复述 ≠ 链 = 最主要的问题"], "cyan", ssize=11)
    s.path("M380 604 H332", "c")
    s.text(356, 596, "写完", 10.5, "middle", fill=C["cyan"])
    s.path("M240 556 C 240 540, 360 540, 378 520", "c", dash="3 3")
    s.text(262, 548, "问题回到链", 11, fill=C["cyan"], weight="bold")
    s.box(20, 662, 310, 84, "用户纠正", ["先看链再动笔：哪条和事实不符",
                                      "“这里看不懂” = 读者缺口，不是措辞",
                                      "每次纠正都可能是一条新规矩"], "store")
    s.path("M334 704 H378", "g", start=True)
    s.text(356, 696, "纠正·确认", 10.5, "middle", fill=C["store"])
    s.box(20, 768, 310, 150, "规矩演进（update · note · reflect）",
          ["note：踩到的坑记进 log.md", "reflect：把 log 合进规范，清空 log",
           "update：用户的调教并进规范", "  合并去重，不盲目追加",
           "下一次 /explain-paper 就按新规矩写", "改的是共享仓库：commit + push"], "trigger", step=16)
    s.path("M380 832 H332", "p")
    s.text(356, 824, "交付后", 10.5, "middle", fill=C["trigger"])
    s.path("M120 746 V766", "g", dash="3 3")
    # ---- bottom: the shared side — the guide itself, its limits, how it is shared
    s.rect(20, 1084, 1160, 164, C["eval"], fill="none", rx=12, dash="6 4", sw=1.5)
    s.text(36, 1106, "共享侧 · 规范本身是一个 git 仓库：每个人装同一份，调教后 push，别人 pull", 13.5,
           weight="bold", fill=C["eval"])
    s.box(36, 1118, 360, 118, "规范 explain-paper.md", ["六段结构 · 反压缩铁律 · DMD 范例",
                                                       "report-progress：信息链 + 行块",
                                                       "report-framework：一句话 + 编号图",
                                                       "review-progress-report：干净读者",
                                                       "画图规则在 diagrams.md"], "eval", step=16)
    s.box(412, 1118, 370, 118, "边界", ["不编数字，不藏局限",
                                      "没出处的主张：补跑，或标 missing",
                                      "不主动把结论映射到某个项目",
                                      "  （除非用户点名）",
                                      "记号不替代文字，术语不跳过定义"], "red", step=16)
    s.box(798, 1118, 366, 118, "安装与更新", ["git clone → ~/.claude/skills/explain-paper",
                                          "git pull 拿到别人的调教",
                                          "update 之后 commit + push",
                                          "每人自己的 log.md 不入库",
                                          "设置：笔记文件夹 · 语言（环境变量）"], "eval", step=16)
    s.path("M300 920 V1082", "p", dash="5 3", start=True)
    s.text(308, 1000, "update / reflect", 10.5, fill=C["trigger"], weight="bold", mono=True)
    s.text(308, 1016, "↑ 新规矩回来", 10.5, fill=C["trigger"], weight="bold")
    s.path("M1180 1100 H1196 V160 H1182", "y", dash="5 3")
    s.text(1176, 1072, "规范决定每一项怎么写 →", 10.5, "end", fill=C["eval"], weight="bold")
    return s.render()


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("hub-diagram.svg")
    out.write_text(hub() + "\n")
    print(out)
