---
source_url: https://nextjs.org/docs/app/guides/package-bundling
source_hash: sha256:9090903fcc68e20d82673b0f6c3be5fbeadfa8f8e177245e2c239eed0b8babd2
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 优化包的打包

打包（bundling）是将应用代码及其依赖合并为面向客户端和服务端的优化产物文件的过程。更小的包加载更快，能减少 JavaScript 执行时间、改善 [Core Web Vitals](https://web.dev/articles/vitals)，并缩短服务器冷启动时间。

Next.js 会通过代码分割、tree-shaking 等技术自动优化打包。不过在某些情况下，你可能需要手动优化你的包。

有两个用于分析应用包的工具：

- [适用于 Turbopack 的 Next.js Bundle Analyzer](#nextjs-bundle-analyzer)
- [适用于 Webpack 的 `@next/bundle-analyzer` 插件](#nextbundle-analyzer-for-webpack)

本指南将带你了解如何使用这两个工具，以及如何[优化过大的包](#optimizing-large-bundles)。

## Next.js 包分析器

> 自 v16.1 起可用。你可以在[专门的 GitHub 讨论](https://github.com/vercel/next.js/discussions/86731)中分享反馈，并在 [turbopack-bundle-analyzer-demo.vercel.sh](https://turbopack-bundle-analyzer-demo.vercel.sh/) 查看演示。

Next.js Bundle Analyzer 与 Turbopack 的模块图集成。你可以通过精确的导入追踪检查服务端和客户端模块，从而更容易找到体积较大的依赖。打开交互式 Bundle Analyzer 演示即可探索模块图。

### 第 1 步：运行 Turbopack Bundle Analyzer

首先运行以下命令，并在浏览器中打开交互视图。

**npm**

```bash title="Terminal" 
npx next analyze
```

**yarn**

```bash title="Terminal" 
yarn next analyze
```

**pnpm**

```bash title="Terminal" 
pnpm next analyze
```

**bun**

```bash title="Terminal" 
bunx next analyze
```

### 第 2 步：筛选并检查模块

在界面中，你可以按路由、环境（客户端或服务端）和类型（JavaScript、CSS、JSON）筛选，或按文件名搜索：

[Next.js Bundle Analyzer 界面演示](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/videos/bundle-analyzer.mp4)

### 第 3 步：通过导入链追踪模块

矩形树图将每个模块显示为一个矩形，其中模块的大小由矩形的面积表示。

点击某个模块即可查看其大小、检查完整的导入链，并准确看到它在应用中的使用位置：

![Image description missing](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/bundle-analyzer.png)

Next.js Bundle Analyzer 导入链视图

### 第 4 步：将输出写入磁盘以便分享或对比

如果你想与队友分享分析结果，或对比优化前后的包体积，可以跳过交互视图，使用 `--output` 标志将分析结果保存为静态文件：

**npm**

```bash title="Terminal" 
npx next analyze --output
```

**yarn**

```bash title="Terminal" 
yarn next analyze --output
```

**pnpm**

```bash title="Terminal" 
pnpm next analyze --output
```

**bun**

```bash title="Terminal" 
bunx next analyze --output
```

该命令会将输出写入 `.next/diagnostics/analyze`。你可以把这个目录复制到别处来对比结果：

```bash title="Terminal"
cp -r .next/diagnostics/analyze ./analyze-before-refactor
```

### 导出分析数据

> 自 v16.4 起可用。你可以在[专门的 GitHub 讨论](https://github.com/vercel/next.js/discussions/86731)中分享反馈，并在 [turbopack-bundle-analyzer-demo.vercel.sh](https://turbopack-bundle-analyzer-demo.vercel.sh/) 查看演示。

使用 `next analyze export` 可以把已保存的快照以 JSON Lines 形式流式输出给脚本或 AI 工具，无需重新构建或启动服务器：

**npm**

```bash title="Terminal" 
npx next analyze --output --snapshot before
npx next analyze export --snapshot before > bundle-graph.jsonl
```

**yarn**

```bash title="Terminal" 
yarn next analyze --output --snapshot before
yarn next analyze export --snapshot before > bundle-graph.jsonl
```

**pnpm**

```bash title="Terminal" 
pnpm next analyze --output --snapshot before
pnpm next analyze export --snapshot before > bundle-graph.jsonl
```

**bun**

```bash title="Terminal" 
bunx next analyze --output --snapshot before
bunx next analyze export --snapshot before > bundle-graph.jsonl
```

导出选项请参阅 [CLI 参考](../api-reference/cli/next.md#next-analyze-export-options)。

> Bundle Analyzer 还提供更多选项，完整列表请参阅 Next.js CLI 参考文档。

### 让你的 AI agent 访问包分析器

[`next-bundle-optimizer`](https://www.skills.sh/vercel/next.js/next-bundle-optimizer) skill 让你的 AI agent 能够访问为 Turbopack 包分析器提供支持的数据，从而自动定位影响网站初始加载性能的大型客户端包来源。

首先安装该 skill：

```bash title="Terminal"
npx skills add vercel/next.js --skill next-bundle-optimizer
```

然后向你的 agent 发出提示。在仅审计模式下，它会生成一份报告而不做任何更改：

使用 next-bundle-optimizer skill 为本站的初始加载性能生成一份报告。

你也可以让 agent 修复发现的问题，它会根据结果优化你的站点。或者在提示中提供某个特定路由，让它专注于该路由。

## 适用于 Webpack 的 `@next/bundle-analyzer`

[`@next/bundle-analyzer`](https://www.npmjs.com/package/@next/bundle-analyzer) 是一个帮助你管理应用包体积的插件。它会生成每个包及其依赖体积的可视化报告。你可以利用这些信息移除大型依赖、拆分代码或[懒加载](./lazy-loading.md)代码。

### 第 1 步：安装

运行以下命令安装该插件：

**pnpm**

```bash
pnpm add @next/bundle-analyzer
```

**npm**

```bash
npm install @next/bundle-analyzer
```

**yarn**

```bash
yarn add @next/bundle-analyzer
```

**bun**

```bash
bun add @next/bundle-analyzer
```

然后，把包分析器的设置添加到你的 `next.config.js`。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {}

const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
})

module.exports = withBundleAnalyzer(nextConfig)
```

### 第 2 步：生成报告

运行以下命令分析你的包：

```bash
ANALYZE=true npm run build
# or
ANALYZE=true yarn build
# or
ANALYZE=true pnpm build
```

报告会在浏览器中打开三个新标签页，供你查看。

## 优化过大的包

找出大型模块后，解决方案取决于你的使用场景。以下是常见原因及其修复方法：

### 导出项很多的包

如果你使用的包导出了数百个模块（例如图标库和工具库），可以通过 `next.config.js` 文件中的 [`optimizePackageImports`](../api-reference/config/next-config-js/optimizePackageImports.md) 选项优化这些导入的解析方式。该选项只会加载你*实际*用到的模块，同时仍然让你能方便地写出包含大量具名导出的 import 语句。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    optimizePackageImports: ['icon-library'],
  },
}

module.exports = nextConfig
```

> **Good to know:**
>
> Next.js 也会自动优化部分库，因此它们无需加入 `optimizePackageImports` 列表。支持的包请参阅[完整列表](../api-reference/config/next-config-js/optimizePackageImports.md)。

### 繁重的客户端计算

客户端包体积过大的一个常见原因是在客户端组件中执行开销很大的渲染工作。这种情况常出现在只为把数据转换为 UI 的库上，例如语法高亮、图表渲染或 Markdown 解析。

如果这些工作不需要浏览器 API 或用户交互，就可以放到服务器组件中执行。

在下面的示例中，一个基于 prism 的高亮器运行在客户端组件里。尽管最终输出只是一个 `<code>` 块，整个高亮库却被打包进了客户端 JavaScript 包：

```tsx title="app/blog/[slug]/page.tsx"
'use client'

import Highlight from 'prism-react-renderer'
import theme from 'prism-react-renderer/themes/github'

export default function Page() {
  const code = `export function hello() {
    console.log("hi")
  }`

  return (
    <article>
      <h1>Blog Post Title</h1>

      {/* The prism package and its tokenization logic are shipped to the client */}
      <Highlight code={code} language="tsx" theme={theme}>
        {({ className, style, tokens, getLineProps, getTokenProps }) => (
          <pre className={className} style={style}>
            <code>
              {tokens.map((line, i) => (
                <div key={i} {...getLineProps({ line })}>
                  {line.map((token, key) => (
                    <span key={key} {...getTokenProps({ token })} />
                  ))}
                </div>
              ))}
            </code>
          </pre>
        )}
      </Highlight>
    </article>
  )
}
```

这会增大包体积，因为即使结果是静态 HTML，客户端也必须下载并执行这个高亮库。

相反，把高亮逻辑移到服务器组件中，在服务器上渲染出最终的 HTML。客户端只会收到渲染后的标记。

```tsx title="app/blog/[slug]/page.tsx"
import { codeToHtml } from 'shiki'

export default async function Page() {
  const code = `export function hello() {
    console.log("hi")
  }`

  // The Shiki package runs on the server and is never bundled for the client.
  const highlightedHtml = await codeToHtml(code, {
    lang: 'tsx',
    theme: 'github-dark',
  })

  return (
    <article>
      <h1>Blog Post Title</h1>

      {/* Client receives plain markup */}
      <pre>
        <code dangerouslySetInnerHTML={{ __html: highlightedHtml }} />
      </pre>
    </article>
  )
}
```

### 让特定包不参与打包

在服务器组件和路由处理器中导入的包会被 Next.js 自动打包。

你可以使用 `next.config.js` 中的 [`serverExternalPackages`](../api-reference/config/next-config-js/serverExternalPackages.md) 选项让特定包不参与打包。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  serverExternalPackages: ['package-name'],
}

module.exports = nextConfig
```

## 版本历史

| 版本      | 变更                                                             |
| --------- | ---------------------------------------------------------------- |
| `v16.4.0` | 新增 `next analyze export` 以及 `next-bundle-optimizer` skill。 |

进一步了解如何为生产环境优化你的应用。

- [生产环境](./production-checklist.md)：在将 Next.js 应用投入生产之前，为确保最佳性能和用户体验的建议。
