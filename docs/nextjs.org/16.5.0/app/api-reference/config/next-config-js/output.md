---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/output
source_hash: sha256:073ee31e2449ad65068fad5060823ffa133a5e6b2c90a9c4a828a6d523705baf
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# output

在构建期间，Next.js 会自动追踪每个页面及其依赖，以确定部署应用生产版本所需的所有文件。

这一特性有助于大幅减小部署体积。以前，用 Docker 部署时你需要安装包的 `dependencies` 中的所有文件才能运行 `next start`。从 Next.js 12 开始，你可以利用 `.next/` 目录中的输出文件追踪，只包含必要的文件。

此外，这也消除了对已弃用的 `serverless` 目标的需求，该目标会引发各种问题并产生不必要的重复。

## 工作原理

在 `next build` 期间，Next.js 会使用 [`@vercel/nft`](https://github.com/vercel/nft) 静态分析 `import`、`require` 和 `fs` 的使用情况，以确定页面可能加载的所有文件。

Next.js 的生产服务器也会被追踪其所需文件，并输出到 `.next/next-server.js.nft.json`，可以在生产环境中利用它。

要利用输出到 `.next` 输出目录中的 `.nft.json` 文件，你可以读取每个追踪中相对于该 `.nft.json` 文件的文件列表，然后把它们复制到你的部署位置。

### Turbopack 的 NFT 扩展

Turbopack 的 `.nft.json` 文件包含 `fileHashes` 和 `symlinks` 扩展字段：

- `fileHashes` 是一个与 `files` 长度相同、顺序一致的平行数组。例如，`fileHashes[0]` 是 `files[0]` 的哈希。消费方可以用该哈希作为内容标识符来缓存或去重被追踪的资源。
- `symlinks` 把同级 `files` 数组中的索引映射到它们的直接目标。当 `symlinks` 存在时，没有对应条目的文件可以视为普通文件或目录。

使用[额外根目录](./turbopack.md#additional-roots-experimental)的追踪还会包含 `additionalRoots` 扩展：

- `additionalRoots` 是具名源码根目录的有序列表。每个根目录都有自己的 `files`、`fileHashes` 和 `symlinks` 列表。其 `path` 相对于包含该 `.nft.json` 文件的目录，用于标识构建机器上的源码位置。名称保证是合法的目录名。

## 自动复制被追踪的文件

Next.js 可以自动创建一个 `standalone` 文件夹，只复制生产部署所需的文件，包括 `node_modules` 中的部分文件。

要利用这种自动复制，你可以在 `next.config.js` 中启用它：

```js title="next.config.js"
module.exports = {
  output: 'standalone',
}
```

这会在 `.next/standalone` 创建一个文件夹，之后无需安装 `node_modules` 即可单独部署它。

在 Windows 上，创建目录符号链接[可能需要管理员权限或开发者模式](https://blogs.windows.com/windowsdeveloper/2016/12/02/symlinks-windows-10/)。如果独立输出生成不得不回退到联结（junction point），Windows 会存储绝对目标，那么该输出就无法迁移位置。

### 运行独立输出

还会输出一个最小的 `server.js` 文件，可用于替代 `next start`。这个最小服务器默认不会复制 `public` 或 `.next/static` 文件夹，因为理想情况下这些应由 CDN 处理，不过你可以手动把这些文件夹复制到 `standalone/public` 和 `standalone/.next/static`，之后 `server.js` 会自动提供它们。

要在 `next build` 之后手动复制，你可以使用 `cp` 命令行工具：

```bash title="Terminal"
cp -r public .next/standalone/ && cp -r .next/static .next/standalone/.next/
```

要在本地启动你的最小 `server.js` 文件，请运行以下命令：

```bash title="Terminal"
node .next/standalone/server.js
```

> **Good to know:**
>
> - 如果你的项目需要监听特定端口或主机名，可以在运行 `server.js` 之前定义 `PORT` 或 `HOSTNAME` 环境变量。例如，运行 `PORT=8080 HOSTNAME=0.0.0.0 node server.js` 以在 `http://0.0.0.0:8080` 启动服务器。

### 环境变量文件

当 `next build` 加载 `.env` 或 `.env.production` 文件时，独立输出会在 `.next/standalone` 中包含它们的副本。运行时，`server.js` 会把这些副本作为默认值读取：服务器启动时设置的环境变量优先，而你没有设置的变量则回退到复制的值。

构建加载的其他文件，例如 `.env.local` 和 `.env.production.local`，不会被复制。它们的值仍然适用于构建期的工作，如预渲染页面和内联的 `NEXT_PUBLIC_` 变量，但请求时运行的服务器代码只有在你在启动服务器时设置它们的情况下才能看到它们。

由于复制的文件会随独立输出一起分发，请只在其中保留非机密的默认值，并在启动 `server.js` 时通过[环境变量](../../../guides/environment-variables.md)提供机密，例如来自托管平台的环境设置或机密管理器。[Docker 示例](https://github.com/vercel/next.js/tree/canary/examples/with-docker)就采用这种做法，通过 `.dockerignore` 把 `.env` 排除在构建上下文之外。

这份副本与[文件追踪](#caveats)是分开的，因此 `outputFileTracingExcludes` 不会移除这些文件。要移除它们，请在 `next build` 之后删除：

```bash title="Terminal"
rm -f .next/standalone/.env .next/standalone/.env.production
```

> **Good to know:**
>
> 删除这些文件也会移除它们的回退值，因此请在运行时设置服务器需要的所有变量。当 `outputFileTracingRoot` 指向项目目录之上时，文件会相对于该根目录复制，例如 `.next/standalone/packages/web-app/.env`。

## 注意事项

- 在 monorepo 环境中追踪时，默认使用项目目录进行追踪。对于 `next build packages/web-app`，`packages/web-app` 就是追踪根目录，该文件夹之外的所有文件都不会被包含。要包含此文件夹之外的文件，你可以在 `next.config.js` 中设置 `outputFileTracingRoot`。

```js title="packages/web-app/next.config.js"
const path = require('path')

module.exports = {
  // this includes files from the monorepo base two directories up
  outputFileTracingRoot: path.join(__dirname, '../../'),
}
```

- 在某些情况下，Next.js 可能无法包含必需的文件，或者错误地包含未使用的文件。在这些情况下，你可以分别在 `next.config.js` 中使用 `outputFileTracingIncludes` 和 `outputFileTracingExcludes`。每个选项都接受一个对象，其键是**路由 glob**（用 [picomatch](https://www.npmjs.com/package/picomatch#basic-globbing) 匹配路由路径，例如 `/api/hello`），其值是**从项目根目录解析的 glob 模式**，用于指定要包含或排除在追踪中的文件。

> **Good to know:**
>
> 在 monorepo 中，`project root` 指的是 Next.js 项目根目录（包含 next.config.js 的文件夹，例如 packages/web-app），不一定是 monorepo 根目录。

```js title="next.config.js"
module.exports = {
  outputFileTracingExcludes: {
    '/api/hello': ['./un-necessary-folder/**/*'],
  },
  outputFileTracingIncludes: {
    '/api/another': ['./necessary-folder/**/*'],
    '/api/login/\\[\\[\\.\\.\\.slug\\]\\]': [
      './node_modules/aws-crt/dist/bin/**/*',
    ],
  },
}
```

使用 `src/` 目录不会改变这些选项的写法：

- **键**仍然匹配路由路径（`'/api/hello'`、`'/products/[id]'` 等）。
- **值**可以引用 `src/` 下的路径，因为它们是相对于项目根目录解析的。

```js title="next.config.js"
module.exports = {
  outputFileTracingIncludes: {
    '/products/*': ['src/lib/payments/**/*'],
    '/*': ['src/config/runtime/**/*.json'],
  },
  outputFileTracingExcludes: {
    '/api/*': ['src/temp/**/*', 'public/large-logs/**/*'],
  },
}
```

你也可以用像 `'/*'` 这样的全局键来针对所有路由：

```js title="next.config.js"
module.exports = {
  outputFileTracingIncludes: {
    '/*': ['src/i18n/locales/**/*.json'],
  },
}
```

这些选项应用于服务器追踪，不影响那些不产生服务器追踪文件的路由：

- Edge Runtime 路由不受影响。
- 完全静态的页面不受影响。

它们也不影响独立输出所复制的 `.env` 和 `.env.production` 文件。参见[环境变量文件](#environment-variable-files)。

独立输出还会复制生产服务器追踪（`.next/next-server.js.nft.json`）中的文件。对于该追踪，排除键与名称 `next-server` 匹配，而不是路由路径，因此以斜杠开头的路由 glob（如 `'/*'`）对它不适用。要从该追踪中排除文件，请在 `outputFileTracingExcludes` 中使用 `'next-server'` 键。该键仅支持用于排除：

```js title="next.config.js"
module.exports = {
  outputFileTracingExcludes: {
    // Route traces
    '/*': ['./scripts/**/*'],
    // Production server trace
    'next-server': ['./scripts/**/*'],
  },
}
```

在 monorepo 中，或当你需要包含应用文件夹之外的文件时，把 `outputFileTracingRoot` 与 include 组合使用：

```js title="next.config.js"
const path = require('path')

module.exports = {
  // Trace from the monorepo root
  outputFileTracingRoot: path.join(__dirname, '../../'),
  outputFileTracingIncludes: {
    '/route1': ['../shared/assets/**/*'],
  },
}
```

> **Good to know:**
>
> - 为兼容不同平台，模式中优先使用正斜杠（`/`）。
> - 尽量让模式保持狭窄，以避免过大的追踪（避免在仓库根目录使用 `**/*`）。

原生/运行时资源的常见 include 模式：

```js title="next.config.js"
module.exports = {
  outputFileTracingIncludes: {
    '/*': ['node_modules/sharp/**/*', 'node_modules/aws-crt/dist/bin/**/*'],
  },
}
```
