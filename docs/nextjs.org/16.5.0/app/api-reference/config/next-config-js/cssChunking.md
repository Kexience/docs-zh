---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/cssChunking
source_hash: sha256:0091cfcc837eb33961c0a4c8e30a7974e1e57b63d7a52ac794f1a44651af0175
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cssChunking

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

CSS 分块（CSS Chunking）是一种通过把 CSS 文件拆分并重新排序成块来提升 Web 应用性能的策略。这样路由只需加载它真正需要的 CSS，而不是一次性加载应用的全部 CSS。

你可以使用 `next.config.js` 文件中的 `experimental.cssChunking` 选项控制 CSS 文件的分块方式：

**TypeScript**

```tsx title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig = {
  experimental: {
    cssChunking: true, // default
  },
} satisfies NextConfig

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    cssChunking: true, // default
  },
}

module.exports = nextConfig
```

## 选项

- **`true`（默认）**（**webpack 和 Turbopack**）：Next.js 会尽可能合并 CSS 文件，根据导入顺序判断文件之间的显式与隐式依赖，从而减少块的数量，进而减少请求数量。
- **`false`**（**仅 webpack**）：Next.js 不会尝试合并或重新排序你的 CSS 文件。
- **`'strict'`**（**仅 webpack**）：Next.js 会按照 CSS 文件被导入到文件中的正确顺序加载它们，这可能导致更多的块和请求。
- **`'graph'`**（**仅 Turbopack**）：Next.js 使用基于代价的图算法在各路由之间对 CSS 进行分组，平衡每个路由下载的字节数和发出的请求数。

## 选择策略

对大多数应用来说，在任一打包器中默认值（`true`）都是合适的选择：它会合并 CSS 以减少请求。只有出于特定理由时才应改用其他策略。

