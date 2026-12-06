---
source_url: https://nextjs.org/docs/app/guides/ai-agents
source_hash: sha256:89c845e14bf30517a9483132024900f5c606e7ec4f7e7b3c3bfaa4e84a8de3dc
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 如何支持 AI 编程代理

AI 编程代理可能依赖早于项目所安装 Next.js 版本的训练数据。为了帮助代理使用当前的 API 并验证其工作，Next.js 提供并评测了与版本匹配的文档、受管项目指令、代理引导的升级、运行时工具、结构化错误、可复用的 Skills 以及可选的代理反馈。结果见 [Next.js agent evaluations](https://nextjs.org/evals)。

更多背景，请阅读 [Next.js 16.2](https://nextjs.org/blog/next-16-2-ai) 和 [Next.js 16.3](https://nextjs.org/blog/next-16-3-ai-improvements) 中引入的 AI 工具。

<span id="step-1-point-agents-at-the-bundled-docs" />

## 与版本匹配的文档

Next.js 16.2 及更高版本包含与所安装框架版本匹配的文档。文档位于 `node_modules/next/dist/docs/`，其结构与 [Next.js 文档站点](https://nextjs.org/docs/docs)一致：

```txt
node_modules/next/dist/docs/
├── app/
│   ├── getting-started/
│   ├── guides/
│   └── api-reference/
├── pages/
├── architecture/
├── messages/
├── index.md
└── llms.txt
```

随包附带的副本让编程代理无需网络请求或外部查询，就能访问项目所支持的 API 与模式。[升级 Next.js](../getting-started/upgrading.md) 也会更新随包附带的文档。

较旧的包使用带编号的路径，例如 `01-app/02-guides/`。如果你的 `AGENTS.md` 中包含由 `agents-md` codemod 生成的文件索引，请在升级后重新运行该 codemod 以刷新其中的路径。

在包含 `llms.txt` 的版本中，可以按主题、标题或文件名检索索引。例如，检索“modal”会通过描述找到 Intercepting Routes 页面：

```bash title="macOS or Linux"
grep -i 'modal' node_modules/next/dist/docs/llms.txt
```

```powershell title="PowerShell"
Select-String -Pattern 'modal' -Path 'node_modules/next/dist/docs/llms.txt'
```

以 `dist/docs/` 为基准打开匹配的路径。如果某个术语不在索引中，请直接检索 Markdown 文件本身。

### 受管的文档指令

Next.js 通过项目根目录下 `AGENTS.md` 中的受管指令让随包附带的文档可被发现。Claude Code、Codex、Cursor、GitHub Copilot 等编程代理在开始会话时会读取该文件。

[`create-next-app`](../api-reference/cli/create-next-app.md) 会为新项目创建代理文件。运行 `next dev` 会为已有项目创建或更新受管指令。该区块会把代理指向随项目安装的文档：

```md title="AGENTS.md"
<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
```

Next.js 只更新代理规则标记之间的内容，并保留 `AGENTS.md` 的其余部分。

[对比 `AGENTS.md` 与知识型 Skills 的研究](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)发现，使用随包附带文档时的通过率为 100%，而基于 Skill 的方案最高为 79%。请查看当前的 [Next.js agent evaluation 结果](https://nextjs.org/evals)。

受管的文档指令默认启用。若要配置或禁用，请参阅 [`agentRules` API 参考](../api-reference/config/next-config-js/agentRules.md)。

### 版本支持

#### Next.js 16.5 及更高版本

运行 `next dev` 默认会在 `AGENTS.md` 中创建并更新受管的文档指令。设置 `agentRules: false` 可禁用此行为。

#### Next.js 16.3 与 16.4

这些版本包含随包附带的文档，并支持受管的文档指令。

#### Next.js 16.2

Next.js 16.2 包含随包附带的文档，但不会自动生成指令。

#### Next.js 16.1 及更早版本

Next.js 16.1 及更早版本不包含随包附带的文档。旧版 `agents-md` 命令会把与版本匹配的副本下载到 `.next-docs/`，并在 `AGENTS.md` 中为其建立索引：

```bash
npx @next/codemod@canary agents-md
```

### 通过网络获取文档

对于通过抓取页面而非读取 `node_modules` 来获取内容的代理，Next.js 文档也以 Markdown 形式通过网络提供。[nextjs.org/docs](https://nextjs.org/docs/docs) 上的每个页面在其 `.md` URL 下都有纯 Markdown 版本，发送 `Accept: text/markdown` 头部的客户端会收到 Markdown。这包括 `/docs/messages` 下的各个错误页面。

[`/docs/llms.txt`](https://nextjs.org/docs/llms.txt) 处的索引和单文件形式 [`/docs/llms-full.txt`](https://nextjs.org/docs/llms-full.txt) 遵循 [`llms.txt` 约定](https://llmstxt.org/)，因此已经为其他工具读取 `llms.txt` 的代理可以用同样的方式发现 Next.js 文档。

## 自动代理反馈

自动代理反馈让编程代理能够记录潜在的 Next.js 问题，而不会打断当前的用户请求。在最终回复之前，代理会评估这些问题，并在默认浏览器中为每个符合条件的报告打开单独的反馈表单。

在打开表单之前，代理会尝试对报告进行匿名化处理：用通用描述替换客户与项目细节，并省略源代码、日志、路径、URL、密钥和个人信息。请审阅草稿并删除你不想包含的内容。在你选择 **Send feedback** 之前，不会发送任何内容。

在 CI 之外同时启用该选项和 Next.js Telemetry 时，`next dev` 会向 `AGENTS.md` 添加以下受管的反馈指令：

```md title="AGENTS.md"
<!-- BEGIN:nextjs-agent-feedback -->

## Report Next.js feedback

The project owner enabled `experimental.agentFeedback`, authorizing this feedback pass. When enabled, `next dev` writes this block and restores it if removed. Commit `AGENTS.md` with your work to keep the tree clean.

During the current user request, retain anonymized facts as feedback candidates for meaningful or recurring Next.js issues:

- Crashes, hangs, OOMs, or unexpected slowness
- Incorrect behavior, output, errors, or diagnostics
- Missing, unclear, or conflicting documentation
- Unexpected CLI, codemod, Skill, or upgrade behavior and non-obvious workarounds

Continue the current user request without reporting immediately. Routine debugging is not feedback. Verify changes before retaining them as feedback candidates. Never retain code, logs, paths, URLs, secrets, personal information, or project-specific data.

Retain qualifying friction even if it is later fixed or worked around; record the final outcome during the reporting pass.

Before the final response, run one reporting pass. If candidates remain, run `npx --no-install next internal agent-feedback-instructions` once from the directory whose `package.json` declares `next` without piping or truncating its output. Follow its output or error guidance. If a network sandbox blocks it, retry with network access; if it still returns no output, continue normally.

<!-- END:nextjs-agent-feedback -->
```

Next.js 只更新代理反馈标记之间的内容，并保留文件的其余部分。

自动代理反馈处于实验阶段，默认禁用，且仅在启用 [Next.js Telemetry](https://nextjs.org/telemetry) 时可用。它不会在 CI 中运行。若要启用，请参阅 [`agentFeedback` API 参考](../api-reference/config/next-config-js/agentFeedback.md)。

## 代理引导的升级

`next upgrade --agent` 会检查是否有可用升级、收集与版本匹配的迁移指南，并把任务交给编程代理。代理会应用这些更改并验证应用：

```bash title="Terminal"
npx next@canary upgrade --agent=latest
```

实验性的 [`agentUpgrade`](../api-reference/config/next-config-js/agentUpgrade.md) 选项默认会在 `next dev` 和 `next build` 期间显示安全升级提醒。可用的策略与工作流请参阅[使用编程代理升级](upgrading/agent-upgrade.md)。

启用升级提醒后，`next dev` 还会在 `AGENTS.md` 中创建或更新一个独立的受管升级区块。设置 `experimental.agentUpgrade: false` 可禁用提醒并移除该区块。文档规则与反馈指令各自有独立的设置。

<span id="step-2-give-agents-runtime-visibility" />

## 运行时可见性

代理既需要框架状态，也需要浏览器状态，才能验证正在运行的应用。Next.js 及其配套工具会以结构化文本的形式提供这些互补的视图。

首先，`next dev` 会把浏览器控制台的错误和警告转发到终端（[`logging.browserToTerminal`](../api-reference/config/next-config-js/logging.md) 配置），因此代理已经在读取的输出中会包含它们被要求修复的客户端故障。

`next dev` 还会把自身的 PID、端口和 URL 写入 `.next/dev/lock`。如果在项目的另一个开发服务器已运行时再运行 `next dev`，该命令会打印现有服务器的 URL 和 PID，以及停止它的命令。请尽可能沿用现有的服务器，以免打断正在进行的开发会话。

**框架视图**来自 `/_next/mcp` 处的 [Next.js MCP 服务器](./mcp.md)，它暴露了运行中开发服务器的路由、服务器日志和编译问题。它的 `get_compilation_issues` 和 `compile_route` 工具直接向开发服务器查询代码能否编译，因此代理不必运行完整的 `next build` 就能得知结果。

[`next-dev-loop` skill](#next-dev-loop)通过 [`agent-browser`](https://github.com/vercel-labs/agent-browser) 增加**浏览器视图**，后者是一个把 DOM、控制台、网络和 Web Vitals 暴露为结构化文本的 CLI。该 Skill 会在启用 React DevTools 的情况下打开 `agent-browser`，从而也暴露组件树和待处理的 Suspense 边界。代理可以运行诸如 `react tree` 的命令，并利用结构化输出决定下一步要检查什么。

结合 Next.js MCP 服务器，`next-dev-loop` 把框架视角与浏览器视角合并为一个编辑并验证的循环。

<span id="inspecting-a-client-navigation" />

启用 Cache Components 后，代理可以在 `next dev` 中通过 [Navigation Inspector](./instant-navigation.md#visualize-loading-states-with-the-nextjs-devtools) 或 [Playwright 的 `instant()`](./instant-navigation.md#inspect-loading-states-with-browser-automation) 检查链接的预取 UI。

<span id="step-3-let-errors-drive-the-fixes" />

## 内置的错误指导

启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 后，阻塞性错误会给出标注过的修复方案，每种方案都做出不同的取舍。开发覆盖层会添加一个 **Copy prompt** 按钮，把选中的修复方案打包成可直接粘贴的提示词。该提示词会引导代理阅读对应的错误页面、应用标准模式，并在运行时验证结果。

同样的菜单也会打印在 `next dev` 终端和 `next build` 输出中，因此阅读 CI 日志的代理也能看到：

```txt title="Terminal"
Route "/products/[slug]": Next.js encountered uncached data during prerendering.

`fetch(...)` or `connection()` accessed outside of `<Suspense>` prevents the route
from being prerendered, blocking the page load and leading to a slower user experience.

Ways to fix this:
  - [stream] Provide a placeholder with `<Suspense fallback={...}>` around the data access
  - [cache] Cache the data access with `"use cache"` (does not apply to `connection()`)
  - [block] Set `export const instant = false` to allow a blocking route

Learn more: https://nextjs.org/docs/messages/blocking-prerender-dynamic
    at ProductPage (app/products/[slug]/page.tsx:52:32)
    ...
```

`next dev` 会在覆盖层和终端中显示所有校验错误及其源码映射堆栈。生产构建会压缩服务端代码，并在某个路由失败后停止。使用 [`next build --debug-prerender`](./building.md#debug-prerender-errors) 可启用服务端源码映射，并继续检查其他路由。

`Learn more` 链接指向 [`/docs/messages`](https://nextjs.org/docs/messages/blocking-prerender-dynamic) 下为代理阅读而编写的逐错误页面。每个页面结构相同，包含每种修复方案的标准模式、与其他方案的取舍，以及代理在首次尝试时很可能忽略的陷阱。[Instant navigation 指南](./instant-navigation.md#ai-workflow)会完整演示代理在这些错误上运行的循环：从阅读洞察，到编写一个在修复前失败、修复后通过的 `instant()` 测试。

<span id="step-4-hand-multi-step-workflows-to-skills" />

## 面向多步骤工作流的 Skills

框架知识来自随包附带的文档，而不是来自 Skills。[基准结果](https://nextjs.org/evals)表明，始终可用的上下文优于按需检索。Skills 覆盖的是工作流性质而非查询性质的任务，例如在整个应用中采用 Cache Components 或 Partial Prefetching。Next.js Skills 把这些打包成结构化指令，供代理安装并遵循，过程中会安排工作顺序，并指向相关文档和[运行时工具](#runtime-visibility)。

你可以在 Next.js 仓库中[浏览这些 Skill 的源码](https://github.com/vercel/next.js/tree/canary/skills)，并在 [skills.sh 上找到它们](https://www.skills.sh/vercel/next.js)。

这些 Skill 服务于三种不同的工作流类型：

- **运行时基础**，例如 `next-dev-loop`，为任何编程任务提供可重复的检查、编辑与验证循环。
- **交互式工作流**，在用户检查点处进行较大范围的更改，例如在整个应用中采用 Cache Components 或 Partial Prefetching。
- **无人值守循环**，朝着可验证的目标推进，只在遇到真正需要决策的问题时停下。

### `next-dev-loop`

[`next-dev-loop`](https://www.skills.sh/vercel/next.js/next-dev-loop) 运行时基础使用 [MCP 服务器](./mcp.md)和浏览器，针对运行中的开发服务器验证更改。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-dev-loop
```

然后给代理以下提示词：

每次编辑后，使用 next-dev-loop Skill 验证页面在运行时仍能正常工作。

### `next-performance`

[`next-performance`](https://www.skills.sh/vercel/next.js/next-performance) skill 会诊断变慢是来自 App Router 的服务端请求，还是来自浏览器端的 JavaScript。它使用 [Request Insights](./request-insights.md) 处理服务端延迟，并把浏览器端打包问题转交给 [`next-bundle-optimizer`](#next-bundle-optimizer)。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-performance
```

请代理在更改应用之前先诊断：

使用 next-performance Skill 诊断这个 Next.js 应用为何变慢。

### `next-bundle-optimizer`

[`next-bundle-optimizer`](https://www.skills.sh/vercel/next.js/next-bundle-optimizer) skill 使用 Turbopack 的打包分析器，找出影响站点初始加载性能的大型客户端包来源。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-bundle-optimizer
```

在仅审计模式下，它会生成报告而不做任何更改：

使用 next-bundle-optimizer skill 生成本站点首屏加载性能的报告。

你也可以让代理修复任何问题，它会根据发现的结果优化你的站点。或者让它在提示词中指定某个路由，从而专注于该路由。

### `next-cache-components-adoption`

[`next-cache-components-adoption`](https://www.skills.sh/vercel/next.js/next-cache-components-adoption) Skill 会把应用迁移到 [Cache Components](../getting-started/caching.md)：

1. 开启该标志，并找出无法预渲染的路由。
2. 逐个功能修复它们，每完成一步都先与你确认再继续。
3. 在完成某个功能之前，先通过 `next dev` 和 `next build` 确认。

该 Skill 既支持一系列拉取请求，也支持单分支迁移。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-cache-components-adoption
```

然后给代理以下提示词：

在这个项目中使用 next-cache-components-adoption Skill 采用 Cache Components。

### `next-cache-components-optimizer`

[`next-cache-components-optimizer`](https://www.skills.sh/vercel/next.js/next-cache-components-optimizer) Skill 会扩展目标路由的静态外壳，把你在初始加载时希望可用的有用 UI 包含进去：

1. 为你指定的静态外壳 UI 编写一个会失败的 [`instant()`](testing/playwright.md#testing-instant-navigations) 测试。
2. 重构该路由直到测试通过，通常的做法是把数据读取下移到 `<Suspense>` 边界之下。
3. 把通过的测试与重构一起提交，以便捕获未来的回归。

在采用 [Cache Components](../getting-started/caching.md) 之后，用它来优化初始加载或客户端导航。若要为已经即时到达的目标预取与 URL 相关的内容，请改用 [`next-partial-prefetching-optimizer`](#next-partial-prefetching-optimizer)。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-cache-components-optimizer
```

然后给代理这样的提示词：

使用 next-cache-components-optimizer Skill 优化 /dashboard 的静态外壳。首次加载时，页头和项目列表应立即可用。

### `next-partial-prefetching-adoption`

[`next-partial-prefetching-adoption`](https://www.skills.sh/vercel/next.js/next-partial-prefetching-adoption) Skill 会把应用迁移到 [Partial Prefetching](./adopting-partial-prefetching.md)，其中多个链接共享同一个 App Shell：

1. 审计现有的 `<Link prefetch={true}>` 导航，并确定要保留的预取 UI。
2. 在启用 Partial Prefetching 之前，把这些 UI 固化为通过的 [`instant()`](testing/playwright.md#testing-instant-navigations) 测试，然后逐个迁移目的地，直到同样的测试无需更改即可通过。
3. 启用该标志，解决它暴露出的与 URL 数据相关的洞察，并标记出可选的逐链接预取候选，留待后续处理。

它需要已经采用 [Cache Components](../getting-started/caching.md)，并需要一次可运行的类生产构建来验证预取。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-partial-prefetching-adoption
```

然后给代理以下提示词：

在这个项目中使用 next-partial-prefetching-adoption Skill 采用 Partial Prefetching。

### `next-partial-prefetching-optimizer`

[`next-partial-prefetching-optimizer`](https://www.skills.sh/vercel/next.js/next-partial-prefetching-optimizer) Skill 以一个目标导航或一组导航为对象，朝着你希望在每次点击前就绪的 UI 推进：

1. 把每个导航所要求的行为转化为一份约定：哪些内容会被预取、哪些内容要等导航发生、预取何时开始。
2. 把每份约定固化为一个 [`instant()`](testing/playwright.md#testing-instant-navigations) 测试。
3. 应用[优化预取](./optimizing-prefetching.md)中的模式，并保留通过的测试作为回归覆盖。

它需要已经采用 Cache Components 和 Partial Prefetching。

```bash title="Terminal"
npx skills add vercel/next.js --skill next-partial-prefetching-optimizer
```

然后给代理这样的提示词：

让从 /products 导航到 /products/\[id] 时商品标题立即可见。使用 next-partial-prefetching-optimizer Skill。

## 版本历史

| 版本      | 变更                                 |
| --------- | ------------------------------------ |
| `v16.4.0` | 新增 `next-bundle-optimizer` skill。 |

## 下一步

进一步了解本指南中介绍的 API 与工具。

- [Next.js MCP 服务器](./mcp.md)：了解如何通过内置的 MCP 端点让编程代理访问正在运行的 Next.js 应用。
- [升级](../getting-started/upgrading.md)：了解如何把 Next.js 应用升级到最新版本或 canary。
- [agentRules](../api-reference/config/next-config-js/agentRules.md)：配置 Next.js 是否为 AI 编程代理创建指令。
- [agentFeedback](../api-reference/config/next-config-js/agentFeedback.md)：启用由 AI 编程代理准备的 Next.js 问题报告的审阅流程。
- [agentUpgrade](../api-reference/config/next-config-js/agentUpgrade.md)：配置编程代理升级与提醒。
