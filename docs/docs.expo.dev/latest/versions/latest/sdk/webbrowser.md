---
source_url: https://docs.expo.dev/versions/latest/sdk/webbrowser
source_hash: sha256:847d668b853521022c9d66612e33faac6dad262c9f5ac31af1ae237bb38ea08a
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo WebBrowser

一个提供系统浏览器访问能力并支持处理重定向的库。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.1.0

`expo-web-browser` 提供对系统浏览器的访问，并支持处理重定向。在 Android 上，它使用 `ChromeCustomTabs`；在 iOS 上，它根据你调用的方法使用 `SFSafariViewController` 或 `ASWebAuthenticationSession`。从 iOS 11 起，`SFSafariViewController` 不再与 Safari 共享 cookie，因此如果你用 `WebBrowser` 做认证，应使用 `WebBrowser.openAuthSessionAsync`；如果你只是想打开网页（例如应用的隐私政策），则使用 `WebBrowser.openBrowserAsync`。

## 安装

```sh
# npm
npx expo install expo-web-browser

# yarn
yarn expo install expo-web-browser

# pnpm
pnpm expo install expo-web-browser

# bun
bun expo install expo-web-browser
```

如果你是在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app 配置中配置

如果你的项目使用 config plugins（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），那么你可以通过 `expo-web-browser` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置一些无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，那么你需要手动配置该库。

## 用法

```jsx Basic WebBrowser usage
import { useState } from 'react';
import { Button, Text, View, StyleSheet } from 'react-native';
import * as WebBrowser from 'expo-web-browser';

export default function App() {
  const [result, setResult] = useState(null);

  const _handlePressButtonAsync = async () => {
    let result = await WebBrowser.openBrowserAsync('https://expo.dev');
    setResult(result);
  };
  return (
    <View style={styles.container}>
      <Button title="Open WebBrowser" onPress={_handlePressButtonAsync} />
      <Text>{result && JSON.stringify(result)}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    paddingTop: Constants.statusBarHeight,
    backgroundColor: '#ecf0f1',
  },
});
```

### 处理来自 WebBrowser 的深链接

#### 使用 Expo Router

如果你的项目使用 Expo Router，深链接会被自动处理。

#### 不使用 Expo Router

