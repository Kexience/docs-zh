---
source_url: https://omp.sh/docs/headless
source_hash: sha256:e41ff83bcdfaf62d1249839311b111e8997674b8015b80a05687b45e3943a71f
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# 无头模式与 CI

> 从脚本或流水线运行 omp，把答案拿到 stdout，并在无人看管时控制它被允许做什么。

传 `-p` 时 omp 不启动终端 UI 直接运行。它接收一条提示词，工作到任务完成，打印答案然后退出。用于 shell 脚本、cron 任务、git 钩子和 CI。

无头运行是一条提示词进、一个答案出。如果你的程序需要保持会话打开并发送多条提示词、取消工作或回答审批请求，用 [RPC](rpc.md)。如果你的程序是 Bun 应用，[SDK](sdk.md) 在同一进程里运行 omp。

```sh
omp -p "Summarize the last commit in two sentences"
```

答案写到 stdout。进度和诊断写到 stderr，以 `Working...` 开头。stdout 上不写别的东西，所以你可以直接管道或捕获：

```sh
summary=$(omp -p "Summarize the last commit in two sentences")
```

## 选择无 UI 运行 omp 的方式

| 你想做的事 | 使用 |
| --- | --- |
| 以一个纯文本答案收场 | `omp -p "prompt"` |
| 记录进度、工具调用和 token 用量 | `omp --mode json "prompt"` |
| 保持一个会话打开并从你的程序驱动它 | `omp --mode rpc`；见 [RPC](rpc.md) |
| 从 Bun 应用调用 omp | [SDK](sdk.md) |
| 在编辑器里使用 omp | `omp acp`；见[编辑器（ACP）](acp.md) |

以下任一为真时 omp 就是无头的：你传了 `-p`（`--print`）、你传了 `--mode`，或 stdin 不是终端。终端里裸 `omp "prompt"` 仍会打开交互式 UI。

## 给 omp 输入

**提示词参数。** 加引号，让 shell 作为一个参数传进去。

```sh
omp -p "List every TODO under src with its file and line"
```

**管道文本。** omp 读到 stdin 结束，然后把你的提示词放在它后面。仅管道就足以让运行变成无头，但请仍然传 `-p`，让脚本读起来清楚。

```sh
git diff main...HEAD | omp -p "Review this diff for bugs. Be specific."
```

**文件。** 给路径加 `@` 前缀即可附加。文本文件加入提示词，图片作为图片发送。

```sh
omp -p @error.log @screenshot.png "Why does the upload fail?"
```

**多条提示词。** 多余的参数在同一会话里依次运行，因此后面的提示词能看到前面的答案。文本模式只打印最后一个答案。

```sh
omp -p "Find the slowest test in tests/api" "Now explain why it is slow"
```

为 `/compact`、`/handoff`、`/retry` 或 `/mcp reauth <name>` 的提示词参数会作为该命令运行而不发给模型，位于提示词参数开头的 `/skill:<name>` 会运行该技能。来自 stdin 或 `@file` 的文本绝不会被当作命令，紧随其后的第一个提示词参数总是发给模型。

## 选择输出模式

| `--mode` | stdout 里有什么 | 用于 |
| --- | --- | --- |
| `text` | 最终答案的纯文本。这就是 `-p` 给你的。 | 想要答案的脚本 |
| `json` | 每行一个 JSON 对象：先是会话头，然后每个事件 | 日志、仪表板、提取工具调用或用量 |
| `rpc`、`rpc-ui` | 双向协议，不是一次性运行 | 见 [RPC](rpc.md) |
| `acp` | Agent Client Protocol | 见[编辑器（ACP）](acp.md) |

### 文本

文本模式只打印最终助手消息的文本。工具调用、中间消息和思考都不在。加 `--print-thoughts` 可包含思考块。

stderr 承载旁观这个任务的人会想知道的内容：

- 第一轮开始时 `Working...`。
- provider 请求失败且 omp 重试时 `Retrying (1/3): <reason>`。
- `Warning: ...` 行，例如某个 MCP 服务器没有连上。
- 运行失败时的错误消息。此时 stdout 保持为空。

### JSON 事件流

JSON 模式随事件发生逐条打印。重定向到文件并用 `jq` 读：

```sh
omp --mode json "Find every TODO under src" > run.jsonl
```

流看起来像这样。这里消息被裁剪到主要字段，`agent_end` 的 `messages` 数组留空。

