---
source_url: https://docs.expo.dev/router/basics/common-navigation-patterns
source_hash: sha256:2c553e86ff67387e5edd64a7c3d4cc47f501747277ce08991004d0e5ee63a071
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router 中常见的导航模式

把 Expo Router 的基础知识应用到你在应用里可能会用到的真实导航模式中。

现在你已经了解 Expo Router 中文件与目录的命名和排列基础，我们把知识应用起来，看看你可能会在应用里用到的一些真实导航模式。

## 标签页中的 stack：嵌套导航器

如果你的应用通常以一组标签页作为起点，但其中一个或多个标签页可能对应多个屏幕，那么把 stack 导航器嵌套进标签页往往是最佳做法。这种模式通常能带来直观的 URL，也便于扩展到桌面 Web 应用——在桌面端，主标签页通常始终可见。

考虑以下导航树：

`src`

 `app`

  `(tabs)`

   `_layout.tsx`

`index.tsx``单页标签页`

   `feed`

`_layout.tsx``内含 stack 的标签页`

    `index.tsx`

    `[postId].tsx`

`settings.tsx``单页标签页`

在 **src/app/(tabs)/_layout.tsx** 文件中返回 `Tabs` 组件：

```tsx src/app/(tabs)/_layout.tsx
import { Tabs } from 'expo-router';

export default function TabLayout() {
  return (
    <Tabs screenOptions={{ headerShown: false }}>
      <Tabs.Screen name="index" options={{ title: 'Home' }} />
      <Tabs.Screen name="feed" options={{ title: 'Feed' }} />
      <Tabs.Screen name="settings" options={{ title: 'Settings' }} />
    </Tabs>
  );
}
```

在 **src/app/(tabs)/feed/_layout.tsx** 文件中返回 `Stack` 组件：

```tsx src/app/(tabs)/feed/_layout.tsx
import { Stack } from 'expo-router';

export const unstable_settings = {
  anchor: 'index',
};

export default function FeedLayout() {
  return <Stack />;
}
```

现在，在 **src/app/(tabs)/feed** 目录内，你可以有指向不同帖子的 `Link` 组件（例如 `/feed/123`）。这些链接会把 `feed/[postId]` 路由压入 stack，而标签页导航器依然可见。

你也可以从任何其他标签页用相同的 URL 导航到 feed 标签页中的某个帖子。配合 `anchor` 使用 `withAnchor`，可确保 `feed/index` 路由始终是 stack 中的第一个屏幕：

```tsx src/app/(tabs)/feed/index.tsx
<Link href="/feed/123" withAnchor>
  Go to post
</Link>
```

你也可以把标签页嵌套在外层 stack 导航器中，这通常更适合在标签页之上显示模态框。

### 回到你来自的那个标签页

指向另一个标签页所属 URL 的 `Link` 会切换标签页，之后的返回按钮会把该标签页内的 stack 弹出。在上面的例子中，从“设置”标签页打开 `/feed/123`，会落在“Feed”标签页中的该帖子；返回时会回到 `feed/index`，而不是“设置”。

在[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)下，标签页导航器会在挂载时立即加载每个标签页。包含 stack 的标签页在你链接进去之前就已经停在该 stack 的第一个屏幕上，无论你是否传 `withAnchor`，那个屏幕都会位于你所链接页面的下方。

如果你希望返回按钮回到你原来的屏幕，可以把详情路由放在标签页之外，改由外层 stack 推入：

`src`

 `app`

`_layout.tsx``包含标签页的 stack`

  `(tabs)`

   `_layout.tsx`

    `index.tsx`

   `feed`

   `_layout.tsx`

    `index.tsx`

   `settings.tsx`

   `feed`

`[postId].tsx``在标签栏之上推入`

```tsx src/app/_layout.tsx
import { Stack } from 'expo-router';

export default function RootLayout() {
  return (
    <Stack>
      <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
      <Stack.Screen name="feed/[postId]" options={{ title: 'Post' }} />
    </Stack>
  );
}
```

这时 `/feed/123` 是根 stack 的屏幕，而不再属于 Feed 标签页。无论当前打开哪个标签页，路由器都会把它推到其上，返回时回到那个标签页。这也是 iOS 应用中详情页常见的行为。

