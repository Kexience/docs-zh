---
source_url: https://omp.sh/docs/collab
source_hash: sha256:fc376b38d1c79b49c6eb8997f1bd9b3f90457a2992db9ce3cf37bb4db2f36901
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 协作与推流

> 让队友加入你的实时会话、把你的终端播给观众，或录制会话稍后回放。

omp 有三种方式把会话展示给别人。它们的区别在于谁能操作，以及什么数据会离开你的机器。

| 你想做的事 | 使用 |
|---|---|
| 一起处理一个会话。队友可以提示和打断。 | `/collab` |
| 让人旁观会话而不动手。 | `/collab view` |
| 把你的终端播给观众，并带聊天。 | `omp stream` |
| 录下会话，稍后回放或发布。 | `/record`，然后 `omp play` 或 `omp clip` |

想发送一份对话快照而不是实时视图，用 `/share`。见[会话](sessions.md)。

## 共享实时会话

在你想共享的会话里运行：

```text
/collab
```

omp 打印两种加入方式，并给出浏览器链接的二维码：

```text
Collab session started!
 • Join from another terminal: omp join "mgAYTZwEnpRQtca0CTgn-Q.gdJUbTovD94ofDaa8YvhY0-ty16w4fn8PgB6PLnoA30"
 • or any web browser: my.omp.sh/#mgAYTZwEnpRQtca0CTgn-Q.gdJUbTovD94ofDaa8YvhY0-ty16w4fn8PgB6PLnoA30
```

把其中一条发给队友。他们有三种加入方式：

- **从 shell：** `omp join "<link>"`
- **从运行中的 omp 会话：** `/join <link>`
- **从浏览器：** 打开网页链接。无需安装 omp。

omp 里的访客会在自己的终端里看到同一个会话，含实时输出、工具调用和状态栏。智能体和所有工具仍在你的机器上运行。访客运行 `/leave`，或你停止共享时，他们之前的会话会回来。

要停止，运行 `/collab stop`。

## 决定访客能做什么

链接决定访问级别。

| 来自 | 访客可以 |
|---|---|
| `/collab` | 读取整个会话、发送提示词、用 `Esc` 打断智能体、回答智能体提出的问题，并在智能体中心里引导、杀掉或复活你的子代理。 |
| `/collab view` | 实时读取一切，包括子代理对话记录。不能提示、打断或控制智能体。 |

访客的提示词会带名字出现在所有人的对话记录里。用 `collab.displayName` 设置你的名字；默认是操作系统用户名。

访客不能在你的机器上换模型、压缩、续接或运行 shell 命令。这些留在主机一侧。访客在只读链接上尝试操作时会看到 **This collab link is read-only**。

只读房间生效时运行 `/collab` 会用一个全控制房间替换它。旧链接上的访客需要新链接。

## 协作命令

| 命令 | 作用 |
|---|---|
| `/collab` | 以全控制开始共享，或再次显示当前链接。 |
| `/collab view` | 开始只读共享，或打印当前房间的只读链接。 |
| `/collab <relay>` | 通过指定中继开始共享。 |
| `/collab status` | 显示链接和已连接的人。 |
| `/collab list` | 列出这台机器上所有正在共享的 omp 会话。不显示链接。 |
| `/collab stop` | 停止共享。 |
| `/join <link>` | 以访客身份加入共享会话。 |
| `/leave` | 以访客身份离开，或作为主机停止共享。 |

一个链接属于一个会话。如果你运行 `/new`、`/resume` 或 `/fork`，房间会关闭、访客被断开。他们绝不会通过旧链接看到别的会话。

## 自动共享每个会话

把 `collab.autoStart` 设为在每个交互式会话启动时就托管它，无需运行 `/collab`：

| 取值 | 效果 |
|---|---|
| `off`（默认） | 只在你运行 `/collab` 时共享。 |
| `view` | 托管每个会话。只能分发只读链接。 |
| `control` | 托管每个会话。可以分发能提示会话的链接。 |

要为自动启动的会话取得链接，在其中运行 `/collab`，或从另一个终端索取：

```sh
omp collab list
omp collab link <instanceId>
omp collab link <instanceId> --view
```

`omp collab list` 显示每个正在共享的会话及其实例 ID、PID、目录和模型。`omp collab link` 打印其中一个的浏览器链接；`--view` 索取只读链接。两者都接受 `--json`。

## 直播你的终端

`omp stream` 把你的 omp 会话播到 `live.omp.sh/<username>` 的公开页面上，并带一栏聊天。观众看到你终端显示的内容，不能往会话里打字。

推流需要 Stencil 账号，且仅限邀请。登录一次：在 omp 里运行 `/login` 并选择 **Stencil (invite only)**。你的 Stencil 用户名就是频道名。

1. 在你的项目目录里启动推流：

   ```sh
   omp stream --title "Refactoring the parser"
   ```

2. 在另一个终端里，在同一目录启动 `omp`。推流期间启动的每个交互式会话都会作为独立窗格加入。它的状态栏显示 **● LIVE** 和观众数。

3. 在推流终端里按 `Ctrl+C` 下线。

在你启动 `omp stream` 时已经在运行的会话不会被接入。请重启它们。

