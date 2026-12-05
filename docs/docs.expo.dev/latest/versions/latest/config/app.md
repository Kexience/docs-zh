---
source_url: https://docs.expo.dev/versions/latest/config/app
source_hash: sha256:7331ca937069d241772976496c27209598c3f88304e476bff013134e11566783
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# app.json / app.config.js

Expo 应用配置中可用属性的参考。

下面列出的是可以在 **app.json** 或 **app.config.json** 的 `"expo"` 键下使用的属性。这些属性可以传给 **app.config.js** 或 **app.config.ts** 的顶层对象。

[使用 app config 进行配置](../../../workflow/configuration.md) —— 了解应用配置、各种 app config 文件之间的区别，以及如何动态使用它们。

## 属性

### `name`

类型：`string`

你的应用名称，它既会显示在 Expo Go 中，也会在你把应用作为独立应用安装后显示在桌面上。

#### 已有的 React Native 应用？

要修改应用名称，请在 Xcode 中编辑 'Display Name' 字段，并编辑 `android/app/src/main/res/values/strings.xml` 中的 `app_name` 字符串

### `description`

类型：`string`

关于你的应用是什么、为什么它很出色的一段简短描述。

### `slug`

类型：`string`

项目的 URL 友好名称，在你的账号内必须唯一。

### `owner`

类型：`string`

拥有该项目的 Expo 账号名称。这在团队协作开发同一个项目时很有用。如果没有提供，owner 默认为当前用户的用户名。

### `currentFullName`

类型：`string`

自动生成的 Expo 账号名称和 slug，用于展示目的。不应直接设置它。格式形如 `@username/slug`。未认证时，用户名为 `@anonymous`。对于已发布的项目，当项目在账号之间转移或被重命名时，这个值可能会变化。

### `originalFullName`

类型：`string`

自动生成的 Expo 账号名称和 slug，用于 Notifications 和 AuthSession 代理等服务。不应直接设置它。格式形如 `@username/slug`。未认证时，用户名为 `@anonymous`。对于已发布的项目，当项目在账号之间转移或被重命名时，这个值不会变化。

### `sdkVersion`

类型：`string`

用于运行项目的 Expo sdkVersion。它应该与 package.json 中指定的版本保持一致。

### `runtimeVersion`

类型之一：

-   `string`，匹配以下模式：`^[a-zA-Z\d][a-zA-Z\d._+()-]{0,254}$`
-   `string`，匹配以下模式：`^exposdk:((\d+\.\d+\.\d+)|(UNVERSIONED))$`
-   一个 `object`，具有以下属性：
    
    #### `policy`
    
    类型：`enum` • 路径：`runtimeVersion.policy`
    
    有效值：`nativeVersion`、`sdkVersion`、`appVersion`、`fingerprint`。
    

表示构建的原生代码与 OTA 更新之间兼容性的属性。

### `version`

类型：`string`

