---
source_url: https://docs.pi.dev/latest/slash-commands
source_hash: sha256:8d44fc21253e7f0cdd468d0484e6a6ed50cc90f3e2b639d9e804a00f1ea93080
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 斜杠命令 [#slash-commands]

在 Pi 的终端编辑器中输入 `/`，即可搜索当前会话可用的命令。本页列出当前 Pi 版本的内置命令。

扩展、提示词模板和技能可以添加命令。因此，Pi 中的命令菜单是了解你所在会话已加载资源的准确参考。

## 模型与设置 [#models-and-settings]

| 命令 | 说明 |
|---|---|
| `/settings` | 打开设置 |
| `/model [provider/model]` | 选择模型 |
| `/thinking [level]` | 设置思考级别 |
| `/scoped-models` | 配置交互式循环所使用的模型 |
| `/login [provider]` | 添加提供商认证 |
| `/logout` | 移除提供商认证 |
| `/llama` | 管理已配置的 llama.cpp 路由器上的模型 |

## 会话与上下文 [#sessions-and-context]

| 命令 | 说明 |
|---|---|
| `/new` | 开始新会话 |
| `/resume` | 恢复另一个会话 |
| `/name [name]` | 设置会话显示名；省略时显示当前名称 |
| `/session` | 显示当前会话信息与统计 |
| `/tree` | 浏览会话树 |
| `/fork` | 从较早的用户消息创建新会话 |
| `/clone` | 在当前位置复制当前会话 |
| `/compact [instructions]` | 压缩当前上下文，可附带自定义指令 |
| `/import <path>` | 导入 JSONL 会话，保留其 ID 和工作目录 |

## 导出与分享 [#export-and-share]

| 命令 | 说明 |
|---|---|
| `/copy` | 复制最后一条助手消息 |
| `/export [path]` | 把会话导出为 HTML 或 JSONL |
| `/share` | 上传会话并返回查看链接 |
| `/bug [description]` | 为 Pi 开发者准备私密缺陷报告 |

导出或分享会话之前请先检查。会话可能包含提示词、工具参数、命令输出、文件内容以及对话期间暴露的凭据。

## 运行时与项目 [#runtime-and-project]

| 命令 | 说明 |
|---|---|
| `/trust` | 为将来的 Pi 进程保存项目信任决定 |
| `/mcp` | 管理 MCP 服务器：登录、重连、启用或禁用，以及更改暴露方式 |
| `/reload` | 重新加载快捷键、扩展、技能、模板、主题和上下文文件 |
| `/hotkeys` | 显示当前生效的键盘快捷键 |
| `/changelog` | 显示变更日志条目 |
| `/quit` | 退出 Pi |

## 由资源添加的命令 [#commands-added-by-resources]

- 扩展可以注册带自身参数和补全行为的命令。
- 每个提示词模板以其模板名提供。
- 启用技能命令时，技能以 `/skill:name` 提供。

添加或修改已发现的命令资源后请运行 `/reload`。它们的加载与命名规则见[扩展](extensions.md)、[提示词模板](prompt-templates.md)和[技能](skills.md)。
