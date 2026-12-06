---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/instrumentation-client
source_hash: sha256:a3e0a8790fccafa3641dd2757bc721aee954dcd5844e469ba488a967525aa7ee
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# instrumentation-client.js

`instrumentation-client.js|ts` 文件让你可以添加监控、分析代码以及其他副作用，它们在应用变得可交互之前运行。这适用于设置性能追踪、错误监控、polyfill 或任何其他客户端可观测性工具。

要使用它，请把该文件放在应用的**根目录**或 `src` 文件夹内。

## 用法

与[服务端 instrumentation](../../guides/instrumentation.md)不同，你不需要导出任何特定的函数。可以直接在文件里编写监控代码：

**TypeScript**

```ts title="instrumentation-client.ts" 
// Set up performance monitoring
performance.mark('app-init')

// Initialize analytics
console.log('Analytics initialized')

// Set up error tracking
window.addEventListener('error', (event) => {
  // Send to your error tracking service
  reportError(event.error)
})
```

**JavaScript**

```js title="instrumentation-client.js" 
// Set up performance monitoring
performance.mark('app-init')

// Initialize analytics
console.log('Analytics initialized')

// Set up error tracking
window.addEventListener('error', (event) => {
  // Send to your error tracking service
  reportError(event.error)
})
```

**错误处理：** 围绕 instrumentation 代码实现 try-catch 块，以确保监控稳健可靠。这样可以防止单个埋点失败影响其他 instrumentation 功能。

## 路由导航追踪

你可以导出 `onRouterTransitionStart` 来观察 App Router 导航的开始：

```ts title="instrumentation-client.ts"
export function onRouterTransitionStart(
  url: string,
  navigationType: 'push' | 'replace' | 'traverse'
) {
  console.log(url, navigationType)
}
```

额外的路由过渡信息是实验性的。启用后可收到第三个 `event` 参数：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    instrumentationClientRouterTransitionEvents: true,
  },
}

export default nextConfig
```

该事件包含导航被派发时已知的过渡元数据和来源上下文：

**TypeScript**

```ts title="instrumentation-client.ts" 
import type { RouterTransitionStartEvent, RouterTransitionType } from 'next'

export function onRouterTransitionStart(
  url: string,
  navigationType: RouterTransitionType,
  { id, timestamp, fromRoutes, prefetchIntent }: RouterTransitionStartEvent
) {
  console.log(id, timestamp, url, navigationType, fromRoutes, prefetchIntent)
}
```

**JavaScript**

```js title="instrumentation-client.js" 
export function onRouterTransitionStart(url, navigationType, event) {
  console.log(
    event.id,
    event.timestamp,
    url,
    navigationType,
    event.fromRoutes,
    event.prefetchIntent
  )
}
```

`onRouterTransitionStart` 接收：

- `url: string` - 正在导航到的 URL
- `navigationType: 'push' | 'replace' | 'traverse'` - 导航类型
- `event.id` - 该次过渡中各个事件共享的不透明 ID
- `event.timestamp` - 由框架捕获的 Unix 时间戳（毫秒）
- `event.fromRoutes` - 导航前可见的路由模式。主 `children` 路由排在最前，随后是按确定顺序排列的并行插槽
- `event.prefetchIntent` - 对于链接导航，表示被点击的链接是请求了完整预取（`full`）、使用了自动预取（`auto`），还是未请求预取（`none`）。对于没有关联链接的导航（编程式 `router.push()`/`router.replace()`，或浏览器前进/后退），该值为 `null`，因为没有链接预取意图可谈

路由条目使用文件系统风格的模式，因此从 `/blog/hello` 离开的导航可能报告 `/blog/[slug]`。

hook 中的错误是被隔离的，不会影响导航或其他 hook。

## 性能注意事项

保持 instrumentation 代码轻量。

Next.js 会在开发环境中监控初始化耗时，如果超过 16ms 就会输出警告，因为这可能影响页面加载的流畅度。

## 执行时机

`instrumentation-client.js` 文件在应用生命周期中的特定时点执行：

1. **在** HTML 文档加载完成**之后**
2. **在** React 水合开始**之前**
3. **在**用户可以交互**之前**

这个时机使它非常适合设置需要捕获应用生命周期早期事件的错误追踪、分析和性能监控。

只有同步的顶层代码才保证在水合之前完成。在这里启动的异步工作（`Promise`、`import()` 或顶层 `await`）不会被等待，可能在已经开始水合之后才完成，因此请把它当作即发即忘（fire-and-forget）处理。如果某些内容必须在组件运行之前就位，请使用[Polyfill](#polyfills)一节中的某个同步模式。

## 另请参阅

`next.config.js` 插件（例如 `withSentry` 这类包装器）可以通过 [`instrumentationClientInject`](../config/next-config-js/instrumentationClientInject.md) 选项注册自己的客户端 instrumentation 模块。注入的模块按数组顺序在本文件之前运行，并且可以导出相同的路由过渡开始 hook。应用代码应当继续直接使用这个文件约定。

## 示例

### 错误追踪

在 React 启动之前初始化错误追踪，并添加导航面包屑，以获得更好的调试上下文。

**TypeScript**

```ts title="instrumentation-client.ts" 
import Monitor from './lib/monitoring'

