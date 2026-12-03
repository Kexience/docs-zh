---
source_url: https://docs.pi.dev/latest
source_hash: sha256:c107426e88eac570e9ecbea325cb45c2a6b778a324fd6e424bd032380a65614d
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# Pi [#pi]

Pi 是一个可扩展的 AI 智能体，在终端中运行。给它一个目标和一间工作目录，它就能查看文件、执行命令、编辑内容，并完成多步骤任务。

无论是软件开发、研究笔记、写作项目、数据文件还是业余折腾，都可以用 Pi。你可以直接使用 Pi，也可以让它按你的工作流自我调整，或者用 SDK 构建由 Pi 驱动的其他应用。

## 开始使用 Pi [#start-using-pi]

初次接触 Pi？请跟随[快速入门](quickstart.md)安装 Pi、连接模型并完成第一个任务。

如果已经安装 Pi，请按目标选择下一步：

- [交互式使用 Pi](usage.md)：添加文件、执行命令、指挥进行中的工作并导出结果。
- [选择模型](models.md)，或接入订阅、API 密钥、本地模型、兼容端点。
- [继续或分叉会话](sessions.md)，在不丢失历史的情况下恢复工作或探索另一种思路。
- [配置 Pi](configuration.md)：偏好设置、工作目录、指令和可复用资源。
- [了解 Pi 如何工作](how-pi-works.md)，包括工具、上下文、会话和智能体循环。

## 定制 Pi [#customize-pi]

Pi 可以复用提示词、加载专用指令、添加可执行集成、改变终端界面、接入模型服务，并把上述资源打包分发。
使用[快速入门中的定制方式选择器](quickstart.md#choose-how-to-customize-pi)，挑选满足需求的最轻量机制。

## 自动化或嵌入 Pi [#automate-or-embed-pi]

- 一次性任务与脚本任务使用[打印模式](cli.md#invocation-and-output)。
- 使用 [JSON 事件流模式](json.md)消费单次运行产生的结构化事件。
- 使用 [RPC 模式](rpc.md)控制一个独立的 Pi 进程。
- 使用 [TypeScript SDK](sdk.md)在应用中运行 Pi。

## 查阅参考与安装信息 [#find-reference-and-setup-information]

参考页可查询 [CLI 选项](cli.md)、[设置](settings.md)、[提供商](providers.md)、[快捷键](keybindings.md)和[环境变量](environment-variables.md)。

平台相关的帮助见[终端配置](terminal-setup.md)、[Windows](windows.md)、[tmux](tmux.md)、[Android 上的 Termux](termux.md) 或[容器化](containerization.md)。

## 安全工作 [#work-safely]

Pi 的工具和扩展以 Pi 进程的权限运行。项目信任决定 Pi 加载哪些项目资源，但它不会对工具调用做沙箱隔离。在使用不受信任的文件、仓库、扩展或无人值守自动化之前，请先阅读[安全](security.md)。
