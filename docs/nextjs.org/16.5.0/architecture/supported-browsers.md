---
source_url: https://nextjs.org/docs/architecture/supported-browsers
source_hash: sha256:59272631d8f06b53c0599914e756ad44c7085483e2e3ddf23e57b04e026a502f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 支持的浏览器

Next.js 支持**现代浏览器**，无需任何配置。

- Chrome 111+
- Edge 111+
- Firefox 111+
- Safari 16.4+

## Browserslist

如果你想针对特定浏览器或特性进行构建，Next.js 支持在 `package.json` 文件中配置 [Browserslist](https://browsersl.ist)。Next.js 默认使用以下 Browserslist 配置：

```json title="package.json"
{
  "browserslist": ["chrome 111", "edge 111", "firefox 111", "safari 16.4"]
}
```

## Polyfill

我们注入了[广泛使用的 polyfill](https://github.com/vercel/next.js/blob/canary/packages/next-polyfill-nomodule/src/index.js)，包括：

- [**fetch()**](https://developer.mozilla.org/docs/Web/API/Fetch_API) — 替代：`whatwg-fetch` 和 `unfetch`。
- [**URL**](https://developer.mozilla.org/docs/Web/API/URL) — 替代：[`url` 包（Node.js API）](https://nodejs.org/api/url.html)。
- [**Object.assign()**](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Object/assign) — 替代：`object-assign`、`object.assign` 和 `core-js/object/assign`。

如果你的任何依赖包含这些 polyfill，它们会自动从生产构建中移除，以避免重复。

此外，为了减小打包体积，Next.js 只会向需要它们的浏览器加载这些 polyfill。全球大多数网络流量都不会下载这些 polyfill。

### 自定义 Polyfill

如果你的代码或任何外部 npm 依赖需要目标浏览器不支持的特性（例如 IE 11），你需要自行添加 polyfill。

#### 在 App Router 中

要引入 polyfill，可以将它们导入到 [`instrumentation-client.js` 文件](../app/api-reference/file-conventions/instrumentation-client.md)中。

```ts title="instrumentation-client.ts"
import './polyfills'
```

#### 在 Pages Router 中

在这种情况下，你应该在[自定义 `<App>`](https://nextjs.org/docs/pages/building-your-application/routing/custom-app)或单个组件中，为所需的**特定 polyfill** 添加顶层导入。

**TypeScript**

```tsx title="pages/_app.tsx" 
import './polyfills'

import type { AppProps } from 'next/app'

export default function MyApp({ Component, pageProps }: AppProps) {
  return <Component {...pageProps} />
}
```

**JavaScript**

```jsx title="pages/_app.jsx" 
import './polyfills'

export default function MyApp({ Component, pageProps }) {
  return <Component {...pageProps} />
}
```

#### 按需加载 polyfill

最佳做法是将不受支持的特性隔离到特定的 UI 区块中，并按需有条件地加载 polyfill。

**TypeScript**

```ts title="hooks/analytics.ts" 
import { useCallback } from 'react'

export const useAnalytics = () => {
  const tracker = useCallback(async (data: unknown) => {
    if (!('structuredClone' in globalThis)) {
      const mod = await import('polyfills/structured-clone')
      globalThis.structuredClone = mod.default
    }

    /* Do some work that uses structured clone */
  }, [])

  return tracker
}
```

**JavaScript**

```js title="hooks/analytics.js" 
import { useCallback } from 'react'

export const useAnalytics = () => {
  const tracker = useCallback(async (data) => {
    if (!('structuredClone' in globalThis)) {
      const mod = await import('polyfills/structured-clone')
      globalThis.structuredClone = mod.default
    }

    /* Do some work that uses structured clone */
  }, [])

  return tracker
}
```

## JavaScript 语言特性

Next.js 让你开箱即可使用最新的 JavaScript 特性。除了 [ES6 特性](https://github.com/lukehoban/es6features)，Next.js 还支持：

- [Async/await](https://github.com/tc39/ecmascript-asyncawait)（ES2017）
- [对象 Rest/Spread 属性](https://github.com/tc39/proposal-object-rest-spread)（ES2018）
- [动态 `import()`](https://github.com/tc39/proposal-dynamic-import)（ES2020）
- [可选链](https://github.com/tc39/proposal-optional-chaining)（ES2020）
- [空值合并](https://github.com/tc39/proposal-nullish-coalescing)（ES2020）
- [类字段](https://github.com/tc39/proposal-class-fields)和[静态属性](https://github.com/tc39/proposal-static-class-features)（ES2022）
- 以及更多！

### TypeScript 特性

Next.js 内置 TypeScript 支持。[在此了解更多](https://nextjs.org/docs/pages/api-reference/config/typescript)。

### 自定义 Babel 配置（高级）

你可以自定义 Babel 配置。[在此了解更多](https://nextjs.org/docs/pages/guides/babel)。
