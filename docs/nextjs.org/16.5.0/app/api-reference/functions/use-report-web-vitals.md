---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-report-web-vitals
source_hash: sha256:607330f9527f8783b5c083ea67db5b4f8123040844928f9458f34e2ded56be86
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useReportWebVitals

`useReportWebVitals` 钩子让你上报 [Core Web Vitals](https://web.dev/vitals/)，并可与你的分析服务结合使用。

传给 `useReportWebVitals` 的新函数会以截至该时刻可用的指标被调用。为避免上报重复数据，请确保回调函数的引用不会变化（如下方代码示例所示）。

```jsx title="app/_components/web-vitals.js"
'use client'

import { useReportWebVitals } from 'next/web-vitals'

const logWebVitals = (metric) => {
  console.log(metric)
}

export function WebVitals() {
  useReportWebVitals(logWebVitals)

  return null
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

> 由于 `useReportWebVitals` 钩子必须在客户端组件中使用，请为 `WebVitals` 组件单独创建一个文件，并在任何导入之前于文件顶部添加 `'use client'`。把这个组件导入根布局，即可让客户端边界仅限该模块及其导入内容。

## useReportWebVitals

作为钩子参数传入的 `metric` 对象由若干属性组成：

- `id`：在该次页面加载上下文中该指标的唯一标识符
- `name`：性能指标的名称。可能的值包括 Web 应用特有的 [Web Vitals](#web-vitals) 指标名称（TTFB、FCP、LCP、INP、CLS）。
- `delta`：指标的当前值与上一次值之间的差值。该值通常以毫秒为单位，表示指标值随时间的变动。
- `entries`：与该指标关联的[性能条目](https://developer.mozilla.org/docs/Web/API/PerformanceEntry)数组。这些条目提供与该指标相关的性能事件的详细信息。
- `navigationType`：表示触发指标收集的导航类型。取值来源于 [PerformanceNavigationTiming.type](https://developer.mozilla.org/docs/Web/API/PerformanceNavigationTiming/type)，可能包括 `"navigate"`、`"reload"`、`"prerender"`、`"back-forward"`（由 `"back_forward"` 归一化而来）、`"back-forward-cache"`（BFCache 恢复）、`"restore"`（页面被丢弃后恢复）以及 `"soft-navigation"`。
- `navigationId`：测量该指标所属导航的 ID。
- `navigationURL`：测量该指标所属导航的 URL。这对软导航尤其有用，因为指标可能在 URL 再次变化之后才上报。
- `navigationStartTime`：测量该指标所属导航的开始时间。
- `navigationInteractionId`：对于软导航，触发该导航的交互 ID。
- `rating`：指标值的定性评级，提供对性能的评估。可能的值为 `"good"`、`"needs-improvement"` 和 `"poor"`。评级通常通过将指标值与指示可接受或次优性能的预定义阈值进行比较来确定。
- `value`：性能条目的实际值或时长，通常以毫秒为单位。该值提供了对该指标所跟踪性能方面的量化度量。值的来源取决于所测量的具体指标，可能来自各种 [Performance API](https://developer.mozilla.org/docs/Web/API/Performance_API)。

## Web Vitals

[Web Vitals](https://web.dev/vitals/) 是一组有用的指标，旨在刻画用户在网页上的
体验。以下 Web Vitals 均已包含：

- [Time to First Byte](https://developer.mozilla.org/docs/Glossary/Time_to_first_byte)（TTFB）
- [First Contentful Paint](https://developer.mozilla.org/docs/Glossary/First_contentful_paint)（FCP）
- [Largest Contentful Paint](https://web.dev/lcp/)（LCP）
- [Cumulative Layout Shift](https://web.dev/cls/)（CLS）
- [Interaction to Next Paint](https://web.dev/inp/)（INP）

你可以使用 `name` 属性处理这些指标的所有结果。

**TypeScript**

```tsx title="app/components/web-vitals.tsx" 
'use client'

import { useReportWebVitals } from 'next/web-vitals'

type ReportWebVitalsCallback = Parameters<typeof useReportWebVitals>[0]

const handleWebVitals: ReportWebVitalsCallback = (metric) => {
  switch (metric.name) {
    case 'FCP': {
      // handle FCP results
    }
    case 'LCP': {
      // handle LCP results
    }
    // ...
  }
}

export function WebVitals() {
  useReportWebVitals(handleWebVitals)
}
```

**JavaScript**

```jsx title="app/components/web-vitals.js" 
'use client'

import { useReportWebVitals } from 'next/web-vitals'

const handleWebVitals = (metric) => {
  switch (metric.name) {
    case 'FCP': {
      // handle FCP results
    }
    case 'LCP': {
      // handle LCP results
    }
    // ...
  }
}

export function WebVitals() {
  useReportWebVitals(handleWebVitals)
}
```

## 将结果发送到外部系统

你可以把结果发送到任意端点，以测量并跟踪你站点上
真实用户的性能。例如：

```js
function postWebVitals(metric) {
  const body = JSON.stringify(metric)
  const url = 'https://example.com/analytics'

  // Use `navigator.sendBeacon()` if available, falling back to `fetch()`.
  if (navigator.sendBeacon) {
    navigator.sendBeacon(url, body)
  } else {
    fetch(url, { body, method: 'POST', keepalive: true })
  }
}

useReportWebVitals(postWebVitals)
```

> **Good to know:**
>
> 如果你使用 [Google Analytics](https://analytics.google.com/analytics/web/)，使用
> `id` 值可以让你手动构建指标分布（用于计算百分位数
> 等）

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
> 进一步了解[将结果发送到 Google Analytics](https://github.com/GoogleChrome/web-vitals#send-the-results-to-google-analytics)。
