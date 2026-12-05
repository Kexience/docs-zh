---
source_url: https://reactnative.dev/docs/linking
source_hash: sha256:dc71649cc88546c3f0415d9ef39b284fbc71593714bbe15643c48f2af59760bc
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Linking

`Linking` 为你提供了一个通用接口，用于处理传入和传出的应用链接。

每个链接（URL）都有 URL Scheme，有些网站以 `https://` 或 `http://` 为前缀，其中的 `http` 就是 URL Scheme。为简便起见，我们称它为 scheme。

除了 `https`，你可能也熟悉 `mailto` scheme。当你打开一个 mailto scheme 的链接时，操作系统会打开已安装的邮件应用。类似地，还有用于打电话和发短信的 scheme。下面可以了解更多[内置 URL](#built-in-url-schemes) scheme。

和使用 mailto scheme 一样，你也可以通过自定义 url scheme 链接到其他应用。例如，当你收到 Slack 发来的 **Magic Link** 邮件时，**Launch Slack** 按钮是一个锚标签，其 href 大致是：`slack://secret/magic-login/other-secret`。与 Slack 类似，你可以告诉操作系统你想处理某个自定义 scheme。Slack 应用打开时，会收到用于打开它的那个 URL。这通常被称为深度链接。了解更多关于如何[获取深度链接](#get-the-deep-link)到应用中的内容。

自定义 URL scheme 并不是在移动端打开应用的唯一方式。例如，如果你想通过邮件给别人一个在移动端打开的链接，使用自定义 URL scheme 并不理想，因为用户可能在桌面端打开邮件，那种情况下链接无法生效。相反，你应该使用标准的 `https` 链接，例如 `https://www.myapp.io/records/1234546`。在移动端，这些链接可以被配置为打开你的应用。在 Android 上，这个特性称为 **Deep Links**，而在 iOS 上，它被称为 **Universal Links**。

### 内置 URL Scheme

如引言所述，有些 URL scheme 对应每个平台都存在的核心功能。下面是一份非穷尽列表，但涵盖了最常用的 scheme。

| Scheme           | 说明                                | iOS | Android |
| ---------------- | ------------------------------------------ | --- | ------- |
| `mailto`         | 打开邮件应用，例如：mailto: hello@world.dev | ✅  | ✅      |
| `tel`            | 打开电话应用，例如：tel:+123456789         | ✅  | ✅      |
| `sms`            | 打开短信应用，例如：sms:+123456789           | ✅  | ✅      |
| `https` / `http` | 打开网页浏览器应用，例如：https://expo.dev | ✅  | ✅      |

### 启用深度链接

  ### 仅适用于包含原生代码的项目
  以下部分仅适用于暴露了原生代码的项目。如果你使用的是托管式 Expo 工作流，请参阅 Expo 文档中的 [Linking](https://docs.expo.dev/guides/linking/) 指南，了解相应的替代方案。

如果你想在应用中启用深度链接，请阅读下面的指南：

#### Android

:::info
关于如何在 Android 上添加深度链接支持的说明，请参考 [Create Deep Links to App Content - Add intent filters for incoming links](https://developer.android.com/training/app-links/create-deeplinks#adding-filters)。
:::

如果你希望在已存在的 MainActivity 实例中接收该 intent，可以在 `AndroidManifest.xml` 中把 MainActivity 的 `launchMode` 设为 `singleTask`。更多信息见 [`<activity>`](https://developer.android.com/guide/topics/manifest/activity-element.html) 文档。

```xml
<activity
  android:name=".MainActivity"
  android:launchMode="singleTask">
```

#### iOS

在 iOS 上，你需要按[这里](./linking-libraries-ios.md#step-3)第 3 步所述，把 `LinkingIOS` 文件夹加入头文件搜索路径。如果你还想在应用运行期间监听传入的应用链接，请从 `SceneDelegate` 转发深度链接。如果你的应用在 `Info.plist` 中声明了 `UIApplicationSceneManifest`，`RCTLinkingManager` 会忽略下面 `AppDelegate` 中的链接方法 —— 你必须改为从 `SceneDelegate` 转发链接。

#### Objective-C

```objc title="SceneDelegate.m"
#import <React/RCTLinkingManager.h>

- (void)scene:(UIScene *)scene openURLContexts:(NSSet<UIOpenURLContext *> *)URLContexts
{
  [RCTLinkingManager scene:scene openURLContexts:URLContexts];
}
```

如果你的应用使用了[通用链接](https://developer.apple.com/ios/universal-links/)，还需要添加以下内容：

```objc title="SceneDelegate.m"
- (void)scene:(UIScene *)scene continueUserActivity:(NSUserActivity *)userActivity
{
  [RCTLinkingManager scene:scene continueUserActivity:userActivity];
}
```

#### Swift

```swift title="SceneDelegate.swift"
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
  RCTLinkingManager.scene(scene, openURLContexts: URLContexts)
}
```

如果你的应用使用了[通用链接](https://developer.apple.com/ios/universal-links/)，还需要添加以下内容：

```swift title="SceneDelegate.swift"
func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
  RCTLinkingManager.scene(scene, continue: userActivity)
}
```

这些回调只覆盖场景已连接期间到达的链接。要处理冷启动时的链接（即应用被自定义 URL scheme 或通用链接启动），你还需要在引导应用时把场景的 `UIScene.ConnectionOptions` 交给 React Native，否则 [`getInitialURL()`](#getinitialurl) 会解析为 `null`：

#### Objective-C

```objc title="SceneDelegate.m"
- (void)scene:(UIScene *)scene
    willConnectToSession:(UISceneSession *)session
                 options:(UISceneConnectionOptions *)connectionOptions
{
  // ...
  [self.reactNativeFactory startReactNativeWithModuleName:@"HelloWorld"
                                                 inWindow:self.window
                                        connectionOptions:connectionOptions];
}
```

#### Swift

```swift title="SceneDelegate.swift"
func scene(
  _ scene: UIScene,
  willConnectTo session: UISceneSession,
  options connectionOptions: UIScene.ConnectionOptions
) {
  // ...
  reactNativeFactory?.startReactNative(
    withModuleName: "HelloWorld",
    in: window,
    connectionOptions: connectionOptions
  )
}
```

完整的 `SceneDelegate` 配置见[使用 SceneDelegate 进行引导](./integration-with-existing-apps.md#6-bootstrapping-with-scenedelegate)。

#### 不使用 UIScene 生命周期的应用

如果你的应用不使用 `SceneDelegate`，请改为在 `AppDelegate` 中添加以下几行：

#### Objective-C

```objc title="AppDelegate.mm"
// iOS 9.x or newer
#import <React/RCTLinkingManager.h>

- (BOOL)application:(UIApplication *)application
   openURL:(NSURL *)url
   options:(NSDictionary<UIApplicationOpenURLOptionsKey,id> *)options
{
  return [RCTLinkingManager application:application openURL:url options:options];
}
```

如果你的应用使用了[通用链接](https://developer.apple.com/ios/universal-links/)，还需要添加以下代码：

```objc title="AppDelegate.mm"
- (BOOL)application:(UIApplication *)application continueUserActivity:(nonnull NSUserActivity *)userActivity
 restorationHandler:(nonnull void (^)(NSArray<id<UIUserActivityRestoring>> * _Nullable))restorationHandler
{
 return [RCTLinkingManager application:application
                  continueUserActivity:userActivity
                    restorationHandler:restorationHandler];
}
```

#### Swift

```swift title="AppDelegate.swift"
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {
  return RCTLinkingManager.application(app, open: url, options: options)
}
```

如果你的应用使用了[通用链接](https://developer.apple.com/ios/universal-links/)，还需要添加以下代码：

```swift title="AppDelegate.swift"
func application(
  _ application: UIApplication,
  continue userActivity: NSUserActivity,
  restorationHandler: @escaping ([UIUserActivityRestoring]?) -> Void) -> Bool {
    return RCTLinkingManager.application(
      application,
      continue: userActivity,
      restorationHandler: restorationHandler
    )
  }
```

### 处理深度链接

有两种方式处理打开你应用的 URL。

#### 1. 如果应用已经打开，应用会被切到前台，并触发 Linking 的 'url' 事件

你可以用 `Linking.addEventListener('url', callback)` 处理这些事件 —— 它会带着链接的 URL 调用 `callback({url})`

#### 2. 如果应用尚未打开，应用会被启动，并把 url 作为 initialURL 传入

你可以用 `Linking.getInitialURL()` 处理这些事件 —— 它返回一个 Promise，如果有 URL 就解析为该 URL。

## 示例

### 打开链接与深度链接（通用链接）

#### JavaScript

```tsx
import {useCallback} from 'react';
import {Alert, Button, Linking, StyleSheet, View} from 'react-native';

const supportedURL = 'https://google.com';

const unsupportedURL = 'slack://open?team=123456';

const OpenURLButton = ({url, children}) => {
  const handlePress = useCallback(async () => {
    // Checking if the link is supported for links with custom URL scheme.
    const supported = await Linking.canOpenURL(url);

    if (supported) {
      // Opening the link with some app, if the URL scheme is "http" the web link should be opened
      // by some browser in the mobile
      await Linking.openURL(url);
    } else {
      Alert.alert(`Don't know how to open this URL: ${url}`);
    }
  }, [url]);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <OpenURLButton url={supportedURL}>Open Supported URL</OpenURLButton>
      <OpenURLButton url={unsupportedURL}>Open Unsupported URL</OpenURLButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useCallback} from 'react';
import {Alert, Button, Linking, StyleSheet, View} from 'react-native';

const supportedURL = 'https://google.com';

const unsupportedURL = 'slack://open?team=123456';

type OpenURLButtonProps = {
  url: string;
  children: string;
};

const OpenURLButton = ({url, children}: OpenURLButtonProps) => {
  const handlePress = useCallback(async () => {
    // Checking if the link is supported for links with custom URL scheme.
    const supported = await Linking.canOpenURL(url);

    if (supported) {
      // Opening the link with some app, if the URL scheme is "http" the web link should be opened
      // by some browser in the mobile
      await Linking.openURL(url);
    } else {
      Alert.alert(`Don't know how to open this URL: ${url}`);
    }
  }, [url]);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <OpenURLButton url={supportedURL}>Open Supported URL</OpenURLButton>
      <OpenURLButton url={unsupportedURL}>Open Unsupported URL</OpenURLButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

### 打开自定义设置

#### JavaScript

```tsx
import {useCallback} from 'react';
import {Button, Linking, StyleSheet, View} from 'react-native';

const OpenSettingsButton = ({children}) => {
  const handlePress = useCallback(async () => {
    // Open the custom settings if the app has one
    await Linking.openSettings();
  }, []);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <OpenSettingsButton>Open Settings</OpenSettingsButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useCallback} from 'react';
import {Button, Linking, StyleSheet, View} from 'react-native';

type OpenSettingsButtonProps = {
  children: string;
};

const OpenSettingsButton = ({children}: OpenSettingsButtonProps) => {
  const handlePress = useCallback(async () => {
    // Open the custom settings if the app has one
    await Linking.openSettings();
  }, []);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <OpenSettingsButton>Open Settings</OpenSettingsButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

### 获取深度链接

#### JavaScript

```tsx
import {useState, useEffect} from 'react';
import {Linking, StyleSheet, Text, View} from 'react-native';

const useInitialURL = () => {
  const [url, setUrl] = useState(null);
  const [processing, setProcessing] = useState(true);

  useEffect(() => {
    const getUrlAsync = async () => {
      // Get the deep link used to open the app
      const initialUrl = await Linking.getInitialURL();

      // The setTimeout is just for testing purpose
      setTimeout(() => {
        setUrl(initialUrl ?? null);
        setProcessing(false);
      }, 1000);
    };

    getUrlAsync();
  }, []);

  return {url, processing};
};

const App = () => {
  const {url: initialUrl, processing} = useInitialURL();

  return (
    <View style={styles.container}>
      <Text>
        {processing
          ? 'Processing the initial url from a deep link'
          : `The deep link is: ${initialUrl || 'None'}`}
      </Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useState, useEffect} from 'react';
import {Linking, StyleSheet, Text, View} from 'react-native';

const useInitialURL = () => {
  const [url, setUrl] = useState<string | null>(null);
  const [processing, setProcessing] = useState(true);

  useEffect(() => {
    const getUrlAsync = async () => {
      // Get the deep link used to open the app
      const initialUrl = await Linking.getInitialURL();

      // The setTimeout is just for testing purpose
      setTimeout(() => {
        setUrl(initialUrl ?? null);
        setProcessing(false);
      }, 1000);
    };

    getUrlAsync();
  }, []);

  return {url, processing};
};

const App = () => {
  const {url: initialUrl, processing} = useInitialURL();

  return (
    <View style={styles.container}>
      <Text>
        {processing
          ? 'Processing the initial url from a deep link'
          : `The deep link is: ${initialUrl || 'None'}`}
      </Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

### 发送 Intent（Android）

#### JavaScript

```tsx
import {useCallback} from 'react';
import {Alert, Button, Linking, StyleSheet, View} from 'react-native';

const SendIntentButton = ({action, extras, children}) => {
  const handlePress = useCallback(async () => {
    try {
      await Linking.sendIntent(action, extras);
    } catch (e) {
      Alert.alert(e.message);
    }
  }, [action, extras]);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <SendIntentButton action="android.intent.action.POWER_USAGE_SUMMARY">
        Power Usage Summary
      </SendIntentButton>
      <SendIntentButton
        action="android.settings.APP_NOTIFICATION_SETTINGS"
        extras={[
          {
            key: 'android.provider.extra.APP_PACKAGE',
            value: 'com.facebook.katana',
          },
        ]}>
        App Notification Settings
      </SendIntentButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useCallback} from 'react';
import {Alert, Button, Linking, StyleSheet, View} from 'react-native';

type SendIntentButtonProps = {
  action: string;
  children: string;
  extras?: Array<{
    key: string;
    value: string | number | boolean;
  }>;
};

const SendIntentButton = ({
  action,
  extras,
  children,
}: SendIntentButtonProps) => {
  const handlePress = useCallback(async () => {
    try {
      await Linking.sendIntent(action, extras);
    } catch (e: any) {
      Alert.alert(e.message);
    }
  }, [action, extras]);

  return <Button title={children} onPress={handlePress} />;
};

const App = () => {
  return (
    <View style={styles.container}>
      <SendIntentButton action="android.intent.action.POWER_USAGE_SUMMARY">
        Power Usage Summary
      </SendIntentButton>
      <SendIntentButton
        action="android.settings.APP_NOTIFICATION_SETTINGS"
        extras={[
          {
            key: 'android.provider.extra.APP_PACKAGE',
            value: 'com.facebook.katana',
          },
        ]}>
        App Notification Settings
      </SendIntentButton>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

# 参考

## 方法

### `addEventListener()`

```tsx
static addEventListener(
  type: 'url',
  handler: (event: {url: string}) => void,
): EventSubscription;
```

通过监听 `url` 事件类型并提供处理函数，为 Linking 的变化添加一个处理函数。

### `canOpenURL()`

```tsx
static canOpenURL(url: string): Promise<boolean>;
```

判断已安装的应用能否处理给定的 URL。

该方法返回一个 `Promise` 对象。当确定给定 URL 能否被处理时，promise 会被解析，第一个参数表示它能否被打开。

在 Android 上，如果无法检查该 URL 是否能被打开，或者当目标为 Android 11（SDK 30）而你没有在 `AndroidManifest.xml` 中声明相关的 intent 查询时，该 `Promise` 会被拒绝。同样在 iOS 上，如果你没有在 `Info.plist` 的 `LSApplicationQueriesSchemes` 键中添加该特定 scheme，promise 也会被拒绝（见下文）。

**参数：**

| 名称                                                     | 类型   | 说明      |
| -------------------------------------------------------- | ------ | ---------------- |
| url（必填）                                              | string | 要打开的 URL。 |

:::note
对于 Web URL，协议（`"http://"`、`"https://"`）必须相应地设置！
:::

:::warning
该方法在 iOS 9+ 上有一些限制。摘自[Apple 官方文档](https://developer.apple.com/documentation/uikit/uiapplication/1622952-canopenurl)：

- 如果你的应用链接的是较早版本的 iOS，但运行在 iOS 9.0 或更高版本上，你最多可以调用该方法 50 次。达到该上限后，后续调用始终解析为 `false`。如果用户重新安装或升级应用，iOS 会重置该上限。
- 从 iOS 9 起，你的应用还需要在 `Info.plist` 中提供 `LSApplicationQueriesSchemes` 键，否则 `canOpenURL()` 将始终解析为 `false`。
  :::

:::info
当目标为 Android 11（SDK 30）时，你必须在 `AndroidManifest.xml` 中为你想要处理的 scheme 声明 intent。常见 intent 的列表可以在[这里](https://developer.android.com/guide/components/intents-common)找到。

例如，要处理 `https` scheme，需要在清单中添加以下内容：

```
<manifest ...>
  <queries>
    <intent>
      <action android:name="android.intent.action.VIEW" />
      <data android:scheme="https"/>
    </intent>
  </queries>
</manifest>
```

:::

### `getInitialURL()`

```tsx
static getInitialURL(): Promise<string | null>;
```

如果应用启动是由应用链接触发的，它会给出该链接 url，否则给出 `null`。

:::info
要在 Android 上支持深度链接，请参考 [Create Deep Links to App Content - Read data from incoming intents](https://developer.android.com/training/app-links/create-deeplinks#handling-intents)。
:::

:::tip
当远程 JS 调试处于激活状态时，`getInitialURL` 可能返回 `null`。请禁用调试器以确保其被传递。
:::

### `openSettings()`

```tsx
static openSettings(): Promise<void>;
```

打开"设置"应用，并显示该应用的自定义设置（如果有的话）。

### `openURL()`

```tsx
static openURL(url: string): Promise<any>;
```

尝试用任何已安装的应用打开给定的 `url`。

你也可以使用其他 URL，例如位置（Android 上的 "geo:37.484847,-122.148386" 或 iOS 上的 "https://maps.apple.com/?ll=37.484847,-122.148386"）、联系人，或任何其他可以用已安装应用打开的 URL。

该方法返回一个 `Promise` 对象。如果用户确认了打开对话框，或 url 自动打开，promise 会被解析。如果用户取消了打开对话框，或者没有已注册的应用能处理该 url，promise 会被拒绝。

**参数：**

| 名称                                                     | 类型   | 说明      |
| -------------------------------------------------------- | ------ | ---------------- |
| url（必填）                                              | string | 要打开的 URL。 |

:::note
如果系统不知道如何打开指定的 URL，该方法会失败。如果你传入的是非 http(s) URL，最好先用 `canOpenURL()` 检查。对于 Web URL，协议（`"http://"`、`"https://"`）必须相应地设置！
:::

:::warning
该方法在模拟器中的行为可能不同，例如在 iOS 模拟器中无法处理 `"tel:"` 链接，因为无法访问拨号应用。
:::

### `sendIntent()` （Android）

```tsx
static sendIntent(
  action: string,
  extras?: Array<{key: string; value: string | number | boolean}>,
): Promise<void>;
```

启动一个带 extras 的 Android intent。

**参数：**

| 名称                                                        | 类型                                                       |
| ----------------------------------------------------------- | ---------------------------------------------------------- |
| action（必填）                                             | string                                                     |
| extras                                                      | `Array<{key: string, value: string ｜ number ｜ boolean}>` |
