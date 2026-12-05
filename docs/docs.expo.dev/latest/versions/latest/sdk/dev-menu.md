---
source_url: https://docs.expo.dev/versions/latest/sdk/dev-menu
source_hash: sha256:5f5117fac3343afee871d159208e2679e32bccd779486c05e7aa06304e4df3fa
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo DevMenu

一个为 debug 构建提供开发者菜单的库。

Android、iOS、tvOS

`expo-dev-menu` 可以作为**独立库**在任何 Expo 项目中使用。它尤其适用于那些不需要完整 [`expo-dev-client`](./dev-client.md) 启动界面的[混合应用（brownfield apps）](./brownfield.md)。

`expo-dev-menu` 为 React Native 应用提供了一个开发者菜单 UI，其中包括：

-   功能强大且可扩展的菜单 UI，可通过摇一摇手势或三指长按打开
-   快速访问常用开发操作
-   支持自定义菜单项以扩展功能

## 安装

```sh
# npm
npx expo install expo-dev-menu

# yarn
yarn expo install expo-dev-menu

# pnpm
pnpm expo install expo-dev-menu

# bun
bun expo install expo-dev-menu
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

安装完成后，开发者菜单即可在你的 debug 构建中使用。你可以通过以下方式打开它：

-   **摇一摇手势**：摇动设备
-   **三指长按**：在屏幕上用三根手指长按
-   **以编程方式**：在代码中调用 `DevMenu.openMenu()`

## 扩展开发者菜单

可以通过 `registerDevMenuItems` API 为开发者菜单添加额外的按钮：

```tsx
import { registerDevMenuItems } from 'expo-dev-menu';

const devMenuItems = [
  {
    name: 'My Custom Button',
    callback: () => console.log('Hello world!'),
  },
];

registerDevMenuItems(devMenuItems);
```

这将在开发者菜单中创建一个新的分区，包含你注册的按钮：

图片：expo-dev-menu 中自定义菜单按钮的示例

> **注意：** 后续调用 `registerDevMenuItems` 会覆盖此前所有条目。

## 与 expo-dev-client 一起使用

如果你使用的是[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，请改为安装 `expo-dev-client`。它除了 `expo-dev-menu` 之外，还包含额外的开发工具：

-   可配置的启动界面，用于在多个开发服务器之间切换
-   改进的调试工具
-   支持从 [Expo Update](https://docs.expo.dev/eas-update/introduction.md) 加载更新

```sh
# npm
npx expo install expo-dev-client

# yarn
yarn expo install expo-dev-client

# pnpm
pnpm expo install expo-dev-client

# bun
bun expo install expo-dev-client
```

更多信息请查看 [`expo-dev-client` 参考](./dev-client.md)。

## API

```js
import * as DevMenu from 'expo-dev-menu';
```

## 方法

### `DevMenu.closeMenu()`

支持的平台：Android、iOS、tvOS。

调用时关闭开发客户端菜单的方法。

返回：`void`

### `DevMenu.hideMenu()`

支持的平台：Android、iOS、tvOS。

调用时隐藏开发客户端菜单的方法。

返回：`void`

### `DevMenu.openMenu()`

支持的平台：Android、iOS、tvOS。

调用时打开开发客户端菜单的方法。

返回：`void`

### `DevMenu.registerDevMenuItems(items)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `items` | [ExpoDevMenuItem[]](https://docs.expo.dev/versions/latest/sdk/dev-menu.md#expodevmenuitem) |

  

一种允许在开发客户端菜单中指定自定义条目的方法。

返回：`Promise<void>`

### `DevMenu.setToolsButtonVisible(visible)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `visible` | `boolean` |

  

设置浮动的工具按钮是否可见。

返回：`void`

## 类型

### `ExpoDevMenuItem`

支持的平台：Android、iOS、tvOS。

一个表示自定义开发客户端菜单条目的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| callback | `() => void` | 用户选择某个条目时要触发的回调。 |
| name | `string` | 条目名称，将用作标签。 |
| shouldCollapse(optional) | `boolean` | 一个布尔值，指定用户交互后菜单是否应关闭。默认值：`false` |