在 Turbopack 中，这个理由通常是性能。切换到 `graph` 可以调整 CSS 在各路由之间共享的方式，减少路由下载的未使用 CSS，代价是更多请求（参见[平衡请求与分组](#balancing-requests-and-grouping)）。

在 webpack 中，这个理由通常是正确性。如果你遇到意外的 CSS 行为，请切换到 `'strict'`。例如，如果你在不同文件中以不同的 `import` 顺序导入 `a.css` 和 `b.css`（`a` 在前 `b` 在后，或 `b` 在前 `a` 在后），`true` 会以任意顺序合并它们并假定它们之间没有依赖关系；如果 `b.css` 依赖 `a.css`，`'strict'` 会阻止合并并按导入顺序加载它们，代价是更多的块和请求。使用 `false` 则完全禁用合并。

## 调试路由实际使用了哪些样式

虽然一定数量的未使用 CSS 是可以接受的，而且大多数应用无需做任何改动，但仍值得把阻塞渲染的 CSS 控制住。[Lighthouse](https://developer.chrome.com/docs/lighthouse/performance/unused-css-rules) 会将其标记为**减少未使用的 CSS**的机会并给出预计可节省量，Chrome DevTools 则会在其[覆盖率面板](https://developer.chrome.com/docs/devtools/coverage)中按样式表显示，其中使用情况条用绿色表示每个样式表已应用的 CSS，用灰色表示未使用的 CSS。

阅读报告时，要注意只在交互时才生效的样式，例如 `:hover`、`:focus`，或由 JavaScript 为菜单和模态框切换的类名，因为在你触发它们之前，覆盖率会把它们计为未使用。

这些未使用 CSS 的来源有两种。一种是路由所导入的样式表中的死代码，你可以在源码中删除未使用的规则，或把它们移到只有使用它们的路由才会导入的样式表中来解决（[CSS Modules](../../../getting-started/css.md#css-modules) 把样式作用域限定在导入它的组件上，天然适合这种做法）。

另一种是打包器把另一个样式表合并进了你的路由所加载的共享块。这由你的[分块策略](#choosing-a-strategy)决定。在 Turbopack 中，[`graph` 模式](#balancing-requests-and-grouping)让你可以微调 CSS 合并的激进程度。

## 平衡请求与分组

`graph` 策略把 CSS 分组到共享块中以减少请求。使用字符串形式开启，它会使用默认调参：

**TypeScript**

```tsx title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig = {
  experimental: {
    cssChunking: 'graph',
  },
} satisfies NextConfig

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    cssChunking: 'graph',
  },
}

module.exports = nextConfig
```

要调整这种平衡，改为传入一个对象。`requestCost` 和 `weightDistribution` 都是可选的，因此只写你想改的那一个即可：

**TypeScript**

```tsx title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig = {
  experimental: {
    cssChunking: {
      type: 'graph',
      requestCost: 100000,
      weightDistribution: 0.1,
    },
  },
} satisfies NextConfig

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    cssChunking: {
      type: 'graph',
      requestCost: 100000,
      weightDistribution: 0.1,
    },
  },
}

module.exports = nextConfig
```

- **`requestCost`**（默认 `20000`）：每个额外 CSS 请求的预估代价（以字节为单位）。值越大越倾向于更少、更大的共享块，总体请求数也更少。
- **`weightDistribution`**（默认 `0.1`）：控制共享块的代价如何在加载它的各个路由之间分配，按每个路由导入的 CSS 量加权。`0` 表示每个路由权重相同；值越高，导入 CSS 较少的路由权重越大，于是算法会优先照顾 CSS 较少的路由，假定额外 CSS 在大路由上不那么明显。

### `graph` 如何决定合并什么

把 CSS 合并进共享块正是默认值（`true`）已经在做的事；`graph` 只是让你控制合并与拆分之间的界线画在哪里。

以两个共享同一个样式表的路由为例：

```txt
/a → [shared.css, only-a.css]
/b → [shared.css]
```

这里 `/b` 从未导入 `only-a.css`，所以只有一个决策要做：把 `only-a.css` 留在共享块中，还是让它单独成块。

保持合并可以让 `/a` 在一次请求中加载它的全部 CSS。代价是同样加载该共享块的 `/b` 现在也会下载 `only-a.css`，尽管它从未导入过它。

把它拆出来可以为 `/b` 省下这些字节，但现在 `/a` 必须发起两次请求。默认情况下用一个固定启发式在这两者之间做选择。

`requestCost` 选项就是 `graph` 为这种权衡定价的方式：值等于一次额外请求所值得的未导入 CSS 量。只要 `only-a.css` 明显低于 `requestCost`，它就会保持合并；一旦它增长到足以超过一次请求的代价，就会被拆分出去。

真正驱动决策的是一次合并会强加给某个路由的未导入 CSS 的大小，而不是它所加入的共享块的大小。在默认的 `requestCost`（约 20 KB）下，`only-a.css` 需要超过大致这个大小才值得单独成块，因此小样式表会保持合并。

**图算法概览**

从高层次看，该算法以单个 CSS 文件为单位工作。它从每个路由导入的 CSS 有序列表出发：

```txt
/dashboard  → [reset.css, theme.css, layout.css, dashboard.css]
/settings   → [reset.css, theme.css, layout.css, settings.css]
/login      → [reset.css, login.css]
```

据此它构建一个带权图，两个 CSS 文件被越多路由以相同顺序一起导入，它们之间的边就越重。它把该图展平成一条保持频繁成对文件相邻的线，然后放置*切点*把这条线划分成块，例如：

```txt
reset theme layout │ dashboard │ settings │ login
└──── chunk 1 ────┘   chunk 2     chunk 3    chunk 4
```

路由会加载每个包含它所导入文件的块，因此 `/dashboard` 加载块 1 和块 2，而 `/login` 加载块 1 和块 4。

算法选择在哪里切分块，以最小化所有路由的总下载代价，在字节数和请求数之间取得平衡。它优化的是这个总量，而不是单独优化每个路由，所以某个路由最终可能携带一些它从未导入过的 CSS，只要这样能降低整体代价。两个选项控制权衡方式：

- **`requestCost`**：`reset.css`、`theme.css` 和 `layout.css` 共享一个块，因此需要它们的路由只发一次请求而不是三次。`requestCost` 是以字节表示的请求价格：调高它，算法就会更多地进行这类合并，用更大的下载量换取更少的请求；把它调向 `0`，它就会把块拆开，于是路由下载的内容更接近它只导入的部分，但请求更多。
- **`weightDistribution`**：`/login` 只需要块 1 中的 `reset.css`，但也会下载 `theme.css` 和 `layout.css`，因为它们共享该块。这个选项决定算法有多在意这一点。取 `0` 时，`/login` 和 `/dashboard` 权重相同，所以它会允许这些额外内容一起加载；调高它，像 `/login` 这样导入 CSS 很少的路由权重更大，于是算法会努力为它们省下从未导入的 CSS，代价是总体请求更多。
