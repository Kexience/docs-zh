---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-groups
source_hash: sha256:856241010290cc2c23df3cead24efdb03257aea7c1b8ef967706c570c8a7b34a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 路由组

路由组是一种文件夹约定，让你按类别或团队来组织路由。

## 约定

把文件夹名用括号包裹起来即可创建路由组：`(folderName)`。

这种约定表示该文件夹仅用于组织目的，**不应被包含**在路由的 URL 路径中。

![使用路由组的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-route-groups.png)

## 使用场景

- 按团队、关注点或功能组织路由。
- 定义多个[根布局](./layout.md#root-layout)。
- 让特定路由段加入共享布局，同时让其他段不加入。

## 注意事项

- **整页加载**：如果在你使用不同根布局的路由之间导航，会触发整页刷新。例如从使用 `app/(shop)/layout.js` 的 `/cart` 导航到使用 `app/(marketing)/layout.js` 的 `/blog`。这**只**适用于多个根布局的情况。
- **路径冲突**：不同组中的路由不应解析到同一个 URL 路径。例如 `(marketing)/about/page.js` 和 `(shop)/about/page.js` 都会解析到 `/about`，从而导致错误。
- **顶层根布局**：如果你使用多个根布局而没有顶层的 `layout.js` 文件，请确保你的首页路由（/）定义在其中一个路由组内，例如 app/(marketing)/page.js。
