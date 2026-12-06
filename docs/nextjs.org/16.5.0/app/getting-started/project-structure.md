---
source_url: https://nextjs.org/docs/app/getting-started/project-structure
source_hash: sha256:df66f87b66cb8d12b61ce084ad1e4b6f1d9a7edcd54726a76c357add88c1c9c5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 项目结构与组织

本页概述 Next.js 中**所有**文件夹与文件约定，并提供组织项目的建议。

## 文件夹与文件约定

### 顶层文件夹

顶层文件夹用于组织应用的代码和静态资源。

![路由段到路径段](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/top-level-folders.png)

|                                                                    |                                    |
| ------------------------------------------------------------------ | ---------------------------------- |
| [`app`](https://nextjs.org/docs/app)                                                 | App Router                         |
| [`pages`](https://nextjs.org/docs/pages/building-your-application/routing)           | Pages Router                       |
| [`public`](../api-reference/file-conventions/public-folder.md) | 要提供的静态资源                   |
| [`src`](../api-reference/file-conventions/src-folder.md)       | 可选的应用源码文件夹               |

### 顶层文件

顶层文件用于配置应用、管理依赖、运行代理、集成监控工具以及定义环境变量。

|                                                                              |                                                                                    |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Next.js**                                                                  |                                                                                    |
| [`next.config.js`](../api-reference/config/next-config-js.md)            | Next.js 的配置文件                                                                 |
| [`package.json`](./installation.md#manual-installation) | 项目依赖与脚本                                                                     |
| [`instrumentation.ts`](../guides/instrumentation.md)                     | OpenTelemetry 与 Instrumentation 文件                                              |
| [`proxy.ts`](../api-reference/file-conventions/proxy.md)                 | Next.js 请求代理                                                                   |
| [`.env`](../guides/environment-variables.md)                             | 环境变量（不应纳入版本控制）                                                       |
| [`.env.local`](../guides/environment-variables.md)                       | 本地环境变量（不应纳入版本控制）                                                   |
| [`.env.production`](../guides/environment-variables.md)                  | 生产环境变量（不应纳入版本控制）                                                   |
| [`.env.development`](../guides/environment-variables.md)                 | 开发环境变量（不应纳入版本控制）                                                   |
| [`eslint.config.mjs`](../api-reference/config/eslint.md)                 | ESLint 的配置文件                                                                  |
| `.gitignore`                                                                 | 要忽略的 Git 文件和文件夹                                                          |
| [`next-env.d.ts`](../api-reference/config/typescript.md#next-envdts)     | Next.js 的 TypeScript 声明文件（不应纳入版本控制）                                 |
| `tsconfig.json`                                                              | TypeScript 的配置文件                                                              |
| `jsconfig.json`                                                              | JavaScript 的配置文件                                                              |

### 路由文件

添加 `page` 以暴露路由，`layout` 用于页头、导航、页脚等共享 UI，`loading` 用于骨架屏，`error` 用于错误边界，`route` 用于 API。

|                                                                               |                     |                              |
| ----------------------------------------------------------------------------- | ------------------- | ---------------------------- |
| [`layout`](../api-reference/file-conventions/layout.md)                   | `.js` `.jsx` `.tsx` | 布局                         |
| [`page`](../api-reference/file-conventions/page.md)                       | `.js` `.jsx` `.tsx` | 页面                         |
| [`loading`](../api-reference/file-conventions/loading.md)                 | `.js` `.jsx` `.tsx` | 加载 UI                      |
| [`not-found`](../api-reference/file-conventions/not-found.md)             | `.js` `.jsx` `.tsx` | 未找到 UI                    |
| [`error`](../api-reference/file-conventions/error.md)                     | `.js` `.jsx` `.tsx` | 错误 UI                      |
| [`global-error`](../api-reference/file-conventions/error.md#global-error) | `.js` `.jsx` `.tsx` | 全局错误 UI                  |
| [`route`](../api-reference/file-conventions/route.md)                     | `.js` `.ts`         | API 端点                     |
| [`template`](../api-reference/file-conventions/template.md)               | `.js` `.jsx` `.tsx` | 重新渲染的布局               |
| [`default`](../api-reference/file-conventions/default.md)                 | `.js` `.jsx` `.tsx` | 并行路由回退页面             |

### 嵌套路由

文件夹定义 URL 段。嵌套文件夹即嵌套段。任意层级的布局都会包裹其子段。当存在 `page` 或 `route` 文件时，路由才会对外公开。

| 路径                        | URL 模式        | 说明                          |
| --------------------------- | --------------- | ----------------------------- |
| `app/layout.tsx`            | —               | 根布局包裹所有路由            |
| `app/blog/layout.tsx`       | —               | 包裹 `/blog` 及其后代         |
| `app/page.tsx`              | `/`             | 公开路由                      |
| `app/blog/page.tsx`         | `/blog`         | 公开路由                      |
| `app/blog/authors/page.tsx` | `/blog/authors` | 公开路由                      |

### 动态路由

用方括号将段参数化。使用 `[segment]` 表示单个参数，`[...segment]` 表示捕获所有，`[[...segment]]` 表示可选捕获所有。通过 [`params`](../api-reference/file-conventions/page.md#params-optional) prop 访问值。

| 路径                            | URL 模式                                                             |
| ------------------------------- | -------------------------------------------------------------------- |
| `app/blog/[slug]/page.tsx`      | `/blog/my-first-post`                                                |
| `app/shop/[...slug]/page.tsx`   | `/shop/clothing`、`/shop/clothing/shirts`                            |
| `app/docs/[[...slug]]/page.tsx` | `/docs`、`/docs/layouts-and-pages`、`/docs/api-reference/use-router` |

### 路由组与私有文件夹

通过路由组 [`(group)`](../api-reference/file-conventions/route-groups.md#convention) 在不改变 URL 的情况下组织代码，并通过私有文件夹 [`_folder`](#private-folders) 将与路由无关的文件就近存放。

| 路径                            | URL 模式    | 说明                                      |
| ------------------------------- | ----------- | ----------------------------------------- |
| `app/(marketing)/page.tsx`      | `/`         | 组在 URL 中省略                           |
| `app/(shop)/cart/page.tsx`      | `/cart`     | 在 `(shop)` 内共享布局                    |
| `app/blog/_components/Post.tsx` | —           | 不可路由；UI 工具的安全存放位置           |
| `app/blog/_lib/data.ts`         | —           | 不可路由；工具函数的安全存放位置          |

### 并行路由与拦截路由

这些功能适用于特定的 UI 模式，例如基于插槽的布局或模态路由。

使用 `@slot` 表示由父布局渲染的命名插槽。使用拦截模式可以在不改变 URL 的情况下在当前布局内渲染另一个路由，例如以模态形式在列表上展示详情视图。

| 模式（文档）                                                                                | 含义             | 典型用例                         |
| ------------------------------------------------------------------------------------------- | ---------------- | -------------------------------- |
| [`@folder`](../api-reference/file-conventions/parallel-routes.md#slots)                 | 命名插槽         | 侧边栏 + 主内容                  |
| [`(.)folder`](../api-reference/file-conventions/intercepting-routes.md#convention)      | 拦截同级         | 以模态预览同级路由               |
| [`(..)folder`](../api-reference/file-conventions/intercepting-routes.md#convention)     | 拦截父级         | 以覆盖层打开父级的子级           |
| [`(..)(..)folder`](../api-reference/file-conventions/intercepting-routes.md#convention) | 拦截两级         | 深层嵌套覆盖层                   |
| [`(...)folder`](../api-reference/file-conventions/intercepting-routes.md#convention)    | 从根拦截         | 在当前视图中展示任意路由         |

### 元数据文件约定

#### 应用图标

|                                                                                                                 |                                     |                          |
| --------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------ |
| [`favicon`](../api-reference/file-conventions/metadata/app-icons.md#favicon)                                | `.ico`                              | Favicon 文件             |
| [`icon`](../api-reference/file-conventions/metadata/app-icons.md#icon)                                      | `.ico` `.jpg` `.jpeg` `.png` `.svg` | 应用图标文件             |
| [`icon`](../api-reference/file-conventions/metadata/app-icons.md#generate-icons-using-code-js-ts-tsx)       | `.js` `.ts` `.tsx`                  | 生成的应用图标           |
| [`apple-icon`](../api-reference/file-conventions/metadata/app-icons.md#apple-icon)                          | `.jpg` `.jpeg` `.png`               | Apple 应用图标文件       |
| [`apple-icon`](../api-reference/file-conventions/metadata/app-icons.md#generate-icons-using-code-js-ts-tsx) | `.js` `.ts` `.tsx`                  | 生成的 Apple 应用图标    |

#### Open Graph 与 Twitter 图片

|                                                                                                                             |                              |                            |
| --------------------------------------------------------------------------------------------------------------------------- | ---------------------------- | -------------------------- |
| [`opengraph-image`](../api-reference/file-conventions/metadata/opengraph-image.md#opengraph-image)                      | `.jpg` `.jpeg` `.png` `.gif` | Open Graph 图片文件        |
| [`opengraph-image`](../api-reference/file-conventions/metadata/opengraph-image.md#generate-images-using-code-js-ts-tsx) | `.js` `.ts` `.tsx`           | 生成的 Open Graph 图片     |
| [`twitter-image`](../api-reference/file-conventions/metadata/opengraph-image.md#twitter-image)                          | `.jpg` `.jpeg` `.png` `.gif` | Twitter 图片文件           |
| [`twitter-image`](../api-reference/file-conventions/metadata/opengraph-image.md#generate-images-using-code-js-ts-tsx)   | `.js` `.ts` `.tsx`           | 生成的 Twitter 图片        |

#### SEO

|                                                                                                              |             |                       |
| ------------------------------------------------------------------------------------------------------------ | ----------- | --------------------- |
| [`sitemap`](../api-reference/file-conventions/metadata/sitemap.md#sitemap-files-xml)                     | `.xml`      | Sitemap 文件          |
| [`sitemap`](../api-reference/file-conventions/metadata/sitemap.md#generating-a-sitemap-using-code-js-ts) | `.js` `.ts` | 生成的 Sitemap        |
| [`robots`](../api-reference/file-conventions/metadata/robots.md#static-robotstxt)                        | `.txt`      | Robots 文件           |
| [`robots`](../api-reference/file-conventions/metadata/robots.md#generate-a-robots-file)                  | `.js` `.ts` | 生成的 Robots 文件    |

## 组织你的项目

Next.js 对如何组织项目文件以及如何就近存放文件**没有既定主张**。但它确实提供了若干功能来帮助你组织项目。

### 组件层级

特殊文件中定义的组件会按特定层级渲染：

- `layout.js`
- `template.js`
- `error.js`（React 错误边界）
- `loading.js`（React suspense 边界）
- `not-found.js`（用于 "not found" UI 的 React 错误边界）
- `page.js` 或嵌套的 `layout.js`

![文件约定的组件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/file-conventions-component-hierarchy.png)

在嵌套路由中，组件会递归渲染，这意味着某个路由段的组件会嵌套在其父段组件的**内部**。

![嵌套文件约定的组件层级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/nested-file-conventions-component-hierarchy.png)

### 就近存放

在 `app` 目录中，嵌套文件夹定义路由结构。每个文件夹代表一个路由段，映射到 URL 路径中对应的段。

然而，即使路由结构是通过文件夹定义的，在向某个路由段添加 `page.js` 或 `route.js` 文件之前，该路由**不会对外公开**。

![示意图：在向路由段添加 page.js 或 route.js 文件之前，路由不会对外公开。](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-not-routable.png)

而且，即使路由已对外公开，也只有 `page.js` 或 `route.js` **返回的内容**会被发送到客户端。

![示意图：page.js 和 route.js 文件如何使路由对外公开。](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-routable.png)

这意味着**项目文件**可以**安全地**就近存放在 `app` 目录的路由段内，而不会被意外路由。

![示意图：就近存放的项目文件即使在段中包含 page.js 或 route.js 文件时也不可路由。](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-colocation.png)

> **Good to know:**
>
> 你**可以**将项目文件就近存放在 `app` 中，但并非**必须**这么做。如果你愿意，也可以[将它们放在 `app` 目录之外](#store-project-files-outside-of-app)。

### 私有文件夹

给文件夹名加上下划线前缀即可创建私有文件夹：`_folderName`

这表示该文件夹是私有的实现细节，不应被路由系统考虑，从而使**该文件夹及其所有子文件夹**退出路由。

![使用私有文件夹的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-private-folders.png)

由于 `app` 目录中的文件[默认可以安全地就近存放](#colocation)，因此就近存放并不需要私有文件夹。不过，它们在以下场景中很有用：

- 将 UI 逻辑与路由逻辑分离。
- 在项目和 Next.js 生态中一致地组织内部文件。
- 在代码编辑器中排序和分组文件。
- 避免与未来的 Next.js 文件约定产生命名冲突。

> **Good to know:**
>
> - 虽然这不是框架约定，你也可以考虑用同样的下划线模式将私有文件夹之外的文件标记为"私有"。
> - 你可以通过给文件夹名加上 `%5F`（下划线的 URL 编码形式）前缀来创建以下划线开头的 URL 段：`%5FfolderName`。
> - 如果你不使用私有文件夹，了解 Next.js 的[特殊文件约定](./project-structure.md#routing-files)有助于避免意外的命名冲突。

### 路由组

用圆括号包裹文件夹即可创建路由组：`(folderName)`

这表示该文件夹仅用于组织目的，**不应包含**在路由的 URL 路径中。

![使用路由组的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-route-groups.png)

路由组适用于：

- 按站点区域、用途或团队组织路由。例如营销页面、管理页面等。
- 在同一路由段层级启用嵌套布局：
  - [在同一段中创建多个嵌套布局，包括多个根布局](#creating-multiple-root-layouts)
  - [为公共段中的部分路由添加布局](#opting-specific-segments-into-a-layout)

### `src` 文件夹

Next.js 支持将应用代码（包括 `app`）存放在可选的 [`src` 文件夹](../api-reference/file-conventions/src-folder.md)中。这样可以将应用代码与大多位于项目根目录的项目配置文件分开。

![包含 `src` 文件夹的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-src-directory.png)

## 示例

以下部分列出了常见策略的概览。最简单的结论是：选择适合你和团队的策略，并在整个项目中保持一致。

> **Good to know:**
>
> 在下面的示例中，我们使用 `components` 和 `lib` 文件夹作为通用占位符，它们的命名对框架没有特殊意义，你的项目可能会使用 `ui`、`utils`、`hooks`、`styles` 等其他文件夹。

### 将项目文件存放在 `app` 之外

这种策略将所有应用代码存放在**项目根目录**的共享文件夹中，并让 `app` 目录纯粹用于路由。

![项目文件位于 app 之外的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-project-root.png)

### 将项目文件存放在 `app` 内的顶层文件夹中

这种策略将所有应用代码存放在 **`app` 目录根下**的共享文件夹中。

![项目文件位于 app 内的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-app-root.png)

### 按功能或路由拆分项目文件

这种策略将全局共享的应用代码存放在根 `app` 目录中，并将更具体的应用代码**拆分**到使用它们的路由段中。

![按功能或路由拆分项目文件的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-app-root-split.png)

### 在不影响 URL 路径的情况下组织路由

要组织路由而不影响 URL，可以创建一个组将相关路由放在一起。圆括号中的文件夹会从 URL 中省略（例如 `(marketing)` 或 `(shop)`）。

![使用路由组组织路由](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-group-organisation.png)

即使 `(marketing)` 和 `(shop)` 内的路由共享相同的 URL 层级，你也可以通过在各文件夹内添加 `layout.js` 文件为每个组创建不同的布局。这些布局会嵌套在现有应用布局中。

![包含多个布局的路由组](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-group-multiple-layouts.png)

### 让特定段使用某个布局

要让特定路由使用某个布局，请创建一个新的路由组（例如 `(shop)`），并将共享该布局的路由移入该组（例如 `account` 和 `cart`）。组外的路由不会共享该布局（例如 `checkout`）。

![使用选择性加入布局的路由组](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-group-opt-in-layouts.png)

### 在特定路由上使用加载骨架屏

要通过 `loading.js` 文件将[加载骨架屏](../api-reference/file-conventions/loading.md)应用到特定路由，请创建一个新的路由组（例如 `/(overview)`），然后将你的 `loading.tsx` 移入该路由组。

![路由组内包含 loading.tsx 和 page.tsx 的文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-group-loading.png)

现在，`loading.tsx` 文件只会应用于你的仪表盘 → 概览页，而不会影响所有仪表盘页面，也不会影响 URL 路径结构。

### 创建多个根布局

要创建多个[根布局](../api-reference/file-conventions/layout.md#root-layout)，请移除顶层的 `layout.js` 文件，并在每个路由组内添加一个 `layout.js` 文件。这对于将应用划分为 UI 或体验完全不同的部分很有用。每个根布局都需要添加 `<html>` 和 `<body>` 标签。

![包含多个根布局的路由组](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-group-multiple-root-layouts.png)

在上面的示例中，`(marketing)` 和 `(shop)` 都有各自的根布局。
