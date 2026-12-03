---
source_url: https://omp.sh/docs/files
source_hash: sha256:ff8dd489809e8af22358b8ed466fd18d188a1f21f68da73aa7855e61436ac3d1
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 文件与 shell

> 让 omp 读取项目里的任何文件、按文本或语义搜索它，并运行命令而不淹没会话。

omp 在你的真实项目上工作，而不是粘贴进来的片段。它有四个文件工具（`read`、`grep`、`glob`、`find`）和一个 shell 工具（`bash`）。你不必自己调用它们：你描述想要什么，omp 来挑工具。本页说明每个工具能做什么，让你知道该提什么要求、怎样读结果。

要修改文件，见[编辑代码](editing.md)。

## 从一个问题开始

```sh
cd my-project
omp
```

```text
Find where refresh tokens are created. Explain the flow and cite the files. Do not edit anything.
```

omp 搜索项目、打开找到的文件的相关部分，并用路径和行号回答。每次工具调用都以可展开的卡片出现在对话里。

| 你想要 | omp 使用 |
|---|---|
| 文件、文件夹、文档、数据库或 URL 的内容 | `read` |
| 某个字符串或正则出现的每一处 | `grep` |
| 按名称或模式找文件 | `glob` |
| 实现你只能描述的行为的代码 | `find` |
| 测试、构建、git、包管理器以及其他一切 | `bash` |

## 读取文件的一部分

omp 会分段读取大文件。100 行及以上的源文件第一次返回的是大纲：保留声明，折叠长函数体。之后 omp 再重读它需要的范围。如果某个答案看起来基于大纲，就要求具体的函数或行范围。

想在提示词里指向精确位置时，可以使用同样的行选择器：

| 选择器 | 读取 |
|---|---|
| `src/app.ts:50-200` | 第 50 到 200 行 |
| `src/app.ts:50+150` | 从第 50 行起 150 行 |
| `src/app.ts:50-` | 第 50 行到结尾 |
| `src/app.ts:-60` | 最后 60 行 |
| `src/app.ts:5-16,960-973` | 同时多个范围 |
| `src/app.ts:raw` | 原样文件，不给大纲 |

想确切看到 omp 对某个路径拿到什么，在 shell 里运行 `omp read <path>`。

## 读取文档、数据与其他格式

`read` 理解的不只是文本。给出文件名，并说明你想从它得到什么。

| 来源 | omp 得到什么 | 示例 |
|---|---|---|
| 文件夹 | 两层的目录树，最新在前，带大小 | `src/` |
| PDF、`.docx`、`.pptx`、`.xlsx`、`.epub` | 转成 Markdown 的文本 | `report.pdf:50-100` |
| PDF 页面作为图片 | 渲染后的页面，用于扫描件和排版 | `report.pdf:page2.png` |
| Jupyter notebook | 可编辑的单元，而不是原始 JSON | `analysis.ipynb` |
| 图片 | 图片本身，或就它的一个问题的答案 | `shot.png?q=what error is shown` |
| SVG 作为图片 | 栅格化渲染 | `logo.svg:img` |
| 视频 | 元数据和预览拼图；按索引或时间取单帧 | `demo.mp4:90s` |
| SQLite 数据库 | 表、schema、行或查询结果 | `cache.db:sessions?limit=5` |
| JSON 或 JSONL | `jq` 过滤器的结果 | `data.json?q=.items[0]` |
| 压缩包 | 列表，或包内的某个文件 | `release.tar.zst:config/prod.yml` |
| 可执行文件 | 文件元数据（格式、架构） | `build/server` |
| 网页 | 该页面的干净文本 | `https://example.com/docs` |
| 通过 SSH 的远程文件 | 已配置主机上的 UTF-8 文件或文件夹 | `ssh://staging/etc/nginx/nginx.conf` |

### SQLite

以 `.sqlite`、`.sqlite3`、`.db` 或 `.db3` 结尾的文件按数据库打开。读取不会修改它们。

