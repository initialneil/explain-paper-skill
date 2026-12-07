---
tags:
  - knowledge
  - writing
---
# explain-paper — 讲解一篇论文/方法的标准结构

> [!note] 用户实测选型（2026-07-15，用 DMD/DMD2 对比了 5 种讲法）：**IMRAD 为骨架（B）+ pitch 开头（A）
> + "对我们意味着什么" delta 收尾（E）**。类比流（rubber duck）和苏格拉底问答被否——"不是正经学术讨论"。
> 适用：向人讲解论文、写 survey/related-work 的方法条目、组会/审稿准备。

## 落点（默认输出位置）

论文笔记写到笔记文件夹 `$EXPLAIN_PAPER_NOTES_DIR/paper-<slug>.md`（未设置时问用户一次，建议当前项目的
`./paper-reading/`）。语言按 `$EXPLAIN_PAPER_LANG`（未设置时跟随用户的语言）；专业术语 / 方法名 / 指标名保留
English，不硬译。用户指定其他位置时才例外；写进 survey/related-work 等文档内的方法条目不落单独文件。

同一文件夹的索引文件（文件夹里已有与它同名的 `<folder>.md` 就用它，否则 `index.md`）：每篇论文一条 = 它的**纲**，标题 · 作者（机构）· 出处 · `[[paper-<slug>]]` 链接，下面三行：
- **要点**：问题 + 那一招，零术语，一到两句。
- **新在哪**：相对最近的前作，本质差异只有一句；有决定性数字就带对照。
- **insight**：消融证明的承重件，或能带走的一条通用认识。

可选第四行 **对我们**：只在用户点名了目标项目时写。两个检验：只读这三行的人能正确判断这篇论文和自己有没有关系；
换一篇论文，这三行就不同（不是套话）。索引从笔记蒸馏，不一致时以笔记为准、改索引。

## 图（diagrams）

方法段的核心流程、对比、架构**画成一张图**，按 `diagrams.md` 写成笔记里的内联 SVG（无需外部文件，Obsidian /
VS Code 预览直接渲染）。一张图只讲一个主张；文字段不重复图已经说清的内容。

## 结构（六段，每段有明确职责）

0. **Pitch（1-2 句）** — 问题 + 那一招，**零术语**。先给读者抓手，再进正文。
1. **问题（Introduction）** — 大问题是什么、为什么重要；**现有方法卡在哪——卡点必须机制化**
   （"逐样本回归 → 最优解是均值 → 糊"，而不是"效果不好"）。
2. **方法（Methods）** — 核心定义/目标函数 → 怎么落地（组件、训练流程、升级版相对前作改了什么）。
   **保留技术细节**（用户点名：跳过细节是缺陷）——损失的数学形式、关键组件从哪来、为什么这样设计。
   术语首现即用日常语言定义；一句只引入一个新概念。
3. **结果（Results）** — 2-3 个决定性数字，**永远带对照**（老师/基线/前作）。
4. **Takeaway（Discussion）** — 结论一句 + **归因**（推力来自哪个组件——消融怎么说）+ **局限**
   （诚实写，优先写与读者相关的局限）。
5. **对我们意味着什么（delta-from-known）** — 站在读者已有知识上做映射："你已经懂 X；这个方法与 X
   的本质差异只有 Y"；然后指出它治我们哪个病、缺什么适配。**只讲差异，不重复机制。**
   写给具体团队时这段价值最高；通用文档可省。**锚点是读者已有的知识，不是读者的其他项目**：
   除非用户点名了目标项目/lane，否则不主动把结论映射到某个具体项目（2026-09-10 用户反馈）。

口头 2 分钟版 = 0-4 每段一到两句。文档版可到 300-500 字。

## 讲解前的 15 分钟略读顺序（倒金字塔）
Title/Abstract（问题+方法+结果的微缩）→ 直接跳 Conclusion（主信息）→ 扫 Figures/Tables（证据的最快
形态）→ 需要时再按 IMRAD 精读。**别按页码顺序读。**

