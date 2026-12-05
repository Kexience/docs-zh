---
source_url: https://docs.expo.dev/router/basics/navigation-layouts
source_hash: sha256:f70819665adb1bcbea59d156d389721cf724cd6be8d2b30cb72e0881c8b75767
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# Expo Router 中的导航布局

了解如何通过目录和布局文件，在页面之间构建各种关系。

[Expo Router 布局文件简介](https://www.youtube.com/watch?v=Yh6Qlg2CYwQ) — 布局文件是什么、如何在屏幕之间导航，以及如何用重定向阻止访问。

**src/app** 目录内的每个目录（包括 **src/app** 本身）都可以通过该目录中的 **_layout.tsx** 文件定义布局。该文件定义了这个目录中所有页面如何组织，你可以在这里定义 stack 导航器、tab 导航器、drawer 导航器，或任何想用于该目录页面的其他布局。布局文件导出一个默认组件，它会在你导航到的该目录内任何页面之前渲染。

我们来看几种常见的布局场景。

## 根布局

几乎所有应用都会在 **src/app** 目录下直接放一个 **_layout.tsx** 文件。这就是根布局，代表导航的入口。除了描述应用的顶层导航器，这个文件也是放置初始化代码的地方——例如加载字体、与启动画面交互或添加 context provider，这些以前可能写在 **App.jsx** 文件中。

下面是一个根布局示例：

```tsx src/app/_layout.tsx
import { useFonts } from 'expo-font';
import { Stack } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { useEffect } from 'react';

SplashScreen.preventAutoHideAsync();

export default function RootLayout() {
  const [loaded] = useFonts({
    SpaceMono: require('@/assets/fonts/SpaceMono-Regular.ttf'),
  });

  useEffect(() => {
    if (loaded) {
      SplashScreen.hide();
    }
  }, [loaded]);

  if (!loaded) {
    return null;
  }

  return <Stack />;
}
```

上例先显示启动画面，等字体加载完成后再渲染 stack 导航器，从而让应用进入初始路由。

## Stack

你可以在根布局中实现 stack 导航器（如上所示），也可以在目录中的任何其他布局文件里实现。假设有这样一个目录内含 stack 的文件结构：

`src`

 `app`

  `products`

   `_layout.tsx`

   `index.tsx`

   `[productId].tsx`

   `accessories`

   `index.tsx`

如果你希望 **src/app/products** 目录内的一切以 stack 关系组织，可以在 **_layout.tsx** 文件中返回 `Stack` 组件：

```tsx src/app/products/_layout.tsx
import { Stack } from 'expo-router';

export default function StackLayout() {
  return <Stack />;
}
```

当你导航到 `/products` 时，会先进入默认路由 **products/index.tsx**。如果你导航到 `/products/123`，该页面会被压入 stack。默认情况下，stack 会在 header 中渲染一个返回按钮，点击后把当前页面弹出 stack，让用户回到上一页。即使某个页面不可见，只要它仍在 stack 中，就仍在被渲染。

`Stack` 组件以 stack 形式组织路由。目录中的文件会自动成为可用路由，因此你不必在导航器中逐个定义屏幕。要设置屏幕选项，可在 `Stack` 组件内添加 `Stack.Screen` 组件，它的 `name` 属性应与路由名一致，这样 Expo Router 就能自动把路由映射到组件。更多选项见 [Stack](https://docs.expo.dev/router/advanced/stack.md)：

```tsx src/app/products/_layout.tsx
import { Stack } from 'expo-router';

export default function StackLayout() {
  return (
    <Stack>
      <Stack.Screen name="[productId]" options={{ headerShown: false }} />
    </Stack>
  );
}
```

虽然可以嵌套导航器，但请只在确实需要时才这样做。在上面的例子中，如果你想把 **products/accessories/index.tsx** 压入 stack，就不需要在 **accessories** 目录中再放一个带 `Stack` 导航器的 **_layout.tsx**——那会在第一个 stack 内部再定义一个 stack。只影响 URL 的目录可以随意添加；除此之外，请与父目录使用同一个导航器。

## Tabs

Expo Router 提供多种实现标签页导航的方式，可按需要选择。

### JavaScript 标签页

你可以在布局文件中使用 `Tabs` 组件实现基于 JavaScript 的标签页导航器，该目录中直接包含的所有路由都会被视为标签页。考虑以下文件结构：

`src`

 `app`

  `(tabs)`

   `_layout.tsx`

   `index.tsx`

   `feed.tsx`

   `profile.tsx`

在 **_layout.tsx** 文件中返回 `Tabs` 组件：

```tsx src/app/(tabs)/_layout.tsx
import { Tabs } from 'expo-router';
import MaterialIcons from '@expo/vector-icons/MaterialIcons';

export default function TabLayout() {
  return (
    <Tabs>
      <Tabs.Screen
        name="index"
        options={{
          title: 'Home',
          tabBarIcon: ({ color }) => <MaterialIcons size={28} name="house.fill" color={color} />,
        }}
      />
      <Tabs.Screen name="feed" options={{ title: 'Feed' }} />
      <Tabs.Screen name="profile" options={{ title: 'Profile' }} />
    </Tabs>
  );
}
```

这样 **index.tsx**、**feed.tsx** 和 **profile.tsx** 会一起出现在同一个 JavaScript 标签页导航器中。其标签栏与屏幕选项见 [Tabs](https://docs.expo.dev/router/advanced/tabs.md)。

使用 `Tabs` 时，你很可能想在导航器中定义各个标签页，因为这会影响标签页的顺序、标题和图标。index 路由会是默认选中的标签页。

### 原生标签页

在 Android 和 iOS 上，你可以用[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)渲染平台内置的标签栏。原生标签页提供用户预期的平台行为，例如点击回到顶部、原生动画以及原生的观感。

和 JavaScript 标签页一样，原生标签页可以用于路由组目录中的布局文件：

`src`

 `app`

  `(tabs)`

   `_layout.tsx`

   `index.tsx`

   `feed.tsx`

   `profile.tsx`

```tsx src/app/(tabs)/_layout.tsx
import { NativeTabs } from 'expo-router/native-tabs';

export default function TabLayout() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="index">
        <NativeTabs.Trigger.Label>Home</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon src={require('@/assets/images/tabIcons/home.png')} />
      </NativeTabs.Trigger>
      <NativeTabs.Trigger name="feed">
        <NativeTabs.Trigger.Label>Feed</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon src={require('@/assets/images/tabIcons/feed.png')} />
      </NativeTabs.Trigger>
      <NativeTabs.Trigger name="profile">
        <NativeTabs.Trigger.Label>Profile</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon src={require('@/assets/images/tabIcons/profile.png')} />
      </NativeTabs.Trigger>
    </NativeTabs>
  );
}
```

### 平台专用标签页

由于原生标签页只在 Android 和 iOS 上可用，一种常见做法是用[平台专用的文件扩展名](https://docs.expo.dev/router/advanced/platform-specific-modules.md)为原生和 Web 分别提供不同的标签页实现。根布局渲染一个标签组件，Expo 的模块解析会根据平台自动选择正确的文件。

`src`

 `app`

   `_layout.tsx`

   `index.tsx`

  `explore.tsx`

 `components`

`app-tabs.native.tsx``原生标签页（Android 和 iOS）`

`app-tabs.tsx``自定义标签页（Web）`

根布局导入并渲染 `AppTabs` 组件：Android 和 iOS 使用 **app-tabs.native.tsx**，Web 使用 **app-tabs.tsx**：

```tsx src/app/_layout.tsx
import AppTabs from '@/components/app-tabs';

export default function RootLayout() {
  return <AppTabs />;
}
```

在 Android 和 iOS 上，**app-tabs.native.tsx** 使用[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)：

```tsx src/components/app-tabs.native.tsx
import { NativeTabs } from 'expo-router/native-tabs';

export default function AppTabs() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="index">
        <NativeTabs.Trigger.Label>Home</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon src={require('@/assets/images/tabIcons/home.png')} />
      </NativeTabs.Trigger>
      <NativeTabs.Trigger name="explore">
        <NativeTabs.Trigger.Label>Explore</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon src={require('@/assets/images/tabIcons/explore.png')} />
      </NativeTabs.Trigger>
    </NativeTabs>
  );
}
```

在 Web 上，**app-tabs.tsx** 使用 `expo-router/ui` 中的[自定义标签页](https://docs.expo.dev/router/advanced/custom-tabs.md)，这是一组无样式、灵活的组件：

```tsx src/components/app-tabs.tsx
import { Tabs, TabList, TabTrigger, TabSlot } from 'expo-router/ui';

export default function AppTabs() {
  return (
    <Tabs>
      <TabSlot />
      <TabList>
        <TabTrigger name="index" href="/">
          Home
        </TabTrigger>
        <TabTrigger name="explore" href="/explore">
          Explore
        </TabTrigger>
      </TabList>
    </Tabs>
  );
}
```

## Slot

有些场景下你可能想要不带导航器的布局，例如在当前路由外围添加 header 或 footer，或在目录内的任意路由之上显示模态框。这时可以使用 `Slot` 组件，它作为当前子路由的占位符。

考虑以下文件结构：

`src`

 `app`

  `social`

   `_layout.tsx`

   `index.tsx`

   `feed.tsx`

   `profile.tsx`

例如，你可能想给 **social** 目录内的任何路由包上 header 和 footer，但希望页面之间的导航只是替换当前页面，而不是把新页面压入 stack、之后再通过“返回”操作弹出。在 **_layout.tsx** 文件中，返回被 header 和 footer 包裹的 `Slot` 组件：

```tsx src/app/social/_layout.tsx
import { Slot } from 'expo-router';

export default function Layout() {
  return (
    <>
      <Header />
      <Slot />
      <Footer />
    </>
  );
}
```

## 其他布局

以上只是常见布局的几个例子，让你了解其工作方式。用布局还能做更多事：

-   实现 [Drawer 导航器](https://docs.expo.dev/router/advanced/drawer.md)
-   在 Android 和 iOS 上使用[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)获得平台原生标签栏
-   用[完全自定义的标签页](https://docs.expo.dev/router/advanced/custom-tabs.md)替换默认标签页
-   用[模态框](https://docs.expo.dev/router/advanced/modals.md)以半透明方式显示页面，让下方父导航器依然可见
-   [适配任何与 React Navigation 兼容的导航器](https://docs.expo.dev/versions/latest/sdk/router.md#withlayoutcontextnav-processscreens)，包括顶部标签页、底部抽屉等等
