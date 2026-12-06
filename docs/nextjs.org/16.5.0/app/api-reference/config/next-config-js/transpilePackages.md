---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/transpilePackages
source_hash: sha256:2b4e3a794e4e02c185630e32d9c18930ccb3ea21ca6bdaac05a563fab012de9e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# transpilePackages

使用 `transpilePackages` 可以对依赖进行编译和打包，而不是把它当作未处理的运行时代码。取值为包名，包括像 `@scope/pkg` 这样的作用域名称。不支持路径和 glob 模式。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  transpilePackages: ['package-name', '@scope/pkg'],
}

module.exports = nextConfig
```

它取代了 `next-transpile-modules` 包。

## 何时需要

在两种 router 下，Turbopack 都会自动转译 monorepo 中的 workspace 包（npm、pnpm 或 Yarn workspaces）。Webpack 对 App Router 也是如此。在以下情况下需要把包添加到 `transpilePackages`：

- **`node_modules` 中的依赖直接发布了原始 TypeScript 或 JSX。** 默认情况下 Next.js 不会编译 `node_modules` 内的代码。列出该包即可将其纳入编译，或者你也可以把该包构建为纯 JavaScript，并让其 `main`/`exports` 指向编译后的产物。
- **你使用 webpack 构建 Pages Router，并且该依赖的源码位于 next 应用目录之外。** 例如，同一 monorepo 中的 `apps/web` 应用导入了 `packages/ui`。
- **你使用 Pages Router，并希望把 `node_modules` 依赖打包进路由。** Pages Router 会在运行时通过 Node.js 的 `require` 加载 `node_modules` 中的服务器端依赖。列出该包即可改为把其源码打包进路由。App Router 已经会打包服务器组件和路由处理器的依赖，除非该包被列在 [`serverExternalPackages`](./serverExternalPackages.md) 中。

> **Good to know:**
>
> 同一个包不能同时出现在 `transpilePackages` 和 [`serverExternalPackages`](./serverExternalPackages.md) 中；如果出现，Next.js 会在构建开始时抛出错误。[`optimizePackageImports`](./optimizePackageImports.md) 中列出的包以及 [`default-transpiled-packages.json`](https://github.com/vercel/next.js/blob/canary/packages/next/src/lib/default-transpiled-packages.json) 中的条目会自动添加；你不需要重复填写。

## 版本历史

| 版本      | 变更                       |
| --------- | -------------------------- |
| `v13.0.0` | 新增 `transpilePackages`。 |
