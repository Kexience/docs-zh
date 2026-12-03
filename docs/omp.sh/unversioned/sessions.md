---
source_url: https://omp.sh/docs/sessions
source_hash: sha256:7e4c312670a4aa9698028d6423191d31443f6bf0e5cee7beca13c82b0f5c3094
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 会话

> 跨项目续接工作、给重要线索命名并固定、移动或安排会话、导出或共享副本，并清理旧历史。

omp 会在消息和工具调用完成时自动保存对话——没有保存命令。每个保存的会话都属于你启动它时所在的工作目录。

随时退出，并在同一个文件夹里接着上次继续：

```sh
cd ~/work/api
omp -c
```

`-c` 续接本终端在当前目录的最后一个会话（或该目录最近修改过的会话，若不存在则新开一个）。如果你不想把某次运行写到磁盘，用 `omp --no-session` 启动。

## 开始、继续与续接

| 你想做的事 | 命令 |
| --- | --- |
| 开始一个新的已保存会话 | `omp`，或在 omp 里 `/new` |
| 清空模型上下文但保留同一会话 | `/clear` |
| 重置 provider 的流状态而不改变对话记录 | `/fresh` |
| 继续本目录里最近的会话 | `omp -c` |
| 交互式挑选一个已保存会话 | `omp -r`，或在 omp 里 `/resume` |
| 按 ID 前缀或文件路径续接指定会话 | `omp -r <id-or-path>`，或 `/resume <id>` |
| 启动时总是续接最近的会话 | `omp config set autoResume true` |
| 导入本地 Claude Code 或 Codex 会话 | `omp --from-claude`、`omp --from-codex`，或 `/resume @claude`、`/resume @codex` |

用 `/session info` 显示当前会话的 ID、标题、文件路径、工作目录和激活模式。简短且唯一的 ID 前缀可用于 `-r`、`/resume`、`/pin`、`/unpin` 和 `--fork`。

## 搜索并浏览续接选择器

在 shell 里运行 `omp -r`，或在 omp 里运行 `/resume`。默认情况下，选择器只打开当前仓库的会话（`session.worktreeScope: repo`，含兄弟工作区；设为 `directory` 则仅限该目录）。

按标题、会话 ID、文件夹路径或匹配段落搜索——包括长会话深处的提示词。固定的会话始终排在最前，**interrupted**、**aborted**、**error** 等状态徽标会标出未完成的运行。

| 按键 | 作用 |
| --- | --- |
| `Enter` | 续接高亮的会话。 |
| `Tab` | 在 **current folder** 和 **all projects** 之间切换（全项目视图会在每条结果前加文件夹）。 |
| `Up` / `Down`、`PageUp` / `PageDown` | 在结果间移动。 |
| `Home` / `End` | 跳到第一条或最后一条结果。 |
| `F2` | 重命名高亮的会话。 |
| `Alt+K` / `Alt+Shift+K` | 固定或取消固定高亮的会话。 |
| `Delete`，或搜索为空时按 `Backspace` | 确认后删除高亮的会话。 |
| `Escape` | 先清除搜索词，再关闭选择器。 |

当你从另一个已存在的目录续接会话时，omp 会把工作目录切到与之匹配的位置。如果记录下来的目录已不存在，交互式启动会提供把会话改根到你当前目录的选项。

## 命名、固定与删除

### 命名与固定

给重要会话一个清晰的标题，而不是依赖首条消息的预览：

```text
/rename Streaming importer investigation
/pin
```

- `/rename [title]` 设置标题；省略 `<title>` 则根据对话生成一个。
- `/pin [session-id]` 把会话固定到续接列表顶部（切换）。
- `/unpin [session-id]` 显式取消固定。

把会话移到另一个文件夹时，固定状态会跟着走。

> **注意：** `/session pin [account]` 与 `/pin` 不是一回事：它把已保存的 OAuth 账号固定到本会话的当前 provider，而不是把会话固定在续接选择器里。

### 删除

