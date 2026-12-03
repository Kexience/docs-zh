---
source_url: https://omp.sh/docs/advisor
source_hash: sha256:ed3c3f21074da87f360a058c4eb0849a5e7ce3e2dde61ed649c27ee87afaf66a
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# Advisor

> 给会话配第二个模型，逐步审查并在错误变贵之前提醒主智能体。

Advisor 是第二个模型，在会话运行期间旁观。每一步之后，它读主智能体刚做了什么，可以打开文件核实其说法，然后把简短笔记发回去：漏掉的需求、不存在的 API、证明不了什么的测试。主智能体权衡每条笔记再决定怎么做。

对长时间或高风险的工作、陌生的代码，或任何一份独立意见值得多花点钱的场合，用 advisor。它有别于[代码审查](review.md)——那是对完成后的改动跑一次性审查；advisor 是在工作仍在进行时持续审查。

Advisor 默认关闭。

## 打开它

1. 运行 `/model`，把某个模型分配到 **Advisor** 角色。
2. 运行 `/advisor on`。
3. 运行 `/advisor status` 确认它在运行：

```text
Advisor is enabled (anthropic/claude-sonnet-4-5). Context: 12,400 / 200,000 tokens (6%). Spend: 11,900 input, 480 output, $0.0412.
```

`/advisor on` 只在当前会话有效。要在每个会话启用 advisor，在 `/settings`（**Model** 标签页）打开 **Enable Advisor**，或把下面内容加到 `~/.omp/agent/config.yml`：

```yaml
modelRoles:
  advisor: anthropic/claude-sonnet-4-5:medium

advisor:
  enabled: true
```

如果你不分配 `advisor` 角色，omp 用你的 `slow` 角色，再用它内置的强模型列表。advisor 以 `medium` 思考，除非模型选择器指定了别的级别。

## 阅读 advisor 的笔记

笔记出现在对话记录里，每条带严重度：

| 严重度 | 含义 | 会发生什么 |
|---|---|---|
| `nit` | 清理项或低风险边界情况。 | 在下一步悄悄加入。从不打断。 |
| `concern` | 真实风险、漏掉的约束，或很可能走错的方向。 | 引导主智能体。如果智能体已经给出最终答案，它会继续处理该笔记。 |
| `blocker` | 继续下去会浪费工作或产出坏结果。 | 立刻打断主智能体，即使正在步骤中途。 |

笔记是建议，不是你的指令。主智能体会被要求把它与你的请求一起权衡。

有三种情况会让笔记作为卡片留在对话记录里而不被处理。笔记会随你的下一条消息送达智能体。

- **你按了 `Esc`。** advisor 绝不会重启你叫停的智能体。
- **计划模式。** 只有你能把计划往前推。
- **智能体已结束且笔记低于继续阈值。** 见下面的 `advisor.continueSeverity`。

## 控制 advisor

| 命令 | 作用 |
|---|---|
| `/advisor` | 为本会话切换 advisor。 |
| `/advisor on` | 为本会话启用并重新加载其配置。 |
| `/advisor off` | 为本会话停止它。 |
| `/advisor status` | 显示每个 advisor 的状态、模型、上下文用量和成本。 |
| `/advisor dump` | 把 advisor 的对话记录复制到剪贴板。 |
| `/advisor configure` | 打开多个 advisor 的编辑器。 |

裸 `/advisor` 是开关，不是状态命令。这些都不会改动你已保存的设置。

对单次无头运行，传 `--advisor`：

```sh
omp -p --advisor "Audit this migration plan and report the safest rollout."
```

该运行会在退出前等待 advisor 的最终审查，因此可能比普通 `-p` 运行晚结束。见[无头模式与 CI](headless.md)。

## 调节它说话的频率

这些设置位于 `/settings` 的 **Model** 标签页，**Advisor** 下。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `advisor.enabled` | `false` | 在每个会话启动 advisor。 |
| `advisor.reviewMode` | `turn` | `turn` 审查每一步。`agent-end` 在智能体给出最终答案时审查一次。 |
| `advisor.reviewInterval` | `1` | 每第 N 步审查一次。跳过的步骤会并入下一次审查。 |
| `advisor.continueSeverity` | `concern` | 让已结束的智能体继续的最低严重度。`nit` 表示每条笔记都继续。`blocker` 只在阻塞项时继续。 |
| `advisor.immuneTurns` | `3` | 一次打断之后，后续 concern 在这几步里悄悄到达。blocker 仍会打断。 |
| `advisor.maxNotesPerUpdate` | `4` | 一次审查最多接受的非阻塞笔记数。 |
| `advisor.syncBacklog` | `off` | 主智能体是否等 advisor 追上。`1`、`3` 或 `5` 表示 advisor 落后这么多审查时最多等 30 秒。`strict` 等待每一次计划中的审查。 |
| `tier.advisor` | `none` | advisor 请求的服务层级。`inherit` 跟随主模型，包括 `/fast`。 |

两种常见配置：

