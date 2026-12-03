---
source_url: https://orca.dev/docs/cli/worktree-checkpoints
source_hash: sha256:52da9c9f3efbee0ea7c39f845933843aaa8002ace3bbd474a9172dc6a0a4f5e5
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 工作区检查点

每个 Orca 工作区都带一个轻量、自由文本的**评论**字段，在 UI 中可见——它是该工作区当前在做什么的状态快照。智能体可以从 CLI 更新它，这也是我们推荐的、让人与智能体保持同步而不必被迫聊天的做法。

## 这套做法

```
orca worktree set --worktree active --comment "reproduced auth failure; testing credential-chain fix" --json
```

## 卡片状态（可选）

除了自由文本评论，在阶段变化时还可以设置工作区卡片状态：

```
orca worktree set --worktree active \
  --comment "fix implemented; running integration tests" \
  --workspace-status in-progress \
  --json
```

状态值：`todo`、`in-progress`、`in-review`、`completed`（或你的工作区使用的自定义 id）。

## 适合打检查点的时机

- 完成了一段有意义的实现。
- 证实或推翻了某个假设。
- 完成了一次代码审查。
- 撞上阻塞（等待外部输入、上游 bug、缺少访问权限）。
- 从调查转向修复，或从修复转向验证。

## 格式

第一行是动作：刚发生了什么、在哪里、以及状态或下一步。

```
orca worktree set --worktree active --comment "added debounce to SearchBar onChange (src/components/SearchBar.tsx); ready for review
goal: reduce redundant API calls per #298" --json
```

## 先读再写

如果评论里可能有用户写下的上下文，先读一遍，免得覆盖掉目标或约束：

```
orca worktree current --json
```

保留仍然有效的内容，丢掉过期的，再把你的更新编织进去。
