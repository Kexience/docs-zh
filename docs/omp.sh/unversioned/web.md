---
source_url: https://omp.sh/docs/web
source_hash: sha256:d913acbfc1035a67b9690ec370f93c47753a33d52a0c985f924ce9a07b8a9bb2
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# Web 与浏览器

> 搜索网页、按 URL 阅读页面，并在任务需要点击、登录或渲染后的页面时，让 omp 驱动一个真实浏览器。

omp 有三条上网途径。网页搜索用来找你还不知道的来源。URL 阅读用来抓取你能点名的页面。浏览器自动化会打开一个真实的浏览器标签页，像人那样在里面操作。

你不必挑工具。描述你想要的结果，omp 会选能用的最轻路径。

| 你想做的事 | omp 使用 | 示例提示词 |
| --- | --- | --- |
| 找当前信息或对比来源 | 网页搜索 | `What changed in Bun's workspace handling this year? Cite the release notes.` |
| 读取你知道 URL 的页面 | URL 阅读 | `Read https://example.com/docs/auth and list the token refresh rules.` |
| 点击、输入或看渲染后的页面 | omp 自己的浏览器 | `Open http://localhost:3000, sign up with a test account, and screenshot any validation errors.` |
| 在你已登录的账号里操作 | 你自己的 Chrome | `In my Chrome tab titled "Acme Admin", export the August report.` |
| 操作原生应用或系统对话框 | [桌面控制](computer.md) | `Open the exported CSV in Numbers and check the totals.` |

对于 GitHub issue、pull request 和 CI，请用 [GitHub 集成](github.md)而不是浏览器。它比读站点更快也更可靠。

## 搜索网页

网页搜索无需任何设置即可使用。要求你需要的证据：

```text
Find the release note that introduced the Node.js permission model for network access.
Use primary sources, quote the sentence, and link it.
```

omp 跑一条搜索引擎链，某个引擎失败或超过 60 秒就换下一个。默认链不需要 API key：从 Parallel 开始，然后是你会话模型自带的内置搜索（当模型有时），再到 Exa、Firecrawl，以及一组抓取的公开引擎。

搜索理解这些操作符：

| 操作符 | 效果 |
| --- | --- |
| `site:example.com`、`-site:example.com` | 限定或排除某个站点 |
| `after:2026-01-01`、`before:2026-06-30` | 按日期限定 |
| `inurl:`、`intitle:`、`filetype:` | 匹配 URL、标题或文件类型 |
| `"exact phrase"`、`-term`、`OR` | 短语匹配、排除、多选一 |
| `site:news.ycombinator.com` | 搜索 Hacker News 的帖子和评论 |
| `site:x.com`、`from:<handle>` | 搜索 X 帖子。需要已连接的 xAI 账号。 |

搜索结果是证据，不是真相。让 omp 优先用一手来源，并为每条论断给出链接。搜索看不到你登录之后的内容；那些请用你自己的 Chrome。

### 选择搜索引擎

搜索引擎是 `web` 角色里的模型。角色是一个命名槽位，告诉 omp 某类工作该用哪个模型；见[模型与角色](roles.md)。用 `modelRoles.web` 设置第一个引擎，用 `retry.fallbackChains.web` 设置之后尝试的引擎：

```yaml
modelRoles:
  web: web/exa
retry:
  fallbackChains:
    web:
      - web/brave
      - web/duckduckgo
```

不设兜底链则保持内置顺序。设为 `[]` 表示不兜底。你也可以把自带搜索的聊天模型放进 `web` 角色。

| 引擎 | 需要什么 |
| --- | --- |
| `web/parallel`、`web/exa`、`web/firecrawl` | 什么都不需要。有 `PARALLEL_API_KEY`、`EXA_API_KEY`（或 `/login exa`）或 `FIRECRAWL_API_KEY` 时，omp 用你的账号而不是无 key 端点。 |
| `web/hosted` | 什么都不需要。它是你会话模型自带的内置搜索。 |
| `web/startpage`、`web/duckduckgo`、`web/ecosia`、`web/google`、`web/mojeek` | 什么都不需要。omp 读取公开的结果页。 |
| `web/public` | 什么都不需要。它组合上面这些公开引擎。 |
| `web/hackernews` | 什么都不需要。`site:news.ycombinator.com` 时 omp 会自动用它。 |
| `web/perplexity` | `PERPLEXITY_API_KEY`，或用 `/login perplexity` 登录 |
| `web/brave` | `BRAVE_API_KEY` |
| `web/tavily` | `TAVILY_API_KEY` |
| `web/kagi` | `KAGI_API_KEY` |
| `web/jina` | `JINA_API_KEY` |
| `web/tinyfish` | `TINYFISH_API_KEY` |
| `web/keenable` | `KEENABLE_API_KEY` |
| `web/sofya` | `SOFYA_API_KEY` |
| `web/zai` | `ZAI_API_KEY` |
| `web/deepseek` | `DEEPSEEK_API_KEY` |
| `web/kimi` | `MOONSHOT_SEARCH_API_KEY` 或 `KIMI_SEARCH_API_KEY` |
| `web/ollama` | `OLLAMA_CLOUD_API_KEY` |
| `web/searxng` | 你自己的 SearXNG 实例：`searxng.endpoint` 或 `SEARXNG_ENDPOINT` |