## 写作铁律
- Pitch 零术语；术语首现即定义；一句一个新概念。
- 卡点机制化；结果带对照；局限不藏。
- delta 段以读者已知为锚（"你已经懂我们的 GAN 训练…"），差异一句话点透。
- 升级版论文（V2/++）必须单独说清"相对 V1 改了哪两件事、分别为什么"。

## 反压缩铁律（2026-07-15，user-tuned——违反任何一条即为劣质输出）

套格式时最常见的失败是**降质压缩**：为了显得凝练，砍掉定语、删掉背景句、用记号替代文字。压缩的
正确对象是"不改变读者理解的细节"，**永远不是连接词、定语和背景句**。

1. **记号不得替代文字。** 名词必须先用带定语的完整文字说出，记号只能跟在后面的括号里。
   - ✗ "最小化 reverse-KL(p_fake‖p_real)"
   - ✓ "最小化学生分布与目标分布之间的 reverse-KL"
2. **问题段的固定形状：背景一句 + "此前的做法要么 A（例子——失败是什么），要么 B（失败是什么）"。**
   背景句（为什么重要/是什么刚需）不可删；枚举式的"要么…要么…"不可压成机制碎片。
   - ✗ "一步网络拟合不动几十步 ODE 的弯曲映射，逐样本回归的最优解退化为条件均值——糊；纯对抗则不稳。"
   - ✓ "扩散模型质量高但采样慢（几十次前向），蒸馏成一步是部署刚需。此前的蒸馏要么逐样本回归老师
     输出（LPIPS 配对回归——保真但糊），要么纯对抗训练（不稳）。"
   机制化的解释（"为什么会糊"）放进方法段或紧随其后，作为补充而不是替代。
3. **概念名词首次出现必须带完整定语**——谁和谁之间的、作用在什么上的、由谁充当的。"real score" 要写成
   "真实分布的 score（由冻结的扩散老师充当）"。
4. **一句一个动作。** 分号串起来的三个断言 = 三句话的材料，不许挤进一句。
5. 自检：把写好的段落读出声——如果需要读者自己在脑内补回定语或展开记号才能懂,就是违反了本节。

## 范例（DMD/DMD2 — 本模块的验收样本）

**Pitch：** 扩散模型生成一张图要几十步，想压成一步。直接让一步学生模仿老师的每张输出会得到"平均图"——糊。
DMD 的一招：不要求每张都像，只要求学生产出的**整体分布**和目标分布一致。

**问题：** 扩散模型质量高但采样慢，蒸馏成一步是部署刚需。此前的蒸馏要么逐样本回归老师输出（配对
LPIPS 回归——保真但糊：一步网络拟合不动几十步 ODE 的弯曲映射，最优解退化为均值），要么纯对抗（不稳）。

**方法：** DMD 把蒸馏定义为分布匹配：最小化学生分布与目标分布的 reverse-KL。这个 KL 的梯度有可计算
形式——**两个 score 之差**（score = "站在这张加噪图上往哪个方向挪会更像这个分布"的方向场），在学生
样本的加噪版本上求值、跨噪声水平积分。real score 由冻结的扩散老师充当；fake score 是第二个网络，
在线训练在学生自己的样本上、随学生演化。DMD1 还需配对回归损失稳住训练；**DMD2 两个升级**：双时间
尺度更新（fake score 更新更勤）去掉配对；在 fake-score 网络上挂 GAN 分类头，让**真实数据直接进场**
而非只经老师转手。

**结果：** 一步生成 ImageNet-64 FID 1.28（多步老师 ≈2.1——**学生超老师**）；SDXL 4 步人评匹敌/超过老师。

**Takeaway：** 蒸馏的正确目标是分布而不是样本；"超过老师"的推力不来自蒸馏本身，来自 GAN 项注入的
老师之外的真实信号（消融：两项缺一即差）。局限：reverse-KL 找模式，逐条件多样性下降。

**对我们意味着什么（示例，一个用单图判别器做一步蒸馏的项目视角）：** 我们的 DINO 特征判别器一次评一张图，原理上看不见
"每个条件永远输出同一张"的塌缩；DMD 的 score-差梯度恰好看得见——这是它对我们唯一的本质增量。我们缺
的 real score 可用解析高斯（确定性 teacher 的加噪边缘）或小型数据 score 网补上。


