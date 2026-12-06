---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/typedRoutes
source_hash: sha256:be24dbf8b73a067a70f809ac58d42590f95ebcb731e9d3096639ea709fa0b7a3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# typedRoutes

> **Note:**
>
> 该选项已被标记为稳定，因此你应使用 `typedRoutes` 而不是 `experimental.typedRoutes`。

支持[静态类型链接](../typescript.md#statically-typed-links)。该功能要求你的项目使用 TypeScript。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  typedRoutes: true,
}

module.exports = nextConfig
```
