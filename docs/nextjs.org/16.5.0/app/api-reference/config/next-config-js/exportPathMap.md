---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/exportPathMap
source_hash: sha256:a10b52ecfcc827f03046ac24f623d4cdb67309257ede86e2f45ab91509b5bf24
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# exportPathMap

> 这是一个旧版 API，不再推荐使用。为向后兼容它仍受支持。

> 此功能仅适用于 `next export`，目前**已弃用**，请改用 `pages` 中的 `getStaticPaths` 或 `app` 中的 `generateStaticParams`。

`exportPathMap` 允许你指定请求路径到页面目标的映射，在导出时使用。在 `exportPathMap` 中定义的路径在使用 [`next dev`](../../cli/next.md#next-dev-options) 时也同样可用。

我们先从一个例子开始，为一个包含以下页面的应用创建自定义 `exportPathMap`：

- `pages/index.js`
- `pages/about.js`
- `pages/post.js`

打开 `next.config.js` 并添加以下 `exportPathMap` 配置：

```js title="next.config.js"
module.exports = {
  exportPathMap: async function (
    defaultPathMap,
    { dev, dir, outDir, distDir, buildId }
  ) {
    return {
      '/': { page: '/' },
      '/about': { page: '/about' },
      '/p/hello-nextjs': { page: '/post', query: { title: 'hello-nextjs' } },
      '/p/learn-nextjs': { page: '/post', query: { title: 'learn-nextjs' } },
      '/p/deploy-nextjs': { page: '/post', query: { title: 'deploy-nextjs' } },
    }
  },
}
```

> **Good to know:**
>
> `exportPathMap` 中的 `query` 字段不能与[自动静态优化页面](https://nextjs.org/docs/pages/building-your-application/rendering/automatic-static-optimization)或 [`getStaticProps` 页面](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-static-props)一起使用，因为这些页面在构建时就被渲染为 HTML 文件，而在 `next export` 期间无法提供额外的查询信息。

随后页面会被导出为 HTML 文件，例如 `/about` 会变成 `/about.html`。

`exportPathMap` 是一个 `async` 函数，接收两个参数：第一个是 `defaultPathMap`，即 Next.js 使用的默认映射。第二个参数是一个对象，包含：

- `dev` - 在开发环境中调用 `exportPathMap` 时为 `true`。运行 `next export` 时为 `false`。在开发环境中，`exportPathMap` 用于定义路由。
- `dir` - 项目目录的绝对路径
- `outDir` - `out/` 目录的绝对路径（[可通过 `-o` 配置](#customizing-the-output-directory)）。当 `dev` 为 `true` 时，`outDir` 的值为 `null`。
- `distDir` - `.next/` 目录的绝对路径（可通过 [`distDir`](https://nextjs.org/docs/pages/api-reference/config/next-config-js/distDir) 配置项配置）
- `buildId` - 生成的构建 id

返回的对象是页面的映射，其中 `key` 是 `pathname`，`value` 是一个接受以下字段的对象：

- `page`：`String` - `pages` 目录内要渲染的页面
- `query`：`Object` - 预渲染时传给 `getInitialProps` 的 `query` 对象。默认为 `{}`

> 导出的 `pathname` 也可以是文件名（例如 `/readme.md`），但如果其内容与 `.html` 不同，在提供该内容时你可能需要把 `Content-Type` 标头设置为 `text/html`。

## 添加尾斜杠

你可以配置 Next.js 把页面导出为 `index.html` 文件并要求尾斜杠，`/about` 会变成 `/about/index.html`，并可通过 `/about/` 路由访问。这是 Next.js 9 之前的默认行为。

要切回并添加尾斜杠，请打开 `next.config.js` 并启用 `trailingSlash` 配置：

```js title="next.config.js"
module.exports = {
  trailingSlash: true,
}
```

## 自定义输出目录

[`next export`](../../../guides/static-exports.md) 默认使用 `out` 作为输出目录，你可以用 `-o` 参数自定义，如下所示：

```bash title="Terminal"
next export -o outdir
```

> **Warning:**
>
> 使用 `exportPathMap` 已弃用，并且会被 `pages` 内的 `getStaticPaths` 覆盖。我们不建议将它们一起使用。