| 路径 | 返回 |
|---|---|
| `app.db` | 表及其行数 |
| `app.db:users` | 表 schema 和五行示例 |
| `app.db:users:42` | 主键为 42 的行 |
| `app.db:users?where=active=1&order=created:desc&limit=20` | 过滤后的行，默认 20 行，最多 500 行 |
| `app.db?q=SELECT count(*) FROM users` | 查询的结果 |

### 压缩包

omp 能列出并读取基于 ZIP 的文件（`.zip`、`.jar`、`.apk`、`.whl` 等）、tar 包（普通、gzip、bzip2、xz、zstd）、`.7z`、`.rar`、`.iso`、`.deb`、`.rpm`、`.asar`，以及 `.gz` 和 `.zst` 这类单流压缩文件。不会把任何内容解包进你的项目。行选择器和 `jq` 过滤器对压缩包内的文件同样有效。

### 图片与视频

接受最大 20 MiB 的图片。如果当前模型看不到图片，omp 可以把图片问题路由给具备视觉能力的模型。视频需要 `PATH` 上有 `ffmpeg` 和 `ffprobe`。

## 搜索项目

| 工具 | 找到 | 好的提示词 |
|---|---|---|
| `grep` | 匹配正则的行。遵循 `.gitignore`。 | “Find every call to `legacyAuth(`.” |
| `glob` | 按模式找文件和文件夹，最新在前。 | “List all `*.test.ts` files under `packages/api`.” |
| `find` | 匹配日常语言描述的文件和行范围，各带相关度分数。 | “Where is the retry delay computed?” |

`find` 是语义搜索。它用 `judge` 模型角色给候选打分，因此只有当该角色解析到专为判定打造的模型时才默认开启；把 `find.enabled` 设为 `on` 可以用任何判定模型。低于约 0.4 的分数是弱证据。同样的搜索也可以从 shell 用：

```sh
omp find "where the retry delay is computed" src/
```

搜索默认跳过被忽略和隐藏的文件。如果答案在构建产物、fixture 或点文件里，请点明路径并说明被忽略的文件也在范围内。

## 运行命令

omp 用 `bash` 工具运行 shell 命令：测试、构建、linter、git、包管理器和一次性脚本。命令在内置 bash 引擎里运行，自带常用工具，所以同样的命令在 macOS、Linux 和 Windows 上都能用。每条命令都从会话的工作目录开始。

```text
Run the unit tests for the parser package and fix the first failure.
```

想自己运行命令而不经过 omp，在提示词里输入 `!` 加命令。

### 长时间运行的命令

| 情况 | 会发生什么 |
|---|---|
| 命令很快结束 | omp 等待并读取输出。 |
| 命令运行超过 60 秒 | 它转入后台任务。omp 继续工作，任务结束时收到结果。 |
| omp 预计运行很久 | 它从一开始就在后台启动该命令。 |
| 开发服务器或监听器 | omp 把它作为命名服务启动，等到端口或日志行显示就绪，之后可以读它的日志、重启或停止它。 |
| 命令需要你的输入 | omp 在交互式 **Console** 浮层里打开它。你直接输入。按 `Esc` 结束。 |

默认命令在 300 秒后被停止。omp 可以设置更长的限制（最多一小时），或为必须持续运行的任务去掉限制。运行 `/jobs` 列出后台任务，`/jobs kill <id>` 取消一个。后台工作的总体说明见[子代理](subagents.md)。

### bash 卡片显示什么

- 命令，如果它在另一个文件夹里运行，还包括开头的 `cd`。
- 运行时的实时输出，然后最终输出和非零退出码以 `[exit code N]` 标出。
- 这次调用是否读了文件、写了文件，或运行了外部程序。
- 命令改动的每个文件，显示在输出下方：已存在的文件显示 diff，新建的文件显示新内容。

