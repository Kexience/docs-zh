---
source_url: https://nextjs.org/docs/app/api-reference/cli/next
source_hash: sha256:1f92ac34f379768b4441d596feba74379ce75b7cceda253e608bbd4efb52bb99
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# next CLI

Next.js CLI 让你可以开发、构建、启动应用，以及执行更多操作。

基本用法：

**pnpm**

```bash
pnpm next [command] [options]
```

**npm**

```bash
npx next [command] [options]
```

**yarn**

```bash
yarn next [command] [options]
```

**bun**

```bash
bunx next [command] [options]
```

> **Good to know:**
>
> 使用 `npm run` 时，请在 CLI 标志前加上 `--`，以便 npm 将它们转发给 `next`。`pnpm`、`yarn` 或 `bun` 不需要这样做。

## 参考

可以使用以下选项：

| 选项                | 描述                        |
| ------------------- | --------------------------- |
| `-h` 或 `--help`    | 显示所有可用选项            |
| `-v` 或 `--version` | 输出 Next.js 版本号         |

### 命令

可以使用以下命令：

| 命令                                                                            | 描述                                                                                                          |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------- |
| [`dev`](#next-dev-options)                                                     | 以开发模式启动 Next.js，支持热模块替换、错误报告等功能。                                                      |
| [`build`](#next-build-options)                                                 | 为你的应用创建优化的生产构建。显示每个路由的相关信息。                                                        |
| [`start`](#next-start-options)                                                 | 以生产模式启动 Next.js。应用应先使用 `next build` 进行编译。                                                   |
| [`info`](#next-info-options)                                                   | 打印当前系统的相关信息，可用于报告 Next.js bug。                                                               |
| [`telemetry`](#next-telemetry-options)                                         | 允许你启用或禁用 Next.js 完全匿名的遥测数据收集。                                                              |
| [`typegen`](#next-typegen-options)                                             | 为路由、页面、布局和路由处理器生成 TypeScript 定义，而无需运行完整构建。                                      |
| [`upgrade`](#next-upgrade-options)                                             | 将你的 Next.js 应用升级到最新版本。                                                                            |
| [`analyze`](#next-analyze-options)                                             | 使用 Turbopack 分析打包输出。不会生成构建产物。                                                                |
| [`experimental-request-insights`](#next-experimental-request-insights-options) | 检查正在运行的开发服务器中最近的 App Router 请求时间线。                                                      |

> **Good to know:**
>
> 不带命令运行 `next` 是 `next dev` 的别名。

### `next dev` 选项

`next dev` 以开发模式启动应用，支持热模块替换（HMR）、错误报告等功能。

> **Good to know:**
>
> 开发构建的输出会写入 `.next/dev` 而不是 `.next`。这让你可以同时运行 `next dev` 和 `next build` 而不会发生冲突。

运行 `next dev` 时可以使用以下选项：

| 选项                                     | 描述                                                                                                                                                  |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-h, --help`                             | 显示所有可用选项。                                                                                                                                     |
| `[directory]`                            | 用于构建应用的目录。如果未提供，则使用当前目录。                                                                                                       |
| `--turbopack`                            | 强制启用 [Turbopack](../turbopack.md)（默认启用）。也可写作 `--turbo`。                                                              |
| `--webpack`                              | 开发时使用内置的 Webpack，而不是默认的 [Turbopack](../turbopack.md) 打包器。                                                         |
| `--custom-webpack`                       | 开发时使用[项目安装的 webpack](../../guides/custom-webpack.md)。                                                                                       |
| `-p` 或 `--port <port>`                  | 指定启动应用的端口号。默认：3000，环境变量：PORT                                                                                                       |
| `-H` 或 `--hostname <hostname>`          | 指定启动应用的主机名。适用于让网络上的其他设备访问该应用。默认：0.0.0.0                                                                                 |
| `--experimental-https`                   | 使用 HTTPS 启动服务器，并生成自签名证书。                                                                                                              |
| `--experimental-https-key <path>`        | HTTPS 密钥文件的路径。                                                                                                                                 |
| `--experimental-https-cert <path>`       | HTTPS 证书文件的路径。                                                                                                                                 |
| `--experimental-https-ca <path>`         | HTTPS 证书颁发机构文件的路径。                                                                                                                         |
| `--experimental-upload-trace <traceUrl>` | 将调试跟踪的一个子集上报到远程 HTTP URL。                                                                                                              |
| `--experimental-cpu-prof`                | 使用 V8 的 inspector 启用 CPU 性能分析。退出时性能分析文件会保存到 `.next-profiles/`。                                                                 |

### `next build` 选项

`next build` 为你的应用创建优化的生产构建。输出会显示每个路由的相关信息。例如：

```bash title="Terminal"
Route (app)
┌ ○ /_not-found
└ ƒ /products/[id]

○  (Static)   prerendered as static content
ƒ  (Dynamic)  server-rendered on demand
```

阅读[构建指南](../../guides/building.md)，了解如何解读输出、预渲染动态路由以及调试构建错误。

`next build` 命令可以使用以下选项：

| 选项                               | 描述                                                                                                                                          |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `-h, --help`                       | 显示所有可用选项。                                                                                                                             |
| `[directory]`                      | 用于构建应用的目录。如果未提供，则使用当前目录。                                                                                               |
| `--turbopack`                      | 强制启用 [Turbopack](../turbopack.md)（默认启用）。也可写作 `--turbo`。                                                      |
| `--webpack`                        | 使用内置的 Webpack 构建。                                                                                                                      |
| `--custom-webpack`                 | 使用[项目安装的 webpack](../../guides/custom-webpack.md)构建。                                                                                 |
| `--analyze`                        | 在 Turbopack 构建期间为交互式分析器生成打包分析数据。                                                                                          |
| `-d` 或 `--debug`                  | 启用更详细的构建输出。启用此标志后，会显示重写、重定向和请求头等额外构建输出。                                                                 |
| `--profile`                        | 启用生产环境的 [React 性能分析](https://react.dev/reference/react/Profiler)。                                                                 |
| `--no-mangling`                    | 禁用[名称压缩](https://en.wikipedia.org/wiki/Name_mangling)。这可能影响性能，仅应用于调试目的。                                                |
| `--experimental-app-only`          | 仅构建 App Router 路由。                                                                                                                       |
| `--experimental-build-mode [mode]` | 使用实验性构建模式。（可选值："compile"、"generate"，默认："default"）                                                                         |
| `--debug-prerender`                | 在开发环境中调试预渲染错误。                                                                                                                   |
| `--debug-build-paths=<patterns>`   | 仅构建特定路由以便调试。                                                                                                                       |
| `--experimental-cpu-prof`          | 使用 V8 的 inspector 启用 CPU 性能分析。退出时性能分析文件会保存到 `.next-profiles/`。                                                         |

### `next start` 选项

`next start` 以生产模式启动应用。应用应先使用 [`next build`](#next-build-options) 进行编译。

`next start` 命令可以使用以下选项：

| 选项                                    | 描述                                                                                       |
| --------------------------------------- | ------------------------------------------------------------------------------------------ |
| `-h` 或 `--help`                        | 显示所有可用选项。                                                                         |
| `[directory]`                           | 用于启动应用的目录。如果未提供目录，则使用当前目录。                                       |
| `-p` 或 `--port <port>`                 | 指定启动应用的端口号。（默认：3000，环境变量：PORT）                                       |
| `-H` 或 `--hostname <hostname>`         | 指定启动应用的主机名（默认：0.0.0.0）。                                                    |
| `--keepAliveTimeout <keepAliveTimeout>` | 指定关闭非活动连接前等待的最大毫秒数。                                                     |
| `--experimental-cpu-prof`               | 使用 V8 的 inspector 启用 CPU 性能分析。退出时性能分析文件会保存到 `.next-profiles/`。     |
| `--experimental-new-server`             | 使用实验性的 Switchyard 服务器。需要一个 Switchyard 二进制文件。                           |

### `next info` 选项

`next info` 打印当前系统的相关信息，在提交 [GitHub issue](https://github.com/vercel/next.js/issues) 时可用于报告 Next.js bug。这些信息包括操作系统平台/架构/版本、二进制文件（Node.js、npm、Yarn、pnpm）、包版本（`next`、`react`、`react-dom`）等。

输出应类似如下：

```bash title="Terminal"
Operating System:
  Platform: darwin
  Arch: arm64
  Version: Darwin Kernel Version 23.6.0
  Available memory (MB): 65536
  Available CPU cores: 10
Binaries:
  Node: 20.12.0
  npm: 10.5.0
  Yarn: 1.22.19
  pnpm: 9.6.0
Relevant Packages:
  next: 15.0.0-canary.115 // Latest available version is detected (15.0.0-canary.115).
  eslint-config-next: 14.2.5
  react: 19.0.0-rc
  react-dom: 19.0.0
  typescript: 5.5.4
Next.js Config:
  output: N/A
```

`next info` 命令可以使用以下选项：

| 选项             | 描述                                    |
| ---------------- | --------------------------------------- |
| `-h` 或 `--help` | 显示所有可用选项                        |
| `--verbose`      | 收集用于调试的额外信息。                |

### `next telemetry` 选项

Next.js 会收集关于一般使用情况的**完全匿名**遥测数据。参与该匿名计划是可选的，如果你不愿分享信息，可以选择退出。

`next telemetry` 命令可以使用以下选项：

| 选项         | 描述                                    |
| ------------ | --------------------------------------- |
| `-h, --help` | 显示所有可用选项。                      |
| `--enable`   | 启用 Next.js 的遥测数据收集。           |
| `--disable`  | 禁用 Next.js 的遥测数据收集。           |

了解更多关于[遥测](https://nextjs.org/telemetry)的信息。

### `next typegen` 选项

`next typegen` 无需执行完整构建即可为应用的路由生成 TypeScript 定义。这对于 IDE 自动补全和对路由用法的 CI 类型检查很有用。

以前，路由类型只在 `next dev` 或 `next build` 期间生成，这意味着直接运行 `tsc --noEmit` 不会验证你的路由类型。现在你可以独立生成类型，并在外部进行验证：

```bash title="Terminal"
# Generate route types first, then validate with TypeScript
next typegen && tsc --noEmit

# Or in CI workflows for type checking without building
next typegen && npm run type-check
```

`next typegen` 命令可以使用以下选项：

| 选项          | 描述                                                                                          |
| ------------- | --------------------------------------------------------------------------------------------- |
| `-h, --help`  | 显示所有可用选项。                                                                            |
| `[directory]` | 用于生成类型的目录。如果未提供，则使用当前目录。                                              |

输出文件会写入 `<distDir>/types`（通常是 `.next/types`）。`next dev` 会将自己的类型写入 `.next/dev/types`。当没有 `next dev` 服务器运行时，`next typegen` 会删除 `.next/dev/types`，以免已移动或删除的路由的类型导致类型检查失败。`next dev` 会在启动时重新生成它们。

```bash title="Terminal"
next typegen
# or for a specific app
next typegen ./apps/web
```

此外，`next typegen` 会生成 `next-env.d.ts` 文件。我们建议将 `next-env.d.ts` 添加到你的 `.gitignore` 文件中。

`next-env.d.ts` 文件会被纳入你的 `tsconfig.json` 文件，以使 Next.js 类型对你的项目可用。

为确保类型检查前存在 `next-env.d.ts`，请运行 `next typegen`。`next dev` 和 `next build` 命令也会生成 `next-env.d.ts` 文件，但在 CI/CD 环境等场景中，仅为了类型检查而运行它们往往并不合适。

> **Good to know:**
>
> `next typegen` 会在生产构建阶段加载你的 Next.js 配置（`next.config.js`、`next.config.mjs` 或 `next.config.ts`）。请确保所需的环境变量和依赖可用，以便配置能够正确加载。

### `next upgrade` 选项

`next upgrade` 将你的 Next.js 应用升级到最新版本。

`next upgrade` 命令可以使用以下选项：

| 选项                    | 描述                                                                                                                                                                                                                                                                                                       |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-h, --help`            | 显示所有可用选项。                                                                                                                                                                                                                                                                                         |
| `[directory]`           | 包含要升级的 Next.js 应用的目录。如果未提供，则使用当前目录。                                                                                                                                                                                                                                               |
| `--revision <revision>` | 指定要升级到的 Next.js 版本或标签（例如 `latest`、`canary`、`15.0.0`）。默认为你当前安装的发布通道。                                                                                                                                                                                                        |
| `--verbose`             | 在升级过程中显示详细输出。                                                                                                                                                                                                                                                                                 |
| `--agent [type]`        | [使用编码代理升级](../../guides/upgrading/agent-upgrade.md)，可选 `security`、`latest` 或 `experimental-future`。默认为 [`experimental.agentUpgrade`](../config/next-config-js/agentUpgrade.md)，或 `security`。不能与 `--revision` 一起使用。                                          |
| `--ci [policy]`         | [在 GitHub 上设置定时升级](../../guides/upgrading/agent-upgrade.md#run-scheduled-upgrades-on-github)。如果未提供策略，会提示选择 `security` 或 `latest`；从编码代理运行时则使用 `security`。不能与 `--agent` 或 `--revision` 一起使用。                                                                  |

### `next analyze` 选项

`next analyze` 使用 [Turbopack](../turbopack.md) 分析应用的打包输出。该命令帮助你了解打包产物的大小和组成，包括 JavaScript、CSS 和其他资源。该命令不会生成应用构建。

**pnpm**

```bash
pnpm next analyze
```

**npm**

```bash
npx next analyze
```

**yarn**

```bash
yarn next analyze
```

**bun**

```bash
bunx next analyze
```

默认情况下，分析完成后该命令会启动一个本地服务器，让你可以在浏览器中查看打包组成。分析器允许你：

- 按路由筛选打包产物，并在客户端和服务器视图之间切换
- 查看完整的导入链，了解某个模块为何被包含
- 追踪跨越服务器到客户端组件边界以及动态导入的导入路径

优化策略参见[包打包](../../guides/package-bundling.md#optimizing-large-bundles)。

要将分析输出写入磁盘而不启动服务器，请使用 `--output`。快照和交互式 UI 文件会写入 `<distDir>/diagnostics/analyze`（通常是 `.next/diagnostics/analyze`）。

```bash title="Terminal"
# Build and save a snapshot without starting the UI server
npx next analyze --output --snapshot audit-1

# Stream that saved graph as one JSON object per line, without rebuilding
npx next analyze export --snapshot audit-1 > graph.jsonl
```

`next analyze` 命令可以使用以下选项：

| 选项                | 描述                                                                                                                                          |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `-h, --help`        | 显示所有可用选项。                                                                                                                             |
| `[directory]`       | 用于分析应用的目录。如果未提供，则使用当前目录。                                                                                               |
| `--no-mangling`     | 禁用[名称压缩](https://en.wikipedia.org/wiki/Name_mangling)。这可能影响性能，仅应用于调试目的。                                                |
| `--profile`         | 启用生产环境的 [React 性能分析](https://react.dev/reference/react/Profiler)。这可能会影响性能。                                                |
| `-o, --output`      | 构建并保存二进制分析器数据和 UI 文件到 `<distDir>/diagnostics/analyze`，而不提供服务。                                                         |
| `--snapshot <name>` | 保存一个命名快照，替换之前同名快照。                                                                                                           |
| `--port <port>`     | 指定提供分析器的端口号。（默认：4000，环境变量：PORT）                                                                                         |

### `next analyze export` 选项

`export` 子命令以一系列 JSON Lines 的形式流式输出现有快照。它本身不运行分析，也不会启动 Web UI。

| 选项                     | 描述                                                                            |
| ------------------------ | ------------------------------------------------------------------------------- |
| `-h, --help`             | 显示所有可用的 export 选项。                                                    |
| `[directory]`            | 包含已保存分析结果的应用目录。默认为当前目录。                                  |
| `--snapshot <name>`      | 按名称选择已保存的快照。默认为最新的保留快照。                                  |
| `--route <route>`        | 将导出限制为一个路由（仍会包含完整的模块图）。                                  |
| `--dist-dir <directory>` | 选择一个明确的相对或绝对构建目录，而不读取 `next.config`。                      |

### `next experimental-request-insights` 选项

`next experimental-request-insights` 检查正在运行的开发服务器中最近的 App Router 请求时间线。需要 `experimental.requestInsights`。诊断工作流参见[诊断缓慢请求](../../guides/request-insights.md)。

| 选项         | 描述                 |
| ------------ | -------------------- |
| `-h, --help` | 显示所有可用选项。   |

### `next experimental-request-insights list` 选项

`list` 子命令（别名 `ls`）列出最近的请求。

| 选项              | 描述                                                                               |
| ----------------- | ---------------------------------------------------------------------------------- |
| `[directory]`     | 包含 Next.js 应用的目录。默认为当前目录。                                          |
| `--url <url>`     | 使用正在运行的开发服务器的 URL 覆盖自动发现。                                      |
| `--json`          | 以 JSON 输出请求摘要。                                                             |
| `--route <route>` | 匹配路由模板或请求 URL 路径名。                                                    |
| `--sort <order>`  | 按 `newest`（默认）或 `start` 时间排序。两者都会保留最近的请求。                   |
| `--limit <count>` | 返回的最大请求数。默认为 10。                                                      |

### `next experimental-request-insights get` 选项

`get` 子命令检查单个请求。

| 选项            | 描述                                                                               |
| --------------- | ---------------------------------------------------------------------------------- |
| `<request-id>`  | 完整的请求 ID 或无歧义的前缀。                                                     |
| `[directory]`   | 包含 Next.js 应用的目录。默认为当前目录。                                          |
| `--url <url>`   | 使用正在运行的开发服务器的 URL 覆盖自动发现。                                      |
| `--json`        | 以 JSON 输出完整请求，包括 span 属性。                                             |
| `--kind <kind>` | 当两者共享同一 ID 时，选择 `request` 或 `instant-insights`。                       |

## 示例

### 调试预渲染错误

如果你在 `next build` 期间遇到预渲染错误，可以传入 `--debug-prerender` 标志以获得更详细的输出：

```bash title="Terminal"
next build --debug-prerender
```

这会启用若干实验性选项，使调试更加容易：

- 禁用服务器代码压缩：
  - `experimental.serverMinification = false`
  - `experimental.turbopackMinify = false`
- 为服务器打包产物生成 source map：
  - `experimental.serverSourceMaps = true`
- 在第一个预渲染错误后仍继续构建，以便一次性看到所有问题：
  - `experimental.prerenderEarlyExit = false`

这有助于在构建输出中呈现更易读的堆栈跟踪和代码帧。

> **Warning:**
>
> `--debug-prerender` 仅用于开发环境调试。不要将通过 `--debug-prerender` 生成的构建部署到生产环境，因为它可能影响性能。

### 构建特定路由

在 App Router 和 Pages Router 中，你可以使用 `--debug-build-paths` 选项只构建特定路由。这在处理大型应用时有助于更快地调试。`--debug-build-paths` 选项接受逗号分隔的文件路径，支持 glob 模式，并排除任何以 `!` 为前缀的路径：

```bash title="Terminal"
# Build a specific route
next build --debug-build-paths="app/page.tsx"

# Build more than one route
next build --debug-build-paths="app/page.tsx,pages/index.tsx"

# Include route group folders in the path
next build --debug-build-paths="app/(marketing)/about/page.tsx"

# Use glob patterns
next build --debug-build-paths="app/**/page.tsx"
next build --debug-build-paths="pages/*.tsx"

# Exclude routes with a ! prefix
next build --debug-build-paths="app/**/page.tsx,!app/admin/**"
```

你可以将 `--debug-build-paths` 与 `--debug-prerender` 结合使用，以获得更详细的预渲染诊断信息。

在将路由放在 `src/` 下的项目中，路径无论是否带 `src/` 前缀都能解析，因此 `app/page.tsx` 和 `src/app/page.tsx` 都会匹配同一路由。

只有匹配的路由才会出现在路由表中。当你选择一个 App Router 路由时，Next.js 还会包含内置的 `/_not-found` 路由。

### 更改默认端口

默认情况下，Next.js 在开发期间和 `next start` 时使用 `http://localhost:3000`。可以使用 `-p` 选项更改默认端口，如下所示：

```bash title="Terminal"
next dev -p 4000
```

或使用 `PORT` 环境变量：

```bash title="Terminal"
PORT=4000 next dev
```

> **Good to know:**
>
> 不能在 `.env` 中设置 `PORT`，因为 HTTP 服务器的启动发生在其他任何代码初始化之前。

### 在开发期间使用 HTTPS

对于 webhook 或身份验证等特定用例，你可以使用 [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS) 在 `localhost` 上获得安全环境。Next.js 可以使用 `--experimental-https` 标志，让 `next dev` 生成自签名证书：

```bash title="Terminal"
next dev --experimental-https
```

有了生成的证书，Next.js 开发服务器将位于 `https://localhost:3000`。除非通过 `-p`、`--port` 或 `PORT` 指定端口，否则使用默认端口 `3000`。

你还可以使用 `--experimental-https-key` 和 `--experimental-https-cert` 提供自定义证书和密钥。此外，你还可以选择通过 `--experimental-https-ca` 提供自定义 CA 证书。

```bash title="Terminal"
next dev --experimental-https --experimental-https-key ./certificates/localhost-key.pem --experimental-https-cert ./certificates/localhost.pem
```

`next dev --experimental-https` 仅用于开发，并使用 [`mkcert`](https://github.com/FiloSottile/mkcert) 创建本地信任的证书。在生产环境中，请使用由受信任机构正式签发的证书。

### 配置下游代理的超时

当将 Next.js 部署在下游代理（例如 AWS ELB/ALB 这样的负载均衡器）之后时，务必将 Next 底层的 HTTP 服务器配置为[keep-alive 超时](https://nodejs.org/api/http.html#http_server_keepalivetimeout)*大于*下游代理的超时。否则，一旦某个 TCP 连接达到 keep-alive 超时，Node.js 会立即终止该连接而不通知下游代理。这会导致代理在尝试复用 Node.js 已终止的连接时出现代理错误。

要配置生产环境 Next.js 服务器的超时值，请将 `--keepAliveTimeout`（以毫秒为单位）传给 `next start`，如下所示：

```bash title="Terminal"
next start --keepAliveTimeout 70000
```

### 传递 Node.js 参数

你可以向 `next` 命令传递任何 [node 参数](https://nodejs.org/api/cli.html#cli_node_options_options)。例如：

```bash title="Terminal"
NODE_OPTIONS='--throw-deprecation' next
NODE_OPTIONS='-r esm' next
NODE_OPTIONS='--inspect' next
```

### CPU 性能分析

你可以捕获 CPU 性能分析数据，以分析 Next.js 应用中的性能瓶颈。`--experimental-cpu-prof` 标志启用 V8 内置的 CPU 分析器，并在进程退出时将分析文件保存到 `.next-profiles/`：

```bash title="Terminal"
# Profile the build process
next build --experimental-cpu-prof

# Profile the dev server (profile saved on Ctrl+C or SIGTERM)
next dev --experimental-cpu-prof

# Profile the production server
next start --experimental-cpu-prof
```

生成的 `.cpuprofile` 文件可以在 Chrome DevTools（Performance 标签页 → Load profile）或其他兼容 V8 的分析工具中打开。

> **Good to know:**
>
> 分析文件以描述性前缀、时间戳和进程 ID 命名。生成哪些分析文件取决于所运行的命令：
>
> **`next dev`：**
>
> - `dev-main-*` - 父进程（开发服务器编排）
> - `dev-server-*` - 子服务器进程（请求处理和渲染）- 这通常是你想要分析的对象
>
> **`next build`（Turbopack）：**
>
> - `build-main-*` - 主构建编排进程，包括 Turbopack 编译
> - `build-static-worker-*` - 静态生成 worker，每个 worker 一个分析文件
>
> **`next build`（Webpack）：**
>
> - `build-main-*` - 主构建编排进程
> - `build-webpack-client-*` - 客户端打包编译 worker
> - `build-webpack-server-*` - 服务器打包编译 worker
> - `build-webpack-edge-server-*` - Edge 运行时编译 worker
> - `build-static-worker-*` - 静态生成 worker，每个 worker 一个分析文件
>
> **`next start`：**
>
> - `start-main-*` - 生产服务器进程

| 版本      | 变更                                                                         |
| --------- | ---------------------------------------------------------------------------- |
| `v16.4.0` | 新增 `next analyze export` 命令。                                            |
| `v16.1.0` | 新增 `next upgrade` 命令                                                     |
| `v16.1.0` | 新增 `next experimental-analyze` 命令                                        |
| `v16.0.0` | 从 `next build` 中移除了 JS 打包体积指标                                     |
| `v15.5.0` | 新增 `next typegen` 命令                                                     |
| `v15.4.0` | 为 `next build` 新增 `--debug-prerender` 选项，用于帮助调试预渲染错误。      |
