---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/intercepting-routes
source_hash: sha256:e143be2f62099a975d9db12258377401b40831dd9e0c199c47578eece0681835
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 拦截路由

拦截路由让你在当前布局中加载应用其他部分的路由。当你希望展示某个路由的内容、但不让用户切换到其他上下文时，这种路由范式会很有用。

例如，在信息流中点击一张照片时，你可以在覆盖信息流的模态框中显示这张照片。在这个场景里，Next.js 拦截 `/photo/123` 路由，遮蔽 URL，并将其覆盖在 `/feed` 之上。

![拦截路由的软导航](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/intercepting-routes-soft-navigate.png)

然而，当通过点击可分享的 URL 或刷新页面来访问这张照片时，应当渲染完整的照片页面，而不是模态框。此时不应发生任何路由拦截。

![拦截路由的硬导航](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/intercepting-routes-hard-navigate.png)

## 约定

拦截路由可以用 `(..)` 约定来定义，它类似于相对路径约定 `../`，只不过作用于路由段。

你可以使用：

- `(.)` 匹配**同一层级**的段
- `(..)` 匹配**上一层**的段
- `(..)(..)` 匹配**上面两层**的段
- `(...)` 匹配 **`app` 根目录**中的段

例如，你可以通过在 `feed` 段内创建 `(..)photo` 目录来拦截 `photo` 段。

![拦截路由的文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/intercepted-routes-files.png)

> **Good to know:**
>
> `(..)` 约定基于*路由段*，而不是文件系统。例如，它不会考虑[并行路由](./parallel-routes.md)中的 `@slot` 文件夹。

## 示例

### 模态框

拦截路由可以与[并行路由](./parallel-routes.md)配合使用来创建模态框。这让你能解决构建模态框时的一些常见挑战，例如：

- 让模态框内容**可通过 URL 分享**。
- 页面刷新时**保留上下文**，而不是关闭模态框。
- **在后退导航时关闭模态框**，而不是回到上一个路由。
- **在前进导航时重新打开模态框**。

考虑下面这个 UI 模式：用户可以从画廊通过客户端导航打开照片模态框，也可以直接从可分享的 URL 导航到照片页面：

![拦截路由的模态框示例](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/intercepted-routes-modal-example.png)

在上面的示例中，指向 `photo` 段的路径可以使用 `(..)` 匹配符，因为 `@modal` 是一个插槽而**不是**段。这意味着 `photo` 路由只高出一个段层级，尽管它在文件系统上高出两个层级。

分步示例请参见[并行路由](./parallel-routes.md#modals)文档，或查看我们的[图片画廊示例](https://github.com/nextjs/nextgram)。

> **Good to know:**
>
> - 其他示例还包括：在顶部导航栏中打开登录模态框，同时又有独立的 `/login` 页面；或者在侧边模态框中打开购物车。

## 后续步骤

了解如何用拦截路由和并行路由创建模态框。

- [并行路由](./parallel-routes.md)：在同一视图中同时渲染一个或多个页面，并可独立导航。这是构建高度动态应用的常用模式。