## report-progress — a progress report of our own work (2026-11-27, user-tuned on a real staging report)

A paper explanation tells someone else's story; a progress report tells **ours**, to people who were not in the work.
What decides its quality is **the logic by which the message is conveyed**, not how much was done. The reader must
be able to retell the story after one pass. Reflect the story from what we did; do not list what we did.

### 1. Settle the message chain before writing anything

Write the chain as a short numbered outline and get it corrected by the user first. Each line is one claim and the
next line follows from it. The shape that worked:

1. **The task, as the real job** — what goes in, what must come out. If what we measured is easier than the real
   job, say so here and say what is missing.
2. **What we have to learn from** — the data, with counts.
3. **What we know from it** — the regularities we extracted (statistics, a codebook) and how strong they are.
4. **Why it is still hard** — the reference number: even the strongest available model, given what we know, reaches
   only X. This sets the scale for every later number.
5. **Where our model starts** — the same task, the same help: the starting number (often 0).
6. **What we did**, grouped by kind, one idea per item, each with its own before → after on the same test:
   harness ideas (how the task is cut up), then training stages (what each stage is taught).
7. **Where it stands and what is missing** — the trend across stages, the gap to the reference, items marked
   **missing / todo** instead of left out.

Check the chain against the facts before building: for every line, is there a run that shows it? A claim without
a run is either run now or marked missing. Tell the user where their outline and the facts disagree.

### 2. Form

- **TL;DR is the headline**: the chain above in 5 to 7 short lines with the numbers. Not a single slogan, not a
  claim of success the numbers do not carry.
- **Body = row blocks**, one claim per block, in chain order: a short title that states the claim, then a
  **diagram, histogram or image** that shows it, then at most two lines of text. One document, full width, no tabs.
- **Stage-to-stage progress is one diagram**: stages left to right, the same measures for each, the reference
  model beside them.
- **Comparisons show both sides** as pictures, large, with the difference marked on the image.
- Real outputs (renders, screenshots), not only charts. Look at the result in a browser before handing it over.

### 3. Rules (each one came from a question the user had to ask)

- **Name the score for what it is.** If the task has many good answers, the score is "matches the human reference"
  (give it a short name), not "right" or "correct". One name, used everywhere.
- **Every term is introduced before it is used**; no label appears from nowhere ("the rules page", "the 9B on its own").
- **Every number says**: which model (which training stage), which task, which evaluation set (validation or
  sealed test), what the model was handed, and the before-training number on the same test.
- **No leakage hidden in the setup.** If the model is handed something derived from the answer (ready-made groups,
  an order), say it, or better make the model do that step itself and score the step.
- **The unit of the score fits the task** (do not score "groups" when pieces were placed one by one).
- **Remove tests that mean nothing** for the story; keep details in a table under the diagram or in the log.
- **Not a Q&A, not a paper**: the user's questions are a list of confusions to remove, not section titles.
- Plain concrete words; no run ids; honest limits in the same size as the wins.


## report-framework — a framework report: the whole system at a glance (2026-11-27, user-tuned on a real umbrella issue)

A progress report tells a story over time; a framework report shows **how a system is built and how work flows
through it**, so a reader can find their place in it after one pass. The model is a good umbrella issue: one sentence,
a reading guide, then numbered diagrams, then who does what in which order.

### 1. Settle the frame before drawing

Answer these from the sources (code, issues, PRs, design doc), one line each, and check each against a source:

1. **One sentence**: what the system is and the one idea it is built around ("everything goes through X").
2. **The parts**: the few nouns everything else is made of (a table, a type, a surface, a state). Usually 4 to 8.
3. **The flow**: what starts work, what it passes through, where it ends, what the user sees.
4. **The states**: the lifecycle of the main object, with who moves it.
5. **Who owns what and in what order**: the pieces, their owner, their status (done / in review / open / missing),
   and what each waits on.
6. **What is still open**: decisions not made, pieces not started, risks.

### 2. Form

