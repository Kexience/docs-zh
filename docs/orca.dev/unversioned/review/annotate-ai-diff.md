---
source_url: https://orca.dev/docs/review/annotate-ai-diff
source_hash: sha256:ce2f9ca89a75d22d2a2013177074e3e69a229e20b26ee8cd3c95915120fae894
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 标注 AI diff

标注 AI diff 是 Orca 为智能体生成的代码提供的行内审查循环。你在任何 AI 生成的 hunk 的任意行上留下评论，然后把它们作为一批发回给智能体修改——不用抄行号，不用来回切换上下文。

![标注 AI diff——钉在 diff 行上的行内评论](https://orca.dev/whats-new/posters/annotate-ai-diff.jpg)

标注 AI diff——钉在 diff 行上的行内评论

## 留下评论

1. 把鼠标悬停在 diff 的任意行上。装订线会出现一个 **+**。跨相邻行拖动，或在扩展选区时按住 `Shift`，可以对一个多行范围评论。Orca 会把范围限制在该 hunk 内，并用所选的行跨度标注它。
2. 点击它（或把光标放在该行按 `c`）。
3. 输入你的反馈——支持 markdown。
4. 按 `Enter` 或 `Cmd/Ctrl-Enter` 保存，`Shift-Enter` 换行，`Esc` 取消。

评论会钉在确切的某一行上；Orca 会跨编辑跟踪它们，所以即使 diff 位移，它们也会跟随该行。

## 发送这一批

审查结束后，点击 diff 顶部的 **Send to agent**。Orca 会把你所有评论组合成一段提示词，带行锚点，然后打开 **Send notes to** 菜单，列出该工作区可用的智能体。选择应该修改改动的那个智能体，或从同一个菜单启动一个新智能体。

**Send Review Notes to Agent** 默认未绑定，以免与其他组合键冲突。在 [Settings → Shortcuts](../settings.md) 下为它分配快捷键，即可从键盘打开那个发送菜单（即使编辑器有焦点也有效）。

## 为什么要批量？

一条一条地发评论会让智能体反复横跳。批量发送让反馈保持连贯：一轮思考、一次修改，命中率高得多。

## 回复、解决、再审

- 智能体修改后评论仍然钉在原处——用它们来验证修复。
- 点击 **Resolve** 折叠一个会话串。
- 未解决的评论会在你再次点击 **Send** 时进入下一批。