```json
{"type":"session","version":3,"id":"019c625b-b900-7000-8000-000000000001","timestamp":"2026-11-18T10:12:03.000Z","cwd":"/home/me/api"}
{"type":"agent_start"}
{"type":"turn_start"}
{"type":"message_end","message":{"role":"assistant","content":[{"type":"toolCall","id":"toolu_01","name":"grep","arguments":{"pattern":"TODO","path":"src"}}],"stopReason":"toolUse"}}
{"type":"tool_execution_start","toolCallId":"toolu_01","toolName":"grep","args":{"pattern":"TODO","path":"src"}}
{"type":"tool_execution_end","toolCallId":"toolu_01","toolName":"grep","result":{"content":[{"type":"text","text":"src/app.ts:14: // TODO retry"}]}}
{"type":"turn_start"}
{"type":"message_update","assistantMessageEvent":{"type":"text_delta","contentIndex":0,"delta":"There is one TODO"}}
{"type":"message_end","message":{"role":"assistant","content":[{"type":"text","text":"There is one TODO: src/app.ts:14."}],"stopReason":"stop"}}
{"type":"agent_end","messages":[],"isTerminal":true,"yielded":true}
```

| 行 `type` | 告诉你什么 |
| --- | --- |
| `session` | 第一行。会话的 `id`、`cwd` 和格式 `version`。把 `id` 用于 `--resume`。 |
| `agent_start`、`agent_end` | 一次运行开始或停止。`isTerminal: false` 的 `agent_end` 表示运行继续，例如重试之后或后台任务回报时。最后的 `agent_end` 带 `isTerminal: true`。 |
| `turn_start`、`turn_end` | 一次模型响应及其后的工具结果。 |
| `message_start`、`message_end` | 一条完整的用户、助手或工具结果消息。助手消息的 `message_end` 带 `usage` 和 `stopReason`。 |
| `message_update` | 仅流式增量：`text_delta`、`thinking_delta`，或 `toolcall_start` / `toolcall_delta` / `toolcall_end` 步骤。完整消息在 `message_end` 到达。 |
| `tool_execution_start`、`tool_execution_update`、`tool_execution_end` | 工具调用开始、报告进度或结束。结束事件带 `result` 和 `isError`。 |
| `auto_retry_start`、`auto_retry_end` | omp 正在重试失败的 provider 请求。 |
| `auto_compaction_start`、`auto_compaction_end` | omp 正在压缩上下文以继续。 |
| `notice` | 一条信息性、警告或错误消息，带 `level` 和 `message`。 |

新的事件类型会随时间出现。忽略你不处理的事件。

两个 `jq` 配方覆盖多数脚本：

```sh
# The final answer
jq -rs '[.[] | select(.type == "message_end" and .message.role == "assistant")]
        | last | .message.content[] | select(.type == "text") | .text' run.jsonl

# Every tool call, in order
jq -r 'select(.type == "tool_execution_start") | "\(.toolName) \(.args | tojson)"' run.jsonl
```

## 检查退出码

文本模式和 JSON 模式下退出码相同。

| 码 | 含义 |
| --- | --- |
| `0` | 运行结束且答案已打印。 |
| `1` | 运行失败：模型请求以错误结束、运行被中止、`--max-time` 用尽、没有可用模型或凭据，或会话无法保存。 |
| `2` | 用法错误：未知参数、参数值无效，或既没有提示词也没有终端。 |
| `3` | 运行在 `--max-cost` 上限处停止。 |
| `129`、`130`、`143` | 进程收到 SIGHUP、SIGINT 或 SIGTERM。 |

## 决定 omp 无人看管时能做什么

在终端 UI 里，omp 可以在工具运行前停下询问。无头运行没人可问，所以需要审批的工具调用会被拒绝。模型看到拒绝，然后不用那个工具继续。

默认审批模式是 `yolo`，批准一切。这意味着裸 `omp -p` 可以编辑文件并运行 shell 命令。对不该如此的任事务请收窄：

| 任务应该 | 这样运行 |
| --- | --- |
| 只读取仓库 | `--no-tools --tools read,grep,glob` |
| 读写文件但不运行命令 | `--approval-mode write` |
| 做任何事，包括 shell 命令 | 默认值，或用 `--auto-approve` 覆盖更严格的设置 |

