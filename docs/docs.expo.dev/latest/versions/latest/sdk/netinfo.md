---
source_url: https://docs.expo.dev/versions/latest/sdk/netinfo
source_hash: sha256:6dd73f1ea7a5a46c95ab8f76cadbf94efda72b2fb1db9372a96f6027b0478e2c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# @react-native-community/netinfo

一个跨平台 API，用于访问网络信息。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：12.0.1

`@react-native-community/netinfo` 让你可以获取连接类型和连接质量的信息。

## 安装

```sh
# npm
npx expo install @react-native-community/netinfo

# yarn
yarn expo install @react-native-community/netinfo

# pnpm
pnpm expo install @react-native-community/netinfo

# bun
bun expo install @react-native-community/netinfo
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库 README 或文档中提供的[安装说明](https://github.com/react-native-community/react-native-netinfo#getting-started)操作。

## API

要导入该库，请使用：

```js
import NetInfo from '@react-native-community/netinfo';
```

如果你只想获取一次网络连接信息，可以使用：

```js
NetInfo.fetch().then(state => {
  console.log('Connection type', state.type);
  console.log('Is connected?', state.isConnected);
});
```

或者，如果你更希望订阅网络状态的更新（这样只要网络状态发生变化，你就可以运行代码或执行操作），请使用：

```js
const unsubscribe = NetInfo.addEventListener(state => {
  console.log('Connection type', state.type);
  console.log('Is connected?', state.isConnected);
});

// To unsubscribe to these update, just use:
unsubscribe();
```

## 访问 SSID

要访问 `ssid` 属性（位于 `state.details.ssid` 下），需要完成一些额外的配置步骤：

-   使用 [`Location.requestForegroundPermissionsAsync()`](./location.md#locationrequestforegroundpermissionsasync) 或 [`Location.requestBackgroundPermissionsAsync()`](./location.md#locationrequestbackgroundpermissionsasync) 请求位置权限。

### 仅 iOS

-   在 **app.json** 的 `ios.entitlements` 下添加 `com.apple.developer.networking.wifi-info` 权限项：
    
    ```json app.json
    "ios": {
        "entitlements": {
          "com.apple.developer.networking.wifi-info": true
        }
      }
    ```
    
-   在应用的 App Identifier 中勾选 **Access Wi-Fi Information** 选项，[可在此处找到](https://developer.apple.com/account/resources/identifiers/list)。
    
-   使用 [`eas build --platform ios`](https://docs.expo.dev/build/setup.md#run-a-build) 或 [`npx expo run:ios`](https://docs.expo.dev/more/expo-cli.md#compiling) 重新构建应用。
    

## 了解更多

[访问官方文档](https://github.com/react-native-netinfo/react-native-netinfo) — 获取关于该 API 及其用法的完整信息。