git、npm、cargo 等工具的啰嗦输出在模型看到之前会被精简。非常大的输出会被裁剪成开头和结尾；全文随会话保存，omp 需要时能翻页读取。

### 控制 shell 能做什么

Shell 命令遵循你的审批模式。你还可以用 `bash.patterns` 写规则来允许、询问或拒绝特定命令，并打开 `bash.gitGuard` 拒绝在主检出里丢弃或移动工作的 git 命令。见[工具审批](approvals.md)。

## 设置

在 `/settings` 或配置文件里修改这些。见[设置](settings.md)。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `read.summarize.enabled` | `true` | 对不带选择器读取的大源文件返回大纲。 |
| `read.summarize.minTotalLines` | `100` | 短于这个行数的文件完整读取。 |
| `read.defaultLimit` | `300` | 开放式读取返回的行数。 |
| `grep.contextBefore`、`grep.contextAfter` | `0` | 每处匹配前后的上下文行数。 |
| `find.enabled` | `auto` | 语义搜索的开关：`auto`、`on` 或 `off`。 |
| `find.timeoutMs` | `20000` | 单次 `find` 调用的时间预算。 |
| `bash.enabled` | `true` | 给 omp shell 工具。 |
| `bash.autoBackground.enabled` | `true` | 把长命令移到后台。 |
| `bash.autoBackground.thresholdMs` | `60000` | omp 在转后台之前等多久。 |
| `async.enabled` | `true` | 是否允许后台命令。 |
| `launch.enabled` | `true` | 允许命名服务。 |
| `bash.direnv` | `auto` | 为命令加载已允许的 `.envrc`。`off` 关闭。 |
| `shellMinimizer.enabled` | `true` | 精简啰嗦的命令输出。 |
| `tools.maxTimeout` | `0` | 任何工具超时的秒数上限。`0` 表示无限制。 |
| `pty.notify` | `on` | 交互式控制台等待输入时通知你。 |

## 限制

- 大于 20 MiB 的图片会被拒绝。
- 通过 `ssh://` 的远程读取限制为 1 MiB，且需要 POSIX 主机。
- 旧版 Office 格式（`.doc`、`.ppt`、`.xls`）和 `.rtf` 不会被转换。请先另存为现代格式或 PDF。
- 文件夹列表显示两层，每个子文件夹 12 项。要看更多请指定子文件夹。
- 搜索结果有上限。请按文件夹或文件类型缩小范围，而不是要“全部”。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| omp 找不到文件 | 路径从 omp 启动的那个文件夹解析。在项目根启动 omp，或给出完整路径。 |
| 被忽略文件夹里的文件没出现在搜索结果 | 点明该文件夹，并说明被忽略的文件也在范围内。 |
| 答案漏掉函数内部的代码 | omp 读的是大纲。要求具体的函数名或行范围，或用 `:raw`。 |
| `find` 不可用 | `judge` 角色没有合适的模型。把 `find.enabled` 设为 `on`，或改用 `grep`。见[模型与角色](roles.md)。 |
| `find` 超时 | 指定更小的文件夹，或调高 `find.timeoutMs`。 |
| PDF 几乎读不出文字 | 它是扫描件。让 omp 把某页当图片读，例如 `report.pdf:page3.png`。 |
| 命令被截断 | 它撞到了时间限制。让 omp 在后台运行它，或用更长的超时。 |
| 任务结束后后台进程还在跑 | 运行 `/jobs`，然后 `/jobs kill <id>` 或 `/jobs kill all`。 |
| 网页返回空白 | 它需要 JavaScript 或登录。让 omp 在浏览器里打开它。见 [Web 与浏览器](web.md)。 |

## 相关

- [编辑代码](editing.md)：omp 如何修改它读过的文件
- [工具审批](approvals.md)：决定哪些读取、写入和命令需要你点头
- [内置工具](tools.md)：每个工具以及如何开关它
- [子代理](subagents.md)：后台任务与并行工作
