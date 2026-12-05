---
source_url: https://docs.expo.dev/router/basics/core-concepts
source_hash: sha256:da29798d93e2312981c9af9552888b93e19f7a100da871fb409210c5b82bd768
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router 中基于文件的路由核心概念

了解 Expo Router 的基本规则，以及它与代码其余部分的关系。

在深入了解如何用 Expo Router 构建应用的导航树之前，我们先理解构成 Expo Router 基于文件的路由基础的核心概念，以及 Expo Router 项目的结构可能与其他 React Native 项目有哪些不同。

## Expo Router 的规则

### 1\. 所有屏幕/页面都是 src/app 目录中的文件

应用中的所有导航路由都由 [**src/app**](https://docs.expo.dev/router/reference/src-directory.md) 目录下的文件和子目录定义。**src/app** 目录中的每个文件（特殊的 **_layout** 文件除外）都有一个默认导出，用于定义应用中一个独立的页面。

相应地，**src/app** 内部的目录把相关屏幕定义成一组。

### 2\. 所有页面都有 URL

所有页面都有一个与其在 **src/app** 目录中位置相匹配的 URL 路径，可以在 Web 浏览器的地址栏中用它导航到该页面，或在原生移动应用中把它作为应用内的深度链接。这就是 Expo Router 支持[通用深度链接](https://docs.expo.dev/linking/overview.md)的含义。无论哪个平台，应用中的所有页面都可以通过 URL 导航到。

### 3\. 第一个 index.tsx 是初始路由

使用 Expo Router 时，你无需在代码中定义初始路由或第一个屏幕。打开应用时，Expo Router 会查找第一个匹配 `/` URL 的 **index.tsx** 文件，在[默认模板](../introduction.md#quick-start)中就是 **src/app/index.tsx**。如果你希望用户默认从导航树更深层的位置开始，可以使用[路由组](./notation.md#parentheses)（名称带括号的目录），它不会计入 URL。如果你想让第一个屏幕是一组标签页，可以把所有标签页放进 **src/app/(tabs)** 目录，并把默认标签页定义为 **index.tsx**。这样 `/` URL 会直接把用户带到 **src/app/(tabs)/index.tsx** 文件。

### 4\. 根 _layout.tsx 取代 App.jsx/tsx

每个项目都应该在 **src/app** 目录下直接放一个 **_layout.tsx** 文件。该文件会在应用中任何其他路由之前渲染，你以前写在 **App.jsx** 里的初始化代码（例如加载字体、设置主题 provider、与启动画面交互）都应该放在这里。例如，默认模板在这个文件中用 `ThemeProvider` 包裹应用以支持深色和浅色模式，并渲染 `AppTabs` 组件。

### 5\. 默认模板根据平台使用不同的标签页实现

默认模板按平台使用两种不同的标签页实现。在 Android 和 iOS 上，标签页用[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)渲染，使用平台内置的标签栏，带来原生的观感。在 Web 上，标签页用 `expo-router/ui` 的[自定义标签页](https://docs.expo.dev/router/advanced/custom-tabs.md)渲染，这是一组无样式、灵活的组件，可以完全控制标签栏的外观。

这是通过[平台专用的文件扩展名](https://docs.expo.dev/router/advanced/platform-specific-modules.md)实现的。标签组件定义在两个文件里：Android 和 iOS 用 **src/components/app-tabs.native.tsx**，Web 用 **src/components/app-tabs.tsx**。Expo 的模块解析会根据平台自动选择正确的文件。之所以采用这种模式，是因为原生平台有系统标签栏，能提供用户预期的行为（例如点击时回到顶部、原生动画），而 Web 则需要自定义样式的标签栏，以契合网站常见的导航习惯。

### 6\. 非导航组件应放在 src/app 目录之外

在 Expo Router 中，**src/app** 目录专门用于定义应用的路由。应用的其他部分，例如组件、hooks、工具函数等，应放在 **src/components**、**src/hooks**、**src/constants** 等其他目录中。如果你把非路由文件放进 **src/app** 目录，Expo Router 会尝试把它当作路由处理。

### 7\. 自定义 stack 与 tab 导航器

Stack 和 tab 导航器支持大量配置选项，涵盖 header、动画、手势等等。完整选项列表与示例见 [Stack](https://docs.expo.dev/router/advanced/stack.md) 和 [Tabs](https://docs.expo.dev/router/advanced/tabs.md) 指南。

## 应用 Expo Router 的规则

让我们用这些基础规则快速识别下面项目文件结构中的关键元素：

`src`

 `app`

  `index.tsx`

  `home.tsx`

  `_layout.tsx`

  `profile`

   `friends.tsx`

 `components`

  `app-tabs.native.tsx`

  `app-tabs.tsx`

  `text-field.tsx`

  `toolbar.tsx`

-   **src/app/index.tsx** 是初始路由，打开应用或访问 Web 应用根 URL 时首先出现。
-   **src/app/home.tsx** 是路由为 `/home` 的页面，因此你可以在浏览器中用 `yourapp.com/home` 这样的 URL 导航到它，或在原生应用中使用 `yourapp://home`。
-   **src/app/_layout.tsx** 是根布局。你以前可能放在 **App.jsx** 中的任何初始化代码都应放在这里。
-   **src/app/profile/friends.tsx** 是路由为 `/profile/friends` 的页面。
-   **src/components/app-tabs.native.tsx** 和 **src/components/app-tabs.tsx** 是[平台专用](https://docs.expo.dev/router/advanced/platform-specific-modules.md)的标签组件：**app-tabs.native.tsx** 用于 Android 和 iOS，**app-tabs.tsx** 用于 Web。根布局导入它们来渲染标签导航器。
-   **src/components/text-field.tsx** 和 **src/components/toolbar.tsx** 不在 **src/app** 目录中，因此不会被视作页面。它们没有 URL，也不能作为导航的目标，但可以在 **src/app** 目录下的页面中作为组件使用。
