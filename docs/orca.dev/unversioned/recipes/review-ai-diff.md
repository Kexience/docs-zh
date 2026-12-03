---
source_url: https://orca.dev/docs/recipes/review-ai-diff
source_hash: sha256:9720f85e8bedf767d81d99b76ca7bd35f70de4aa37e90aa24249abe82059810f
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 逐行审查 AI 生成的 diff

把 AI 的 diff 审好，是快速交付和交付 bug 之间的差别。下面是这套循环。

## 步骤

1. 打开该工作区的 diff 视图。
2. 用 `j` / `k` 逐个文件看。对每个 hunk 问：这个改动必要吗？够小吗？和文件其余部分风格一致吗？
3. 用 `c` 在任何你想改的地方留下评论——写完整句子效果最好。
4. 整个 diff 过完之后，点击 **Send to agent**。Orca 会把所有评论打包成一段提示词。
5. 看着智能体修改。状态圆点会变成黄色（等待更多输入）或绿色（工作中）。
6. 等它空闲后重新打开 diff。你的评论仍然钉在那里；把已修好的标记为已解决，剩下的继续追加。
7. 重复到干净为止，然后提交。
