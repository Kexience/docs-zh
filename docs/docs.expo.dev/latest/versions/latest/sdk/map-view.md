---
source_url: https://docs.expo.dev/versions/latest/sdk/map-view
source_hash: sha256:d5e524aae9bda8313190071986fb778df43d7bd31478e7c191c38c3d7342f2cc
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-maps

一个提供 Map 组件的库，在 Android 上使用 Google Maps，在 iOS 上使用 Apple Maps 或 Google Maps。

Android、iOS，已包含在 Expo Go 中

推荐版本：1.29.11

> [`expo-maps`](./maps.md) 是 Expo 打造的 `react-native-maps` 替代方案，在 Android 上由 Google Maps 驱动，在 iOS 上由 Apple Maps 驱动。

`react-native-maps` 提供一个 Map 组件，在 Android 上使用 Google Maps，在 iOS 上使用 Apple Maps 或 Google Maps。

使用 Expo Go 测试项目时无需额外配置。不过，**要在应用商店部署应用二进制文件**，Google Maps 还需要额外的步骤。更多信息请参阅[下面的说明](./map-view.md#deploy-app-with-google-maps)。

## 安装

```sh
# npm
npx expo install react-native-maps

# yarn
yarn expo install react-native-maps

# pnpm
pnpm expo install react-native-maps

# bun
bun expo install react-native-maps
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库 README 或文档中提供的[安装说明](https://github.com/react-native-maps/react-native-maps/blob/master/docs/installation.md)操作。

## 用法

完整文档请参见 [`react-native-maps/react-native-maps`](https://github.com/react-native-maps/react-native-maps)。

```jsx MapView
import React from 'react';
import MapView from 'react-native-maps';
import { StyleSheet, View } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <MapView style={styles.map} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  map: {
    width: '100%',
    height: '100%',
  },
});
```

## 使用 Google Maps 部署应用

### Android

> 如果你已经在 Android 上为其他 Google 服务（例如 Google Sign In）注册了项目，请在项目中启用 **Maps SDK for Android** 并跳到第 4 步。

#### 注册 Google Cloud API 项目并启用 Maps SDK for Android

-   在浏览器中打开 [Google API Manager](https://console.cloud.google.com/apis) 并创建一个项目。
-   项目创建完成后，进入该项目并启用 **Maps SDK for Android**。

#### 复制应用的 SHA-1 证书指纹

#### 面向 Google Play 商店

-   **如果你要把应用部署到 Google Play 商店**，需要至少一次[把应用二进制文件上传到 Google Play 控制台](https://docs.expo.dev/submit/android.md)。这是 Google 生成应用签名凭据的前提条件。
-   前往 **[Google Play 控制台](https://play.google.com/console) >（你的应用）> Test and release > App integrity > Play app signing > Settings > App signing key certificate**。
-   复制 **SHA-1 certificate fingerprint** 的值。

#### 面向开发构建

-   如果你已经创建了[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，项目将使用 debug keystore 签名。
-   构建完成后，前往[项目的控制台](https://expo.dev/accounts/%5Busername%5D/projects/%5Bproject-name%5D)，然后在 **Configure** 下点击 **Credentials**。
-   在 **Application Identifiers** 下点击项目的包名，然后在 **Android Keystore** 下复制 **SHA-1 Certificate Fingerprint** 的值。

#### 创建 API 密钥

-   前往 [Google Cloud Credential manager](https://console.cloud.google.com/apis/credentials)，点击 **Create Credentials**，然后点击 **API Key**。
-   在弹出的窗口中点击 **Edit API key**。
-   在 **Key restrictions** > **Application restrictions** 下选择 **Android apps**。
-   在 **Restrict usage to your Android apps** 下点击 **Add an item**。
-   把 **app.json** 中的 `android.package`（例如 `com.company.myapp`）添加到包名字段。
-   然后添加第 2 步中 **SHA-1 certificate fingerprint** 的值。
-   点击 **Done**，然后点击 **Save**。

#### 把 API 密钥添加到项目

由于你使用 Google 作为地图提供方，需要把 API 密钥添加到 `react-native-maps` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 中，即 `plugins.react-native-maps.androidGoogleMapsApiKey`。

把密钥粘贴到 **app.json**，或存入 **.env** 文件并从 **app.config.js** 读取。**app.json** 无法读取环境变量，因此像 `"process.env.GOOGLE_MAPS_API_KEY"` 这样的值会以该字面字符串的形式到达原生项目。

#### app.json

```json app.json
{
  "expo": {
    "plugins": [
      [
        "react-native-maps",
        {
          "androidGoogleMapsApiKey": "YOUR_GOOGLE_MAPS_API_KEY"
        }
      ]
    ]
  }
}
```

#### app.config.js

```js app.config.js
export default ({ config }) => ({
  ...config,
  plugins: [
    ...(config.plugins ?? []),
    [
      'react-native-maps',
      {
        androidGoogleMapsApiKey: process.env.GOOGLE_MAPS_API_KEY,
      },
    ],
  ],
});
```

`config` 参数持有 **app.json** 中的值。如果 **app.json** 中已经列出了 `react-native-maps`，请删除该条目。

> 如果 Expo Build 没有读取到 API 密钥，请确认项目包含 [.easignore](https://docs.expo.dev/build-reference/easignore.md) 文件。该文件应镜像 **.gitignore** 的内容，但不得排除 **.env**，以便 Expo Build 能够访问你的环境变量。

-   在代码中从 `react-native-maps` 导入 `{ PROVIDER_GOOGLE }`，并为 `<MapView>` 添加属性 `provider={PROVIDER_GOOGLE}`。该属性在 Android 和 iOS 上都有效。
-   重新构建应用二进制文件（如果应用已经上传，则重新提交到 Google Play 商店）。测试配置是否成功的一个简单方法是做一次[模拟器构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。

### iOS

> 如果你已经在 iOS 上为其他 Google 服务（例如 Google Sign In）注册了项目，请在项目中启用 **Maps SDK for iOS** 并跳到第 3 步。

#### 注册 Google Cloud API 项目并启用 Maps SDK for iOS

-   在浏览器中打开 [Google API Manager](https://console.cloud.google.com/apis) 并创建一个项目。
-   然后进入该项目，点击 **Enable APIs and Services** 并启用 **Maps SDK for iOS**。

#### 创建 API 密钥

-   前往 [Google Cloud Credential manager](https://console.cloud.google.com/apis/credentials)，点击 **Create Credentials**，然后点击 **API Key**。
-   在弹出的窗口中点击 **Edit API key**。
-   在 **Key restrictions** > **Application restrictions** 下选择 **iOS apps**。
-   在 **Accept requests from an iOS application with one of these bundle identifiers** 下点击 **Add an item** 按钮。
-   把 **app.json** 中的 `ios.bundleIdentifier`（例如 `com.company.myapp`）添加到 bundle ID 字段。
-   点击 **Done**，然后点击 **Save**。

#### 把 API 密钥添加到项目

由于你使用 Google 作为地图提供方，需要把 API 密钥添加到 `react-native-maps` 的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 中，即 `plugins.react-native-maps.iosGoogleMapsApiKey`。

把密钥粘贴到 **app.json**，或存入 **.env** 文件并从 **app.config.js** 读取。**app.json** 无法读取环境变量，因此像 `"process.env.GOOGLE_MAPS_API_KEY"` 这样的值会以该字面字符串的形式到达原生项目。

#### app.json

```json app.json
{
  "expo": {
    "plugins": [
      [
        "react-native-maps",
        {
          "iosGoogleMapsApiKey": "YOUR_GOOGLE_MAPS_API_KEY"
        }
      ]
    ]
  }
}
```

#### app.config.js

```js app.config.js
export default ({ config }) => ({
  ...config,
  plugins: [
    ...(config.plugins ?? []),
    [
      'react-native-maps',
      {
        iosGoogleMapsApiKey: process.env.GOOGLE_MAPS_API_KEY,
      },
    ],
  ],
});
```

`config` 参数持有 **app.json** 中的值。如果 **app.json** 中已经列出了 `react-native-maps`，请删除该条目。

-   在代码中从 `react-native-maps` 导入 `{ PROVIDER_GOOGLE }`，并为 `<MapView>` 添加属性 `provider={PROVIDER_GOOGLE}`。该属性在 Android 和 iOS 上都有效。
-   重新构建应用二进制文件。测试配置是否成功的一个简单方法是做一次[模拟器构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。
