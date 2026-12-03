---
source_url: https://orca.dev/docs/recipes/parallel-agents
source_hash: sha256:b7893daf906c4931027b0fee30aad05ac7968b2cd7bf5360662e9f665ba8e99a
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 让三个智能体赛跑同一个任务

把同一个任务并行交给多个智能体，是 Orca 的杀手锏。同一个提示词，三个分支，挑出赢家。

## 步骤

1. 从同一个起始 ref 创建三个工作区。分别命名为 `fix-bug`、`fix-bug-2`、`fix-bug-3`。
2. 每个里启动一个不同的智能体——Claude Code、Codex、Cursor CLI。
3. 把同一段提示词分别粘贴进去。
4. 分屏，方便看它们干活——把标签页拖到边缘。
5. 它们完成后逐个审查 diff。对赢家使用[标注 AI diff](../review/annotate-ai-diff.md)。
6. 从胜出的工作区提交、推送、开 PR。
7. 删掉两个输家——一键移除工作区和分支。

## 为什么有效

不同的智能体会犯不同的错。并行跑同一个任务比串行重试更便宜，而且能把分歧暴露成信号。三个智能体一致的地方，答案大概率是对的。它们分歧的地方，就是难点所在。