`--no-tools` 把运行限制到你在 `--tools` 里点名的内置工具。它还会跳过 MCP 服务器、扩展、语言服务器和记忆，因此任务无法触达你没列出的东西。

`--approval-mode` 接受 `always-ask`、`always-ask-cached`、`write` 或 `yolo`。在无头运行里，“询问”意味着“拒绝”。对单个工具或单条 shell 命令的规则，放进配置文件并用 `--config` 加载：

```yaml
# ci.yml
tools:
  approvalMode: write
  approval:
    bash: deny
```

```sh
omp -p --config ci.yml "Update the changelog for the commits since the last tag"
```

模式与逐工具策略见[工具审批](approvals.md)。

> **警告：** 审批模式决定哪些工具调用会运行，它们不是沙箱。可以运行 shell 命令的任务能做任务用户账号能做的一切，所以不可信的提示词请放进容器或一次性 runner。

## 限制时间与成本

| 参数 | 作用 |
| --- | --- |
| `--max-time <duration>` | 运行这么久后停止，例如 `600`、`10m` 或 `1h`。运行以 `1` 退出。 |
| `--max-cost <usd>` | 会话花费这么多美元后停止发送模型请求。运行以 `3` 退出。 |
| `--warn-cost <usd>` | 支出达到该金额时向 stderr 打印一条警告。 |

如果运行启动了后台任务或子代理，omp 退出前会等它们，并把每个结果交回模型。把 `async.printWake` 设为 `false` 可在最后一条提示词后退出；`--wait-async` 为一次运行强制等待。配 `--max-time` 时，等待在截止时间结束，运行中的任务被取消。

## 续接或丢弃会话

无头运行作为普通会话保存。你之后可以在脚本或终端 UI 里接着用它。

```sh
omp -p "Find the flaky test in tests/api and explain the cause"
omp -p -c "Now fix it and run that test"
```

| 参数 | 作用 |
| --- | --- |
| `-c`、`--continue` | 继续本目录最近的会话。 |
| `--resume <id>` | 按 ID 前缀或文件路径续接指定会话。 |
| `--no-session` | 不保存这次运行。 |
| `--session-dir <dir>` | 在此目录而不是默认目录存储和查找会话。 |

在 CI 里，除非后续步骤需要这段对话，否则用 `--no-session`。已保存会话的其他用法见[会话](sessions.md)。

## 钉住模型与设置

脚本不应依赖你上次在 UI 里挑的模型。点名它：

```sh
omp -p --model anthropic/claude-sonnet-4-5 --thinking low "Write a commit message for the staged changes"
```

| 参数 | 作用 |
| --- | --- |
| `--model <name>` | 使用的模型。裸名称宽松匹配；`provider/id` 精确匹配。 |
| `--thinking <level>` | 本次运行的思考级别。 |
| `--config <file>` | 在常规设置之上加载额外设置文件。可重复。 |
| `--append-system-prompt <text>` | 为本次运行添加固定指令。 |
| `--cwd <dir>` | 在此目录工作而不是当前目录。 |
| `--no-context-files`、`--no-skills`、`--no-rules`、`--no-extensions` | 跳过该类项目或用户定制。 |

全部参数见 [CLI 参考](cli.md)。

## 在 CI 里提供凭据

omp 在无头运行里从不打开登录提示。没有可用凭据时它打印 `No models available.` 并以 `1` 退出。

**API key。** 从密钥设置 provider 的环境变量：`ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY` 等。[Provider](providers.md) 列出每个 provider 的变量。把它设在运行 omp 的那一步，而不是整个 job，这样其他步骤读不到它。

**订阅登录。** 你用 `/login` 做的登录留在你机器上 omp 的凭据存储里。要在 runner 上用，先导出一次，在 job 里导入：

```sh
# On your machine. The output contains live credentials.
omp auth export > credentials.json

# In the job, with the file's contents stored as a secret
printf '%s' "$OMP_CREDENTIALS" | omp auth import -
```

> **警告：** 导出内容包含 omp 存过的每一份凭据。把它放在你的密钥管理器里，绝不要放进仓库；能用 API key 时，只给 job 它需要的那个 provider。

omp 如何存储和解析凭据见[凭据与密钥](secrets.md)。

**MCP 服务器。** 如果配置的 MCP 服务器在第一条提示词运行时还没就绪，omp 打印警告并在没有其工具的情况下继续。设 `OMP_MCP_REQUIRE_READY=1` 则改为让运行以退出码 `1` 失败。

