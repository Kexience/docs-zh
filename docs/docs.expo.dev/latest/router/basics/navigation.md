---
source_url: https://docs.expo.dev/router/basics/navigation
source_hash: sha256:24c3e60fce5d4d6d2bdfdceac7ef3d597620dd5c0ee55730ffa858433d83ff03
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 在 Expo Router 的页面之间导航

了解在 Expo Router 中链接和导航到页面的各种方式。

应用中有了一些页面、也设置好它们的布局之后，就该在页面之间导航了。Expo Router 中每个页面默认都有 URL，因此你可以像在 Web 上那样，用链接和相同的 URL 模式在页面之间导航。

## 用 `useRouter` 做原生导航的基础

和 React Navigation 一样，你可以在 `onPress` 处理函数中调用函数来导航到另一个页面。在 Expo Router 中，可以用 `useRouter` hook 访问导航函数：

```tsx
import { useRouter } from 'expo-router';
import { Button } from 'react-native';

export default function Home() {
  const router = useRouter();

  return <Button title="Go to About" onPress={() => router.navigate('/about')} />;
}
```

Expo Router 应用默认使用 stack 导航：导航到新路由会把屏幕压入 stack，从该路由返回则会把它弹出 stack。通常你会想用 `router.navigate` 函数，它要么把新页面压入 stack，要么回退到 stack 中已存在的路由。但你也可以调用 `router.push` 显式把新页面压入 stack，用 `router.back` 返回上一页，或用 `router.replace` 替换 stack 中的当前页面。

在 Expo Router 中，你用页面的 URL，或它相对于 **src/app** 目录的位置来引用页面。看看下面的文件结构，以及你会如何导航到每个页面：

`src`

 `app`

`index.tsx``router.navigate("/")`

`about.tsx``router.navigate("/about")`

  `profile`

`index.tsx``router.navigate("/profile")`

`friends.tsx``router.navigate("/profile/friends")`

