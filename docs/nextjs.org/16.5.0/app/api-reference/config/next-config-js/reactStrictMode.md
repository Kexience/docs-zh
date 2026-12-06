---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/reactStrictMode
source_hash: sha256:9f04c78aa323c807d8d844a5b8b960d390d2869882380b20fb0cd75231b96ae0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# reactStrictMode

> **Good to know:**
>
> 从 Next.js 13.5.1 起，`app` router 默认启用严格模式（`true`），因此上面的配置只对 `pages` 是必需的。你仍可以通过设置 `reactStrictMode: false` 来禁用严格模式。

> **Suggested:**
>
> 我们强烈建议在 Next.js 应用中启用严格模式，以便为 React 的未来做好准备。

React 的[严格模式](https://react.dev/reference/react/StrictMode)仅在开发模式下生效，用于凸显应用中的潜在问题。它有助于发现不安全的生命周期、过时的 API 用法以及其他一些特性。

Next.js 运行时兼容严格模式。要选择启用严格模式，请在 `next.config.js` 中配置以下选项：

```js title="next.config.js"
module.exports = {
  reactStrictMode: true,
}
```

如果你或你的团队还没准备好在整个应用中启用严格模式，也没关系！你可以使用 `<React.StrictMode>` 逐页渐进迁移。
