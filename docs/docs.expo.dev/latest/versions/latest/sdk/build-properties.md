---
source_url: https://docs.expo.dev/versions/latest/sdk/build-properties
source_hash: sha256:f78765a7852848229b682f545ea94cf42a738f4d54052ae888bc1381fedea774
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo BuildProperties

一个 config plugin（配置插件），用于在 prebuild 期间自定义原生构建属性。

Android、iOS、tvOS

推荐版本：~58.0.12

`expo-build-properties` 是一个 [config plugin](https://docs.expo.dev/config-plugins/introduction.md)，用于在 [Prebuild](../../../workflow/continuous-native-generation.md) 期间配置 **android/gradle.properties** 和 **ios/Podfile.properties.json** 目录的原生构建属性。

> 这个 config plugin 会配置 [Prebuild 命令](../../../workflow/continuous-native-generation.md#usage)如何生成原生 **android** 和 **ios** 目录，因此不能用于不运行 `npx expo prebuild` 的项目（即已有的 React Native 项目）。

## 安装

```sh
# npm
npx expo install expo-build-properties

# yarn
yarn expo install expo-build-properties

# pnpm
pnpm expo install expo-build-properties

# bun
bun expo install expo-build-properties
```

如果你是在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 带 config plugin 的 app.json 示例

#### app.json

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-build-properties",
        {
          "android": {
            "compileSdkVersion": 37,
            "targetSdkVersion": 36,
            "buildToolsVersion": "37.0.0"
          },
          "ios": {
            "deploymentTarget": "16.4"
          }
        }
      ]
    ]
  }
}
```

#### app.config.js

```js app.config.js
export default {
  expo: {
    plugins: [
      [
        'expo-build-properties',
        {
          android: {
            compileSdkVersion: 37,
            targetSdkVersion: 36,
            buildToolsVersion: '37.0.0',
          },
          ios: {
            deploymentTarget: '16.4',
          },
        },
      ],
    ],
  },
};
```

### 所有可配置属性

[`PluginConfigType`](./build-properties.md#pluginconfigtype) 接口表示当前可用的配置属性。

## API

## 方法

### `BuildProperties.resolveConfigValue(config, platform, key)`

支持平台：Android、iOS、tvOS。

| Parameter | Type |
| --- | --- |
| `config` | [PluginConfigType](./build-properties.md#pluginconfigtype) |
| `platform` | `'android' \| 'ios'` |
| `key` | `K` |

  

解析共享的配置值，并支持按平台覆盖。平台专属的值优先于顶层值。

返回：`SharedBuildConfigFields[K]`

### `BuildProperties.withBuildProperties(config, props)`

支持平台：Android、iOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [ExpoConfig](https://github.com/expo/expo/blob/main/packages/%40expo/config-types/src/ExpoConfig.ts) | 应用的 Expo 配置。 |
| `props` | [PluginConfigType](./build-properties.md#pluginconfigtype) | build properties 插件的配置。 |

  

允许为托管应用自定义 Android 和 iOS 原生构建属性的 config plugin。

返回：`ExpoConfig`

## 接口

### `AndroidMavenRepository`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| authentication(optional) | `'basic' \| 'digest' \| 'header'` | 访问 Maven 仓库时使用的认证方式。 |
| credentials(optional) | [AndroidMavenRepositoryCredentials](./build-properties.md#androidmavenrepositorycredentials) | 访问 Maven 仓库时使用的凭据。可以是 PasswordCredentials、HttpHeaderCredentials 或 AWSCredentials 类型。参见：Gradle 文档中关于认证方式的一节，了解更多信息。 |
| url | `string` | Maven 仓库的 URL。 |

### `AndroidMavenRepositoryAWSCredentials`

支持平台：Android。

用于 AWS S3 的 Android Maven 仓库凭据。

| Property | Type | Description |
| --- | --- | --- |
| accessKey | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |
| secretKey | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |
| sessionToken(optional) | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |

### `AndroidMavenRepositoryHttpHeaderCredentials`

支持平台：Android。

以 HTTP 请求头形式传递的 Android Maven 仓库凭据。

| Property | Type | Description |
| --- | --- | --- |
| name | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |
| value | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |

### `AndroidMavenRepositoryPasswordCredentials`

支持平台：Android。

用于基础认证的 Android Maven 仓库凭据。

| Property | Type | Description |
| --- | --- | --- |
| password | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |
| username | `string` | 凭据值。你也可以传入 `"System.getenv('ENV_VAR_NAME')"`，从环境变量中获取该值。 |

### `ExtraIosPodDependency`

支持平台：iOS。

表示额外的 CocoaPods 依赖的接口。

> **另见：** [Podfile 语法参考](https://guides.cocoapods.org/syntax/podfile.html#pod)

| Property | Type | Description |
| --- | --- | --- |
| branch(optional) | `string` | 要拉取的 git 分支。更多信息参见 `git` 属性。 |
| commit(optional) | `string` | 要拉取的 git 提交。更多信息参见 `git` 属性。 |
| configurations(optional) | `string[]` | 应安装该 pod 的构建配置。示例`['Debug', 'Release']` |
| git(optional) | `string` | 使用 Pod 的最新（bleeding edge）版本。示例见表格下方的示例 1。这相当于添加下面这条 pod 依赖声明：见表格下方的示例 2。 |
| modular_headers(optional) | `boolean` | 该 pod 是否应使用 modular headers。 |
| name | `string` | pod 的名称。 |
| path(optional) | `string` | 用于添加该依赖的自定义本地文件系统路径。示例`~/Documents/AFNetworking` |
| podspec(optional) | `string` | 自定义 podspec 路径。示例。`https://example.com/JSONKit.podspec` |
| source(optional) | `string` | 用于搜索该依赖的自定义源。示例`https://github.com/CocoaPods/Specs.git` |
| tag(optional) | `string` | 要拉取的 git 标签。更多信息参见 `git` 属性。 |
| testspecs(optional) | `string[]` | 可以通过 :testspecs 选项选择性地包含测试规范。默认情况下，Pod 的测试规范都不会被包含。示例`['UnitTests', 'SomeOtherTests']` |
| version(optional) | `string` | pod 的版本。CocoaPods 支持多种[版本写法](https://guides.cocoapods.org/using/the-podfile.html#pod)。示例`~> 0.1.2` |

`git(optional)` 的示例 1：

```json
{
  "name": "AFNetworking",
  "git": "https://github.com/gowalla/AFNetworking.git",
  "tag": "0.7.0"
}
```

`git(optional)` 的示例 2：

```rb
pod 'AFNetworking', :git => 'https://github.com/gowalla/AFNetworking.git', :tag => '0.7.0'
```

### `PluginConfigType`

支持平台：Android、iOS、tvOS。

继承：[SharedBuildConfigFields](./build-properties.md#sharedbuildconfigfields)

表示基础构建属性配置的接口。

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | [PluginConfigTypeAndroid](./build-properties.md#pluginconfigtypeandroid) | 支持平台：Android。表示 Android 原生构建属性的可用配置的接口。 |
| ios(optional) | [PluginConfigTypeIos](./build-properties.md#pluginconfigtypeios) | 支持平台：iOS。表示 iOS 原生构建属性的可用配置的接口。 |

### `PluginConfigTypeAndroid`

支持平台：Android。

继承：[SharedBuildConfigFields](./build-properties.md#sharedbuildconfigfields)

表示 Android 原生构建属性的可用配置的接口。

| Property | Type | Description |
| --- | --- | --- |
| buildArchs(optional) | `string[]` | 覆盖 **gradle.properties** 中默认要构建的 ABI 列表 `reactNativeArchitectures`。默认值：`["armeabi-v7a", "arm64-v8a", "x86", "x86_64"]`。参见：Android 文档，了解更多信息。示例见表格下方的示例 1。 |
| buildExpoModulesCoreFromSource(optional) | `boolean` | 从源码编译 `expo-modules-core` 原生库，而不是使用包中附带的预编译库。开启后会增加构建时间。当你修改 `expo-modules-core` 的 C++ 源码时再启用。默认值：`false` |
| buildFromSource(optional) | `boolean` | 已弃用：请改用 buildReactNativeFromSource。启用从源码构建 React Native。开启后会显著增加构建时间。默认值：`false` |
| buildToolsVersion(optional) | `string` | 覆盖 **build.gradle** 中默认的 `buildToolsVersion` 版本号。 |
| cmakeVersion(optional) | `string` | 覆盖 CMake 版本，会应用于应用以及所有自动链接的原生模块。 |
| compileSdkVersion(optional) | `number` | 覆盖 **build.gradle** 中默认的 `compileSdkVersion` 版本号。 |
| enableBundleCompression(optional) | `boolean` | 启用 JavaScript bundle 压缩。开启后 APK 体积更小，但应用启动时间可能变长。默认值：`false`。参见：更快的应用启动 |
| enableMinifyInReleaseBuilds(optional) | `boolean` | 在 release 构建中启用 [R8](https://developer.android.com/topic/performance/app-optimization/enable-app-optimization)，以混淆 Java 代码并减小应用体积。 |
| enablePngCrunchInReleaseBuilds(optional) | `boolean` | 在 release 构建中启用 [`crunchPngs`](https://developer.android.com/topic/performance/reduce-apk-size#crunch) 以优化 PNG 文件。该属性默认启用，但“可能会让已经压缩过的 PNG 文件变大”，因此如果你自己做 PNG 优化，可以把它关掉。默认值：`true` |
| enableShrinkResourcesInReleaseBuilds(optional) | `boolean` | 在 release 构建中启用 [`shrinkResources`](https://developer.android.com/studio/build/shrink-code#shrink-resources)，以从应用中移除未使用的资源。该属性应与 `enableMinifyInReleaseBuilds` 配合使用。 |
| exclusiveMavenMirror(optional) | `string` | 指定单个 Maven 仓库，作为所有依赖解析的唯一镜像。设置后，其他所有 Maven 仓库都会被忽略，只使用该仓库拉取依赖。参见：使用 Maven 镜像 |
| extraMavenRepos(optional) | (string \| [AndroidMavenRepository](./build-properties.md#androidmavenrepository))[] | 为所有 gradle 项目添加额外的 maven 仓库。接受对象数组或字符串数组。字符串会作为对象的 `url` 属性传入，不带凭据和认证方式。这会把以下代码添加到 **android/build.gradle**：见表格下方的示例 2。通过使用 `AndroidMavenRepository` 对象，你可以指定凭据和认证方式。见表格下方的示例 3。参见：Gradle 文档 |
| extraProguardRules(optional) | `string` | 把自定义的 [Proguard 规则](https://www.guardsquare.com/manual/configuration/usage)追加到 **android/app/proguard-rules.pro**。 |
| gifEnabled(optional) | `boolean` | 在 React Native 的 `<Image>` 组件中启用 GIF 支持。该属性不影响 `expo-image`，后者在 Android 上使用 Glide。默认值：`true`。参见：优化应用体积 |
| kotlinVersion(optional) | `string` | 覆盖构建应用时使用的 Kotlin 版本。 |
| manifestQueries(optional) | [PluginConfigTypeAndroidQueries](./build-properties.md#pluginconfigtypeandroidqueries) | 指定应用打算与之交互的其他应用的集合。这些应用通过包名、intent 签名或 provider authority 来指定。参见：Android 文档 |
| minSdkVersion(optional) | `number` | 覆盖 **build.gradle** 中默认的 `minSdkVersion` 版本号。 |
| networkInspector(optional) | `boolean` | 启用 Network Inspector。默认值：`true` |
| packagingOptions(optional) | [PluginConfigTypeAndroidPackagingOptions](./build-properties.md#pluginconfigtypeandroidpackagingoptions) | 表示 Android Gradle 插件 [`PackagingOptions`](https://developer.android.com/reference/tools/gradle-api/7.0/com/android/build/api/dsl/PackagingOptions) 的可用配置的接口。 |
| targetSdkVersion(optional) | `number` | 覆盖 **build.gradle** 中默认的 `targetSdkVersion` 版本号。 |
| useDayNightTheme(optional) | `boolean` | 把应用主题改为 DayNight 变体，以正确支持深色模式。参见：Android 文档 |
| useLegacyPackaging(optional) | `boolean` | 指示 Android Gradle 插件使用旧版打包系统在 APK 中压缩原生库。默认值：`false`。参见：Android 文档 |
| usePrecompiledHeaders(optional) | `boolean` | 为 Android 原生构建启用预编译头（PCH）。启用后会为所有自动链接的原生库创建支持 PCH 的自定义 CMakeLists.txt，通过预编译常用的 React Native 头文件显著加快 C++ 编译速度。也可以通过设置 `EXPO_USE_ANDROID_PRECOMPILED_HEADERS=1` 环境变量来启用。注意：该功能是实验性的，可能无法与所有原生库配合使用。默认值：`false` |
| usesCleartextTraffic(optional) | `boolean` | 指示应用是否打算使用明文网络流量。在 Android 8 及以下，平台相关的默认值为 `true`；在 Android 9 及以上，平台相关的默认值为 `false`。参见：Android 文档 |
| webpAnimated(optional) | `boolean` | 在 React Native 的 `<Image>` 组件中启用动画 WebP 支持。需要 `webpEnabled` 也为 `true`。iOS 不支持通过 React Native 的 `<Image>` 显示动画 WebP。默认值：`false`。参见：优化应用体积 |
| webpEnabled(optional) | `boolean` | 在 React Native 的 `<Image>` 组件中启用 WebP 支持。该属性不影响 `expo-image`，后者在 Android 上使用 Glide。默认值：`true`。参见：优化应用体积 |

`buildArchs(optional)` 的示例 1：

```json
["arm64-v8a", "x86_64"]
```

`extraMavenRepos(optional)` 的示例 2：

```groovy
allprojects {
 repositories {
  maven {
   url "https://foo.com/maven-releases"
 }
}
```

`extraMavenRepos(optional)` 的示例 3：

```groovy
allprojects {
  repositories {
    maven {
      url "https://foo.com/maven-releases"
      credentials {
       username = "bar"
       password = "baz"
      }
      authentication {
       basic(BasicAuthentication)
      }
    }
  }
}
```

### `PluginConfigTypeAndroidPackagingOptions`

支持平台：Android。

表示 Android Gradle 插件 [`PackagingOptions`](https://developer.android.com/reference/tools/gradle-api/7.0/com/android/build/api/dsl/PackagingOptions) 的可用配置的接口。

| Property | Type | Description |
| --- | --- | --- |
| doNotStrip(optional) | `string[]` | 不应移除调试符号的原生库的模式数组。 |
| exclude(optional) | `string[]` | 应从 APK 打包中排除的原生库的模式数组。 |
| merge(optional) | `string[]` | 应把所有出现项拼接后一起打包进 APK 的原生库的模式数组。 |
| pickFirst(optional) | `string[]` | 只把第一次出现的项打包进 APK 的原生库的模式数组。 |

### `PluginConfigTypeAndroidQueries`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| intent(optional) | [PluginConfigTypeAndroidQueriesIntent[]](https://docs.expo.dev/versions/latest/sdk/build-properties.md#pluginconfigtypeandroidqueriesintent) | 指定 intent filter 签名。你的应用可以发现带有匹配 `<intent-filter>` 元素的其他应用。与典型的 intent filter 签名相比，这些 intent 有一些限制。参见：Android 文档，了解更多信息。 |
| package(optional) | `string[]` | 指定你的应用打算访问的一个或多个应用。这些应用可能会与你的应用集成，你的应用也可能使用它们提供的服务。 |
| provider(optional) | `string[]` | 指定一个或多个内容提供器 authority。你的应用可以发现内容提供器使用指定 authority 的其他应用。与典型的 `<provider>` manifest 元素相比，这个 `<provider>` 元素中可包含的选项有一些限制。你只能指定 `android:authorities` 属性。 |

### `PluginConfigTypeAndroidQueriesData`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| host(optional) | `string` | 指定要处理的 URI authority host |
| mimeType(optional) | `string` | 指定要处理的 MIME 类型 |
| scheme(optional) | `string` | 指定要处理的 URI scheme |

### `PluginConfigTypeAndroidQueriesIntent`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| action(optional) | `string` | 命名要执行的动作的字符串。通常是平台定义的值之一，例如 `SEND` 或 `VIEW`。参见：Android 文档，了解更多信息。 |
| category(optional) | `string \| string[]` | 提供另一种方式来描述处理该 intent 的 activity，通常与该 activity 由何种用户手势或从何处启动有关。 |
| data(optional) | [PluginConfigTypeAndroidQueriesData](./build-properties.md#pluginconfigtypeandroidqueriesdata) | 该 intent 关联数据的描述。 |

### `PluginConfigTypeIos`

支持平台：iOS。

继承：[SharedBuildConfigFields](./build-properties.md#sharedbuildconfigfields)

表示 iOS 原生构建属性的可用配置的接口。

| Property | Type | Description |
| --- | --- | --- |
| ccacheEnabled(optional) | `boolean` | 为 iOS 构建启用 C++ 编译器缓存。它会缓存之前编译的结果，从而加快 C++ 代码的编译。参见：React Native 关于本地缓存的文档以及 Ccache 文档。 |
| deploymentTarget(optional) | `string` | 已弃用：请改用内置的 ios.deploymentTarget 属性（SDK 56 及更高版本）。覆盖以下项目中的默认 iOS “Deployment Target” 版本：在 CocoaPods 项目中，应用工程中 `productType` 为 "com.apple.product-type.application" 的 `PBXNativeTarget`。 |
| enableSceneSupport(optional) | `boolean` | 在 Expo SDK 57 的 iOS 项目中采用 UIKit scene 生命周期，这是 iOS 27 SDK（Xcode 27）的要求。当为 `true` 时，AppDelegate 会暴露其 `ExpoReactNativeFactory`，React Native 的启动移到 Expo 的 scene delegate，并且 scene manifest 会被添加到 **Info.plist**。当为 `false` 时，这些改动会被还原。只支持标准的 SDK 57 Swift AppDelegate 模板。需要 Expo SDK 57.0.23 或更新版本。Expo SDK 58 及更新版本已包含 scene 生命周期支持，因此该属性不再需要，可以移除。 |
| extraPods(optional) | [ExtraIosPodDependency[]](https://docs.expo.dev/versions/latest/sdk/build-properties.md#extraiospoddependency) | 为所有 target 添加额外的 CocoaPods 依赖。该配置负责把新的 Pod 条目添加到 **ios/Podfile**。示例。在配置中创建如下条目：见表格下方的示例 1。会在生成的 **ios/Podfile** 中产生以下条目：见表格下方的示例 2。 |
| forceStaticLinking(optional) | `string[]` | 应以静态方式而不是以 framework 方式链接的 CocoaPods 列表。仅当启用 `use_frameworks!` 时才有意义。有些 pod（尤其是 React Native 预编译二进制）在以动态 framework 构建时可能因 modular header 问题而失败。在此声明它们可确保其以静态方式链接，从而避免这些兼容性问题。该属性由 `expo-modules-autolinking` 中的 `use_expo_modules` 函数使用。 |
| networkInspector(optional) | `boolean` | 启用 Network Inspector。默认值：`true` |
| privacyManifestAggregationEnabled(optional) | `boolean` | 启用从 CocoaPods 资源 bundle 中聚合隐私清单（`PrivacyInfo.xcprivacy`）。启用后，这些清单会被合并到单个文件中。未启用时，开发者需要手动聚合它们。参见：隐私清单指南以及 Apple 关于隐私清单文件的文档。 |
| useFrameworks(optional) | `'static' \| 'dynamic'` | 在 `Podfile` 中启用 [`use_frameworks!`](https://guides.cocoapods.org/syntax/podfile.html#use_frameworks_bang)，让 Pod 使用 framework 而不是静态库。 |
| usePrecompiledModules(optional) | `boolean` | 启用使用预编译的 Expo 模块（XCFrameworks）而不是从源码构建。启用后，会在 `pod install` 期间把 `EXPO_USE_PRECOMPILED_MODULES` 环境变量设为 `1`，从而让匹配的模块以 vendored framework 方式链接。默认值：`true` |

`extraPods(optional)` 的示例 1：

```json
[
  {
    name: "Protobuf",
    version: "~> 3.14.0",
  }
]
```

`extraPods(optional)` 的示例 2：

```ruby
pod 'Protobuf', '~> 3.14.0'
```

### `SharedBuildConfigFields`

支持平台：Android、iOS、tvOS。

可在顶层设置或按平台覆盖的共享构建配置字段。平台专属的值优先。

| Property | Type | Description |
| --- | --- | --- |
| buildReactNativeFromSource(optional) | `boolean` | 启用从源码构建 React Native。开启后会显著增加构建时间。在 iOS 上，它控制是否支持预编译的 React Native iOS 依赖（`ReactNativeDependencies.xcframework`）。把该值设为 `true` 会启用从源码构建 React Native，并禁用预编译的 xcframework。使用新架构时，该功能从 React Native 0.80 起可用。从 React Native 0.81 起，该设置还会控制是否使用预编译的 React Native Core（`React.xcframework`）。默认值：`false`。参见：iOS 的预编译 React Native：0.81 将带来更快的构建，了解更多信息。 |
| reactNativeReleaseLevel(optional) | `'stable' \| 'canary' \| 'experimental'` | 项目要使用的 React Native 发布级别。可以用它来启用不同的 React Native 内部功能标志集合。默认值：`'stable'` |
| useHermesV1(optional) | `boolean` | 启用 Hermes V1 引擎。开启后会带来更快的启动时间、更好的运行时性能和更低的内存占用。从 React Native 0.84 起，Hermes V1 是默认的 JavaScript 引擎。把它设为 `false` 可以改用旧版 Hermes 引擎，但同时还要求把 `buildReactNativeFromSource` 设为 `true`。默认值：`true`。参见：Hermes V1 成为默认引擎 |

## 类型

### `AndroidMavenRepositoryCredentials`

支持平台：Android。

字面量类型：`union`

可接受的值为：[AndroidMavenRepositoryPasswordCredentials](./build-properties.md#androidmavenrepositorypasswordcredentials) | [AndroidMavenRepositoryHttpHeaderCredentials](./build-properties.md#androidmavenrepositoryhttpheadercredentials) | [AndroidMavenRepositoryAWSCredentials](./build-properties.md#androidmavenrepositoryawscredentials)