如果你使用 `WebBrowser` 窗口做认证，或有其他需要把信息通过深链接传回应用的使用场景，请在打开浏览器之前用 `Linking.addEventListener` 添加处理器。监听器触发时，你应调用 [`dismissBrowser`](./webbrowser.md#webbrowserdismissbrowser)。处理深链接时浏览器不会被自动关闭。除此之外，来自 `WebBrowser` 的重定向与其他深链接的工作方式相同。更多内容请阅读 [Linking](https://docs.expo.dev/linking/into-your-app.md#handle-urls)。

## API

```js
import * as WebBrowser from 'expo-web-browser';
```

## 方法

### `WebBrowser.coolDownAsync(browserPackage)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `browserPackage`(optional) | `string` | 要冷却的浏览器包名。如果未设置，将使用首选浏览器。 |

  

该方法会移除由 [`warmUpAsync`](./webbrowser.md#webbrowserwarmupasyncbrowserpackage) 或 [`mayInitWithUrlAsync`](./webbrowser.md#webbrowsermayinitwithurlasyncurl-browserpackage) 创建的所有服务绑定。当你不再需要它们时应调用该方法，以避免潜在的内存泄漏。不过，这些绑定会在应用被销毁时被清除，在大多数情况下这已经足够了。

返回：`Promise<ServiceActionResult>`

该 promise 在执行冷却时兑现为 `WebBrowserCoolDownResult`；如果没有需要释放的连接，则兑现为空对象。

### `WebBrowser.dismissAuthSession()`

支持平台：iOS、Web。

关闭当前的认证会话。在 Web 上，它会关闭与认证过程关联的弹出窗口。

返回：`void`

成功时返回 `void`；如果关闭功能不可用，则抛出错误。

### `WebBrowser.dismissBrowser()`

支持平台：iOS。

关闭已呈现的浏览器。

返回：`Promise<{ type: DISMISS }>`

成功时该 promise 会解析为 `{ type: 'dismiss' }`；如果关闭功能不可用，则抛出错误。

### `WebBrowser.getCustomTabsSupportingBrowsersAsync()`

支持平台：Android。

返回支持 Custom Tabs、Custom Tabs 服务、用户选择的和首选的浏览器包名列表。由于它底层使用 `PackageManager.getResolvingActivities`，结果可能不完全可靠。（例如，当另一个浏览器被设为默认后，某些浏览器可能不再出现在 browserPackages 列表中。）

返回：`Promise<WebBrowserCustomTabsResults>`

该 promise 兑现为 [`WebBrowserCustomTabsResults`](./webbrowser.md#webbrowsercustomtabsresults) 对象。

### `WebBrowser.maybeCompleteAuthSession(options)`

支持平台：Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [WebBrowserCompleteAuthSessionOptions](./webbrowser.md#webbrowsercompleteauthsessionoptions) |

  

在 Web 上于窗口弹窗中尽可能完成认证会话。该方法应在窗口重定向到的页面上调用。

返回：`WebBrowserCompleteAuthSessionResult`

返回一个对象，其中包含关于重定向为何失败或成功的消息：

如果 `type` 被设为 `failed`，原因取决于消息内容：

-   `Not supported on this platform`：平台不支持该方法（Android、iOS）。
-   `Cannot use expo-web-browser in a non-browser environment`：代码在 SSR 或 node 环境中执行。
-   `No auth session is currently in progress`：（在本地存储中找不到缓存的状态）。当窗口重定向到与初始网站源不同的源（网站）时可能发生。如果这在开发期间发生，可能是因为认证在 localhost 上开始，而结束在你电脑的某个端口上（例如 `128.0.0.*`）。这由 `redirectUrl` 和 `returnUrl` 控制。
-   `Current URL "<URL>" and original redirect URL "<URL>" do not match`：当重定向 URL 与最初定义为 `returnUrl` 的不一致时可能发生。你可以在开发期间向函数传入 `{ skipRedirectCheck: true }` 跳过该检查。

如果 `type` 被设为 `success`，父窗口会立即尝试关闭子窗口。

如果抛出了 `ERR_WEB_BROWSER_REDIRECT` 错误，可能意味着父窗口在认证完成之前被重新加载了。此时你需要手动关闭子窗口。

### `WebBrowser.mayInitWithUrlAsync(url, browserPackage)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 打开浏览器时很可能最先加载的页面 url。 |
| `browserPackage`(optional) | `string` | 要通知的浏览器包名。如果未设置，将使用首选浏览器。 |

  

该方法会（在需要时）初始化 [CustomTabsSession](https://developer.android.com/reference/android/support/customtabs/CustomTabsSession.html#maylaunchurl)，并为包名指定的浏览器调用其 `mayLaunchUrl` 方法。

返回：`Promise<ServiceActionResult>`

一个兑现为 `WebBrowserMayInitWithUrlResult` 对象的 promise。

### `WebBrowser.openAuthSessionAsync(url, redirectUrl, options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要在浏览器中打开的 url。这应该是一个登录页面。 |
| `redirectUrl`(optional) | `string \| null` | _可选_ - 用于深链接回应用的 url。在 Web 上，它默认为 [`Linking.createURL("")`](./linking.md#linkingcreateurlpath-namedparameters) 的输出。 |
| `options`(optional) | [AuthSessionOpenOptions](./webbrowser.md#authsessionopenoptions) | _可选_ - 一个扩展了 [`WebBrowserOpenOptions`](./webbrowser.md#webbrowseropenoptions) 的对象。如果没有可用的原生 AuthSession 实现（Android 上就是这种情况），这些参数会被用在浏览器 polyfill 中。如果存在原生 AuthSession 实现，这些参数会被忽略。默认值：`{}` |

  

#### 在 Android 上：

这将通过 “custom Chrome tabs” 浏览器、[AppState](https://reactnative.dev/docs/appstate) 和 [Linking](./linking.md) API 完成。

#### 在 iOS 上：

使用 `ASWebAuthenticationSession` 在模态中以 Safari 打开该 url。用户会被询问是否允许应用使用给定的 url 进行认证。为了处理重定向回移动应用，认证服务器中设置的重定向 URI 必须使用 **app.json** 中 [`expo.scheme`](../config/app.md#scheme) 作为 scheme 提供的协议。例如，使用 `demo://` 协议而不是 `https://`。不需要使用 `Linking.addEventListener`，而且它可能带来副作用。

#### 在 Web 上：

> 该 API 只能在安全环境（localhost/https）中使用，以便对此进行测试。否则会抛出错误码为 [`ERR_WEB_BROWSER_CRYPTO`](./webbrowser.md#err_web_browser_crypto) 的错误。这会使用浏览器的 [`window.open()`](https://developer.mozilla.org/en-US/docs/Web/API/Window/open) API。

-   _桌面端_：这会在浏览器中创建一个新的 Web 弹窗，之后可以用 `WebBrowser.maybeCompleteAuthSession()` 关闭它。
-   _移动端_：这会在浏览器中打开一个新标签页，可以用 `WebBrowser.maybeCompleteAuthSession()` 关闭它。

它在 Web 上的工作方式：

-   会创建一个用于校验重定向的加密状态。
    -   这意味着你需要用 `npx expo start --https` 运行
-   该状态会被添加到窗口的 `localstorage`。这确保只有当认证在与启动时相同的源上运行的页面中完成才能成功。例如，如果在 `https://localhost:19006` 上调用 `openAuthSessionAsync`，那么 `maybeCompleteAuthSession` 必须在从源 `https://localhost:19006` 托管的页面上调用。使用不同的网站，甚至像 `https://128.0.0.*:19006` 这样的不同主机，都不会生效。
-   会启动一个每 1000 毫秒（1 秒）检查一次的定时器，以检测窗口是否被用户关闭。如果被关闭，promise 会以 `{ type: 'dismiss' }` 解析。

> 在移动端 Web 上，Chrome 和 Safari 会阻止任何在用户交互后等待过久才触发的 [`window.open()`](https://developer.mozilla.org/en-US/docs/Web/API/Window/open) 调用。该方法必须在用户交互之后立即调用。如果事件被阻止，会抛出错误码为 [`ERR_WEB_BROWSER_BLOCKED`](./webbrowser.md#err_web_browser_blocked) 的错误。

返回：`Promise<WebBrowserAuthSessionResult>`

-   如果用户不允许应用使用给定的 url 进行认证，Promise 兑现为 `{ type: 'cancel' }` 对象。
-   如果用户关闭了 Web 浏览器，Promise 兑现为 `{ type: 'cancel' }` 对象。
-   如果浏览器是通过 [`dismissBrowser`](./webbrowser.md#webbrowserdismissbrowser) 关闭的，Promise 兑现为 `{ type: 'dismiss' }` 对象。

### `WebBrowser.openBrowserAsync(url, browserParams)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | `string` | 要在浏览器中打开的 url。 |
| `browserParams`(optional) | [WebBrowserOpenOptions](./webbrowser.md#webbrowseropenoptions) | 一个键值对字典。默认值：`{}` |

  

在 iOS 上使用 [`SFSafariViewController`](https://developer.apple.com/documentation/safariservices/sfsafariviewcontroller) 以模态方式用 Safari 打开该 url；在 Android 上则在新打开的 [custom tab](https://developer.chrome.com/multidevice/android/customtabs) 中用 Chrome 打开。在 iOS 上，模态 Safari 不会与系统 Safari 共享 cookie。如果你需要这一点，请使用 [`openAuthSessionAsync`](./webbrowser.md#webbrowseropenauthsessionasyncurl-redirecturl-options)。

返回：`Promise<WebBrowserResult>`

该 promise 的行为因平台而异。在 Android 上，如果成功打开浏览器，promise 会解析为 `{ type: 'opened' }`。在 iOS 上：

-   如果用户关闭了 Web 浏览器，Promise 解析为 `{ type: 'cancel' }`。
-   如果浏览器是通过 [`dismissBrowser`](./webbrowser.md#webbrowserdismissbrowser) 关闭的，Promise 解析为 `{ type: 'dismiss' }`。

### `WebBrowser.warmUpAsync(browserPackage)`

支持平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `browserPackage`(optional) | `string` | 要预热的浏览器包名。如果未设置，将预热首选浏览器。 |

  

该方法会为指定的包调用 [CustomTabsClient](https://developer.android.com/reference/android/support/customtabs/CustomTabsClient.html#warmup\(long\)) 的 `warmUp` 方法。

返回：`Promise<ServiceActionResult>`

一个兑现为 `WebBrowserWarmUpResult` 对象的 promise。

## 类型

### `AuthSessionOpenOptions`

支持平台：Android、iOS、Web。

如果没有可用的原生 AuthSession 实现（Android 上就是这种情况），浏览器 polyfill 中会使用从 [`WebBrowserOpenOptions`](./webbrowser.md#webbrowseropenoptions) 继承的参数。否则，浏览器参数会被忽略。

类型：[WebBrowserOpenOptions](./webbrowser.md#webbrowseropenoptions) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| preferEphemeralSession(optional) | `boolean` | 支持平台：iOS。决定会话是否应向浏览器请求私密认证会话。把它设为 `true`，表示请求浏览器在认证会话与用户的常规浏览器会话之间不共享 cookie 或其他浏览数据。该请求是否被接受取决于用户的默认浏览器。默认值：`false` |
| preferUniversalLinks(optional) | `boolean` | 支持平台：iOS。是否使用 HTTPS 通用链接回调而不是自定义 URL scheme 回调。当你的应用已为重定向 URL 主机配置了 Associated Domains 权限，并且希望在 iOS 17.4+ 上使用 HTTPS 回调时，把它设为 `true`。当为 `false`（默认值）时，会使用传统的 `callbackURLScheme` API，它无需任何权限配置即可工作。默认值：`false` |

### `WebBrowserAuthSessionResult`

支持平台：Android、iOS、Web。

字面量类型：`union`

可接受的值为：[WebBrowserRedirectResult](./webbrowser.md#webbrowserredirectresult) | [WebBrowserResult](./webbrowser.md#webbrowserresult)

### `WebBrowserCompleteAuthSessionOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| skipRedirectCheck(optional) | `boolean` | 尝试关闭窗口，而不检查认证重定向是否与缓存的 redirect URL 匹配。 |

### `WebBrowserCompleteAuthSessionResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| message | `string` | 关于结果的附加说明或原因。 |
| type | `'success' \| 'failed'` | 结果的类型。 |

### `WebBrowserCoolDownResult`

支持平台：Android、iOS、Web。

类型：`ServiceActionResult`

### `WebBrowserCustomTabsResults`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| browserPackages | `string[]` | `PackageManager` 认定的所有可处理 Custom Tabs 的包。空数组表示设备上没有支持的浏览器。 |
| defaultBrowserPackage(optional) | `string` | 用户选择的默认包名，如果没有这样的包则为 `null`。`null` 通常还意味着会提示用户从可用包中选择。 |
| preferredBrowserPackage(optional) | `string` | `CustomTabsClient` 首选的用于处理 Custom Tabs 的包。只要用户设为默认的浏览器同时存在于 `browserPackages` 和 `servicePackages` 列表中，它就会优先使用该浏览器。只有这类浏览器才被视为完全支持 Custom Tabs。当没有安装这样的浏览器，或默认浏览器不在 `servicePackages` 列表中时，它可能是 `null`。 |
| servicePackages | `string[]` | `PackageManager` 认定的所有可处理 Custom Tabs Service 的包。[`warmUpAsync`](./webbrowser.md#webbrowserwarmupasyncbrowserpackage)、[`mayInitWithUrlAsync`](./webbrowser.md#webbrowsermayinitwithurlasyncurl-browserpackage) 和 [`coolDownAsync`](./webbrowser.md#webbrowsercooldownasyncbrowserpackage) 都使用该服务。 |

### `WebBrowserMayInitWithUrlResult`

支持平台：Android、iOS、Web。

类型：`ServiceActionResult`

### `WebBrowserOpenOptions`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| browserPackage(optional) | `string` | 支持平台：Android。用于处理 Custom Tabs 的浏览器包名。可用包列表可通过 [`getCustomTabsSupportingBrowsers`](./webbrowser.md#webbrowsergetcustomtabssupportingbrowsersasync) 方法查询。 |
| controlsColor(optional) | `string` | 支持平台：iOS。SKSafariViewController 中控件的着色颜色。支持 React Native 的[颜色格式](https://reactnative.dev/docs/colors)。 |
| createTask(optional) | `boolean` | 支持平台：Android。一个布尔值，决定浏览器应在新任务中打开还是与你的应用在同一任务中打开。默认值：`true` |
| dismissButtonStyle(optional) | `'done' \| 'close' \| 'cancel'` | 支持平台：iOS。关闭按钮的样式。应为以下之一：`done`、`close` 或 `cancel`。 |
| enableBarCollapsing(optional) | `boolean` | 一个布尔值，决定用户滚动网站时工具栏是否应隐藏。 |
| enableDefaultShareMenuItem(optional) | `boolean` | 支持平台：Android。一个布尔值，决定是否应向菜单添加默认的分享项。 |
| presentationStyle(optional) | [WebBrowserPresentationStyle](./webbrowser.md#webbrowserpresentationstyle) | 支持平台：iOS。浏览器窗口的[呈现样式](https://developer.apple.com/documentation/uikit/uiviewcontroller/1621355-modalpresentationstyle)。默认值：`WebBrowser.WebBrowserPresentationStyle.OverFullScreen` |
| readerMode(optional) | `boolean` | 支持平台：iOS。一个布尔值，决定 Safari 在可用时是否应进入阅读器模式。 |
| secondaryToolbarColor(optional) | `string` | 支持平台：Android。次级工具栏的颜色。支持 React Native 的[颜色格式](https://reactnative.dev/docs/colors)。 |
| showInRecents(optional) | `boolean` | 支持平台：Android。一个布尔值，决定所浏览的网站是否应作为独立条目显示在 Android 的最近任务/多任务视图中。要求 `createTask` 为 `true`（默认值）。默认值：`false` |
| showTitle(optional) | `boolean` | 支持平台：Android。一个布尔值，决定浏览器是否应在工具栏上显示网站标题。 |
| toolbarColor(optional) | `string` | 工具栏的颜色。支持 React Native 的[颜色格式](https://reactnative.dev/docs/colors)。 |
| useProxyActivity(optional) | `boolean` | 支持平台：Android。一个布尔值，决定是否使用代理 activity 来启动浏览器。仅在 `createTask` 为 `true` 时可用，否则会被忽略。当为 `true` 时，浏览器会通过一个具有不同 task affinity 的透明代理 activity 启动。这可以防止应用进入后台时浏览器被销毁。当为 `true` 时，`showInRecents` 始终被视为 `true`。设为 `false` 可改用旧的直接启动行为。默认值：`true` |
| windowFeatures(optional) | string \| [WebBrowserWindowFeatures](./webbrowser.md#webbrowserwindowfeatures) | 支持平台：Web。与 `window.open()` 一起使用的特性。 |
| windowName(optional) | `string` | 支持平台：Web。要赋给弹出窗口的名称。 |

### `WebBrowserRedirectResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| type | `'success'` | 结果的类型。 |
| url | `string` | - |

### `WebBrowserResult`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| type | [WebBrowserResultType](./webbrowser.md#webbrowserresulttype) | 结果的类型。 |

### `WebBrowserWarmUpResult`

支持平台：Android、iOS、Web。

类型：`ServiceActionResult`

### `WebBrowserWindowFeatures`

支持平台：Android、iOS、Web。

类型：`Record<string, number | boolean | string>`

## 枚举

### `WebBrowserPresentationStyle`

支持平台：iOS。

一种浏览器呈现样式。它的值直接映射到 [`UIModalPresentationStyle`](https://developer.apple.com/documentation/uikit/uiviewcontroller/1621355-modalpresentationstyle)。

#### `AUTOMATIC`

支持平台：iOS。

`WebBrowserPresentationStyle.AUTOMATIC = "automatic"`

由系统选择的默认呈现样式。在更旧的 iOS 版本上，回退到 `WebBrowserPresentationStyle.FullScreen`。

#### `CURRENT_CONTEXT`

`WebBrowserPresentationStyle.CURRENT_CONTEXT = "currentContext"`

一种呈现样式，浏览器显示在应用内容之上。

#### `FORM_SHEET`

`WebBrowserPresentationStyle.FORM_SHEET = "formSheet"`

一种呈现样式，浏览器居中显示在屏幕上。

#### `FULL_SCREEN`

`WebBrowserPresentationStyle.FULL_SCREEN = "fullScreen"`

一种呈现样式，呈现的浏览器覆盖整个屏幕。

#### `OVER_CURRENT_CONTEXT`

`WebBrowserPresentationStyle.OVER_CURRENT_CONTEXT = "overCurrentContext"`

一种呈现样式，浏览器显示在应用内容之上。

#### `OVER_FULL_SCREEN`

`WebBrowserPresentationStyle.OVER_FULL_SCREEN = "overFullScreen"`

一种呈现样式，浏览器视图覆盖整个屏幕。

#### `PAGE_SHEET`

`WebBrowserPresentationStyle.PAGE_SHEET = "pageSheet"`

一种呈现样式，部分覆盖其下方的内容。

#### `POPOVER`

`WebBrowserPresentationStyle.POPOVER = "popover"`

一种呈现样式，浏览器显示在 popover 视图中。

### `WebBrowserResultType`

支持平台：Android、iOS、Web。

#### `CANCEL`

支持平台：iOS。

`WebBrowserResultType.CANCEL = "cancel"`

#### `DISMISS`

支持平台：iOS。

`WebBrowserResultType.DISMISS = "dismiss"`

#### `LOCKED`

`WebBrowserResultType.LOCKED = "locked"`

#### `OPENED`

支持平台：Android。

`WebBrowserResultType.OPENED = "opened"`

## 错误码

### `ERR_WEB_BROWSER_REDIRECT`

**仅 Web：** 窗口无法完成重定向请求，因为发起调用的窗口没有对其父窗口的引用。如果父窗口被重新加载，就可能发生这种情况。

### `ERR_WEB_BROWSER_BLOCKED`

**仅 Web：** 弹出窗口被浏览器阻止或打开失败。在移动端浏览器上，如果在用户输入触发之后等待过久才调用 `window.open()` 方法，就可能发生这种情况。

移动端浏览器这样做是为了防止恶意网站打开大量不需要的弹窗。

你的方法仍然可以在 async 函数中运行，但它之前不能有任何长时间运行的任务。你可以使用 hooks 在其它进程加载完成之前禁用用户输入。

### `ERR_WEB_BROWSER_CRYPTO`

**仅 Web：** 当前环境不支持加密。请确保你从安全源（localhost/https）运行。
