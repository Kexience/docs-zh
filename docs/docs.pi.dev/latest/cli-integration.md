---
source_url: https://docs.pi.dev/latest/cli-integration
source_hash: sha256:edf8e723a70b4c3c40275db0391219e55d30597936212a9cfdef33963dd37f93
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# CLI 集成 [#cli-integration]

默认情况下，运行 `pi` 会打开交互式终端界面。当输入或输出被管道或重定向时，Pi 改用打印模式。你也可以为脚本和应用程序显式选择打印、JSON 或 RPC 模式。

四种模式都使用相同的智能体、会话、资源和工具。模式决定输入如何进入 Pi、输出如何暴露，以及进程是否继续可用以接收更多命令。

SDK 不是一种 CLI 模式。它把智能体直接嵌入 Node.js 或 Bun 进程。当直接的 TypeScript 访问优于进程边界时，请参见 [SDK](sdk.md)。

## 选择模式 [#choose-a-mode]

| 模式 | 接口 | 生命周期 | 适用场景 |
|---|---|---|---|
| 交互式 | 终端 UI | 直到用户退出 | 有人直接使用 Pi |
| 打印 | stdout 上的最终文本 | 单次调用 | 脚本需要最终助手回复 |
| JSON | stdout 上的 JSONL 事件 | 单次调用 | 进程需要一次运行的结构化进度 |
| RPC | JSONL 命令、响应和事件 | 长驻 | 进程需要双向控制 |

CLI 选项仍独立于模式地选择工作目录、模型、工具、资源和会话持久化。完整的启动选项见[命令行](cli.md)。

## 打印到 stdout [#print-to-stdout]

打印模式运行给定的提示词，把最终助手文本写到 stdout 后退出：

```bash
pi --print "Summarize the changes in this repository"
```

只在需要最终文本时使用打印模式，包括命令替换、管道和一次性任务。中间事件不会暴露。

打印模式把错误写到 stderr。最终助手回复的停止原因为 `error` 或 `aborted` 时会产生非零退出状态。因达到模型输出令牌上限而截断的回复（`length` 停止原因）仍会把部分文本打印到 stdout，向 stderr 写入警告，并产生非零退出状态。

未显式选择模式时，非 TTY 的 stdin 或 stdout 也会选择打印模式。这样无需添加 `--print` 即可使用管道输入输出。

## 流式输出 JSON 事件 [#stream-json-events]

JSON 模式先写一个会话头，然后以换行分隔的 JSON 写出智能体事件和会话事件：

```bash
pi --mode json "Review this repository" > events.jsonl
```

这是结构化事件输出，不是单个 JSON 结果，也不约束模型回复的格式。

所有提示词都在进程启动时提供。进程为该次运行流式输出事件后退出，不接受之后的命令。

失败或中止的助手回复会出现在事件流中，但本身不会产生非零退出状态。成功与否重要时请检查事件。如果调用抛出错误，Pi 仍以非零状态退出。

流式的 `message_update` 记录包含增量而非不断增长的完整消息快照。请用增量事件拼装实时输出，然后用 `message_end` 中的权威消息替换它。

`agent_end` 之后可能还有自动恢复或排队的工作。`agent_settled` 标记当前运行自动工作的结束。

stdout 专用于 JSONL。诊断和应用日志写到 stderr。帧格式、事件形状和重建规则见 [JSON 事件流](json.md)。

## 用 RPC 控制 Pi [#control-pi-with-rpc]

RPC 模式让 Pi 保持运行，由另一个进程发送命令并接收响应和事件：

```bash
pi --mode rpc --no-session
```

命令是写入 stdin 的 JSON 对象。响应和事件是写到 stdout 的 JSON 对象。每条记录占一行。

为需要关联的命令添加 `id`。匹配的响应会重复该 ID。事件通常没有命令 ID，因为它们描述的是会话活动而非某个请求。

成功的 `prompt` 响应只表示提示词已被接受、排队或处理，不表示运行已完成。完成与否重要时，请继续消费事件直到 `agent_settled`。

RPC 命令可以切换模型、检查状态、管理会话、运行 shell 命令并应答扩展 UI 请求。

扩展对话框构成请求-响应子协议。其他扩展 UI 更新是通知，客户端可以显示或忽略。仅在 TUI 中可用的扩展能力在交互模式之外不可用或降级。

对于 Node.js 或 TypeScript 集成，优先使用 `@earendil-works/pi-coding-agent` 的 `RpcClient`。它启动一个 Pi RPC 子进程、关联请求、暴露带类型的命令方法，并把会话事件投递给监听器。

[RPC 客户端示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/rpc-client.ts)发送一个提示词、流式接收文本和工具活动、等待 `agent_settled`，然后关闭子进程。它包含在仓库的 TypeScript 检查中。

`RpcClient.promptAndWait()` 在发送提示词之前安装事件监听器，避免与快速完成产生竞争。对于分开的操作，请在调用 `prompt()` 之前订阅，并只在运行活跃时调用 `waitForIdle()`。

客户端需要一个可运行的 Pi CLI 路径。仓库中的示例指向 `dist/cli.js`，因此从检出目录运行该示例之前必须先构建包。

如果你要在不使用 `RpcClient` 的情况下编写客户端，请先阅读 [RPC 协议](rpc.md)，然后把 [RPC 命令](rpc-commands.md)和 [JSON 事件流](json.md)作为线协议参考。

## 分叉并重塑 Pi [#fork-and-rebrand-pi]

源码分叉可以通过 `package.json` 更改 CLI 名称和配置目录：

```json
{
  "piConfig": {
    "name": "my-agent",
    "configDir": ".my-agent"
  }
}
```

修改顶层 `bin` 字段可设置可执行文件名。这些设置会影响 CLI 横幅、配置路径和派生的环境变量名。

## 示例与参考 [#examples-and-references]

- [RPC 客户端](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/rpc-client.ts)：带类型的 Node.js 集成
- [RPC 扩展 UI](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/rpc-extension-ui.ts)：带扩展对话框的自定义终端客户端
- [命令行](cli.md)：启动选项与模式选择
- [JSON 事件流](json.md)：JSON 事件参考
- [RPC 协议](rpc.md)：RPC 生命周期、帧格式、错误与关闭
- [RPC 命令](rpc-commands.md)：命令与响应参考
- [RPC 扩展 UI](rpc-extension-ui.md)：扩展交互子协议
- [SDK 示例](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/sdk/)：进程内 TypeScript 集成
