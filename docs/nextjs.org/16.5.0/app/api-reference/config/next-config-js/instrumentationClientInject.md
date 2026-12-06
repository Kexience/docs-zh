---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/instrumentationClientInject
source_hash: sha256:db3514f777bb019b61077765f7877491847a9885508fc431a8c1558b3b88b2af
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# instrumentationClientInject

`instrumentationClientInject` 是一个模块列表，这些模块会在用户 [`instrumentation-client.{js,ts}`](../../file-conventions/instrumentation-client.md) 文件运行之前、React 水合之前，因副作用而于客户端被导入。

该选项主要面向 **`next.config.js` 插件**（例如扩展项目配置的 `withSentry`、`withAnalytics` 之类的包装函数）。它让此类插件可以注入自己的客户端插桩模块——包括导航钩子——而无需每个项目都编写或修改 `instrumentation-client` 文件。应用代码通常应继续直接使用 [`instrumentation-client.{js,ts}`](../../file-conventions/instrumentation-client.md) 文件约定。

插件通常会把自身的模块追加到项目已有的配置之后：

```js title="withMyInstrumentation.js"
module.exports = function withMyInstrumentation(nextConfig = {}) {
  return {
    ...nextConfig,
    instrumentationClientInject: [
      ...(nextConfig.instrumentationClientInject ?? []),
      'my-instrumentation-package/client',
    ],
  }
}
```

也可以直接设置：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
module.exports = {
  instrumentationClientInject: [
    'my-analytics-package',
    './lib/sentry-client.js',
  ],
}
```

每个条目可以是：

- 一个裸 npm 包名，从项目的 `node_modules` 解析。
- 一个相对于项目根目录的路径。

## 执行顺序

模块在客户端按以下顺序运行：

1. `instrumentationClientInject` 中的每个条目，按数组顺序。
2. 项目的 `instrumentation-client.{js,ts}` 文件（如果存在）。
3. React 水合。

## 路由导航钩子

每个注入的模块都可以选择导出一个 `onRouterTransitionStart` 函数，其签名与 [`instrumentation-client` 文件约定](../../file-conventions/instrumentation-client.md#router-navigation-tracking)中记录的相同。Next.js 会组合出一个单一钩子，在每次导航时把调用分发给所有导出的 `onRouterTransitionStart`，按数组顺序调用，用户文件中的钩子最后运行。

```js title="lib/sentry-client.js"
// Side-effectful setup runs at load time.
setupSentry()

export function onRouterTransitionStart(url, navigationType) {
  recordNavigationBreadcrumb(url, navigationType)
}
```

未导出 `onRouterTransitionStart` 的模块在导航期间会被跳过。

## 版本历史

| 版本   | 变更                                  |
| --------- | ---------------------------------------- |
| `v16.3.0` | 引入 `instrumentationClientInject` |