Monitor.initialize()

export function onRouterTransitionStart(url: string) {
  Monitor.pushEvent({
    message: `Navigation to ${url}`,
    category: 'navigation',
  })
}
```

**JavaScript**

```js title="instrumentation-client.js" 
import Monitor from './lib/monitoring'

Monitor.initialize()

export function onRouterTransitionStart(url) {
  Monitor.pushEvent({
    message: `Navigation to ${url}`,
    category: 'navigation',
  })
}
```

### 分析追踪

初始化分析并追踪带有详细元数据的导航事件，用于用户行为分析。

**TypeScript**

```ts title="instrumentation-client.ts" 
import { analytics } from './lib/analytics'

analytics.init()

export function onRouterTransitionStart(url: string, navigationType: string) {
  analytics.track('page_navigation', {
    url,
    type: navigationType,
    timestamp: Date.now(),
  })
}
```

**JavaScript**

```js title="instrumentation-client.js" 
import { analytics } from './lib/analytics'

analytics.init()

export function onRouterTransitionStart(url, navigationType) {
  analytics.track('page_navigation', {
    url,
    type: navigationType,
    timestamp: Date.now(),
  })
}
```

### 性能监控

使用 Performance Observer API 和 performance mark 追踪可交互时间与导航性能。

**TypeScript**

```ts title="instrumentation-client.ts" 
const startTime = performance.now()

const observer = new PerformanceObserver(
  (list: PerformanceObserverEntryList) => {
    for (const entry of list.getEntries()) {
      if (entry instanceof PerformanceNavigationTiming) {
        console.log('Time to Interactive:', entry.loadEventEnd - startTime)
      }
    }
  }
)

observer.observe({ entryTypes: ['navigation'] })

export function onRouterTransitionStart(url: string) {
  performance.mark(`nav-start-${url}`)
}
```

**JavaScript**

```js title="instrumentation-client.js" 
const startTime = performance.now()

const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    if (entry instanceof PerformanceNavigationTiming) {
      console.log('Time to Interactive:', entry.loadEventEnd - startTime)
    }
  }
})

observer.observe({ entryTypes: ['navigation'] })

export function onRouterTransitionStart(url) {
  performance.mark(`nav-start-${url}`)
}
```

### Polyfill

如[执行时机](#execution-timing)所述，这里只有同步的顶层代码会在水合之前运行，因此条件式的 `import()` 或顶层 `await` 可能在已经开始水合之后才完成。

要保证 polyfill 在组件运行之前生效，请静态导入它，并在特性检测后同步应用。由于导入是静态的，polyfill 会发送给每一位访客：

```ts title="instrumentation-client.ts"
import ResizeObserverPolyfill from './lib/polyfills/resize-observer'

if (!window.ResizeObserver) {
  window.ResizeObserver = ResizeObserverPolyfill
}
```

不要在这里用条件式的 `import()` 加载 polyfill。该导入是即发即忘的，polyfill 可能在已经开始水合之后才应用，对你的组件来说可能已经太晚：

```ts title="instrumentation-client.ts"
// Avoid: the dynamic import is fire-and-forget, so `ResizeObserver`
// may still be undefined when your components run.
if (!window.ResizeObserver) {
  import('./lib/polyfills/resize-observer').then((mod) => {
    window.ResizeObserver = mod.default
  })
}
```

对于任何按需加载的内容，最好在使用该特性的代码里进行 polyfill。该方案以及其他策略请参见[自定义 Polyfill](../../../architecture/supported-browsers.md#custom-polyfills)。

Next.js 已经为需要的浏览器注入了一组[广泛使用的 polyfill](../../../architecture/supported-browsers.md#polyfills) 基线（例如 `fetch`、`URL` 和 `Object.assign`），所以你只需为该基线之外的其他特性添加 polyfill。

## 版本历史

| 版本      | 变更                                 |
| --------- | ------------------------------------ |
| `v16.3.0` | 引入实验性的路由过渡开始事件         |
| `v15.3`   | 引入 `instrumentation-client`        |