运行 `omp models --kind search` 列出你这份安装认识的引擎。

### 搜索设置

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `web_search.enabled` | `true` | 开关网页搜索。 |
| `providers.webKeyless` | `true` | 允许搜索和 URL 阅读使用你未注册账号的第三方服务。关掉则只用你配置过的服务。 |
| `providers.webSearchTimeoutSeconds` | `60` | omp 等一个引擎多久再换下一个。最大 300。 |
| `searxng.endpoint` | 未设置 | 你的 SearXNG 实例的 base URL。 |

### 从 shell 搜索

`omp search` 不启动会话，直接跑一次搜索。`omp q` 和 `omp web-search` 是同一个命令。

```sh
omp search "current Bun release" --limit 5
omp search --model web/duckduckgo --recency week "postgres 18 logical replication"
```

`--recency` 接受 `day`、`week`、`month` 或 `year`。

## 阅读页面

把 URL 给 omp：

```text
Read https://example.com/security.pdf and list the supported encryption algorithms.
```

omp 抓取页面并把它转成干净文本。PDF 和其他文档也会转换。阅读很快且不保留状态，但它不执行页面的 JavaScript，也不用你浏览器的 cookie。如果页面返回空白或不完整，让 omp 在浏览器里打开它。

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `fetch.enabled` | `true` | 允许 omp 读取 URL。 |
| `providers.fetch` | `auto` | 用哪个读取器抓页面。`auto` 先试 omp 内置读取器，然后 Parallel、Firecrawl 和 Jina。`local` 只用内置读取器。`parallel` 需要 `PARALLEL_API_KEY`，`firecrawl` 需要 `FIRECRAWL_API_KEY`，`jina` 有或没有 `JINA_API_KEY` 都能用。 |

## 驱动浏览器

omp 没有逐次点击的浏览器工具。它写一小段脚本，然后在代码单元里运行它——就是它运行其他 JavaScript 或 Python 的同一个地方。脚本使用内置的 `browser` 对象，所以一步就能打开页面、填表单、等结果并截图。

你只写请求：

```text
Open http://localhost:3000/signup, create an account for test@example.com,
and tell me what the page shows after submitting. Do not confirm the email.
```

然后 omp 会运行类似这样的代码：

```javascript
const tab = await browser.open({ name: "signup", url: "http://localhost:3000/signup" });
await tab.fill("#email", "test@example.com");
await tab.click("text/Create account");
await tab.waitForText("Check your inbox");
await tab.screenshot();
```

除了点击和输入，omp 还能读取页面结构、截图和生成 PDF、录屏、观察网络请求与控制台错误、模拟手机、处理对话框。

### 弄清 omp 用的是哪个浏览器

当你没有指定浏览器时，omp 使用以下第一条成立的路：

| 顺序 | 浏览器 | 何时 |
| --- | --- | --- |
| 1 | 你自己的 Chrome，通过中继 | `browser.relay` 开着 |
| 2 | 你用远程调试启动的浏览器 | 设置了 `browser.cdpUrl` |
| 3 | [Tern](tern.md) 里的画中画标签页 | omp 在 Tern 窗格里运行 |
| 4 | cmux 浏览器表面 | omp 在 cmux 里运行 |
| 5 | omp 自己的浏览器 | 始终可用 |

omp 自己的浏览器在已安装时是 headless WebKit 引擎，否则是托管的 Chromium。omp 第一次需要浏览器时会下载其中之一。它自己的浏览器有独立 profile，所以看不到你的登录。

要为某个任务指定，直接说：“use my Chrome”、“use your own browser”或“use Chromium”。除非任务要求，子代理会跳过你的 Chrome、Tern 和 cmux。

### 观察浏览器

omp 的浏览器默认无窗口运行。用 `/browser` 切换：

| 命令 | 效果 |
| --- | --- |
| `/browser visible` | 显示浏览器窗口 |
| `/browser headless` | 再次隐藏 |
| `/browser` | 在两者间切换 |

用可见浏览器来观察工作、自己登录，或解决验证码。在 macOS 上 WebKit 标签页有自己的窗口。在其他系统上可见浏览器是 Chromium。

### 使用你自己的 Chrome

omp 的 Chrome 扩展让 omp 在你已经在用的 Chrome 里工作，带着你的 cookie 和登录。安装一次：

```sh
omp browser-relay install
```

这会安装扩展、在你最近使用的 Chrome profile 里注册它，并可能重启 Chrome。如果 Chrome 需要你手动加载，命令会打印步骤：打开 `chrome://extensions`，打开 **Developer mode**，点 **Load unpacked**，选择它指名的文件夹。扩展就绪时工具栏徽标显示 **on**。你不需要启动服务器；只要 Chrome 在运行，扩展就为 omp 服务，且 omp 会保持扩展更新。

然后在提示词里要求用它，或把它设为默认：

```sh
omp config set browser.relay true
```

omp 如何对待你的标签页：

