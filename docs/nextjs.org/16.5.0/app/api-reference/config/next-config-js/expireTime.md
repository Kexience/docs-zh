---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/expireTime
source_hash: sha256:6fdab96d119156a1119fc995a8523a7940f765066a6e9055239dba16aad9d7c7
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# expireTime

你可以为 CDN 指定自定义的 `stale-while-revalidate` 过期时间，供其在启用 ISR 的页面的 `Cache-Control` 标头中使用。

打开 `next.config.js` 并添加 `expireTime` 配置：

```js title="next.config.js"
module.exports = {
  // one hour in seconds
  expireTime: 3600,
}
```

现在发送 `Cache-Control` 标头时，过期时间会根据具体的重新验证周期来计算。

例如，如果某个路径的重新验证时间为 15 分钟，而过期时间为一小时，生成的 `Cache-Control` 标头将是 `s-maxage=900, stale-while-revalidate=2700`，这样它保持过期的时长会比配置的过期时间少 15 分钟。