[Router 命令式导航 API 参考](https://docs.expo.dev/versions/latest/sdk/router.md#imperativerouter) — 了解命令式导航可用的全部函数。

## 链接与按钮

在 Expo Router 中链接到页面的典型方式，和 Web 应用一样使用链接。Expo Router 提供 `Link` 组件用于页面间导航，其中 `href` 与 `router.navigate` 中使用的路由相同：

```tsx src/app/index.tsx
import { View } from 'react-native';
import { Link } from 'expo-router';

export default function Page() {
  return (
    <View>
      <Link href="/about">About</Link>
    </View>
  );
}
```

默认情况下，`Link` 组件会把子元素渲染在 `<Text>` 元素内部。这意味着非文本子元素（例如 `View`）可能会出现意料之外的布局行为。要完全控制布局，请配合 `asChild` 属性使用 `Pressable` 或其他接受 `onPress`/`onClick` 属性的组件：

```tsx
import { Pressable, Text } from 'react-native';
import { Link } from 'expo-router';

export default function Page() {
  return (
    <Link href="/other" asChild>
      <Pressable>
        <Text>Home</Text>
      </Pressable>
    </Link>
  );
}
```

[Link API 参考](https://docs.expo.dev/versions/latest/sdk/router/link.md#link) — 了解用 Link 导航时可用的选项。

[链接预览](https://docs.expo.dev/router/reference/link-preview.md) — 了解在 Expo Router 中如何为 iOS 上的链接添加预览。

## 相对路由

你并非总要用路由的绝对路径。以 `./`（当前目录）或 `../`（父目录）开头的路径会相对于当前路由进行导航。

相对 URL 是以 `./` 开头的 URL 前缀，例如 `./article` 或 `./article/`。相对 URL 相对于当前渲染的屏幕解析。

```tsx
<Link href="./article">Go to article</Link>
```

```ts
router.navigate('./article');
```

## 动态路由与 URL 参数

[在 Expo Router 中使用动态路由](https://www.youtube.com/watch?v=izZv6a99Roo&t=350) — 了解如何把路由的某一段设为动态。

动态路由可以用完整 URL 链接，也可以传 `params` 对象。

考虑以下文件结构：

`src`

 `app`

  `user`

   `[id].tsx`

下面这些链接都会导航到同一个页面：

```tsx src/app/index.tsx
import { Link, router } from 'expo-router';
import { View, Pressable, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Link
        href="/user/bacon">
        View user (id inline)
      </Link>
      <Link
        href={{
          pathname: '/user/[id]',
          params: { id: 'bacon' }
        }}
      >
        View user (id in params in href)
      </Link>
      <Pressable
        onPress={() =>
          router.navigate({
            pathname: '/user/[id]',
            params: { id: 'bacon' }
          })
        }
      >
        <Text>View user (imperative)</Text>
      </Pressable>
    </View>
  );
}
```

> 有些参数是 Expo Router 与 React Navigation 内部保留使用的，可在[使用 URL 参数指南](https://docs.expo.dev/router/reference/url-parameters.md#reserved-parameters)中查看。

### 传递查询参数

你可以在链接 URL 中直接指定查询参数，也可以在 `params` 对象中作为额外参数传入。任何名称与动态路由变量不匹配的参数都等同于查询参数。

```tsx
<Link href="/users?limit=20">View users</Link>

<Link
  href={{
    pathname: '/users',
    params: { limit: 20 }
  }}>
  View users
</Link>
```

### 在目标页面中使用动态路由变量和查询参数

链接 URL 中的所有变量都能通过 `useLocalSearchParams` hook 在接收页面中访问。该 hook 返回包含所有 URL 参数的对象，包括通过 `params` 传入的参数。

例如，如果你有这样的链接：

```tsx
<Link href="/users?limit=20">View users</Link>
```

那么你可以在另一端这样读取参数：

```tsx
import { useLocalSearchParams } from 'expo-router';
import { View, Text } from 'react-native';

export default function Users() {
  const { id, limit } = useLocalSearchParams();

  return (
    <View>
      <Text>User ID: {id}</Text>
      <Text>Limit: {limit}</Text>
    </View>
  );
}
```

### 不导航也能更新查询参数

查询参数可以在不导航到新页面的情况下更新。这可以通过使用与当前页面相同 URL、但查询参数已更新的 `Link` 实现，也可以用命令式方式完成。

```tsx
<Link href="/users?limit=50">View more users</Link>

<Pressable onPress={() => router.setParams({ limit: 50 })}>
  <Text>View more users</Text>
</Pressable>
```

[使用 URL 参数](https://docs.expo.dev/router/reference/url-parameters.md) — 进一步了解如何在 Expo Router 中设置和使用 URL 参数。

## 重定向

你可以用 `Redirect` 组件从页面或布局立即重定向到另一个路由。它的作用类似命令式的 `replace` 导航函数：重定向会直接导航到新路由，而不渲染当前页面。

```tsx
import { Redirect } from 'expo-router';

export default function Page() {
  return <Redirect href="/about" />;
}
```

## 预取

`<Link />` 组件上的 `prefetch` 属性会在组件渲染时预取目标屏幕，从而提前准备好屏幕、实现更快的导航。

```tsx
import { Link } from 'expo-router';

export default function Page() {
  return <Link href="/about" prefetch />;
}
```

设置 `prefetch` 后，Expo Router 会尝试在屏幕外渲染目标屏幕。具体行为取决于所用的导航器类型：

-   **Expo Router 导航器**：在屏幕外渲染目标屏幕以实现预加载。
-   **自定义导航器**：可能以不同方式实现预取，或不支持预取。

在 stack 导航器中预加载的屏幕有几项限制：

-   它不能使用命令式的 `router` API。
-   它不能用 `useNavigation().setOptions()` 更新选项。
-   它不能监听导航器的事件（例如 focus、tabPress 等）。

一旦导航到该屏幕，导航对象就会被更新。因此如果你在 useEffect hook 中注册事件监听，并把 navigation 作为依赖，那么在导航到该屏幕时会添加相应监听：

```tsx
const navigation = useNavigation();

useEffect(() => {
  const unsubscribe = navigation.addListener('tabPress', () => {
    // do something
  });

  return () => {
    unsubscribe();
  };
}, [navigation]);
```

同样地，对于派发 action 或更新选项，你可以先检查屏幕是否已聚焦再执行：

```tsx
const navigation = useNavigation();

if (navigation.isFocused()) {
  navigation.setOptions({ title: 'Updated title' });
}
```

## 深度链接

深度链接是指用 URL 打开应用中的特定页面。Expo Router 默认支持深度链接，因此你可以像在应用内用 `Link` 那样，从应用外部用 URL 链接到应用中的任何页面。这在分享指向应用中特定页面的链接时特别有用。

在 Web 上，深度链接就是在浏览器中访问该 URL 那么简单。在移动端，你在[应用配置](../../workflow/configuration.md)文件中定义 `scheme`，它会成为进入应用的深度链接前缀。

假设你的 `scheme` 是 `myapp`，下面是从网页或其他应用链接到应用内页面的一些示例：

`src`

 `app`

`about.tsx``myapp://about`

  `profile`

`index.tsx``myapp://profile`

  `users`

`[username].tsx``myapp://users/evanbacon`

借助应用链接和通用链接，你还可以用 `https` URL 链接到你的应用。更多信息见[通用链接](https://docs.expo.dev/linking/overview.md#universal-linking)。

## 锚点路由

打开指向应用内某页面的深度链接时，你很可能希望返回导航的表现就像用户是从首页导航过去的。为此，你可以指定 `anchor` 配置，它定义布局中应在深度链接目标页面之前加载的页面。

考虑以下文件结构：

`src`

 `app`

  `index.tsx`

  `stack`

  `index.tsx`

   `second.tsx`

   `_layout.tsx`

`stack` 是一个 stack 导航器，`/stack/index` 始终是 stack 中的第一个路由。

为了确保即使深度链接到 `/stack/second` 也总是先加载 `/stack/index`，可以在 **src/app/stack/_layout.tsx** 中设置 `anchor`：

```tsx
export const unstable_settings = {
  // Ensure any route can link back to `/`
  anchor: 'index',
};
```

默认情况下，`anchor` 只在深度链接时生效，在应用内导航时不生效。不过你可以在 `Link` 上使用 `withAnchor` 属性，强制在应用内直接导航到另一个 stack 时也加载锚点路由。

因此，如果 **src/app/index.tsx** 中有一个指向 `/stack/second` 的链接，加上 `withAnchor` 属性即可确保先加载 `/stack/index`，这样用户从 `/stack/second` 按返回按钮时会回到 `/stack/index`：

```tsx
<Link href="/stack/second" withAnchor>
  Go to second
</Link>
```

> 如果你在测试深度链接时发现缺少返回按钮，通常可以通过设置 `anchor` 解决。
