---
source_url: https://omp.sh/docs/best-practices
source_hash: sha256:8bb0fbcb8ea2bdab6c46e0be120180d0ebab09d8d211ec638e9141a66d2d051a
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 最佳实践

> 写出一次就能命中的提示词、可靠地验证改动，并让长会话保持锋利。

用 omp 得到好结果，主要不靠措辞巧妙，而靠给出清晰约束、一个真正的验证步骤和干净的上下文。无论小修小补还是跨文件重构，这些习惯都能省下好几个轮次。

## 提示词的四个部分

包含**目标**、**上下文**、**约束**和**完成标准**的提示词通常一遍就成，而不是来回四遍。

弱的提示词：

```text
Fix the retry bug in the HTTP client.
```

强的提示词：

```text
Fix the retry bug where 429 responses ignore the Retry-After header.
Context: client code is in src/http/client.ts and tests are in test/http/client.test.ts.
Constraints: keep the public fetchWithRetry signature unchanged and do not add dependencies.
Done when: a new test covers both delta-seconds and HTTP-date Retry-After headers and `bun test test/http/client.test.ts` passes.
```

你不必粘贴文件内容——把 omp 指向正确的区域，并说明哪些不能改，就够了。

## 大改动之前先规划

只要任务涉及多个文件、改变 schema 或 API，或者存在多种可行设计，就用[计划模式](plan.md)（`/plan` 或 `Alt+Shift+P`）。

在计划模式里，omp 只检查仓库而不编辑文件，写出一份具体计划供你审查。在 20 行的计划里发现一个错误假设只要几秒；在十个文件里回滚改动要花几分钟。你批准计划后，omp 就一步步实现它。

如果任务更适合由更强的规划模型配更快的实现模型，开启 [Prewalk](prewalk.md)，它会自动把你的 `plan` 模型和日常编码模型配对。

## 把固定指令放进上下文文件

不要在每个提示词里重复同样的构建命令、风格规则或架构怪癖。运行 `/init` 起草一份 `AGENTS.md` 初稿，或创建 `.omp/AGENTS.md` 放项目背景、`.omp/RULES.md` 放每一轮都必须满足的简短规则（子代理里同样适用）。

上下文文件要保持简洁，`AGENTS.md` 里的每一行都会在每一轮发送：

| 放在哪里 | 什么时候 |
|---|---|
| [上下文文件](context-files.md)（`AGENTS.md`、`RULES.md`） | 该规则几乎适用于仓库里的每个任务 |
| [技能](skills.md) | 工作流很细，只偶尔需要（迁移、发布清单） |
| [流规则](ttsr.md) | 模型总是重复某个具体错误，应该只在它发生时纠正 |
| [提示词模板](prompt-templates.md) | 你会反复运行同一个带参数的提示词 |

## 每次改动都要验证

绝不要停在“看起来对了”。给 omp 一个快速的本地检查——一个聚焦的单元测试、类型检查或 lint 目标——而不是每次编辑都跑整套测试。

收尾之前：

- 打开 `/git` 阅读分栏 diff 并按块暂存，或者运行 `/review` 自动审查本地 diff 或某个 pull request。
- 如果你在同一个工作区里还有自己的编辑或其他工具的改动，运行 `/commit`：它只暂存并提交 omp 及其子代理做过的改动。
- 如果检查失败，让 omp 读失败输出并修根因，而不是绕过症状打补丁。

见[代码审查](review.md)和[提交与 git](commit.md)。

## 该拆分工作的时候就委派

让主会话专注于一条工作线索，把旁支工作外派：

- **快速侧问而不污染上下文：** 用 `/btw`（或以 `?` 开头）得到一个不进入主对话记录的答案，或用 `/tan` 开一个简短的探索性旁支。
- **并行的独立工作：** 让 omp 把独立调查或编辑分发给[子代理](subagents.md)（比如并行审计三个包）。按 `Alt+A` 打开智能体中心，观察进度或引导某个工作进程。
- **无人值守的目标迭代：** 当你有自动化的通过/失败命令（比如测试套件或基准）时，用[目标与循环](goal.md)（`/goal` 或 `/loop --until <command>`）。
- **持续的第三方审查：** 在敏感的改重构上开启 [Advisor](advisor.md)，让第二个模型在你工作时指出遗漏。

## 让模型匹配任务

不是每一轮都需要你最慢、最贵的模型：

- 用 `/switch`（`Alt+P`）为当前会话换模型而不改动全局默认值（`/model` 或 `Alt+M`）。
- 按 `Shift+Tab` 或运行 `/effort`，在困难调试时提高推理力度，在机械式编辑时降低。
- 快速迭代时切换 `/fast` 或 `/ultrafast`，想要更深的推理角色时用 `/slow`。
- 用 `/modelpreset` 保存角色与思考级别的组合，这样一个命令就能切换整套设置。
- 想在某一轮临时加码时，直接在提示词里用单词式**魔法关键词**——比如 `ultrathink` 追求最大推理、`chillax` 用最小力度、`orchestrate` 走多智能体派发。完整列表与开关方式见[提示词模板与关键词](prompt-templates.md)。

见[模型与角色](roles.md)和[速度、用量与成本](usage.md)。

## 让会话保持精简

又长又散的对话记录会削弱模型注意力，并抬高每一轮的成本。

- **一个会话一个任务：** 转到无关任务时，用 `/new` 从头开始（或用 `/clear` 丢掉上下文但保留会话）。
- **尽早压缩或交接：** 自动压缩会在窗口填满前触发（百万 token 模型上封顶 690,000 token），但在完成一个里程碑后立刻运行 `/compact` 或 `/handoff`，得到的摘要比等到上限更干净。
- **回退死路而不是争论：** 如果某条分支走歪了，打开 `/tree` 跳回最后一个好的轮次，带着更清晰的约束重试。失败的尝试会从活动上下文消失，但仍保存在历史里。

## 相关

- [计划模式](plan.md)：在任何代码改动之前先审查并打磨实现计划。
- [提示词模板与关键词](prompt-templates.md)：可复用的斜杠命令与魔法关键词（`ultrathink`、`chillax`、`orchestrate`、`workflowz`、`jevify`）。
- [上下文与压缩](context.md)：管理上下文大小、压缩方法和干净的交接。
- [会话树](session-tree.md)：回退错误、分叉替代方案，而不丢历史。
