---
source_url: https://opencode.ai/docs/cli/commands/
source_hash: sha256:1380735816dfb290cc01fc2eedaf204dabbce774131c6f7de60e3201bb05e589
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# CLI 命令

每个命令都接受 `--help` 来查看完整的标志列表，例如 `opencode run --help`。部分由服务器支持的命令接受 `--standalone` 以运行私有服务器，或接受 `--server <url>` 以指定特定的服务器；请查看命令的帮助以了解其支持的标志。

## run

发送一条消息并打印回复，而不打开交互式界面。

```bash
$ opencode run "Explain this repository"
```

### CI

在 CI 中，将 provider API key 作为 secret 传入，并使用 standalone 模式，以便私有服务器能够接收到它。例如，以下 GitHub Actions job 会审查已检出的仓库：

```yaml
name: OpenCode review
on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install --global @opencode/cli
      - run: opencode run --standalone --model anthropic/claude-sonnet-5-5 "Review this repository for correctness and summarize any issues."
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

选择模型。

```bash
$ opencode run --model anthropic/claude-sonnet-5-5 "Refactor parseToken"
```

继续上一个会话。

```bash
$ opencode run --continue "Now handle the expired case"
```

为脚本输出以换行分隔的 JSON。

```bash
$ opencode run --format json "List the TODO comments"
```

将文件附加到消息中。

```bash
$ opencode run --file src/server.ts --file src/client.ts "Review these for bugs"
```

使用特定的 agent 运行。

```bash
$ opencode run --agent build "Fix the failing test"
```

继续特定的会话。

```bash
$ opencode run --session ses_4f2a1c "Check edge cases"
```

自动批准未被明确拒绝的权限。

```bash
$ opencode run --auto "Fix the failing test"
```

以已归档状态创建会话，使脚本化或 CI 运行不出现在会话列表和收件箱中。会话仍然存在：`opencode session list` 会包含它，你可以通过 ID 打开它。

```bash
$ opencode run --archived "Review this diff"
```

查看所有子命令和标志。

```bash
$ opencode run --help
```

## mini

启动最小化的交互式界面，而非全屏 TUI。

```bash
$ opencode mini
```

继续上一个会话。

```bash
$ opencode mini --continue
```

使用模型和初始提示词启动。

```bash
$ opencode mini --model anthropic/claude-sonnet-5-5 --prompt "Summarize this repository"
```

继续特定的会话。

```bash
$ opencode mini --session ses_4f2a1c
```

查看所有子命令和标志。

```bash
$ opencode mini --help
```

## session

管理会话。

```bash
$ opencode session list
```

限制列表数量并打印 JSON。

```bash
$ opencode session list --max-count 20 --format json
```

删除一个会话及其子会话。

```bash
$ opencode session delete ses_9c1b08
```

将会话数据导出为 JSON。

```bash
$ opencode session export ses_4f2a1c
```

导出时对敏感的对话记录和文件数据进行脱敏。

```bash
$ opencode session export ses_4f2a1c --sanitize
```

从 JSON 文件或 URL 导入会话数据。

```bash
$ opencode session import session.json
```

导入到指定目录。

```bash
$ opencode session import session.json --directory ~/code/project
```

查看所有子命令和标志。

```bash
$ opencode session --help
```

## auth

管理 AI provider 和凭据。

```bash
$ opencode auth list
```

以 JSON 列出它们。

```bash
$ opencode auth list --format json
```

登录到一个 provider。

```bash
$ opencode auth login anthropic
```

使用特定的认证方式登录。

```bash
$ opencode auth login anthropic --method key
```

登出已保存的账户。

```bash
$ opencode auth logout anthropic work
```

切换某个集成的活动账户。

```bash
$ opencode auth switch anthropic work
```

导出已保存的凭据，并在另一台机器上导入它们。该文件包含机密信息。

```bash
$ opencode auth export anthropic > credentials.json
$ opencode auth import credentials.json
```

查看所有子命令和标志。

```bash
$ opencode auth --help
```

## models

列出所有可用的模型。

```bash
$ opencode models
```

查看所有子命令和标志。

```bash
$ opencode models --help
```

## mcp

管理 MCP（Model Context Protocol）服务器。

```bash
$ opencode mcp list
```

添加一个远程服务器。

```bash
$ opencode mcp add context7 --url https://mcp.context7.com/mcp
```

将本地服务器添加到全局配置。

```bash
$ opencode mcp add everything --global -- npx -y @modelcontextprotocol/server-everything
```

添加带有环境变量的本地服务器。

```bash
$ opencode mcp add everything --env LOG_LEVEL=debug -- npx -y @modelcontextprotocol/server-everything
```

添加带有 header 的远程服务器。

```bash
$ opencode mcp add context7 --url https://mcp.context7.com/mcp --header CONTEXT7_API_KEY=secret
```

使用支持 OAuth 的远程服务器进行认证。

```bash
$ opencode mcp auth sentry
```

移除服务器已存储的 OAuth 凭据。

```bash
$ opencode mcp logout sentry
```

查看所有子命令和标志。

```bash
$ opencode mcp --help
```

## plugin

管理插件。

```bash
$ opencode plugin list
```

包含内置的服务器插件。

```bash
$ opencode plugin list --builtin
```

安装插件并将其添加到全局配置。

```bash
$ opencode plugin add @example/opencode-tui
```

检查包插件的更新。

```bash
$ opencode plugin check
```

更新包插件。

```bash
$ opencode plugin update
```

从全局配置中移除插件。

```bash
$ opencode plugin remove @example/opencode-tui
```

查看所有子命令和标志。

```bash
$ opencode plugin --help
```

## stats

显示可分享的使用统计信息。

```bash
$ opencode stats
```

显示最近 7 天。

```bash
$ opencode stats --days 7
```

显示模型使用情况。

```bash
$ opencode stats --models
```

显示成本和 token 详情。

```bash
$ opencode stats --cost
```

打印 JSON 而非报告。

```bash
$ opencode stats --json
```

仅显示当前项目。

```bash
$ opencode stats --project .
```

查看所有子命令和标志。

```bash
$ opencode stats --help
```

## serve

启动 API 和 web 服务器。参见 [Web](../web/index.md)。

```bash
$ opencode serve
```

绑定到固定端口上的所有接口。

```bash
$ opencode serve --hostname 0.0.0.0 --port 4096
```

允许来自其他源的浏览器客户端。

```bash
$ opencode serve --cors https://app.example.com
```

查看所有子命令和标志。

```bash
$ opencode serve --help
```

## pair

打印一次性链接，以及第一个链接的二维码，用于将浏览器或应用登录到服务器。链接在 5 分钟后过期且仅可使用一次。

```bash
$ opencode pair
```

在链接中使用外部 URL。

```bash
$ opencode pair --url https://dev.example.com
```

通过 OpenTunnel 远程地址从任意位置进行配对。这会将服务器暴露到互联网，因此首次启用远程访问时，它会说明这一点并要求你接受。参见 [远程访问](../web/index.md#remote-access)。

```bash
$ opencode pair --remote
```

无需提示即接受，例如在没有终端的脚本中。

```bash
$ opencode pair --remote --yes
```

查看所有子命令和标志。

```bash
$ opencode pair --help
```

## service

管理后台服务器。参见 [Web](../web/index.md)。

```bash
$ opencode service start
```

重启它。

```bash
$ opencode service restart
```

显示其状态。

```bash
$ opencode service status
```

停止它。

```bash
$ opencode service stop
```

读取一项设置。

```bash
$ opencode service get hostname
```

设置一项设置。

```bash
$ opencode service set hostname 0.0.0.0
```

允许额外的 CORS 源。

```bash
$ opencode service set cors https://app.example.com
```

向服务器进程传递环境变量。

```bash
$ opencode service set env OPENCODE_LOG_LEVEL DEBUG
```

将设置重置为默认值。

```bash
$ opencode service unset hostname
```

查看所有子命令和标志。

```bash
$ opencode service --help
```

## reload

在不重启服务器的情况下重新加载配置。运行中的会话会在下一个步骤边界使用新的服务继续。

```bash
$ opencode reload
```

## api

向正在运行的服务器发起请求。

```bash
$ opencode api GET /api/session
```

使用查询参数调用操作 ID。

```bash
$ opencode api session.list --param limit=10
```

发送 JSON 请求体。

```bash
$ opencode api session.create --data '{"title": "New session"}'
```

添加请求 header。

```bash
$ opencode api GET /api/session -H "accept: application/json"
```

查看所有子命令和标志。

```bash
$ opencode api --help
```

## acp

通过 stdin 和 stdout 启动用于编辑器集成的 Agent Client Protocol 服务器。它会一直运行，直到客户端关闭连接。

```bash
$ opencode acp
```

查看所有子命令和标志。

```bash
$ opencode acp --help
```

## debug

提供调试和故障排查工具。

```bash
$ opencode debug agents
```

列出配置来源。

```bash
$ opencode debug config
```

写入运行中的后台服务器的堆快照并打印其路径。

```bash
$ opencode debug heap-dump
```

将快照写入你选择的目录。

```bash
$ opencode debug heap-dump --directory ./snapshots
```

显示全局路径。

```bash
$ opencode debug paths
```

打印单个路径。

```bash
$ opencode debug paths db
```

查看所有子命令和标志。

```bash
$ opencode debug --help
```

## upgrade

将 OpenCode 升级到最新版本或指定版本。别名：`update`。

```bash
$ opencode upgrade
```

使用指定的包管理器升级到指定版本。

```bash
$ opencode upgrade 2.0.21 --method bun
```

查看所有子命令和标志。

```bash
$ opencode upgrade --help
```

## uninstall

停止后台服务，移除全局缓存，并卸载 OpenCode。会话数据、配置和状态不会被移除。

```bash
$ opencode uninstall
```

预览将会被移除的内容。

```bash
$ opencode uninstall --dry-run
```

查看所有子命令和标志。

```bash
$ opencode uninstall --help
```