| 操作 | 会发生什么 |
| --- | --- |
| 在 `/resume` 里按 `Delete` / `Backspace` | 确认后删除高亮会话及其产物。 |
| `/session delete` | 删除当前会话并回到会话选择器。 |
| `/delete` | 删除当前会话并立即开始一个新会话。 |
| `/new` | 把当前会话留在磁盘上，开始一个新会话。 |

删除是永久的。如果你之后可能还需要对话记录，先运行 `/export` 或复制 `/session info` 显示的 JSONL 文件。

## 移动会话、文件夹与机器

- **把当前会话移到另一个目录**：运行 `/move <path>`。omp 会移动已保存的会话及其产物，更新工作目录，并把会话列在目标文件夹下。
- **把当前会话移进新的工作区**：运行 `/wt [branch]`（别名 `/worktree`），创建包含当前改动的工作区并把会话迁进去。
- **在磁盘上移动项目文件夹**：关闭该文件夹里打开的 omp 会话，然后运行 `omp mv <source> <destination>`。它在同一文件系统上移动目录，连同已保存的 omp 会话、提示词历史和回顾一起搬走。
- **添加额外的工作区目录**：用 `/add-dir <path>`、`/remove-dir <path>` 和 `/dirs` 在一个会话里跨多个根目录工作。
- **把会话传到另一台机器**：

```sh
omp session pack <session-id-or-jsonl> /tmp/session.tar
omp session unpack /tmp/session.tar --cwd ~/src/project
omp session moved <session-id-or-jsonl> --to cloud
```

`pack` 把会话连同其产物和图片块打包。`unpack` 把它安装到 `--cwd` 下（并打印新的会话文件路径）。`moved` 把留在原处的副本标记为过期，这样之后续接它会干净地分叉，而不是悄悄产生分歧。用 `omp session lease [--json] -- <session-id>...` 检查某个运行中的 omp 进程当前是否占有某个会话。

## 安排稍后发送的提示词

用 `/schedule` 在延迟之后、在某个本地时钟时间、或当你的 provider 限流重置时自动发送一条提示词：

```text
/schedule 45m Check whether the staging deploy finished and summarize any errors
/schedule 14:05 Run the integration suite and open a PR if green
/schedule reset Continue migrating the remaining callers
```

接受的时间格式：

- **时长**：`d`、`h`、`m`、`s` 的组合（例如 `30m`、`2h30m`、`1d`）。
- **时钟时间**：24 小时或 12 小时本地时间（例如 `14:05`、`9pm`、`7:30am`），指向下一次出现的时间。
- **限流重置**：`reset` 或 `limit` 在当前 provider 的限流窗口重置后 30 秒安排该提示词。

已安排的提示词会随会话跨重启和续接保留。如果到点时某轮正在运行，它排在该轮之后；如果到点时 omp 已关闭，则在你以交互方式续接时触发。用 `/schedule`（或 `/schedule list`）和 `/schedule cancel <id>|all` 查看或取消待发提示词。

## 导出、分享与查看产物

- **导出本地 HTML**：`/export [path]`（或 `omp --export <session.jsonl> <out.html>`）写出一个自包含的只读 HTML 文件。HTML 导出无法续接。
- **分享加密链接**：`/share`（或 `omp share <session-id-or-path>`）在客户端加密快照并上传加密数据块。解密密钥留在 URL 片段里，不发给服务器。密钥脱敏默认开启，但任何拿到完整 URL 的人都能读到快照——分享前先检查。
- **复制或导出对话记录**：
  - `/dump` 把纯文本对话记录复制到剪贴板，并把原始 LLM 请求 JSON 写入临时文件。
  - `/dump all` 写出一个 zip，包含主对话记录、LLM 请求 JSON 和子代理文件。
  - `/dump anon`（或 `omp anonymize`）写出脱敏 zip，内容替换为一致的模拟 token，同时保留元数据。
- **交接一份可编辑的副本**：发送 `/session info` 报告的 JSONL 文件。接收方用 `omp --fork ./received-session.jsonl` 把它干净地分叉到自己的检出里。
- **查看会话文件与追踪**：运行 `/local [name]`（或按 `Alt+G`）在 `$EDITOR` 里打开会话的 `local://` 暂存或外溢文件，或用 `/trace` 在本地统计仪表板里打开本会话的追踪。

