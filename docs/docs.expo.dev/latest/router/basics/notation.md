---
source_url: https://docs.expo.dev/router/basics/notation
source_hash: sha256:95702cd8b3cb6d0bfd03d81a9a04e602655824082f8261ca600c44fe2b1e4c40
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# Expo Router 记法

了解如何在项目的文件结构中使用特殊的文件名与记法，来表达性地定义应用的导航树。

查看一个典型 Expo Router 项目的 **src/app** 目录，你会看到很多东西，远不止简单的文件和目录名。圆括号和方括号是什么意思？我们来了解基于文件的路由记法的含义，以及它如何让你定义复杂的导航模式。

## 路由记法的类型

### 简单名称/无记法

`src`

 `app`

  `home.tsx`

  `feed`

   `favorites.tsx`

不带任何记法的普通文件和目录名表示*静态路由*，它们的 URL 与在文件树中的样子完全一致。因此，位于 **feed** 目录中的 **favorites.tsx** 文件，其 URL 是 `/feed/favorites`。

### 方括号

`src`

 `app`

  `[userName].tsx`

  `products`

   `[productId]`

    `index.tsx`

如果你在文件或目录名中看到方括号，那是一个*动态路由*。该路由的名称包含一个参数，可以在渲染页面时使用。参数既可以出现在目录名中，也可以出现在文件名中。例如名为 **[userName].tsx** 的文件会匹配 `/evanbacon`、`/expo` 或其他用户名。随后你可以在页面中用 `useLocalSearchParams` hook 访问该参数，用它加载该用户对应的数据。

### 圆括号

`src`

 `app`

  `(home)`

    `index.tsx`

   `settings.tsx`

名称被圆括号包围的目录表示*路由组*。这类目录适合把路由分组，而不影响 URL。例如 **src/app/(home)/settings.tsx** 文件的 URL 是 `/settings`，尽管它并不直接位于 **src/app** 目录中。

路由组可以用于简单的组织目的，但在定义路由之间的复杂关系时往往更为重要。

### index.tsx 文件

`src`

 `app`

  `(home)`

    `index.tsx`

  `profile`

    `index.tsx`

和在 Web 上一样，**index.tsx** 文件表示某个目录的默认路由。例如 **profile/index.tsx** 文件会匹配 `/profile`；**(home)/index.tsx** 文件会匹配 `/`，实际上成为整个应用的默认路由。

### _layout.tsx 文件

`src`

 `app`

  `_layout.tsx`

  `(home)`

  `_layout.tsx`

  `feed`

  `_layout.tsx`

**_layout.tsx** 是特殊文件，它们本身不是页面，而是定义目录内各组路由之间如何关联。如果一个目录中的路由以 stack 或 tabs 的形式组织，那么布局路由就是用 stack 导航器或 tab 导航器定义这种关系的地方。

布局路由会在其目录中的实际页面路由之前渲染。这意味着直接位于 **src/app** 目录中的 **_layout.tsx** 会在应用中的其他一切之前渲染，你以前写在 **App.jsx** 文件里的初始化代码就应该放在这里。

### 加号

`src`

 `app`

  `+not-found.tsx`

  `+html.tsx`

  `+native-intent.tsx`

  `+middleware.ts`

包含 `+` 的路由对 Expo Router 有特殊含义，用于特定用途。以下是几个例子：

-   [`+not-found`](https://docs.expo.dev/router/error-handling.md#unmatched-routes)，用于捕获应用中不匹配任何路由的请求。
-   [`+html`](https://docs.expo.dev/router/web/static-rendering.md#root-html) 用于在 Web 上自定义应用所使用的 HTML 样板。
-   [`+native-intent`](https://docs.expo.dev/router/advanced/native-intent.md) 用于处理进入应用但不匹配特定路由的深度链接，例如第三方服务生成的链接。
-   [`+middleware`](https://docs.expo.dev/router/web/middleware.md) 用于在渲染路由之前运行代码，让你可以针对每个请求执行认证或重定向之类的任务。

> 有些路径名（例如 `/assets`）被 Metro 和 Expo Router 保留，请避免把它们用作路由。完整列表见[保留路径](https://docs.expo.dev/router/reference/reserved-paths.md)。

## 应用路由记法

结合下面的项目文件结构，识别其中表示的各类路由：

`src`

 `app`

  `(home)`

  `_layout.tsx`

    `index.tsx`

   `feed.tsx`

   `profile.tsx`

  `_layout.tsx`

  `users`

   `[userId].tsx`

  `+not-found.tsx`

  `about.tsx`

-   **src/app/about.tsx** 是匹配 `/about` 的静态路由。
-   **src/app/users/[userId].tsx** 是匹配 `/users/123`、`/users/456` 等的动态路由。
-   **src/app/(home)** 是一个路由组，不参与 URL 构成，因此 `/feed` 会匹配 **src/app/(home)/feed.tsx**。
-   **src/app/(home)/index.tsx** 是 **(home)** 目录的默认路由，会匹配 `/` URL。
-   **src/app/(home)/_layout.tsx** 是布局文件，定义 **src/app/(home)/** 内部的页面之间如何关联。
-   **src/app/_layout.tsx** 是根布局文件，在应用中任何其他路由之前渲染。
-   **src/app/+not-found.tsx** 是特殊路由，当用户导航到应用中不存在的路由时会显示它。