推流终端是一个聊天控制台。输入消息按 `Enter` 以频道主身份聊天。`/title <text>` 改标题，`/quit` 停止推流。

| 参数 | 默认 | 作用 |
|---|---|---|
| `--title <text>` | 目录名 | 推流标题，最多 120 字符。 |
| `--server <url>` | `stream.serverUrl` | 使用的推流服务器。 |
| `--no-tui` | 关 | 用普通行日志代替全屏控制台。 |

## 录制并回放会话

在任何交互式会话里运行 `/record` 开始录制屏幕。状态栏显示 **● REC**。再运行一次 `/record` 停止。omp 打印文件保存位置：

```text
Saved 4m12s recording to /tmp/omp-recordings/2026-09-22T10-00-00-1a2b3c4d.ompcast · replay: omp play · share: omp clip
```

录制文件保存在系统临时目录下的 `omp-recordings` 文件夹里。录制不需要账号，并且可以与直播同时进行。

在终端里回放：

```sh
omp play                      # newest recording
omp play <file> -s 2 -i 1     # 2x speed, pauses capped at 1 second
```

回放期间 `Space` 暂停与继续。`q`、`Esc` 或 `Ctrl+C` 退出。

把录制发布成 `live.omp.sh` 上的短片：

```sh
omp clip -t "Streaming the lexer" -d "Rewrote the tokenizer live"
```

`omp clip` 上传最新的录制或你指定的文件，并打印短片的页面。它需要与 `omp stream` 相同的 Stencil 登录。

## 隐私

**协作。** 会话数据在离开你的机器之前已加密。中继在你和访客之间传递消息，但读不到内容。密钥是链接的一部分，所以链接是保护会话的唯一屏障：

- 任何拿到完整链接的人都能读取会话并驱动你的智能体，而它会在你的机器上运行工具。请像对待密码一样对待它。
- 任何拿到只读链接的人都能读到会话里的一切，包括智能体显示的文件内容。
- 访客加入时会收到之前的对话，而不仅是之后发生的事。
- Advisor 的对话记录不会发给访客。

**推流与录制。** 观众得到的是渲染后的屏幕，不是会话数据。一行内容离开会话之前，omp 会用 `••••••` 遮掉密钥：

- 名字看起来像密钥的环境变量值，以及目录 `.env` 文件里的每个值；
- `.omp/secrets.yml` 和 `~/.omp/agent/secrets.yml` 里的条目；
- 常见凭据格式，例如 provider API key、JWT 和私钥块；
- 任何匹配你加到 `stream.redactPatterns` 的模式的内容。

> **警告：** 脱敏只抓住 omp 能识别的密钥。omp 从未见过的、格式特殊的 token 会被显示。推流是公开的，已经发出的一行无法收回。你在推流控制台里打的聊天消息不会被脱敏。

屏幕上的其他一切都对观众可见：你的提示词、文件内容、命令输出和路径。录制在捕获时同样脱敏，所以短片上传的内容正是录制文件里的内容。

见[哪些数据会离开你的机器](privacy.md)。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `collab.relayUrl` | `wss://my.omp.sh` | 未传中继时 `/collab` 使用的中继。 |
| `collab.webUrl` | 空 | `/collab` 链接里用的浏览器页面。留空则从中继推导。 |
| `collab.displayName` | 操作系统用户名 | 展示给其他参与者的名字。 |
| `collab.autoStart` | `off` | 托管每个交互式会话：`off`、`view` 或 `control`。 |
| `stream.serverUrl` | `https://live.omp.sh` | `omp stream` 和 `omp clip` 使用的服务器。 |
| `stream.redactPatterns` | 空 | 在推流和录制中额外要遮掉的正则表达式。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **This collab link is read-only** | 你用只读链接加入的。请主机运行 `/collab` 并发送完整链接。 |
| **Collab ended: …** | 中继关闭了房间，或连接落后太多。再运行 `/collab` 并把新链接发给访客。开着 `collab.autoStart` 时，omp 会自行托管替代房间。 |
| 访客的链接失效了 | 主机切换了会话或停止了共享。链接不会延续到另一个会话。 |
| `omp collab link` 以 `stale_generation` 失败 | 你列出之后该会话开了新房间。再运行一次 `omp collab list`。 |
| **stream: a stencil.so account is required: run omp and use /login → Stencil, or set STENCIL_API_KEY** | 用 `/login` 登录并选择 **Stencil (invite only)**。 |
| 某个会话没有出现在推流里 | 它是在 `omp stream` 之前、或在另一个目录里启动的。在推流目录里重启它。 |
| **no recordings in …; start one with /record** | `omp play` 和 `omp clip` 没找到可用的录制。先录一次会话，或传入文件路径。 |
| **omp play needs an interactive terminal** | 直接在终端里运行 `omp play`，不要通过管道。 |

## 相关

- [会话](sessions.md)：把完成的对话作为链接共享或导出
- [哪些数据会离开你的机器](privacy.md)：omp 发出什么、发往何处的全貌
- [子代理](subagents.md)：协作访客可以使用的智能体中心
- [CLI 参考](cli.md)：`omp join`、`omp collab`、`omp stream`、`omp play` 和 `omp clip` 的全部参数