- **One sentence on top**, bold on the core idea. Then a short paragraph at most.
- **Reading guide**: a small table "if you do X → read these diagrams / sections".
- **Numbered diagrams, one idea each**, titled `N · <the claim>` (e.g. "2 · Storage: one table; the dashboard is
  only a view of it"). Order: **architecture hub first** — `1 · 架构 + 流转：一切围绕「X」`, drawn per the
  **hub diagram** section of `diagrams.md` (triggers on top, layers on the left merging into X, X in the center
  with the rule people get wrong, what X selects on the right as chips, the loop and outputs below, feedback
  loops around the outside, the operator side as a bottom band) — then storage / types, then state machines, then one **concrete walk-through**
  of a real case through the whole flow, then surfaces / deployment. Secondary diagrams fold away.
- **Diagram style**: boxes with a colored left bar; **one color per category, used the same way in every diagram**
  (trigger purple, runner/core accent, store green, eval/config yellow, sub-system orange, surface blue, warning
  red dashed); pills for triggers and chips for options with the chosen one filled; arrows labelled with what
  travels on them; a dashed red box for the one rule people get wrong. Text inside boxes is a title plus 2 to 4
  short lines, never a paragraph.
- **Who / order table** after the diagrams: `# · piece · owner · can start when · status`, then the checklist of
  sub-issues / PRs with links.
- **Rules at the end**, short: the few invariants every piece must respect.
- Lean text: if a diagram says it, the text does not repeat it. Every name used in a diagram is either obvious or
  defined in the one sentence / a diagram title.

### 3. Rules

- **Facts from sources, with links** (issue, PR, file). Status from the source now, not from memory; mark
  unknowns as unknown.
- **Name pieces by what they do**, codename in brackets after.
- One fact lives in one place: a diagram, the table, or the rules, not all three.
- Output: an HTML page (inline SVG per `diagrams.md`, light/dark safe) or the repo's PNG diagrams + markdown, as the
  audience needs.
  Open it in a browser and look at every diagram before handing it over.
- Creation includes one `review-progress-report` pass with the brief adapted: the reader writes back the
  system in 3 to 5 lines and says where they could not place a part or a flow.

## review-progress-report — a clean reader asks what the user would ask

The author cannot see their own gaps. Spawn **one clean subagent** (fresh context; no fork) and give it only the
report (file path or link, and the rendered screenshots if it is a page). Never give it our notes, the chain, or
what we think the message is.

Brief for the subagent:

> You are a busy senior colleague seeing this progress report for the first time, minutes before a meeting. You
> know the field but not this project. Read it once, top to bottom, the way it will be shown (open the page or
> the screenshots; look at every image and diagram).
> 1. Write the message you take away in 3 to 5 lines, and the logic chain you believe the report follows.
> 2. Raise every question you had to stop for, in reading order, each with where it occurred and how blocking it
>    is (blocking / slows me down / nitpick). Ask like this: What is this term, where was it introduced? Which
>    model, which stage, which data is this number from? What was the model given, is that a leak? Is the task
>    here the real job or an easier one? What is the baseline, what does the strongest model get? Why is this
>    scored in this unit? Why is this test here, what does it tell me? Where is the picture for this
>    comparison, where is the other side? Is this text needed, could a diagram say it? Does this headline claim
>    more than the numbers show? Does this block follow from the one before?
> 3. Name what you would cut and what is missing.
> Do not praise. Do not fix. Do not guess at answers.

When it runs:
- **On creation, always.** `report-progress` is not finished until one review pass has run and its blocking
  questions are fixed. Do not ask first; do it, then hand over the report with a short note of what the reviewer
  asked and what changed.
- **Afterwards, suggest, do not auto-run.** When the report is revised later, offer another review in one line if
  the change is more than numbers or wording (the story or its order changed, blocks, terms or measures were
  added, or the user's own questions show a reader gap). Run it when the user agrees or calls the action. A
  refresh of numbers needs none.

Loop: compare the takeaway in (1) with the intended chain; a mismatch is the main finding. Fix every blocking
question in the report itself (not by replying), rebuild, and send a **new** clean subagent (a reader who has
seen the earlier version is no longer clean). Stop when the takeaway matches the chain and no blocking question
is left; two or three rounds are usual. Tell the user what the reviewer asked and what changed.