- **更便宜、更安静：** 把 `advisor.reviewMode` 设为 `agent-end`，把 `advisor.continueSeverity` 设为 `blocker`。advisor 对每个完成答案审查一次，只在严重问题时重开它。
- **在你看到答案之前先审查：** 把 `advisor.reviewMode` 设为 `agent-end`，把 `advisor.syncBacklog` 设为 `strict`。智能体的最终答案会等待审查。

## 告诉 advisor 该盯什么

把审查重点放进 `WATCHDOG.md` 文件。只有 advisor 读它，所以不占用主智能体的上下文。

```markdown
# Review priorities

Especially watch for:

- Writes that bypass the durable queue in `src/jobs/`.
- User-controlled text rendered without escaping.
- Schema changes without a backwards-compatible rollout.
- Claims of success that no test or command output supports.
```

omp 会加载它在这些位置找到的每个 `WATCHDOG.md`：

| 位置 | 作用域 |
|---|---|
| `~/.omp/agent/WATCHDOG.md` | 你所有的项目。 |
| 当前目录及上溯到仓库根的各级目录里的 `WATCHDOG.md` 或 `.omp/WATCHDOG.md` | 本项目。 |

这些文件会累加；最近的那个不会替换其他。像 `@docs/security-review.md` 这样的行会导入另一个文件。

列表要具体。“Write good code”只会花 token，什么也改变不了。

## 运行多个 advisor

多数工作一个 advisor 就够了。想要专家分工时，例如一个管架构、一个管安全，运行 `/advisor configure`。编辑器把一份名册保存到 `WATCHDOG.yml`，本项目放在仓库根，或放 `~/.omp/agent/` 供所有项目使用。

名册里的每个 advisor 有名称、自己的指令，可选地还有自己的模型、工具和审查节奏：

```yaml
advisors:
  - name: Architecture
    model: anthropic/claude-sonnet-4-5:medium
    instructions: |
      Watch module boundaries and public API growth.

  - name: Final check
    reviewMode: agent-end
    instructions: |
      Review the complete answer. Stay silent unless you have concrete evidence of a problem.
```

没有 `model` 的 advisor 使用 `advisor` 角色。编辑器里保存的改动立即生效。手工改完文件后，运行 `/advisor off` 再 `/advisor on`。

默认 advisor 的工具是只读的：它能读取和搜索文件。名册条目可以授予更多工具，包括能编辑文件或运行命令的工具。

> **警告：** 拥有 `edit`、`write` 或 `bash` 的 advisor 能改你的项目。你的审批设置对它仍然生效，但只把这类工具授予你信任的模型，且只在 advisor 确实需要时。

## 给子代理配 advisor

除非你显式启用，子代理运行时没有 advisor。打开 `/agents`，在某个智能体上按 `Enter`，把它的 advisor 设为开、关或某个模型。此后该类每个子代理都有自己的 advisor。见[子代理](subagents.md)。

## 成本与隐私

- **成本。** advisor 发出自己的模型请求，单独计费。`/advisor status` 显示它花了多少。多个 advisor 会成倍增加。
- **它看到什么。** 你的提示词、主智能体的输出与推理、工具调用及其结果、你项目的上下文文件，以及它打开的任何文件。这些都会在 omp 遮掉它已知的密钥之后发到 advisor 模型的 provider。如果 advisor 用的厂商与你主模型不同，你的代码就到达了两个厂商。
- **保存什么。** Advisor 的对话记录随会话保存。它们在智能体中心里以只读行出现。

见[哪些数据会离开你的机器](privacy.md)。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **Advisor setting enabled, but no model is assigned to the 'advisor' role.** | 在 `/model` 里分配 **Advisor** 角色，并确认该 provider 已登录。然后运行 `/advisor on`。 |
| `/advisor status` 显示某个 advisor 为 `quota exhausted` | 它的 provider 撞到用量上限。给该角色换一个模型，或为 `advisor` 角色加兜底（见[模型与角色](roles.md)），然后运行 `/advisor off` 再 `/advisor on`。 |
| `/advisor status` 显示某个 advisor 为 `error` | 反复的请求失败让它停止，以便主智能体继续。检查模型，然后运行 `/advisor off` 再 `/advisor on`。 |
| 迟到的 concern 没有重启智能体 | 在你按 `Esc` 之后、计划模式里，以及低于 `advisor.continueSeverity` 的笔记，这都是预期行为。笔记会随你的下一条消息发送。 |
| advisor 打断得太频繁 | 调高 `advisor.immuneTurns`，把 `advisor.reviewMode` 改成 `agent-end`，或收窄 `WATCHDOG.md`。 |
| 手工修改 `WATCHDOG.yml` 没有生效 | 运行 `/advisor off` 再 `/advisor on`。YAML 无效的文件会被跳过并警告。 |

## 相关

- [代码审查](review.md)：对完成的改动跑一次性审查
- [模型与角色](roles.md)：分配 `advisor` 角色及其兜底
- [子代理](subagents.md)：给单个智能体配自己的 advisor
- [速度、用量与成本](usage.md)：看 advisor 给会话成本增加了多少