## 重启与崩溃恢复

- **干净重启**：在 omp 里运行 `/restart`，用相同启动参数重启并续接当前会话及其运行中的子代理。
- **崩溃或终端重启后恢复**：用 `omp --restore` 启动（在 [Tern](tern.md) 里自动生效），或回到项目目录运行 `omp -c`。
- **突然停止后核对**：omp 保留崩溃前完成的每个条目，忽略不完整的尾部记录。在 `omp -r` 里检查标记为 **interrupted** 的会话，阅读待处理工具的警告，并在重跑命令前确认外部副作用。

## 清理旧会话（`omp gc`）

运行 `omp gc` 查看存储清理（默认试运行），然后加 `--apply` 执行：

```sh
omp gc
omp gc --apply
omp gc --stale --compress --apply
```

默认情况下，`omp gc --apply` 会清扫未被引用的数据块（`--blobs`）、归档冷会话（`--archive`），并对数据库 WAL 文件做检查点（`--wal`）。另外三个阶段需要显式开启：

- `--stale`：清理悬空的会话标记，以及旧的调试报告或协作副本。
- `--compress`：对闲置会话文件应用透明的文件系统压缩（APFS、NTFS）。
- `--strip`：从旧的闲置会话里剥离 provider 重放数据（签名、加密推理、缓存响应）。

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `autoResume` | `false` | 裸 `omp` 时自动继续最新的项目会话。 |
| `session.worktreeScope` | `repo` | `repo` 在续接选择器的当前文件夹里包含兄弟 Git 工作区；`directory` 仅限确切目录。 |
| `gc.coldArchiveAfterDays` | `30` | 会话至少闲置这么多天后，`omp gc --archive` 才归档它。 |
| `gc.retainNewestGlobal` | `20` | 全局至少保留不归档的最新会话数。 |
| `gc.retainNewestPerCwd` | `10` | 每个工作目录至少保留不归档的最新会话数。 |
| `gc.autoCompress` | `false` | 交互式启动时每天最多运行一次分离的 `omp gc --compress --apply`。 |

## Profile、位置与隐私

会话按 **profile**（`omp --profile <name>`）和**工作目录**划分。默认 profile 把会话存在 `~/.omp/agent/sessions/`；命名 profile 存在 `~/.omp/profiles/<name>/agent/sessions/`。传入 `--session-dir <path>` 可把会话存储和续接放在自定义目录。

已保存的会话可能包含源码摘录、工具输出、文件路径以及命令打印出来的密钥。请像对待源码和凭据一样谨慎对待你的会话目录。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| 续接选择器说没有会话 | 按 `Tab` 查看所有项目，确认启动时用了相同的 `--profile` 或 `--session-dir`，或在原会话里查看 `/session info`。 |
| `omp -c` 打开了错误的会话 | `-c` 优先本终端的最后一个会话，其次是文件夹里最新的会话。用 `omp -r`，或用 `/rename` 和 `/pin` 标记你的主会话。 |
| 找不到某个会话 ID | 在 `/resume` 里按 `Tab` 跨所有项目搜索，使用更长的 ID 前缀，或切回原来的 `--profile`。 |
| `/fork` 或 `/delete` 不可用 | 等待或中止任何流式生成的轮次。用 `--no-session` 启动的会话没有文件可分叉或删除，全新的空会话也还没有保存文件。 |
| `/schedule reset` 提示重置时间未知 | 当前 provider 尚未报告重置时间。改用时长（`2h30m`）或时钟时间（`14:05`）。 |
| 项目文件夹在 omp 之外被重命名了 | 在交互式终端按 ID 续接，把会话改根到你当前目录；或者下次用 `omp mv` 一起移动文件夹和会话。 |

## 相关

- [会话树](session-tree.md)：回退到更早的轮次、就地开分支，或分叉成新会话。
- [上下文与压缩](context.md)：上下文填满时压缩、交接或抖掉长会话。
- [记忆](memory.md)：让 omp 在不同会话之间携带事实。
- [会话格式](session-format.md)：供脚本和工具使用的磁盘 JSONL 结构。