## 示例：在 GitHub Actions 里审查 pull request

这个工作流审查每个 pull request 并把结果作为评论发布。omp 那一步只能读取仓库，有时间与成本上限，并且是唯一看到 API key 的步骤。

```yaml
name: omp review

on:
  pull_request:
    types: [opened, synchronize]

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Install omp
        run: |
          curl -fsSL https://omp.sh/install | sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"

      - name: Review the diff
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          BASE_REF: ${{ github.base_ref }}
        run: |
          git diff "origin/$BASE_REF...HEAD" | omp -p \
            --model anthropic/claude-sonnet-4-5 \
            --no-tools --tools read,grep,glob \
            --no-session \
            --max-time 10m \
            --max-cost 2 \
            "Review this pull request diff. Read surrounding code when you need context. Report only real bugs and risky changes, each with file and line. If you find none, say so in one line." \
            > review.md

      - name: Post the review
        env:
          GH_TOKEN: ${{ github.token }}
          PR_NUMBER: ${{ github.event.pull_request.number }}
        run: gh pr comment "$PR_NUMBER" --body-file review.md
```

这个工作流里有几处选择值得照抄：

- diff 作为数据通过管道传入。pull request 内容不可信，而管道文本绝不会作为 omp 命令运行。
- `--no-tools --tools read,grep,glob` 意味着通过 diff 注入的提示词无法让 omp 编辑文件或运行命令。
- omp 非零退出时该步骤失败，因此 provider 故障或成本上限会表现为检查失败，而不是一条空评论。
- 由 fork 的 `pull_request` 触发的工作流收不到密钥。只让维护者批准后再为 fork 运行审查。
- 要可重复运行，请钉住 omp 版本：`curl -fsSL https://omp.sh/install | sh -s -- --binary --ref v<version>`。

要让 omp 在 CI 里改代码，去掉 `--no-tools --tools ...`，给 job `contents: write`，并在你控制的后续步骤里提交。从会话内部处理 pull request 见 [GitHub 与 GitLab](github.md)。

## 无头运行不做什么

- 它们不提问题。工具审批、计划审查和登录提示无处显示。
- 它们不以计划模式启动。`plan.defaultOnStartup` 被忽略；用 `--plan-yolo` 在一次运行里先规划再实现。见[计划模式](plan.md)。
- 它们不跑目标。`--goal` 需要终端 UI。
- 它们在运行开始后不接收新输入。若要从你的程序引导或取消运行，用 [RPC](rpc.md)。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| `Error: interactive mode requires a terminal, but stdin is not a TTY.` | omp 在没有终端也没有提示词的情况下启动。用 `-p "..."` 传提示词，或在 stdin 上管道输入。 |
| 运行什么也没打印也从不开始 | omp 还在读 stdin。确保喂管道的命令会退出，或在用参数传提示词时把 stdin 重定向自 `/dev/null`。 |
| `No models available.` | 没有凭据到达进程。在运行 omp 的步骤上设置 provider 的 API key 变量，或导入凭据导出。 |
| `Tool "bash" requires approval but no interactive UI available.` | 审批模式或逐工具策略要求确认。用 `--approval-mode`、`tools.approval.<tool>: allow` 条目或 `--auto-approve` 为这个 job 允许该工具，或让它保持拒绝。 |
| 带 `-c` 或 `--resume` 时 `Could not restore model <provider/id>` | 已存会话的模型在这台机器上不可用。传 `--model` 选一个。 |
| `Error: --max-time reached before the run ended; any running jobs were cancelled.` | 后台任务仍在运行时截止时间到了。调高 `--max-time` 或减少任务量。 |
| `Note: plan.defaultOnStartup is ignored in print mode ...` | 信息性提示。想要规划步骤就用 `--plan-yolo`。 |
| `--goal requires an interactive terminal (not --print or --mode).` | 目标需要终端 UI。把目标写进提示词。 |
| stdout 为空且退出码是 `1` | 运行失败。原因在 stderr；用 `2> omp.log` 捕获它。 |

## 相关

- [CLI 参考](cli.md)：每个启动参数与子命令
- [工具审批](approvals.md)：审批模式与逐工具策略
- [RPC](rpc.md)：用 JSON 行驱动的长生命周期会话
- [会话格式](session-format.md)：会话头与已保存消息里的字段
