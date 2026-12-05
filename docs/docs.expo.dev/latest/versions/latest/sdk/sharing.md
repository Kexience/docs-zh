---
source_url: https://docs.expo.dev/versions/latest/sdk/sharing
source_hash: sha256:967f1779f7f61d09bca5e21bc5d6107f1058d31f1f03da3f790d0e7046ec3d7d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Sharing

一个库，提供与其他应用共享数据以及接收其他应用所共享数据的功能。

Android, iOS, Web, Included in Expo Go

推荐版本：~58.0.24

`expo-sharing` 让你可以直接与其他兼容的应用共享文件，并接收其他应用共享来的兼容数据。

#### web 上的共享限制

-   web 端的 `expo-sharing` 构建在 Web Share API 之上，而它的[浏览器支持仍然非常有限](https://caniuse.com/#feat=web-share)。调用前请务必先用 `Sharing.isAvailableAsync()` 确认该 API 可用。
-   **web 上需要 HTTPS**：只有当页面通过 https 提供服务时，Web Share API 才在 web 上可用。用 `npx expo start --tunnel` 运行你的应用即可启用。
-   **web 上不能共享本地文件**：按 URI 共享本地文件在 Android 和 iOS 上可用，但在 web 上不行。你无法在 web 上按 URI 共享本地文件 —— 需要先把它们上传到某处，再共享那个 URI。

## 安装

```sh
# npm
npx expo install expo-sharing

# yarn
yarn expo install expo-sharing

# pnpm
pnpm expo install expo-sharing

# bun
bun expo install expo-sharing
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你在项目中使用 config plugin（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），可以通过 `expo-sharing` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、且需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，就需要手动配置该库。

### 使用 config plugin 的 app.json 示例

下面的示例展示了一种配置，它允许在 Android 和 iOS 上共享单张或多张图片：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-sharing",
        {
          "ios": {
            "enabled": true,
            "activationRule": {
              "supportsImageWithMaxCount": 5
            }
          },
          "android": {
            "enabled": true,
            "singleShareMimeTypes": ["image/*"],
            "multipleShareMimeTypes": ["image/*"]
          }
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `ios.enabled` | `false` | 一个布尔值，用于启用 iOS 共享扩展（Share Extension）。若为 `true`，会向项目中添加一个共享扩展 target。 |
| `ios.extensionBundleIdentifier` | `{appBundleIdentifier}.ShareExtension` | iOS 共享扩展的 bundle identifier。 |
| `ios.appGroupId` | `group.{appBundleIdentifier}` | 用于在应用与扩展之间共享数据的 App Group ID。 |
| `ios.activationRule` | `{}` | **Info.plist** 中 `NSExtensionActivationRule` 的配置。可以是一个符合 [`ActivationRuleOptions`](./sharing.md#activationruleoptions) 类型的对象，以生成标准谓词；也可以是直接指定自定义谓词的原始字符串（例如 `SUBQUERY(...)`）。 |
| `android.enabled` | `false` | 一个布尔值，用于启用 Android 共享 intent 处理。若为 `true`，会在 **AndroidManifest.xml** 中添加所需的 `intent-filter`。 |
| `android.singleShareMimeTypes` | `[]` | 用于单文件共享（使用 `ACTION_SEND` intent）时可接受的 MIME 类型数组。 |
| `android.multipleShareMimeTypes` | `[]` | 用于多文件共享（使用 `ACTION_SEND_MULTIPLE` intent）时可接受的 MIME 类型数组。 |

## 从其他应用共享到你的应用

> **Note**：该功能目前是[实验性](https://docs.expo.dev/more/release-statuses.md#experimental)的。在 iOS 上，共享扩展会打开主 target，而不是在共享用的 `ViewController` 中处理这次共享，这并不被 Apple 官方支持，并且在未来的 iOS 版本中可能失效。

当应用用户把内容共享给你的应用时，操作系统会启动你的应用（也就是把它带到前台的过程）。要处理这个动作，你需要配置导航以处理传入的 deep link。

### Expo Router

如果你使用 [Expo Router](../../../router/introduction.md)，可以用 [**+native-intent.ts**](https://docs.expo.dev/router/advanced/native-intent.md) 文件来处理传入的共享 intent。这样你可以检查传入的路径并重定向到特定路由。

```tsx app/+native-intent.ts
import { getSharedPayloads } from 'expo-sharing';

export async function redirectSystemPath({ path, initial }: { path: string; initial: boolean }) {
  try {
    // Check if the URL is from the share extension/intent
    if (new URL(path).hostname === 'expo-sharing') {
      return '/handle-share';
    }
    return path;
  } catch {
    // Fallback to the root path on error
    return '/';
  }
}
```

### React Navigation

如果你使用 [React Navigation](https://reactnavigation.org/)，可以用 `linking` 属性拦截 deep link。你应当检查传入 URL 的 hostname 是否匹配 `expo-sharing` 的 scheme，并把用户重定向到特定的处理页面。

```tsx
import * as Linking from 'expo-linking';
import { createStaticNavigation } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import HandleShare from './HandleShare';

const RootStack = createNativeStackNavigator({
  screens: {
    // Other screens
    HandleShare: {
      screen: HandleShare,
      linking: {
        path: '/handle-share',
      },
    },
  },
});

const Navigation = createStaticNavigation(RootStack);

function processUrl(url: string | null) {
  if (!url) return null;

  // The path to your share handler screen
  const handlerUrl = Linking.createURL('/handle-share');

  // Check if the URL is from the share extension/intent
  if (new URL(url).hostname === 'expo-sharing') {
    return handlerUrl;
  }
  return url;
}

export default function App() {
  return (
    <Navigation
      // The rest of your navigation config
      linking={{
        prefixes: [Linking.createURL('/')],
        async getInitialURL() {
          const initialUrl = await Linking.getInitialURL();
          return processUrl(initialUrl);
        },
        subscribe(listener) {
          const linkingSubscription = Linking.addEventListener('url', ({ url }) => {
            const processedUrl = processUrl(url) ?? url;
            listener(processedUrl);
          });

          return () => {
            linkingSubscription.remove();
          };
        },
      }}
    />
  );
}
```

### 不使用导航库

如果你在构建一个没有导航库的基础应用，主界面本身就是处理页面。可以直接进入下一节。

## 显示共享的内容

把用户重定向到处理页面后，你可以用 `useIncomingShare` hook 访问并显示共享的数据。

下面的示例展示了一个显示共享图片的页面：

```tsx
import { Image } from 'expo-image';
import { useIncomingShare } from 'expo-sharing';
import { View, StyleSheet, ActivityIndicator } from 'react-native';

export default function ShareReceived() {
  const { resolvedSharedPayloads, isResolving } = useIncomingShare();

  if (isResolving) {
    return (
      <View style={styles.container}>
        <ActivityIndicator size="large" />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      {resolvedSharedPayloads.map((payload, index) => {
        if (payload.contentType === 'image') {
          return <Image source={{ uri: payload.contentUri }} style={styles.image} key={index} />;
        }
        return null;
      })}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: 'white',
  },
  image: {
    width: 300,
    height: 300,
    marginBottom: 20,
    borderRadius: 10,
  },
});
```

## API

```js
import * as Sharing from 'expo-sharing';
```

## Hooks

### `useIncomingShare()`

支持的平台：Android、iOS、Web。

一个 hook，返回与应用共享的数据，并在共享载荷发生变化时更新数据。

返回：`UseIncomingShareResult`

## Props

### `android`

支持的平台：Android、iOS、Web。

可选 • 类型：`{ enabled: boolean, multipleShareMimeTypes: string[], singleShareMimeTypes: string[] }`

### `ios`

支持的平台：Android、iOS、Web。

可选 • 类型：{ activationRule: [ActivationRule](./sharing.md#activationrule), appGroupId: string, enabled: boolean, extensionBundleIdentifier: string }

## 方法

### `Sharing.clearSharedPayloads()`

支持的平台：Android、iOS、Web。

清除与应用共享的数据。

返回：`void`

### `Sharing.getResolvedSharedPayloadsAsync()`

支持的平台：Android、iOS。

返回已解析的、与应用共享的数据。与 [`getSharedPayloads`](./sharing.md#sharinggetsharedpayloads) 返回的数据相比，它包含更多有助于读取和显示数据的信息。例如，当某个 web `URL` 被共享给应用时，解析后的载荷会包含关于该 URL 内容的额外信息。

> 取决于共享的内容，该方法可能需要网络连接才能解析内容详情。

返回：`Promise<ResolvedSharePayload[]>`

### `Sharing.getSharedPayloads()`

支持的平台：Android、iOS。

返回与应用共享的原始数据。如果还没有数据被共享给应用，则返回空数组。

返回：`SharePayload[]`

### `Sharing.isAvailableAsync()`

支持的平台：Android、iOS、Web。

判断共享 API 是否可在此应用中使用。

返回：`Promise<boolean>`

一个 promise，若共享 API 可用则兑现为 `true`，否则为 `false`。

### `Sharing.shareAsync(url, options)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要共享的本地文件 URL。 |
| `options`(optional) | `SharingOptions` | 一个共享选项 map。默认值：`{}` |

  

打开操作表单，把文件共享给能处理该类型文件的其他应用。

返回：`Promise<void>`

## 类型

### `BaseResolvedSharePayload`

支持的平台：Android、iOS、Web。

类型：`SharePayload`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| contentMimeType | `string \| null` | 可通过 `contentUri` 访问的内容的 MIME 类型。 |
| contentSize | `number \| null` | 可通过 `contentUri` 访问的内容大小。 |
| contentType | [ContentType](./sharing.md#contenttype) \| null | 可通过 `contentUri` 访问的内容类型。 |
| contentUri | `string \| null` | 可用于访问所共享内容的 URI。在解析带重定向的 URL 内容时，包含重定向目标的 URI。在解析带 `text` [`ShareType`](./sharing.md#sharetype) 的 [`SharePayload`](./sharing.md#sharepayload) 时为 null。 |
| originalName | `string \| null` | 若适用，为 `suggestedFilename` HTTP 响应头字段的值，否则为 `contentUri` 字段路径的最后一段。 |

### `ContentType`

支持的平台：Android、iOS。

字面量类型：`string`

描述解析后的内容类型。

可接受的值为：`'text'` | `'audio'` | `'image'` | `'video'` | `'file'` | `'website'`

### `ResolvedSharePayload`

支持的平台：Android、iOS。

字面量类型：`union`

表示与应用共享的载荷，并附带关于所共享内容的额外信息。

可接受的值为：[UriBasedResolvedSharePayload](./sharing.md#uribasedresolvedsharepayload) | [TextBasedResolvedSharePayload](./sharing.md#textbasedresolvedsharepayload)

### `SharePayload`

支持的平台：Android、iOS。

表示与应用共享的原始数据。

| Property | Type | Description |
| --- | --- | --- |
| mimeType(optional) | `string` | `value` 字段内容的 MIME 类型。默认值：`'text/plain'` |
| shareType(optional) | [ShareType](./sharing.md#sharetype) | 所共享内容的类型。默认值：`'text'` |
| value(optional) | `string` | 内容的主要取值。对于 `text`，它是消息正文。对于 `url`，它是 URL 字符串。对于 `file`、`image`、`video` 或 `audio`，它通常是文件 URI。默认值：`""` |

### `ShareType`

支持的平台：Android、iOS。

字面量类型：`string`

决定所共享内容的类型。

-   `text`：纯文本内容。
-   `url`：特定 URL。
-   `audio`：音频文件。
-   `image`：图片文件。
-   `video`：视频文件。
-   `file`：通用文件。

可接受的值为：`'text'` | `'url'` | `'audio'` | `'image'` | `'video'` | `'file'`

### `SharingOptions`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| anchor(optional) | `{ height: number, width: number, x: number, y: number }` | 支持的平台：iOS。设置 iPad 上的锚点 |
| dialogTitle(optional) | `string` | 支持的平台：Android、Web。设置共享对话框的标题。 |
| mimeType(optional) | `string` | 支持的平台：Android、iOS。目标文件的 MIME 类型，例如 `image/jpeg`。在 Android 上，它设置共享 `Intent` 的 `mimeType`。在 iOS 上，当 `UTI` 无法提供文件扩展名时，它决定共享文件的类型。注意：在 iOS 上，MIME 类型不会作为元数据附加到共享项上。它只用于给文件赋予匹配的扩展名，共享表单正是据此推断类型。因此 iOS 无法映射到规范文件扩展名的 MIME 类型（例如 application/octet-stream）没有任何效果。注意：在 iOS 上使用时，mimeType 优先于文件已有的扩展名。原扩展名不会被移除，而是把首选的扩展名追加在后面。例如，以 image/jpeg MIME 类型共享的 image.pdf 会以 image.pdf.jpeg 共享。所提供的 mimeType 被视为权威来源，不会与实际文件内容进行校验。 |
| UTI(optional) | `string` | 支持的平台：iOS。[Uniform Type Identifier](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/understanding_utis/understand_utis_conc/understand_utis_conc.html)。目标文件的类型。当 iOS 能将该标识符映射到规范文件扩展名时，它优先于 `mimeType`。注意：iOS 只能解析由系统或已安装应用注册的类型。如果无法把 UTI 映射到规范文件扩展名，则忽略 UTI 而改用 mimeType。注意：当能够映射时，UTI 优先于文件已有的扩展名。原扩展名不会被移除，而是把首选的扩展名追加在后面。例如，以 public.jpeg UTI 共享的 image.pdf 会以 image.pdf.jpeg 共享。所提供的 UTI 被视为权威来源，不会与实际文件内容进行校验。 |

### `TextBasedResolvedSharePayload`

支持的平台：Android、iOS。

表示一个解析后的载荷，其中共享给应用的是文本。

类型：[BaseResolvedSharePayload](./sharing.md#baseresolvedsharepayload)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| contentType(optional) | `'text'` | - |

### `UriBasedResolvedSharePayload`

支持的平台：Android、iOS。

表示一个解析后的载荷，其数据可以通过 URI 访问。

类型：[BaseResolvedSharePayload](./sharing.md#baseresolvedsharepayload)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| contentType | `'audio' \| 'file' \| 'video' \| 'image' \| 'website'` | - |
| contentUri | `string` | - |

### `UseIncomingShareResult`

支持的平台：Android、iOS。

由 [`useIncomingShare`](./sharing.md#useincomingshare) hook 返回的对象，包含与应用共享的数据的信息。

| Property | Type | Description |
| --- | --- | --- |
| clearSharedPayloads | `() => void` | 清除与应用共享的载荷。 |
| error | [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error) \| null | 包含解析共享载荷时遇到的错误。成功时为 Null。 |
| isResolving | `boolean` | 布尔值，表示当前共享载荷是否正在解析中。 |
| refreshSharePayloads | `() => void` | 强制刷新共享载荷。 |
| resolvedSharedPayloads | `ResolvedSharePayload[]` | 包含与应用共享的已解析载荷数组。如果共享载荷正在解析中或解析失败，则返回空数组。 |
| sharedPayloads | `SharePayload[]` | 返回与应用共享的未解析载荷。是同步的，在创建该 hook 之后立即可用。 |

## config plugin 类型

### `ActivationRule`

支持的平台：Android、iOS、Web。

字面量类型：`union`

可接受的值为：[ActivationRuleOptions](./sharing.md#activationruleoptions) | `string`

### `ActivationRuleOptions`

支持的平台：iOS。

描述 iOS 上应用中可共享数据类型的配置。

| Property | Type | Description |
| --- | --- | --- |
| supportsAttachmentsWithMaxCount(optional) | `number` | 决定可与应用共享的附件最大数量。为 `0` 时应用不接受共享附件。默认值：`0` |
| supportsFileWithMaxCount(optional) | `number` | 决定可与应用共享的文件最大数量。为 `0` 时应用不接受共享文件。默认值：`0` |
| supportsImageWithMaxCount(optional) | `number` | 决定可与应用共享的图片最大数量。为 `0` 时应用不接受共享图片。默认值：`0` |
| supportsMovieWithMaxCount(optional) | `number` | 决定可与应用共享的视频最大数量。为 `0` 时应用不接受共享视频。默认值：`0` |
| supportsText(optional) | `boolean` | 应用是否应接受共享的文本。默认值：`false` |
| supportsWebPageWithMaxCount(optional) | `number` | 决定可与应用共享的网页最大数量。为 `0` 时应用不接受共享网页。默认值：`0` |
| supportsWebUrlWithMaxCount(optional) | `number` | 决定可与应用共享的 web URL 最大数量。为 `0` 时应用不接受共享 web URL。默认值：`0` |

### `IntentFilter`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| action | [ShareAction](./sharing.md#shareaction) | - |
| category | `'android.intent.category.DEFAULT'` | - |
| data | `undefinedarray` | - |
| filters | `string[]` | - |

### `MultiIntentFilter`

支持的平台：Android、iOS、Web。

类型：[IntentFilter](./sharing.md#intentfilter)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| action | `MultiShareAction` | - |

### `ShareAction`

支持的平台：Android、iOS、Web。

字面量类型：`union`

可接受的值为：`SingleShareAction` | `MultiShareAction`

### `SingleIntentFilter`

支持的平台：Android、iOS、Web。

类型：[IntentFilter](./sharing.md#intentfilter)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| action | `SingleShareAction` | - |
