---
source_url: https://nextjs.org/docs/app/guides/analytics
source_hash: sha256:264f01cacf75517937f4d09bee1662c962690de97e4e8e10df8e9e322f3d4ed9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何为 Next.js 应用添加分析

Next.js 内置支持测量和报告性能指标。你既可以使用 [`useReportWebVitals`](../api-reference/functions/use-report-web-vitals.md) hook 自行管理上报，也可以使用 Vercel 提供的[托管服务](https://vercel.com/analytics?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website)自动收集并可视化这些指标。

## 客户端插桩

对于更高级的分析与监控需求，Next.js 提供了 `instrumentation-client.js|ts` 文件，它会在应用的前端代码开始执行之前运行。这非常适合设置全局分析、错误跟踪或性能监控工具。

要使用它，请在应用的根目录下创建 `instrumentation-client.js` 或 `instrumentation-client.ts` 文件：

```js title="instrumentation-client.js"
// Initialize analytics before the app starts
console.log('Analytics initialized')

// Set up global error tracking
window.addEventListener('error', (event) => {
  // Send to your error tracking service
  reportError(event.error)
})
```

## 自行实现

```jsx title="app/_components/web-vitals.js"
'use client'

import { useReportWebVitals } from 'next/web-vitals'

export function WebVitals() {
  useReportWebVitals((metric) => {
    console.log(metric)
  })
}
```

```jsx title="app/layout.js"
import { WebVitals } from './_components/web-vitals'

export default function Layout({ children }) {
  return (
    <html>
      <body>
        <WebVitals />
        {children}
      </body>
    </html>
  )
}
```

> 由于 `useReportWebVitals` hook 必须在客户端组件中使用，请为 `WebVitals` 组件单独创建一个文件，并在所有 import 之前于顶部加上 `'use client'`。把这个组件引入根布局，就能让客户端边界仅限于该模块及其导入的内容。

更多信息请参阅 [API 参考](../api-reference/functions/use-report-web-vitals.md)。

## Web Vitals

[Web Vitals](https://web.dev/vitals/) 是一组有用的指标，旨在捕捉网页的用户体验。以下 Web Vitals 均已包含在内：

- [Time to First Byte](https://developer.mozilla.org/docs/Glossary/Time_to_first_byte)（TTFB）
- [First Contentful Paint](https://developer.mozilla.org/docs/Glossary/First_contentful_paint)（FCP）
- [Largest Contentful Paint](https://web.dev/lcp/)（LCP）
- [Cumulative Layout Shift](https://web.dev/cls/)（CLS）
- [Interaction to Next Paint](https://web.dev/inp/)（INP）

你可以使用 `name` 属性处理这些指标的全部结果。

**TypeScript**

```tsx title="app/_components/web-vitals.tsx" 
'use client'

import { useReportWebVitals } from 'next/web-vitals'

export function WebVitals() {
  useReportWebVitals((metric) => {
    switch (metric.name) {
      case 'FCP': {
        // handle FCP results
      }
      case 'LCP': {
        // handle LCP results
      }
      // ...
    }
  })
}
```

**JavaScript**

```jsx title="app/_components/web-vitals.js" 
'use client'

import { useReportWebVitals } from 'next/web-vitals'

export function WebVitals() {
  useReportWebVitals((metric) => {
    switch (metric.name) {
      case 'FCP': {
        // handle FCP results
      }
      case 'LCP': {
        // handle LCP results
      }
      // ...
    }
  })
}
```

## 将结果发送到外部系统

你可以把结果发送到任意端点，以测量和跟踪站点上真实用户的性能表现。例如：

```js
useReportWebVitals((metric) => {
  const body = JSON.stringify(metric)
  const url = 'https://example.com/analytics'

  // Use `navigator.sendBeacon()` if available, falling back to `fetch()`.
  if (navigator.sendBeacon) {
    navigator.sendBeacon(url, body)
  } else {
    fetch(url, { body, method: 'POST', keepalive: true })
  }
})
```

> **Good to know:**
>
> 如果你使用 [Google Analytics](https://analytics.google.com/analytics/web/)，使用
> `id` 值可以让你手动构建指标分布（用于计算百分位数
> 等）。

> ```js
> useReportWebVitals((metric) => {
>   // Use `window.gtag` if you initialized Google Analytics as this example:
>   // https://github.com/vercel/next.js/blob/canary/examples/with-google-analytics
>   window.gtag('event', metric.name, {
>     value: Math.round(
>       metric.name === 'CLS' ? metric.value * 1000 : metric.value
>     ), // values must be integers
>     event_label: metric.id, // id unique to current page load
>     non_interaction: true, // avoids affecting bounce rate.
>   })
> })
> ```
>
> 进一步了解[把结果发送到 Google Analytics](https://github.com/GoogleChrome/web-vitals#send-the-results-to-google-analytics)。
