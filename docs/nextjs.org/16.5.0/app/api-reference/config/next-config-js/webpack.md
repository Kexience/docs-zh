---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/webpack
source_hash: sha256:97e079570a986a779a449f24bf271ab0dd9758f7b5449a924e990195bc410096
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 自定义 Webpack 配置

> **Good to know:**
>
> webpack 配置的变更不受 semver 约束，因此请自行承担风险

在继续为你的应用添加自定义 webpack 配置之前，请确认 Next.js 是否已经支持你的用例：

- [CSS 导入](../../../getting-started/css.md)
- [CSS modules](../../../getting-started/css.md#css-modules)
- [Sass/SCSS 导入](../../../guides/sass.md)
- [Sass/SCSS 模块](../../../guides/sass.md)

一些常见的需求可以通过插件实现：

- [@next/mdx](https://github.com/vercel/next.js/tree/canary/packages/next-mdx)
- [@next/bundle-analyzer](https://github.com/vercel/next.js/tree/canary/packages/next-bundle-analyzer)

为了扩展我们对 `webpack` 的使用，你可以在 `next.config.js` 中定义一个用于扩展其配置的函数，如下所示：

```js title="next.config.js"
module.exports = {
  webpack: (
    config,
    { buildId, dev, isServer, defaultLoaders, nextRuntime, webpack }
  ) => {
    // Important: return the modified config
    return config
  },
}
```

> `webpack` 函数会被执行三次：两次用于服务器（nodejs / edge 运行时），一次用于客户端。这样你就可以通过 `isServer` 属性来区分客户端和服务器配置。

`webpack` 函数的第二个参数是一个对象，包含以下属性：

- `buildId`：`String` - 构建 ID，用作不同构建之间的唯一标识符。
- `dev`：`Boolean` - 指示编译是否在开发模式下进行。
- `isServer`：`Boolean` - 服务器端编译为 `true`，客户端编译为 `false`。
- `nextRuntime`：`String | undefined` - 服务器端编译的目标运行时；取值为 `"edge"` 或 `"nodejs"`，客户端编译时为 `undefined`。
- `defaultLoaders`：`Object` - Next.js 内部使用的默认 loader：
  - `babel`：`Object` - 默认的 `babel-loader` 配置。

`defaultLoaders.babel` 的用法示例：

```js
// Example config for adding a loader that depends on babel-loader
// This source was taken from the @next/mdx plugin source:
// https://github.com/vercel/next.js/tree/canary/packages/next-mdx
module.exports = {
  webpack: (config, options) => {
    config.module.rules.push({
      test: /\.mdx/,
      use: [
        options.defaultLoaders.babel,
        {
          loader: '@mdx-js/loader',
          options: pluginOptions.options,
        },
      ],
    })

    return config
  },
}
```

#### `nextRuntime`

请注意，当 `nextRuntime` 为 `"edge"` 或 `"nodejs"` 时 `isServer` 为 `true`，`nextRuntime` 为 `"edge"` 目前仅用于 edge 运行时中的代理和服务器组件。
