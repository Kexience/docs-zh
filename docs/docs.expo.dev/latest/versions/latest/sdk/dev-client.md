---
source_url: https://docs.expo.dev/versions/latest/sdk/dev-client
source_hash: sha256:3a7a7caf38f3f1712528db37e29742ca0d237135ed4467891bcd5deba3023e5e
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo DevClient

一个用于创建开发构建的库，其中包含实用的开发工具。

Android、iOS、tvOS

推荐版本：~58.0.22

`expo-dev-client` 为你的调试构建添加多种实用开发工具：

-   可配置的启动器 UI，让你可以启动更新（例如来自 [PR 预览](https://docs.expo.dev/develop/development-builds/development-workflows.md#pr-previews)的更新），并在不同开发服务器之间切换，而无需重新编译原生应用
-   改进的调试工具（例如支持[检查网络请求](../../../debugging/tools.md#inspecting-network-requests-expo-only)）
-   [功能强大且可扩展的开发者菜单 UI](../../../debugging/tools.md#developer-menu)

Expo 文档把包含 `expo-dev-client` 的调试构建称为[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)。

## 安装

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

用 Expo Build 创建构建时，请在 **eas.json** 的构建配置里把 `developmentClient` 设为 `true`。否则 Expo Build 会生成一个不带开发工具的独立构建。例如：

```json eas.json
{
  "build": {
    "development": {
      "developmentClient": true,
      "distribution": "internal"
      ... 
    }
  }
  ... 
}
```

更多信息见 [eas.json 参考中的 `developmentClient` 属性](https://docs.expo.dev/eas/json.md#developmentclient)。

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请先在项目中安装 [`expo`](https://docs.expo.dev/bare/installing-expo-modules.md)，然后按照[在现有 React Native 项目中安装 `expo-dev-client`](https://docs.expo.dev/bare/install-dev-builds-in-bare.md) 的说明操作。

## 在应用配置中配置

如果你的项目使用配置插件（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），你可以用开发客户端启动器内置的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制文件才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置此库。

### 带配置插件的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-dev-client",
        {
          "launchMode": "most-recent",
          "defaultLaunchURL": "http://localhost:8081",
          "android": {
            "defaultLaunchURL": "http://10.0.2.2:8081"
          },
          "toolsButton": true,
          "skipOnboarding": false,
          "showMenuAtLaunch": true
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `launchMode` | `"most-recent"` | 决定是启动最近打开的项目还是跳转到启动器界面。`most-recent` - 尝试直接启动之前打开过的项目，如果无法连接则回退到启动器界面。`launcher` - 打开启动器界面。 |
| `addGeneratedScheme` | `true` | 默认情况下，`expo-dev-client` 会注册一个自定义 URL scheme 用于打开项目。将此属性设为 `false` 可禁用该 scheme。 |
| `defaultLaunchURL` | - | 直接启动到此 URL，而不是跳转到启动器界面。如果 `launchMode` 设为 `most-recent`，启动器会把 `defaultLaunchURL` 作为回退。 |
| `toolsButton` | `true` | 是否默认显示浮动工具按钮。可在运行时用 `expo-dev-client` 的 `setToolsButtonVisible` 更改它。 |
| `embeddedBundle` | `false` | 是否允许从启动器加载内嵌的 JavaScript bundle。启用后，如果应用中存在 bundle 文件，启动器中会出现“Load embedded bundle”选项。 |
| `skipOnboarding` | `false` | 跳过应用首次启动时在开发者菜单中显示的引导界面。 |
| `showMenuAtLaunch` | `true` | 启动应用后立即显示开发者菜单。 |

这些属性设置的是构建时默认值。要在某次启动时跳过引导、隐藏工具按钮或保持开发者菜单关闭，可在启动 URL 中添加 `__expo_disable_onboarding=1`、`__expo_disable_fab=1` 或 `__expo_disable_auto_launch=1`。参见[深度链接到更新的 URL](https://docs.expo.dev/develop/development-builds/development-workflows.md#deep-linking-to-an-updates-url)。

## TV 支持

-   **Android TV**：支持所有操作，与 Android 手机类似。
-   **Apple TV**：支持使用本地或隧道打包服务器的基本操作。尚不支持对 Expo 服务的身份验证以及构建和更新列表。

## API

```js
import * as DevClient from 'expo-dev-client';
```

## 方法

### `DevClient.closeMenu()`

支持的平台：Android、iOS、tvOS。

调用时关闭开发客户端菜单的方法。

返回：`void`

### `DevClient.hideMenu()`

支持的平台：Android、iOS、tvOS。

调用时隐藏开发客户端菜单的方法。

返回：`void`

### `DevClient.openMenu()`

支持的平台：Android、iOS、tvOS。

调用时打开开发客户端菜单的方法。

返回：`void`

### `DevClient.registerDevMenuItems(items)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `items` | [ExpoDevMenuItem[]](https://docs.expo.dev/versions/latest/sdk/dev-client.md#expodevmenuitem) |

  

允许在开发客户端菜单中指定自定义条目的方法。

返回：`Promise<void>`

### `DevClient.setToolsButtonVisible(visible)`

支持的平台：Android、iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `visible` | `boolean` |

  

设置浮动工具按钮是否可见。

返回：`void`

## 类型

### `ExpoDevMenuItem`

支持的平台：Android、iOS、tvOS。

表示自定义开发客户端菜单条目的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| callback | `() => void` | 用户选择条目时触发的回调。 |
| name | `string` | 条目名称，将用作标签。 |
| shouldCollapse(optional) | `boolean` | 一个布尔值，指定用户交互后菜单是否应关闭。默认值：`false` |