你的应用版本。除了这个字段，你还会用到 `ios.buildNumber` 和 `android.versionCode` —— 关于如何为你的应用设置版本号，请阅读[这里](https://docs.expo.dev/build-reference/app-versions.md)。在 iOS 上它对应 `CFBundleShortVersionString`，在 Android 上它对应 `versionName`。所需格式可以在[这里](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleshortversionstring)找到。

#### 已有的 React Native 应用？

要修改应用版本，请在 Xcode 中编辑 'Version' 字段，并编辑 `android/app/build.gradle` 中的 `versionName` 字符串

### `platforms`

类型：`array`

你的项目明确支持的平台。如果未指定，默认为 `["ios", "android"]`。如果安装了 `react-dom`，默认还会包含 `web`。

示例

`[ "ios", "android", "web" ]`

### `githubUrl`

类型：`string`

如果你想在 Github 上分享应用的源代码，请在这里填入代码仓库的 URL，它会被链接到你的 Expo 项目页面。

示例

`"https://github.com/expo/expo"`

### `orientation`

类型：`enum` • 以下之一：`default`, `portrait`, `landscape`

用 portrait 或 landscape 将应用锁定到特定方向。默认不锁定。有效值：`default`、`portrait`、`landscape`

### `userInterfaceStyle`

类型：`enum` • 以下之一：`light`, `dark`, `automatic`

用于强制应用始终使用浅色或深色界面外观（例如"深色模式"），或让它自动跟随系统偏好的配置。如果没有提供，默认为 `light`。要在 Android 上生效，需要在项目中安装 `expo-system-ui`。

### `backgroundColor`

类型：`string`

你的应用的背景色，位于所有 React 视图之后。它也被称为根视图背景色。要在 iOS 上生效，需要在项目中安装 `expo-system-ui`。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`。默认为白色：`'#ffffff'`

### `primaryColor`

类型：`string`

在 Android 上，它将决定应用在多任务界面中的颜色。目前在 iOS 上并未使用它，但将来可能用于其他用途。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

### `icon`

类型：`string`

用作应用图标的图片的本地路径或远程 URL。我们建议使用 1024x1024 的 png 文件。该图标会显示在桌面上以及 Expo Go 应用内。

#### 已有的 React Native 应用？

要修改应用图标，请编辑或替换 `ios/<PROJECT-NAME>/Assets.xcassets/AppIcon.appiconset`（建议使用 Xcode）和 `android/app/src/main/res/mipmap-<RESOLUTION>` 中的文件。请务必遵循各平台的指南（[iOS](https://developer.apple.com/design/human-interface-guidelines/ios/icons-and-images/app-icon/)、[Android 7.1 及更低版本](https://material.io/design/iconography/#icon-treatments) 以及 [Android 8+](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)），并在每个现存的尺寸中提供新的图标。

### `androidStatusBar`

类型：`object`

Android 上状态栏的配置。更多细节请前往[配置 StatusBar](https://docs.expo.dev/develop/user-interface/system-bars.md)。已废弃：请改用 `expo-status-bar` 插件的配置

#### `barStyle`

类型：`enum` • 以下之一：`light-content`, `dark-content` • 路径：`androidStatusBar.barStyle`

把状态栏图标配置为浅色或深色。有效值：`light-content`、`dark-content`。默认为 `dark-content`

#### `backgroundColor`

类型：`string` • 路径：`androidStatusBar.backgroundColor`

指定状态栏的背景色。对于 `dark-content` 栏样式，默认为 `#00000000`（透明）；对于 `light-content` 栏样式，默认为 `#00000088`（半透明黑色）。

6 个字符长的十六进制颜色字符串 `'#RRGGBB'`，例如表示黑色的 `'#000000'`。或 8 个字符长的十六进制颜色字符串 `'#RRGGBBAA'`，例如表示半透明黑色的 `'#00000088'`。

#### `hidden`

类型：`boolean` • 路径：`androidStatusBar.hidden`

指示系统状态栏是否可见。默认为 `false`

#### `translucent`

类型：`boolean` • 路径：`androidStatusBar.translucent`

当为 false 时，系统状态栏会把应用内容向下推（类似于 `position: relative`）。当为 true 时，状态栏浮在应用内容之上（类似于 `position: absolute`）。默认值为 `true`，以匹配 iOS 状态栏的行为（iOS 状态栏只能浮在内容之上）。显式将该属性设置为 `true` 会向 `styles.xml` 添加 `android:windowTranslucentStatus`，并且在 Android 上使用设置为 `resize` 的 `softwareKeyboardLayoutMode` 时，可能导致意外的键盘行为。这种情况下你将不得不使用 `KeyboardAvoidingView` 来管理键盘布局。

### `developmentClient`

类型：`object`

专门适用于在开发客户端中运行此应用的设置

#### `silentLaunch`

类型：`boolean` • 路径：`developmentClient.silentLaunch`

如果为 true，应用会在开发客户端中启动，不显示额外的对话框或进度指示器，就像在独立应用中一样。

### `scheme`

类型之一：

-   `string`，匹配以下模式：`^[a-z][a-z0-9+.-]*$`
`{ "type": "array", "items": { "type": "string", "pattern": "^[a-z][a-z0-9+.-]*$" } }`

用于链接到应用的 URL scheme。例如，如果把它设置为 `'demo'`，那么点击 demo:// 开头的 URL 就会打开你的应用。这是构建时的配置，在 Expo Go 中没有效果。

以**小写**字母开头、后跟**小写**字母、数字、"+"、"." 或 "-" 的任意组合的字符串

#### 已有的 React Native 应用？

要修改应用的 scheme，请替换 `Info.plist` 和 `AndroidManifest.xml` 中所有旧 scheme 的出现位置

### `extra`

类型：`object`

你想传给应用体验的任意额外字段。这些值可以通过 `Constants.expoConfig.extra` 访问（[了解更多](../sdk/constants.md#nativeconstants)）

### `updates`

类型：`object`

expo-updates 库的配置

#### `enabled`

类型：`boolean` • 路径：`updates.enabled`

更新系统是否会运行。默认为 true。如果设置为 false，构建将只使用构建时打包的代码和资源。

#### `checkAutomatically`

类型：`enum` • 以下之一：`ON_ERROR_RECOVERY`, `ON_LOAD`, `WIFI_ONLY`, `NEVER` • 路径：`updates.checkAutomatically`

默认情况下，expo-updates 会在每次加载应用时检查更新。将其设置为 `ON_ERROR_RECOVERY` 可以在除从错误中恢复之外的情况下禁用自动检查。将其设置为 `NEVER` 可以禁用自动检查。有效值：`ON_LOAD`（默认值）、`ON_ERROR_RECOVERY`、`WIFI_ONLY`、`NEVER`

#### `useEmbeddedUpdate`

类型：`boolean` • 路径：`updates.useEmbeddedUpdate`

是否加载内嵌更新。默认为 true。如果设置为 false，启动时会去获取一个更新。设置为 false 时，请确保 `checkAutomatically` 被设置为 `ON_LOAD`，且 `fallbackToCacheTimeout` 足够长，以便初始的远程更新能够下载完成。不应在生产环境中使用。

#### `fallbackToCacheTimeout`

类型：`number` • 路径：`updates.fallbackToCacheTimeout`

启动时，在回退到设备上已有的最近一次更新之前，等待应用检查并获取新更新的时长（单位：毫秒）。默认为 0。必须在 0 到 300000（5 分钟）之间。如果启动时的更新检查耗时超过该值，检查期间下载到的任何更新都会在下次启动应用时应用。

#### `url`

类型：`string` • 路径：`updates.url`

expo-updates 从中获取更新清单的 URL

#### `codeSigningCertificate`

类型：`string` • 路径：`updates.codeSigningCertificate`

用于验证经代码签名的更新的 PEM 格式 X.509 证书的本地路径。提供该值后，expo-updates 下载的所有更新都必须签名。

#### `codeSigningMetadata`

类型：`object` • 路径：`updates.codeSigningMetadata`

`codeSigningCertificate` 的元数据

##### `alg`

类型：`enum` • 以下之一：`rsa-v1_5-sha256` • 路径：`updates.codeSigningMetadata.alg`

用于生成清单代码签名签名的算法。有效值：`rsa-v1_5-sha256`

##### `keyid`

类型：`string` • 路径：`updates.codeSigningMetadata.keyid`

证书中密钥的标识符。用于在签名或验证签名时指示签名机制。

#### `requestHeaders`

类型：`object` • 路径：`updates.requestHeaders`

`expo-updates` 在获取清单或资源时发起的 HTTP 请求中附带的额外 HTTP 头。这些头可以覆盖预设的头。

#### `assetPatternsToBeBundled`

类型：`array` • 路径：`updates.assetPatternsToBeBundled`

指定哪些文件应包含在更新中的 glob 模式数组。glob 模式相对于项目根目录。值为 `['**']` 时会匹配项目根目录下的所有资源文件。未提供时，所有资源文件都会被包含。示例：如果值为 `['app/images/**/*.png', 'app/fonts/**/*.woff']`，则 `app/images` 所有子目录中的 `.png` 文件以及 `app/fonts` 所有子目录中的 `.woff` 文件都会被包含在更新中。

#### `disableAntiBrickingMeasures`

类型：`boolean` • 路径：`updates.disableAntiBrickingMeasures`

是否禁用内置的 expo-updates 防变砖措施。默认为 false。如果设置为 true，将允许通过 JS API 覆盖某些配置选项，如果不谨慎处理，这有可能让应用处于变砖状态。不应在生产环境中使用。

#### `useNativeDebug`

类型：`boolean` • 路径：`updates.useNativeDebug`

在启用更新的情况下调试原生代码。默认为 false。如果设置为 true，EX_UPDATES_NATIVE_DEBUG 环境变量会被写入 Podfile.properties.json 和 gradle.properties。这会导致 Xcode 和 Android Studio 的调试构建在启用 expo-updates、禁用 JS 调试（通过开发客户端或打包器）的情况下构建。不应在生产环境中使用。

#### `enableBsdiffPatchSupport`

类型：`boolean` • 路径：`updates.enableBsdiffPatchSupport`

是否启用使用 bsdiff 下载并应用 bundle diff 的支持。默认为 true。

#### `excludeFromBackup`

类型：`boolean` • 路径：`updates.excludeFromBackup`

仅限 iOS。是否将 expo-updates 目录排除在设备备份（iCloud）之外。默认为 false。设置为 true 时，下载的更新不会包含在备份中，对于更新体积较大的应用，这可以显著缩小备份体积。恢复时，设备没有缓存的更新，会运行内嵌更新，直到再次下载到最新更新。

#### `maxUpdatesToKeep`

类型：`integer` • 路径：`updates.maxUpdatesToKeep`

要保留的更新数量，包括当前正在运行的那一个。例如 3 表示保留正在运行的更新以及最多两个更早的更新。匹配清单过滤器的更新优先，其中最新的更新优先保留。默认为 2。该值控制除正在运行的更新之外还要保留多少个更早的更新。清理时会跳过其他 scope 的更新以及提交时间等于或晚于正在运行更新的更新，因此缓存中可能包含比该值更多的更新。

### `locales`

类型：`object`

为系统对话框提示（例如权限弹窗）提供按语言区域划分的值，并创建 Localizable.strings 文件来本地化（例如）推送通知。平台特定的语言区域字符串应嵌套在 `ios` 和 `android` 键下。

#### 已有的 React Native 应用？

要在 iOS 应用中添加或修改语言和本地化信息，你需要使用 Xcode。

### `plugins`

类型：`array`

为项目添加额外功能的 config plugin。[了解更多](https://docs.expo.dev/config-plugins/introduction.md)。

#### 已有的 React Native 应用？

添加修改的插件只能配合[预构建（prebuilding）](https://expo.fyi/prebuilding)和托管的 EAS Build 使用

### `buildCacheProvider`

类型：`undefined`

启用从远程下载缓存的构建。

### `ios`

类型：`object`

iOS 平台特定的配置。

#### `appleTeamId`

类型：`string` • 路径：`ios.appleTeamId`

用于所有原生 target 的 Apple 开发团队 ID。你可以在 [Apple Developer Portal](https://developer.apple.com/help/account/manage-your-team/locate-your-team-id/) 中找到你的团队 ID。

#### `publishManifestPath`

类型：`string` • 路径：`ios.publishManifestPath`

iOS 版本应用的清单会在发布时写入该路径。

#### `publishBundlePath`

类型：`string` • 路径：`ios.publishBundlePath`

iOS 版本应用的 bundle 会在发布时写入该路径。

#### `bundleIdentifier`

类型：`string` • 路径：`ios.bundleIdentifier`

iOS 独立应用的 bundle identifier。它由你自行编造，但必须在 App Store 上唯一。参见[这个 StackOverflow 问题](http://stackoverflow.com/questions/11347470/what-does-bundle-identifier-mean-in-the-ios-project)。

iOS bundle identifier 表示应用的唯一名称。例如 `host.exp.expo`，其中 `exp.host` 是我们的域名，`expo` 是我们的应用名。

#### 已有的 React Native 应用？

在 `info.plist` 的 `CFBundleIdentifier` 下设置该值

#### `buildNumber`

类型：`string` • 路径：`ios.buildNumber`

iOS 独立应用的构建号。对应 `CFBundleVersion`，并且必须符合 Apple [规定的格式](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleversion)。（注意：Transporter 会从 `expo.version` 而不是 `expo.ios.buildNumber` 中取值作为 `Version Number`。）

#### 已有的 React Native 应用？

在 `info.plist` 的 `CFBundleVersion` 下设置该值

#### `deploymentTarget`

类型：`string` • 路径：`ios.deploymentTarget`

设置 iOS 部署目标（最低 iOS 版本）。该值的格式应为 `MAJOR.MINOR`（例如 `"18.6"`），或只写主版本号（例如 `"26"`）。它设置你的应用支持的最低 iOS 版本。

#### 已有的 React Native 应用？

在 Xcode 项目的构建设置中，于 `IPHONEOS_DEPLOYMENT_TARGET` 下设置该值

#### `backgroundColor`

类型：`string` • 路径：`ios.backgroundColor`

iOS 应用的背景色，位于所有 React 视图之后。如果存在，会覆盖顶层的 `backgroundColor` 键。要在 iOS 上生效，需要在项目中安装 `expo-system-ui`。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

#### `scheme`

类型之一：

-   `string`，匹配以下模式：`^[a-z][a-z0-9+.-]*$`
`{ "type": "array", "items": { "type": "string", "pattern": "^[a-z][a-z0-9+.-]*$" } }`

用于链接到 iOS 应用的 URL scheme。添加到此字段的 scheme 会与配置顶层的 `scheme` 键中的 scheme 合并。

以**小写**字母开头、后跟**小写**字母、数字、"+"、"." 或 "-" 的任意组合的字符串

#### 已有的 React Native 应用？

要修改应用的 scheme，请替换 `Info.plist` 和 `AndroidManifest.xml` 中所有旧 scheme 的出现位置

#### `icon`

类型之一：

-   `string`，匹配以下模式：`\.icon$`
-   `string`
-   一个 `object`，具有以下属性：
    
    ##### `light`
    
    类型：`string` • 路径：`ios.icon.light`
    
    浅色图标。当既不使用深色图标也不使用色调图标，或未提供它们时，会显示该图标。
    
    ##### `dark`
    
    类型：`string` • 路径：`ios.icon.dark`
    
    深色图标。当用户的系统外观为深色时，应用会显示该图标。更多信息请参见 Apple 的 [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/app-icons#iOS-iPadOS)。
    
    ##### `tinted`
    
    类型：`string` • 路径：`ios.icon.tinted`
    
    色调图标。当用户的系统外观为色调模式时，应用会显示该图标。更多信息请参见 Apple 的 [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/app-icons#iOS-iPadOS)。
    

用作 iOS 上应用图标的图片的本地路径或远程 URL。或者，也可以提供指定各种系统外观（例如深色、色调）下不同图标的对象。你还可以提供一个 .icon 目录的路径。如果指定了，它会覆盖顶层的 `icon` 键。请使用遵循 Apple 图标界面指南（包括色彩配置和透明度）的 1024x1024 图标。

Expo 会生成其他所需的尺寸。该图标会显示在桌面上以及 Expo Go 应用内。

#### `appStoreUrl`

类型：`string` • 路径：`ios.appStoreUrl`

你的应用在 Apple App Store 上的 URL（如果你已在上面发布）。如果你的应用是公开的，它会用于从 Expo 项目页面链接到你的商店页面。

示例

`"https://apps.apple.com/us/app/expo-client/id982107779"`

#### `bitcode`

类型：`undefined` • 路径：`ios.bitcode`

在原生构建中启用 iOS Bitcode 优化。接受一个 iOS 构建配置的名称，以便为单个配置启用并为其他所有配置禁用，例如 Debug、Release。在 Expo Go 中不可用。默认为 `undefined`，即使用模板预定义的设置。

#### `config`

类型：`object` • 路径：`ios.config`

注意：该属性键不会包含在生产清单中，求值结果为 `undefined`。它只在构建过程中内部使用，因为它包含一些开发者希望保密的 API 密钥。

##### `usesNonExemptEncryption`

类型：`boolean` • 路径：`ios.config.usesNonExemptEncryption`

将独立 ipa 的 Info.plist 中的 `ITSAppUsesNonExemptEncryption` 设置为给定的布尔值。

##### `googleMapsApiKey`

类型：`string` • 路径：`ios.config.googleMapsApiKey`

你的独立应用使用的 [Google Maps iOS SDK](https://developers.google.com/maps/documentation/ios-sdk/start) 密钥。

#### `googleServicesFile`

类型：`string` • 路径：`ios.googleServicesFile`

[Firebase 配置文件](https://support.google.com/firebase/answer/7015592) 用于配置 Firebase 的 `GoogleService-Info.plist` 文件的位置。

#### `supportsTablet`

类型：`boolean` • 路径：`ios.supportsTablet`

你的独立 iOS 应用是否支持平板屏幕尺寸。默认为 `false`。

#### 已有的 React Native 应用？

在 `info.plist` 的 `UISupportedInterfaceOrientations~ipad` 下设置该值

#### `isTabletOnly`

类型：`boolean` • 路径：`ios.isTabletOnly`

如果为 true，表示你的独立 iOS 应用不支持手机，只支持平板。

#### 已有的 React Native 应用？

在 `info.plist` 的 `UISupportedInterfaceOrientations` 下设置该值

#### `requireFullScreen`

类型：`boolean` • 路径：`ios.requireFullScreen`

如果为 true，表示你的独立 iOS 应用在 iPad 上不支持 Slide Over 和 Split View。默认为 `false`

#### 已有的 React Native 应用？

使用 Xcode 设置 `UIRequiresFullScreen`

#### `userInterfaceStyle`

类型：`enum` • 以下之一：`light`, `dark`, `automatic` • 路径：`ios.userInterfaceStyle`

用于强制应用始终使用浅色或深色界面外观（例如"深色模式"），或让它自动跟随系统偏好的配置。如果没有提供，默认为 `light`。

#### `infoPlist`

类型：`object` • 路径：`ios.infoPlist`

要添加到独立应用原生 Info.plist 中的任意配置字典。会在所有其他 Expo 特定配置之前应用。不会做其他校验，因此请自行承担被 App Store 拒绝的风险。

#### `entitlements`

类型：`object` • 路径：`ios.entitlements`

要添加到独立应用原生 \*.entitlements（plist）中的任意配置字典。会在所有其他 Expo 特定配置之前应用。不会做其他校验，因此请自行承担被 App Store 拒绝的风险。

#### `privacyManifests`

类型：`object` • 路径：`ios.privacyManifests`

要添加到应用原生 PrivacyInfo.xcprivacy 文件中的隐私清单定义字典。[了解更多](https://developer.apple.com/documentation/bundleresources/privacy_manifest_files)

##### `NSPrivacyAccessedAPITypes`

类型：`array` • 路径：`ios.privacyManifests.NSPrivacyAccessedAPITypes`

你的应用使用受限 API 类别的必需原因列表。[了解更多](https://developer.apple.com/documentation/bundleresources/privacy_manifest_files/describing_use_of_required_reason_api)

##### `NSPrivacyAccessedAPIType`

类型：`string` • 路径：`ios.privacyManifests.NSPrivacyAccessedAPITypes.NSPrivacyAccessedAPIType`

一个字符串，用于标识你的应用使用的必需原因 API 类别

##### `NSPrivacyAccessedAPITypeReasons`

类型：`array` • 路径：`ios.privacyManifests.NSPrivacyAccessedAPITypes.NSPrivacyAccessedAPITypeReasons`

某个特定类别的原因列表。

##### `NSPrivacyTrackingDomains`

类型：`array` • 路径：`ios.privacyManifests.NSPrivacyTrackingDomains`

你的应用用于跟踪的域名列表。

##### `NSPrivacyTracking`

类型：`boolean` • 路径：`ios.privacyManifests.NSPrivacyTracking`

一个布尔值，指示你的应用或第三方 SDK 是否将数据用于跟踪。

##### `NSPrivacyCollectedDataTypes`

类型：`array` • 路径：`ios.privacyManifests.NSPrivacyCollectedDataTypes`

你的应用收集的数据类型列表。

##### `NSPrivacyCollectedDataType`

类型：`string` • 路径：`ios.privacyManifests.NSPrivacyCollectedDataTypes.NSPrivacyCollectedDataType`

##### `NSPrivacyCollectedDataTypeLinked`

类型：`boolean` • 路径：`ios.privacyManifests.NSPrivacyCollectedDataTypes.NSPrivacyCollectedDataTypeLinked`

##### `NSPrivacyCollectedDataTypeTracking`

类型：`boolean` • 路径：`ios.privacyManifests.NSPrivacyCollectedDataTypes.NSPrivacyCollectedDataTypeTracking`

##### `NSPrivacyCollectedDataTypePurposes`

类型：`array` • 路径：`ios.privacyManifests.NSPrivacyCollectedDataTypes.NSPrivacyCollectedDataTypePurposes`

#### `associatedDomains`

类型：`array` • 路径：`ios.associatedDomains`

包含独立应用 Associated Domains 的数组。[了解更多](https://developer.apple.com/documentation/safariservices/supporting_associated_domains)。

条目必须遵循 `applinks:<fully qualified domain>[:port number]` 格式。[了解更多](https://developer.apple.com/documentation/safariservices/supporting_associated_domains)。

#### 已有的 React Native 应用？

使用 EAS 构建，或用 Xcode 手动启用该能力。[了解更多](https://developer.apple.com/documentation/safariservices/supporting_associated_domains)。

#### `usesIcloudStorage`

类型：`boolean` • 路径：`ios.usesIcloudStorage`

一个布尔值，指示应用是否将 iCloud Storage 用于 `DocumentPicker`。详情请参见 `DocumentPicker` 文档。

#### 已有的 React Native 应用？

使用 Xcode 或 ios.entitlements 来配置。

#### `usesAppleSignIn`

类型：`boolean` • 路径：`ios.usesAppleSignIn`

一个布尔值，指示应用是否使用 Apple 登录。详情请参见 `AppleAuthentication` 文档。

#### `usesBroadcastPushNotifications`

类型：`boolean` • 路径：`ios.usesBroadcastPushNotifications`

一个布尔值，指示应用是否使用 Push Notifications 能力的 Push Notifications Broadcast 选项。如果为 true，EAS CLI 会在同步能力时使用该值。如果不使用 EAS CLI，除非有其他工具操作它，否则该配置不会产生任何效果，这种情况下请在 Apple Developer Portal 上手动启用该能力。

#### `accessesContactNotes`

类型：`boolean` • 路径：`ios.accessesContactNotes`

一个布尔值，指示应用是否可以访问联系人的备注。你必须先[获得 Apple 的许可](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_contacts_notes)，才能带着该能力提交应用审核。

#### `runtimeVersion`

类型之一：

-   `string`，匹配以下模式：`^[a-zA-Z\d][a-zA-Z\d._+()-]{0,254}$`
-   `string`，匹配以下模式：`^exposdk:((\d+\.\d+\.\d+)|(UNVERSIONED))$`
-   一个 `object`，具有以下属性：
    
    ##### `policy`
    
    类型：`enum` • 路径：`ios.runtimeVersion.policy`
    
    有效值：`nativeVersion`、`sdkVersion`、`appVersion`、`fingerprint`。
    

表示 iOS 构建的原生代码与 iOS 平台 OTA 更新之间兼容性的属性。如果提供，它会覆盖 iOS 上顶层 `runtimeVersion` 键的值。

#### `version`

类型：`string` • 路径：`ios.version`

你的 iOS 应用版本。优先于根级的 `version` 字段。除了这个字段，你还会用到 `ios.buildNumber` —— 关于如何为你的应用设置版本号，请阅读[这里](https://docs.expo.dev/build-reference/app-versions.md)。它对应 `CFBundleShortVersionString`。所需格式可以在[这里](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleshortversionstring)找到。

#### 已有的 React Native 应用？

要修改应用版本，请在 Xcode 中编辑 'Version' 字段

### `android`

类型：`object`

Android 平台特定的配置。

#### `publishManifestPath`

类型：`string` • 路径：`android.publishManifestPath`

Android 版本应用的清单会在发布时写入该路径。

#### `publishBundlePath`

类型：`string` • 路径：`android.publishBundlePath`

Android 版本应用的 bundle 会在发布时写入该路径。

#### `package`

类型：`string` • 路径：`android.package`

Android 独立应用的包名。它由你自行编造，但必须在 Play Store 上唯一。参见[这个 StackOverflow 问题](http://stackoverflow.com/questions/6273892/android-package-name-convention)。

反向 DNS 记法表示应用的唯一名称。有效的 Android Application ID。例如 `com.example.app`，其中 `com.example` 是我们的域名，`app` 是我们的应用。名称只能包含大小写字母（a-z、A-Z）、数字（0-9）和下划线（_），并用句点（.）分隔。名称的每一段都应以小写字母开头。

#### 已有的 React Native 应用？

它在 `android/app/build.gradle` 中设置为 `applicationId`，同时也在 `AndroidManifest.xml` 文件中（多处）设置。

#### `versionCode`

类型：`integer` • 路径：`android.versionCode`

Google Play 要求的版本号。每次发布递增 1。必须是正整数。[了解更多](https://developer.android.com/studio/publish/versioning.html)

#### 已有的 React Native 应用？

它在 `android/app/build.gradle` 中设置为 `versionCode`

#### `backgroundColor`

类型：`string` • 路径：`android.backgroundColor`

Android 应用的背景色，位于所有 React 视图之后。如果存在，会覆盖顶层的 `backgroundColor` 键。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

#### 已有的 React Native 应用？

它在 `android/app/src/main/AndroidManifest.xml` 的 `android:windowBackground` 下设置

#### `userInterfaceStyle`

类型：`enum` • 以下之一：`light`, `dark`, `automatic` • 路径：`android.userInterfaceStyle`

用于强制应用始终使用浅色或深色界面外观（例如"深色模式"），或让它自动跟随系统偏好的配置。如果没有提供，默认为 `light`。要在 Android 上生效，需要在项目中安装 `expo-system-ui`。

#### `scheme`

类型之一：

-   `string`，匹配以下模式：`^[a-z][a-z0-9+.-]*$`
`{ "type": "array", "items": { "type": "string", "pattern": "^[a-z][a-z0-9+.-]*$" } }`

用于链接到 Android 应用的 URL scheme。添加到此字段的 scheme 会与配置顶层的 `scheme` 键中的 scheme 合并。

以**小写**字母开头、后跟**小写**字母、数字、"+"、"." 或 "-" 的任意组合的字符串

#### 已有的 React Native 应用？

要修改应用的 scheme，请替换 `Info.plist` 和 `AndroidManifest.xml` 中所有旧 scheme 的出现位置

#### `icon`

类型：`string` • 路径：`android.icon`

用作 Android 上应用图标的图片的本地路径或远程 URL。如果指定了，它会覆盖顶层的 `icon` 键。我们建议使用 1024x1024 的 png 文件（针对 Google Play Store 建议使用透明背景）。该图标会显示在桌面上以及 Expo Go 应用内。

#### `adaptiveIcon`

类型：`object` • 路径：`android.adaptiveIcon`

Android 上自适应启动图标的设置。[了解更多](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)

##### `foregroundImage`

类型：`string` • 路径：`android.adaptiveIcon.foregroundImage`

用作 Android 上应用图标的图片的本地路径或远程 URL。如果指定了，它会覆盖顶层的 `icon` 和 `android.icon` 键。应遵循[指定的指南](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)。该图标会显示在桌面上。

##### `monochromeImage`

类型：`string` • 路径：`android.adaptiveIcon.monochromeImage`

表示 Android 13+ 单色图标的图片的本地路径或远程 URL。应遵循[指定的指南](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)。当用户在运行 Android 13+ 的设备上于系统设置中启用"Themed icons"时，该图标会显示在桌面上。

##### `backgroundImage`

类型：`string` • 路径：`android.adaptiveIcon.backgroundImage`

用于 Android 上应用自适应图标背景图片的本地路径或远程 URL。如果指定了，它会覆盖 `backgroundColor` 键。尺寸必须与 `foregroundImage` 相同，且在未指定 `foregroundImage` 时不起作用。应遵循[指定的指南](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)。

##### `backgroundColor`

类型：`string` • 路径：`android.adaptiveIcon.backgroundColor`

用作 Android 上应用自适应图标背景的颜色。默认为白色 `#FFFFFF`。在未指定 `foregroundImage` 时不起作用。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

#### `playStoreUrl`

类型：`string` • 路径：`android.playStoreUrl`

你的应用在 Google Play Store 上的 URL（如果你已在上面发布）。如果你的应用是公开的，它会用于从 Expo 项目页面链接到你的商店页面。

示例

`"https://play.google.com/store/apps/details?id=host.exp.exponent"`

#### `permissions`

类型：`array` • 路径：`android.permissions`

预构建时要添加到应用 `AndroidManifest.xml` 中的权限列表。例如：`['android.permission.SCHEDULE_EXACT_ALARM']`

#### 已有的 React Native 应用？

要修改应用请求的权限，请直接编辑 `AndroidManifest.xml`。要阻止应用请求某些权限（这些权限可能通过已安装的原生包自动添加），请将这些权限添加到 `AndroidManifest.xml` 中，并附上 `tools:node="remove"` 标签。

#### `blockedPermissions`

类型：`array` • 路径：`android.blockedPermissions`

要在最终的 `AndroidManifest.xml` 中屏蔽的权限列表。这对于移除原生包的 `AndroidManifest.xml` 文件（会被合并进最终清单）所添加的权限很有用。内部该功能使用 `tools:node="remove"` XML 属性来移除权限。在 Expo Go 中不可用。

#### `googleServicesFile`

类型：`string` • 路径：`android.googleServicesFile`

[Firebase 配置文件](https://support.google.com/firebase/answer/7015592) 用于配置 Firebase 的 `google-services.json` 文件的位置。包含该键会自动在你的独立应用中启用 FCM。

#### 已有的 React Native 应用？

直接在该路径添加或编辑文件：`android/app/google-services.json`

#### `config`

类型：`object` • 路径：`android.config`

注意：该属性键不会包含在生产清单中，求值结果为 `undefined`。它只在构建过程中内部使用，因为它包含一些开发者希望保密的 API 密钥。

##### `googleMaps`

类型：`object` • 路径：`android.config.googleMaps`

你的独立应用使用的 [Google Maps Android SDK](https://developers.google.com/maps/documentation/android-api/signup) 配置。

##### `apiKey`

类型：`string` • 路径：`android.config.googleMaps.apiKey`

你的 Google Maps Android SDK API 密钥

#### `intentFilters`

类型：`array` • 路径：`android.intentFilters`

在 Android 清单中设置自定义 intent filter 数组的配置。[了解更多](https://developer.android.com/guide/components/intents-filters)

#### 已有的 React Native 应用？

它直接在 `AndroidManifest.xml` 中设置。[了解更多。](https://developer.android.com/guide/components/intents-filters)

示例

`[ { "autoVerify": true, "action": "VIEW", "data": { "scheme": "https", "host": "*.example.com" }, "category": [ "BROWSABLE", "DEFAULT" ] } ]`

##### `autoVerify`

类型：`boolean` • 路径：`android.intentFilters.autoVerify`

你也可以使用 intent filter 将应用设置为链接的默认处理程序（不向用户显示带选项的对话框）。要做到这一点，使用 `true`，然后配置你的服务器提供一个 JSON 文件，以验证你拥有该域名。[了解更多](https://developer.android.com/training/app-links)

##### `action`

类型：`string` • 路径：`android.intentFilters.action`

##### `data`

类型：`undefined` • 路径：`android.intentFilters.data`

##### `category`

类型：`undefined` • 路径：`android.intentFilters.category`

#### `allowBackup`

类型：`boolean` • 路径：`android.allowBackup`

允许你的用户的应用数据自动备份到他们的 Google Drive。如果设置为 false，应用将永远不会执行备份或恢复（如果你的应用涉及敏感信息，这会很有用）。默认使用 Android 的默认值，即 `true`。

#### `softwareKeyboardLayoutMode`

类型：`enum` • 以下之一：`resize`, `pan` • 路径：`android.softwareKeyboardLayoutMode`

决定软键盘如何影响应用的布局。它映射到 `android:windowSoftInputMode` 属性。默认为 `resize`。有效值：`resize`、`pan`。

#### `runtimeVersion`

类型之一：

-   `string`，匹配以下模式：`^[a-zA-Z\d][a-zA-Z\d._+()-]{0,254}$`
-   `string`，匹配以下模式：`^exposdk:((\d+\.\d+\.\d+)|(UNVERSIONED))$`
-   一个 `object`，具有以下属性：
    
    ##### `policy`
    
    类型：`enum` • 路径：`android.runtimeVersion.policy`
    
    有效值：`nativeVersion`、`sdkVersion`、`appVersion`、`fingerprint`。
    

表示 Android 构建的原生代码与 Android 平台 OTA 更新之间兼容性的属性。如果提供，它会覆盖 Android 上顶层 `runtimeVersion` 键的值。

#### `version`

类型：`string` • 路径：`android.version`

你的 android 应用版本。优先于根级的 `version` 字段。除了这个字段，你还会用到 `android.versionCode` —— 关于如何为你的应用设置版本号，请阅读[这里](https://docs.expo.dev/build-reference/app-versions.md)。它对应 `versionName`。所需格式可以在[这里](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleshortversionstring)找到。

#### 已有的 React Native 应用？

要修改应用版本，请编辑 `android/app/build.gradle` 中的 `versionName` 字符串

#### `predictiveBackGestureEnabled`

类型：`boolean` • 路径：`android.predictiveBackGestureEnabled`

让你的应用可以在 Android 13（API 级别 33）及更高版本上使用[预测性返回手势](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)。默认为 false。

#### 已有的 React Native 应用？

要修改该设置，请更新 `AndroidManifest.xml` 中的 `android:enableOnBackInvokedCallback` 值。

### `web`

类型：`object`

web 平台特定的配置。

#### `output`

类型：`enum` • 以下之一：`single`, `static`, `server` • 路径：`web.output`

设置 web 应用在 `expo start` 和 `expo export` 下的导出方式。`static` 会为 `app/` 目录中的每个路由静态渲染 HTML 文件，仅适用于 Expo Router 应用。`single` 会输出单页应用（SPA），输出文件夹中只有一个 `index.html`，没有可被静态索引的 HTML。`server` 会在每次请求时渲染 HTML 页面并支持 API 路由，需要部署到服务器。默认为 `single`。

#### `favicon`

类型：`string` • 路径：`web.favicon`

用作应用 favicon 的图片的相对路径。

#### `name`

类型：`string` • 路径：`web.name`

定义文档标题，默认为外层的 name

#### `shortName`

类型：`string` • 路径：`web.shortName`

应用名称的简短版本，不超过 12 个字符。用于应用启动器和新标签页。映射到 PWA manifest.json 中的 `short_name`。默认为 `name` 属性。

最长 12 个字符

#### `lang`

类型：`string` • 路径：`web.lang`

指定 name 和 short_name 成员值的主要语言。该值是一个包含单个语言标签的字符串。

#### `scope`

类型：`string` • 路径：`web.scope`

定义该网站上下文的导航范围。它限制了在应用清单时可以看到哪些网页。如果用户导航到范围之外，就会回到浏览器标签页/窗口中的普通网页。如果 scope 是相对 URL，则基础 URL 为清单的 URL。

#### `themeColor`

类型：`string` • 路径：`web.themeColor`

定义 Android 工具栏的颜色，可能会反映在任务切换器中的应用预览中。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

#### `description`

类型：`string` • 路径：`web.description`

提供关于所固定的网站做什么的一般描述。

#### `dir`

类型：`enum` • 以下之一：`auto`, `ltr`, `rtl` • 路径：`web.dir`

指定 name、short_name 和 description 成员的主要文本方向。它与 lang 成员一起，有助于正确显示从右到左的语言。

#### `display`

类型：`enum` • 以下之一：`fullscreen`, `standalone`, `minimal-ui`, `browser` • 路径：`web.display`

定义开发者首选的网站显示模式。

#### `startUrl`

类型：`string` • 路径：`web.startUrl`

用户启动应用（例如添加到桌面时）时加载的 URL，通常是索引页。注意：它必须是相对 URL，相对于清单 URL。

#### `orientation`

类型：`enum` • 以下之一：`any`, `natural`, `landscape`, `landscape-primary`, `landscape-secondary`, `portrait`, `portrait-primary`, `portrait-secondary` • 路径：`web.orientation`

定义网站所有顶层浏览上下文的默认方向。

#### `backgroundColor`

类型：`string` • 路径：`web.backgroundColor`

定义网站的预期“背景色”。该值重复了网站的 CSS 中已有的内容，但当清单比样式表更早可用时，浏览器可以用它来绘制快捷方式的背景色。这可以在启动 web 应用和加载网站内容之间创造平滑的过渡。

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

#### `barStyle`

类型：`enum` • 以下之一：`default`, `black`, `black-translucent` • 路径：`web.barStyle`

如果 content 设置为 default，状态栏显示正常。如果设置为 black，状态栏背景为黑色。如果设置为 black-translucent，状态栏为黑色且半透明。如果设置为 default 或 black，web 内容显示在状态栏下方。如果设置为 black-translucent，web 内容显示在整个屏幕上，并部分被状态栏遮挡。

#### `preferRelatedApplications`

类型：`boolean` • 路径：`web.preferRelatedApplications`

向用户代理提供提示，向用户表明指定的原生应用（在 expo.ios 和 expo.android 中定义）比网站更被推荐。

#### `dangerous`

类型：`object` • 路径：`web.dangerous`

实验性功能。这些功能会失效且不会提供废弃通知。

#### `splash`

类型：`object` • 路径：`web.splash`

PWA 启动画面的配置。

#### 已有的 React Native 应用？

使用 [expo-splash-screen](https://github.com/expo/expo/tree/main/packages/expo-splash-screen#expo-splash-screen)

##### `backgroundColor`

类型：`string` • 路径：`web.splash.backgroundColor`

用于填充加载界面背景的颜色

6 个字符长的十六进制颜色字符串，例如 `'#000000'`

##### `resizeMode`

类型：`enum` • 以下之一：`cover`, `contain` • 路径：`web.splash.resizeMode`

决定 `image` 在启动加载界面中的显示方式。必须是 `cover` 或 `contain` 之一，默认为 `contain`。

##### `image`

类型：`string` • 路径：`web.splash.image`

用于填充加载界面背景的图片的本地路径或远程 URL。图片尺寸和宽高比由你决定。必须是 .png。

#### `config`

类型：`object` • 路径：`web.config`

Firebase web 配置。在 web 和原生平台上由 expo-firebase 系列包使用。[了解更多](https://firebase.google.com/docs/reference/js/firebase.html#initializeapp)

##### `firebase`

类型：`object` • 路径：`web.config.firebase`

##### `apiKey`

类型：`string` • 路径：`web.config.firebase.apiKey`

##### `authDomain`

类型：`string` • 路径：`web.config.firebase.authDomain`

##### `databaseURL`

类型：`string` • 路径：`web.config.firebase.databaseURL`

##### `projectId`

类型：`string` • 路径：`web.config.firebase.projectId`

##### `storageBucket`

类型：`string` • 路径：`web.config.firebase.storageBucket`

##### `messagingSenderId`

类型：`string` • 路径：`web.config.firebase.messagingSenderId`

##### `appId`

类型：`string` • 路径：`web.config.firebase.appId`

##### `measurementId`

类型：`string` • 路径：`web.config.firebase.measurementId`

#### `bundler`

类型：`enum` • 以下之一：`webpack`, `metro` • 路径：`web.bundler`

设置 web 平台使用的打包器。仅在本地 CLI `npx expo` 中受支持。如果安装了 `@expo/webpack-config` 包，默认为 `webpack`，否则默认为 `metro`。

### `experiments`

类型：`object`

启用可能不稳定、不受支持或被移除且不提供废弃通知的实验性功能。

#### `outOfTreePlatforms`

类型：`boolean` • 路径：`experiments.outOfTreePlatforms`

在安装了相应支持包的情况下，为部分非内置（out-of-tree）平台启用实验性支持。

#### `onDemandFilesystem`

类型：`boolean` • 路径：`experiments.onDemandFilesystem`

启用 Expo 的按需文件系统（On-Demand Filesystem），允许在 watchFolders 之外以及使用包管理器全局虚拟存储的情况下进行 Metro 打包。

#### `autolinkingModuleResolution`

类型：`boolean` • 路径：`experiments.autolinkingModuleResolution`

将 Expo 自动链接的搜索结果应用到 Metro 的模块解析中。这会强制你的项目对 `react`、`react-dom` 和 `react-native` 的依赖，以及所有 Expo 和 React Native 模块的自动链接版本，在打包应用时按照项目声明的版本解析。它可以防止版本错配，对 monorepo 很有用，也能避免冲突。

#### `baseUrl`

类型：`string` • 路径：`experiments.baseUrl`

相对于域名的子路径导出网站。该路径会原样前置到所有打包资源的链接上。给路径加上前缀 `/`（推荐）可以让所有资源相对于服务器根路径加载。如果路径**不以** `/` 开头，资源将相对于请求它们的代码加载，这可能导致意外的行为。例如 '/subpath'。默认为 ''（空字符串）。

#### `buildCacheProvider`

> 已废弃

类型：`undefined` • 路径：`experiments.buildCacheProvider`

该字段不再被标记为实验性，并将在未来的版本中移除，请改用 `buildCacheProvider` 字段。

#### `supportsTVOnly`

类型：`boolean` • 路径：`experiments.supportsTVOnly`

如果为 true，表示该项目不支持平板或手机，只支持 Apple TV 和 Android TV

#### `tsconfigPaths`

类型：`boolean` • 路径：`experiments.tsconfigPaths`

为 Metro 中的导入别名启用 tsconfig/jsconfig 的 `compilerOptions.paths` 和 `compilerOptions.baseUrl` 支持。

#### `typedRoutes`

类型：`boolean` • 路径：`experiments.typedRoutes`

启用 Expo Router 中对静态类型链接的支持。此功能要求在 Expo Router v2 项目中配置好 TypeScript。

#### `turboModules`

类型：`boolean` • 路径：`experiments.turboModules`

启用 Turbo Modules，这是一种原生模块，在 JS 与平台代码之间使用不同的通信方式。安装 Turbo Module 时需要启用这个实验性选项（库本身仍需已是 Expo SDK 的一部分，例如 react-native-reanimated v2）。Turbo Modules 不支持远程调试，启用该选项会禁用远程调试。

#### `reactCanary`

类型：`boolean` • 路径：`experiments.reactCanary`

实验性地使用 React 的内置 canary 构建，以测试即将推出的功能。

#### `reactCompiler`

类型：`boolean` • 路径：`experiments.reactCompiler`

实验性地启用 React Compiler。

#### `reactServerComponentRoutes`

类型：`boolean` • 路径：`experiments.reactServerComponentRoutes`

实验性地在 Expo Router 中默认启用 React Server Components，并为过渡启用并发路由。

#### `reactServerFunctions`

类型：`boolean` • 路径：`experiments.reactServerFunctions`

实验性地在 Expo CLI 和 Expo Router 中启用 React Server Functions 支持。

#### `inlineModules`

类型：`object` • 路径：`experiments.inlineModules`

内联模块的配置。定义后会启用 expo cli 和 expo-modules-autolinking 中的内联模块功能。

##### `watchedDirectories`

类型：`array` • 路径：`experiments.inlineModules.watchedDirectories`

为内联模块监听变更的目录列表。

##### `xcodeProjectTargets`

类型：`array` • 路径：`experiments.inlineModules.xcodeProjectTargets`

要添加内联模块文件的 target 列表。如果为 undefined，则默认为仅主 target。

#### `chunking`

类型：`object` • 路径：`experiments.chunking`

配置生产环境 web 应用中异步路由的 JavaScript 拆分方式。需要启用 `asyncRoutes`。

##### `mode`

类型：`enum` • 以下之一：`legacy`, `granular` • 路径：`experiments.chunking.mode`

用于拆分异步路由 JavaScript 的策略。使用 `granular` 可按需要它们的异步路由对共享依赖进行分组。省略 `chunking` 时默认为 `legacy`。

### `_internal`

类型：`object`

开发者工具使用的内部属性

#### `pluginHistory`

类型：`object` • 路径：`_internal.pluginHistory`

已在该配置上运行过的插件列表
