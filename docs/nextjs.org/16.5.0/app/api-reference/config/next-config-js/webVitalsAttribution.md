---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/webVitalsAttribution
source_hash: sha256:5413b7acfa079c2954a5e10d24e75501449b68307a59e52a37819448e871f5f5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# webVitalsAttribution

> 此功能目前处于实验阶段，可能随时变更，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

在调试与 Web Vitals 相关的问题时，如果能够精确定位问题来源，通常会很有帮助。
例如，对于累积布局偏移（CLS），我们可能想知道在最大的单次布局偏移发生时，第一个发生偏移的元素是哪个。
又或者，对于最大内容绘制（LCP），我们可能想确定页面上与 LCP 对应的元素。
如果 LCP 元素是一张图片，知道该图片资源的 URL 可以帮助我们找到需要优化的资源。

精确定位 Web Vitals 得分的最大贡献者，也就是[归因](https://github.com/GoogleChrome/web-vitals/blob/4ca38ae64b8d1e899028c692f94d4c56acfc996c/README.md#attribution)，
可以让我们获得更深入的信息，例如 [PerformanceEventTiming](https://developer.mozilla.org/docs/Web/API/PerformanceEventTiming)、[PerformanceNavigationTiming](https://developer.mozilla.org/docs/Web/API/PerformanceNavigationTiming) 和 [PerformanceResourceTiming](https://developer.mozilla.org/docs/Web/API/PerformanceResourceTiming) 的条目。

Next.js 中默认禁用归因，但可以通过在 `next.config.js` 中指定以下内容来**按指标**启用。

```js title="next.config.js"
module.exports = {
  experimental: {
    webVitalsAttribution: ['CLS', 'LCP'],
  },
}
```

有效的归因值就是 [`NextWebVitalsMetric`](https://github.com/vercel/next.js/blob/442378d21dd56d6e769863eb8c2cb521a463a2e0/packages/next/shared/lib/utils.ts#L43) 类型中指定的所有 `web-vitals` 指标。
