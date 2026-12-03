---
source_url: https://omp.sh/docs/acp
source_hash: sha256:e241360c940d5d8ef8fd000ecf579f73049d68a19223dc9a62cb580a570c0aee
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 编辑器（ACP）

> 把 omp 加进 Zed、JetBrains IDE 或任何其他 ACP 编辑器，并在编辑器的智能体面板里使用它。

[Agent Client Protocol（ACP）](https://agentclientprotocol.com)让编辑器在自己的面板里托管编程智能体。编辑器显示对话、diff 和权限提示。omp 干活，用它你已在终端里使用的模型、凭据、设置和技能。

除 omp 之外无需安装任何东西。每次你打开一个线程，编辑器会替你以子进程方式启动 omp。你不用跑服务器或开端口。

想在编辑器里把 omp 放在代码旁边时用它。要用 omp 自己的界面，就在终端里运行 `omp`。想从你自己的程序驱动 omp，见 [RPC](rpc.md)。

## 开始之前

1. 在运行你项目的编辑器所在机器上[安装 omp](install.md)。
2. 登录一个模型 provider。在终端运行 `omp`，输入 `/login`，完成登录。见 [Provider](providers.md)。
3. 找到 omp 的完整路径。从 dock 或开始菜单启动的编辑器常常看不到你 shell 的 `PATH`。

```sh
command -v omp
```

每个编辑器都需要同样的两个值：

| 字段 | 值 |
| --- | --- |
| Command | `omp`，或 `command -v omp` 给出的完整路径 |
| Arguments | `acp` |

## 把 omp 加进 Zed

1. 打开命令面板并运行 **agent: open settings**。
2. 进入 **External Agents**，点 **Add Agent**，选择 **Add Custom Agent**。Zed 打开你的设置文件。
3. 在 `agent_servers` 下添加 `omp` 条目：

```json
{
  "agent_servers": {
    "omp": {
      "type": "custom",
      "command": "omp",
      "args": ["acp"],
      "env": {}
    }
  }
}
```

4. 打开 Agent Panel，开一个新线程，选择 **omp**。

如果 Zed 报告找不到该命令，把 `"omp"` 换成完整路径。想只给 omp 传某个 provider API key，放进 `env`。

## 把 omp 加进 JetBrains IDE

带 AI Assistant 的 JetBrains IDE 从 `~/.jetbrains/acp.json` 读取自定义智能体。

1. 打开 **AI Chat** 工具窗口。
2. 点它右上角的菜单按钮，选择 **Add Custom Agent**。IDE 会创建并打开 `acp.json`。
3. 用可执行文件的完整路径添加 omp：

```json
{
  "agent_servers": {
    "omp": {
      "command": "/full/path/to/omp",
      "args": ["acp"],
      "env": {}
    }
  }
}
```

4. 在 AI Chat 的智能体列表里选 **omp**。

JetBrains 在该文件的[Agent Client Protocol (ACP)](https://www.jetbrains.com/help/ai-assistant/acp.html) 文档里说明了其他选项。

## 把 omp 加进其他编辑器

任何 ACP 客户端都同理：添加一个自定义智能体，命令是 `omp`，唯一参数是 `acp`。协议站点维护着一份[客户端列表](https://agentclientprotocol.com/get-started/clients)。

编辑器询问如何登录时，omp 提供两个选择：

- **Use existing local credentials**：使用 omp 已有的登录和 API key。如果你完成了上面的步骤，选这个。
- **Set up omp in terminal**：在终端里打开 omp 自己的登录流程。只有能启动终端的编辑器才提供。

你为编辑器内置助手配置的模型 key 不会与 omp 共享。omp 用自己的。

## 在线程里工作

像在终端里那样输入请求：

```text
Rename issueToken to mintToken across this project, update every caller, and run the tests for the auth package.
```

omp 把答案流式写进面板。周围发生什么取决于编辑器支持什么：

| 如果编辑器支持 | omp 这样做 |
| --- | --- |
| 文件访问 | 通过编辑器读取文件，因此能看到未保存的改动；通过编辑器写入，因此你能在打开的缓冲区里看到编辑。 |
| 终端 | 在编辑器的终端里运行 shell 命令。 |
| 图片与附加上下文 | 接受你在消息里附加的图片和文件。 |
| 会话历史 | 列出你早先的线程，并让你重开、分叉或关闭它们。 |

没有文件访问时，omp 读写磁盘上的文件，所以请先保存缓冲区。没有终端时，omp 自己运行命令并报告输出。

一个线程就是普通的 omp 会话。你之后可以在终端里用 `omp --resume` 接着用它。见[会话](sessions.md)。

### 切换模式、模型与思考级别

omp 给编辑器三个控件。它们出现在哪里取决于编辑器。

| 控件 | 选项 |
| --- | --- |
| **Mode** | **Default**，或 **Plan**，在任何文件改动之前先调查并写出计划。 |
| **Model** | 用你当前登录 omp 能用的每个模型。 |
| **Thinking** | **Off**、**Auto**，或所选模型支持的某个级别。 |

从模式控件选 **Plan** 即以计划模式开始。omp 给你看完成的计划，等你批准之后才编辑任何东西。见[计划模式](plan.md)。

### 使用斜杠命令

编辑器的命令菜单列出在没有终端 UI 时也能工作的 omp 斜杠命令，例如 `/compact` 和 `/mcp`，以及你的技能和自定义命令。会打开终端界面的命令，例如 `/login` 和 `/quit`，不列出。请在终端里登录。

## 批准 omp 的操作

在编辑器里，omp 在最难撤销的操作之前询问：

- 运行 shell 命令；
- 删除文件；
- 移动或重命名文件，包括在更大的编辑里做这些。

编辑器显示请求和四个答案：**Allow once**、**Always allow**、**Reject** 和 **Always reject**。“Always” 答案只在当前线程有效。对文件内容的普通编辑不会询问。

如果你拒绝请求、关闭提示，或编辑器无法显示它，该操作不会运行。

要为你信任的项目停止提示，请显式选择启用。要么在[设置](settings.md)里设置审批模式：

```yaml
tools:
  approvalMode: yolo
```

要么给编辑器的启动参数加一个标志：

```json
{
  "command": "omp",
  "args": ["acp", "--approval-mode", "yolo"]
}
```

你在 `tools.approval` 里设为 `prompt` 或 `deny` 的工具仍会提示或被阻止。

想被问得比上面更多，选更严格的模式，例如 `always-ask`。那些额外问题需要能显示 omp 审批表单的编辑器；不能显示的编辑器里，该工具调用会被拒绝。见[工具审批](approvals.md)。

## 设置与 MCP 服务器

omp 在编辑器里读取与终端里相同的设置：你的全局设置，加上线程所在文件夹的项目设置。你在 `acp` 之后加的任何启动参数都会作用于该编辑器的每个线程，例如 `--model` 或 `--config extra.yml`。

MCP 服务器是例外。在 ACP 线程里由编辑器决定 omp 得到哪些 MCP 服务器，omp 不会从自己的 MCP 配置加载服务器。请在编辑器设置里添加服务器并开一个新线程。见 [MCP 服务器](mcp.md)。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| 编辑器说找不到命令 | 用 `command -v omp` 打印的完整路径作为命令。对远程项目，在远程机器上安装并登录 omp。 |
| 线程打开了但没有模型响应 | omp 没有可用的登录。在终端运行 `omp`，输入 `/login`，然后开新线程。只设在 shell 配置里的 API key 可能到不了从 dock 启动的编辑器；请放进智能体的 `env`。 |
| **Model** 里缺少你想要的模型 | 列表只包含你的登录能解锁的模型。登录该 provider，然后开新线程。 |
| omp 看不到未保存的改动 | 编辑器没有给智能体文件访问。先保存文件。 |
| 权限提示从不出现，操作失败 | 编辑器没有回答该请求。更新编辑器，或按上面设置审批模式。 |
| MCP 工具缺失 | 在编辑器里配置服务器，而不只在 omp 里配置，然后开新线程。 |
| 在终端运行 `omp acp` 打印 `omp acp: ACP server speaking JSON-RPC over stdio.` 并等待 | 这是预期行为。该命令是给编辑器启动的，不是手工运行的。按 `Ctrl+C`。 |
| 你想看编辑器和 omp 之间说了什么 | 在 Zed 里运行 **dev: open acp logs**。omp 把自己的日志写在 `~/.omp/logs/` 下。 |

## 写给构建 ACP 客户端的人

`omp acp` 通过 stdio 讲 ACP：JSON-RPC，每行一条消息。stdout 留给协议，诊断从 stderr 读。`omp --mode acp` 是同一回事。

omp 支持创建、列出、加载、续接、分叉和关闭会话。它接受提示词里的图片和嵌入上下文，以及 stdio、HTTP 和 SSE 的 MCP 服务器。客户端声明时它使用客户端的文件系统与终端能力，并通过标准权限请求索取许可。消息 schema 见 [ACP 规范](https://agentclientprotocol.com)。

## 相关

- [工具审批](approvals.md)：审批模式与逐工具策略
- [计划模式](plan.md)：**Plan** 模式做什么
- [Provider](providers.md)：第一个线程之前先登录
- [RPC](rpc.md)：omp 自己的协议，用于不属于编辑器的宿主