[嵌套导航器](https://docs.expo.dev/router/advanced/nesting-navigators.md) — 进一步了解如何在 Expo Router 应用中使用嵌套导航器。

## 每个平台不同的标签页：平台专用标签页

构建跨平台应用时，你可能希望在 Android 和 iOS 上用[原生标签页](https://docs.expo.dev/router/advanced/native-tabs.md)获得平台原生的观感，同时在 Web 上用[自定义标签页](https://docs.expo.dev/router/advanced/custom-tabs.md)完全控制样式。你可以通过[平台专用的文件扩展名](https://docs.expo.dev/router/advanced/platform-specific-modules.md)实现这一点。

`src`

 `app`

`_layout.tsx``导入 AppTabs`

    `index.tsx`

  `feed.tsx`

  `profile.tsx`

 `components`

`app-tabs.native.tsx``AppTabs（原生标签页），用于 Android 和 iOS`

`app-tabs.tsx``AppTabs（自定义标签页），用于 Web`

根布局渲染 `AppTabs` 组件。Expo 的模块解析会在 Android 和 iOS 上自动选用 **app-tabs.native.tsx**，在 Web 上选用 **app-tabs.tsx**，让每个平台都能使用符合其惯例的标签页实现。

包含代码的完整示例见布局指南中的[平台专用标签页](./navigation-layouts.md#platform-specific-tabs)。

## 一个屏幕，两个标签页：共享路由

路由组可以让两个不同的标签页共享同一个屏幕。设想一个导航树，包含 Feed 标签页和 Search 标签页，二者共享查看用户资料的页面：

`src`

 `app`

  `(tabs)`

   `_layout.tsx`

   `(feed)`

`index.tsx``默认路由`

   `(search)`

    `search.tsx`

   `(feed,search)`

`_layout.tsx``两个标签页共享的布局`

    `users`

`[username].tsx``共享的用户资料页`

每个标签页都被放进一个组，这样你就可以再定义第三个目录，在两个组之间共享路由（**src/app/(tabs)/(feed,search)/**）。即便多了这一层，**src/app/(tabs)/(feed)/index.tsx** 仍是最靠近的 index，因此它仍是默认路由。

```tsx src/app/(tabs)/_layout.tsx
import { Tabs } from 'expo-router';

export default function TabLayout() {
  return (
    <Tabs>
      <Tabs.Screen name="(feed)" options={{ title: 'Feed' }} />
      <Tabs.Screen name="(search)" options={{ title: 'Search' }} />
    </Tabs>
  );
}
```

`(feed)` 和 `(search)` 两个路由组都包含 stack，因此它们也可以共享同一个布局：

```tsx src/app/(tabs)/(feed,search)/_layout.tsx
import { Stack } from 'expo-router';

export default function SharedLayout() {
  return <Stack />;
}
```

共享组也可以只包含共享页面，而每个独立组各自拥有自己的布局文件。

现在，两个标签页都能导航到 `/users/evanbacon`，看到同一个用户资料页面。

当你已经聚焦在某个标签页中并导航到某用户时，你会留在当前标签页的组内。但如果是应用外部直接深度链接到某个用户资料页，Expo Router 必须从两个组中选一个，它会按字母顺序选择第一个组。因此深度链接到 `/users/evanbacon` 会在 Feed 标签页中显示用户资料。

[共享路由](https://docs.expo.dev/router/advanced/shared-routes.md) — 进一步了解在 Expo Router 中不同路由如何共享同一个 URL。

## 仅限已认证用户：受保护路由

对于需要身份认证的移动应用，你很可能有一组只应对已认证用户开放的路由。

例如，设想如下导航树：其中有一个底部标签页布局、一个登录页、一个注册页，以及一个只应对已认证用户可见的模态框：

`src`

 `app`

`_layout.tsx``根布局`

  `(tabs)`

   `_layout.tsx`

`index.tsx``受保护`

`settings.tsx``受保护`

  `sign-in.tsx`

  `create-account.tsx`

`modal.tsx``受保护`

应用首次启动时，路由器会尝试打开根 index，即 **src/app/(tabs)/index.tsx**。如果你用带 `guard={false}` 的 `Stack.Protected` 包裹该屏幕，它就会变得不可访问，转而打开下一个可用屏幕。在本例中会打开 `sign-in` 屏幕，因为它是下一个可用路由。

```tsx src/app/_layout.tsx
import { Stack } from 'expo-router';
import { useAuthState } from '@/utils/authState';

export default function RootLayout() {
  const { isLoggedIn } = useAuthState();

  return (
    <Stack>
      <Stack.Protected guard={isLoggedIn}>
        <Stack.Screen name="(tabs)" />
        <Stack.Screen name="modal" />
      </Stack.Protected>

      <Stack.Protected guard={!isLoggedIn}>
        <Stack.Screen name="sign-in" />
        <Stack.Screen name="create-account" />
      </Stack.Protected>
    </Stack>
  );
}
```

这样你就可以从状态存储中获取认证状态并展示相应屏幕。如果认证状态发生变化，布局会重新渲染，因此当 `isLoggedIn` 从 `false` 变为 `true` 时，应用会自动导航到 `(tabs)` 组的根。

受保护路由的另一个好处是，即使你直接深度链接到某个页面，它们也会被检查。例如，未认证用户深度链接到上面的模态框屏幕时，会被重定向到登录页。

受保护路由还可以用来按条件显示底部标签页。在下面的例子中，`vip` 标签页只对 VIP 成员的已认证用户显示：

```tsx src/app/(tabs)/_layout.tsx
import { Stack } from 'expo-router';
import { useAuthState } from '@/utils/authState';

export default function TabsLayout() {
  const { isVip } = useAuthState();

  return (
    <Tabs>
      <Tabs.Screen name="index" />

      <Tabs.Protected guard={isVip}>
        <Tabs.Screen name="vip" />
      </Tabs.Protected>

      <Tabs.Screen name="settings" />
    </Tabs>
  );
}
```

[Expo Router 认证](https://docs.expo.dev/router/advanced/authentication.md) — 查看使用受保护路由实现认证的深入指南。

## 有时最好的路由根本不是路由

把导航状态拆分成独立路由，是为了服务你和你的应用。有时最合适的方式根本不涉及导航到另一个路由。由于布局文件就是 React 组件，你可以用它们在导航器周围、旁边，或代替导航器来展示各种 UI。

回到认证的例子：如果用户只是不应该在未登录时访问某些页面，受保护路由的配置非常合适。但如果希望未认证用户以只读模式浏览应用呢？这种情况下，你可能想在应用之上显示一个登录模态框，而不是把用户重定向到登录页：

```tsx src/app/(logged-in)/_layout.tsx
import { Modal } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { Stack } from 'expo-router';

export default function Layout() {
  const isAuthenticated = /* check for valid auth token / session */

  return (
    <SafeAreaView>
      <Stack />
      <Modal visible={!isAuthenticated}>{/* login UX */}</Modal>
    </SafeAreaView>
  );
}
```

[Expo Router 中的模态框](https://docs.expo.dev/router/advanced/modals.md) — 了解在 Expo Router 中显示模态框的多种模式，包括在布局文件内使用模态框。