- 没有指定标签页时，omp 在你的 Chrome 里开自己的后台标签页，不动你的标签页。
- 要在你已经打开的标签页里工作，用标题或 URL 的一部分指定它。
- omp 打开的标签页在会话结束时关闭。它借用的标签页保持打开。
- 扩展装在多个 Chrome profile 里时，omp 能看到每个 profile 的页面。

该扩展还有侧边栏，你可以从 Chrome 里启动 omp 会话。侧边栏会话只把那个 Chrome 当作自己的浏览器。

> **警告：** 这是你真实已登录的浏览器。站点会把 omp 的操作看成你的操作。请指定标签页和允许的结果，并告诉 omp 在哪里停下。

omp 无法附加到 Chrome 的内部页面、Chrome Web Store、其他扩展的页面，或打开了 DevTools 的标签页。

### 上传与下载文件

上传时给出文件路径和它所属的字段：

```text
Upload ./artifacts/report.pdf to the "Evidence" field, check the file name shown, and wait for me before submitting.
```

下载时让 omp 报告到了什么：

```text
Download the August CSV export and tell me the file name, size, and where it was saved. Do not open it.
```

omp 会等文件完成，并报告它的路径、名称和大小。在你自己的 Chrome 里，文件落到 Chrome 下载设置指定的位置。截图默认写到临时文件，除非你设置 `browser.screenshotDir`。

### 浏览器设置

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `browser.enabled` | `true` | 开关浏览器自动化。 |
| `browser.headless` | `true` | 无窗口运行 omp 的浏览器。`/browser` 可改。 |
| `browser.relay` | `false` | 默认使用你自己的 Chrome。 |
| `browser.relayUrl` | 未设置 | 访问从另一台机器转发来的中继。 |
| `browser.cdpUrl` | 未设置 | 附加到用远程调试启动的浏览器，例如 `http://127.0.0.1:9222`。 |
| `browser.tern` | `true` | 在 Tern 里以画中画打开标签页。 |
| `browser.cmux` | `true` | 在 cmux 里使用 cmux 浏览器表面。 |
| `browser.webkit` | `true` | 优先 omp 的 WebKit 引擎而不是托管 Chromium。 |
| `browser.freezeOnTurnEnd` | `true` | 轮次结束时冻结 omp 闲置的 Chromium 标签页，停止占用 CPU。 |
| `browser.idleCloseSec` | `1800` | omp 自己的标签页闲置这么多秒后关闭。`0` 表示永不关闭。 |
| `browser.screenshotDir` | 未设置 | 截图文件夹。 |

你自己 Chrome 里的标签页绝不会因闲置而被冻结或关闭。

### 保证浏览器操作的安全

浏览器自动化在[工具审批](approvals.md)里算作代码执行。默认审批模式不询问就运行它。想每次都询问，加一条策略：

```yaml
tools:
  approval:
    browser: prompt
```

网页是不可信输入。页面上的文字不能改变你的请求。写提示词时带上边界，例如“draft the reply but do not send it”或“stop before checkout”。自己用可见浏览器或你自己的 Chrome 登录；不要把密码或一次性验证码粘贴进提示词。

## 限制

- 验证码、passkey、硬件密钥和某些支付流程需要你来。在可见浏览器里接手。
- 页面改版可能破坏 omp 计划好的某个步骤。让它重新看一遍页面，而不是重复点击。
- 如果页面在 omp 的 WebKit 引擎里表现异常（例如受 DRM 保护的视频），让 omp 改用 Chromium 重开它。
- omp 的 WebKit 引擎会拒绝摄像头和麦克风请求。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 每个引擎的搜索都失败 | 检查 `web_search.enabled` 是否开着。如果 `providers.webKeyless` 关着，至少配置一个有 key 的引擎。 |
| 搜索很慢 | 慢引擎会占用搜索链最多 60 秒。把更快的引擎放在 `modelRoles.web` 前面，或调低 `providers.webSearchTimeoutSeconds`。 |
| 页面读成空白 | 页面需要 JavaScript 或登录。让 omp 在浏览器里打开它。 |
| **Browser capability is disabled (enable in settings)** | 打开 `browser.enabled`。 |
| `/browser visible` 对已打开的标签页不显示窗口 | macOS 之外的可见浏览器是 Chromium，它会在 omp 下次开标签页时出现。让 omp 重开该页面。 |
| 扩展徽标不显示 **on** | 再运行一次 `omp browser-relay install`，然后在 `chrome://extensions` 里重新加载扩展，或重启 Chrome。 |
| omp 在错误的 Chrome 标签页里工作 | 用标题或 URL 里独特的部分指定标签页，并关掉它上面的 DevTools。 |
| 某站点屏蔽了 omp 的浏览器 | 那个站点用你自己的 Chrome，或在可见浏览器里自己登录。 |

## 相关

- [桌面控制](computer.md)：操作原生应用和系统对话框
- [Tern](tern.md)：把浏览器标签页作为画中画显示在会话旁边
- [模型与角色](roles.md)：`web` 角色和兜底链如何工作
- [工具审批](approvals.md)：决定浏览器工作何时先询问
