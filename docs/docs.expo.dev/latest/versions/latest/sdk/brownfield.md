---
source_url: https://docs.expo.dev/versions/latest/sdk/brownfield
source_hash: sha256:93393f0d99b465cc9ef8616882e0e61c33fa3ab971b215e9878d7ff1b9ce44ff
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Brownfield

用于把 Expo 集成进现有原生应用的工具包与 API。

Android, iOS

推荐版本：~58.0.20

`expo-brownfield` 是一个工具包，用于把 React Native 视图添加到现有的原生 Android 和 iOS 应用中。它提供：

-   **内置 API**，用于原生应用与 React Native 应用之间的双向通信与导航
-   **Config plugin**，用于在你的 Expo 项目中自动配置 brownfield target
-   **CLI**，用于构建构件并发布到 Maven 仓库（Android）和 XCFramework（iOS）

## 安装

```sh
# npm
npx expo install expo-brownfield

# yarn
yarn expo install expo-brownfield

# pnpm
pnpm expo install expo-brownfield

# bun
bun expo install expo-brownfield
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### 通信 API

通信 API 让原生（宿主）应用与 React Native 之间能够进行基于消息的双向通信。

#### 从 React Native 向原生端发送消息

```typescript
import * as Brownfield from 'expo-brownfield';

Brownfield.sendMessage({
  type: 'MyMessage',
  data: {
    language: 'TypeScript',
    expo: true,
    platforms: ['android', 'ios'],
  },
});
```

#### 在 React Native 中接收来自原生端的消息

```typescript
import * as Brownfield, { type MessageEvent } from 'expo-brownfield';
import { useEffect } from 'react';

function MyComponent() {
  useEffect(() => {
    const handleMessage = (event: MessageEvent) => {
      console.log('Received message:', event);
    };

    Brownfield.addMessageListener(handleMessage);

    return () => {
      Brownfield.removeMessageListener(handleMessage);
    };
  }, []);

  // ...
}
```

#### 从原生端向 React Native 发送消息

#### Android

```kotlin
import expo.modules.brownfield.BrownfieldMessaging

BrownfieldMessaging.sendMessage(mapOf(
    "type" to "MyAndroidMessage",
    "timestamp" to System.currentTimeMillis(),
    "data" to mapOf(
        "platform" to "android"
    )
))
```

#### iOS

```swift
import ExpoBrownfield

BrownfieldMessaging.sendMessage([
    "type": "MyIOSMessage",
    "timestamp": Date().timeIntervalSince1970,
    "data": [
        "platform": "ios"
    ]
])
```

#### 在原生端接收来自 React Native 的消息

#### Android

```kotlin
import expo.modules.brownfield.BrownfieldMessaging

val listenerId = BrownfieldMessaging.addListener { event ->
    println("Message from React Native: $event")
}

// Later, to remove the listener:
BrownfieldMessaging.removeListener(listenerId)
```

#### iOS

```swift
import ExpoBrownfield

let listenerId = BrownfieldMessaging.addListener { message in
    print("Message from React Native: \(message)")
}

// Later, to remove the listener:
BrownfieldMessaging.removeListener(id: listenerId)
```

## 在应用配置中配置

`expo-brownfield` 包提供了一个 [config plugin](https://docs.expo.dev/config-plugins/introduction.md)，在使用 [Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md) 时可用它来配置 brownfield 集成。该插件允许你自定义 Expo 项目如何打包并集成到你现有的原生应用中。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-brownfield",
        {
          "ios": {
            "targetName": "MyBrownfieldTarget",
            "bundleIdentifier": "com.example.brownfield"
          },
          "android": {
            "group": "com.example",
            "libraryName": "brownfield",
            "package": "com.example.brownfield",
            "version": "1.0.0"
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
| `ios.targetName` | `"<scheme>brownfield" or "<slug>brownfield"` | 仅适用于：iOS。brownfield 集成所用 Xcode target 的名称。它用于在 Xcode 项目中为 React Native 代码创建一个单独的 target。 |
| `ios.bundleIdentifier` | `"<ios.bundleIdentifier base>.<targetName>" or "com.example.<targetName>"` | 仅适用于：iOS。brownfield target 的 bundle identifier。它应当唯一，且不同于主应用的 bundle identifier。 |
| `ios.buildReactNativeFromSource` | `false` | 仅适用于：iOS。从源码构建 React Native，而不是使用预构建的 framework。开启后会显著增加构建时间。 |
| `android.group` | `"<package without last segment>"` | 仅适用于：Android。所生成 Android 库的 Maven group ID。将库发布到 Maven 仓库时会用到它。 |
| `android.libraryName` | `"brownfield"` | 仅适用于：Android。所生成 Android 库模块的名称。 |
| `android.package` | `"<android.package>.brownfield" or "com.example.brownfield"` | 仅适用于：Android。所生成 Android 库代码的 Java/Kotlin 包名。 |
| `android.version` | `"1.0.0"` | 仅适用于：Android。所生成 Android 库的版本字符串。发布到 Maven 仓库时会用到它。 |
| `android.publishing` | `[{ type: "localMaven" }]` | 仅适用于：Android。所生成 Android 库的发布配置。支持 `localMaven`、`localDirectory`、`remotePublic` 和 `remotePrivate` 四种发布类型。每种类型都有不同的配置选项，用于指定库发布到哪里以及如何发布。 |

## 发布构件

`expo-brownfield` CLI 会把 Android 构件推送到一个或多个 Maven 仓库，这些仓库通过应用配置中的 `android.publishing` 声明。支持的仓库类型有：

| `type` | Description |
| --- | --- |
| `localMaven` | 发布到 **~/.m2/repository**。默认值。在开发期间做本机宿主应用集成时很有用。 |
| `localDirectory` | 发布到本地文件系统路径（`path` 字段）。适用于把构件检入同级的 git 仓库。 |
| `remotePublic` | 发布到无需认证的公共 Maven 仓库。 |
| `remotePrivate` | 发布到需要认证的远程 Maven 仓库。凭据可以是内联字符串，也可以是对环境变量的引用。 |

`remotePrivate` 上的 `url`、`username` 和 `password` 既可以接受纯字符串，也可以接受一个 `EnvValue` 对象（`{ "variable": "SOME_ENV_VAR" }`），后者会在构建时通过 Gradle 的 `providers.environmentVariable(...)` 解析出值。请把机密固定到环境变量上，避免它们出现在你提交的应用配置里。

### 发布到 GitHub Packages

GitHub Packages 托管一个限定到某个 GitHub 仓库的私有 Maven 仓库。认证使用 `GITHUB_ACTOR`（用户或机器人名称）以及一个带有 `write:packages` 和 `read:packages` 权限范围的[个人访问令牌（PAT）](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages#authenticating-to-github-packages)。在 GitHub Actions 中，工作流的 `GITHUB_TOKEN` 已经拥有针对该工作流自身仓库的相应权限范围。

在 `android.publishing` 中添加一条 `remotePrivate` 条目，指向你测试仓库的 GitHub Packages URL：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-brownfield",
        {
          "android": {
            "group": "com.example",
            "libraryName": "brownfield",
            "publishing": [
              { "type": "localMaven" },
              {
                "type": "remotePrivate",
                "name": "GitHubPackages",
                "url": "https://maven.pkg.github.com/<owner>/<repo>",
                "username": { "variable": "GITHUB_ACTOR" },
                "password": { "variable": "GITHUB_TOKEN" }
              }
            ]
          }
        }
      ]
    ]
  }
}
```

`name` 字段同时决定 Gradle Maven 仓库名和 `--repo` CLI 参数的值。设为 `"name": "GitHubPackages"` 后，release 发布任务就变成 `publishBrownfieldReleasePublicationToGitHubPackagesRepository`（debug 对应的则是 `publishBrownfieldDebugPublicationToGitHubPackagesRepository`）。默认调用会同时运行两者：

```sh
npx expo-brownfield build:android --fused --repo GitHubPackages
```

### 只发布融合后的构件

非融合的发布流程会为每个被自动链接的 Expo Android 模块产出一个 Maven 坐标（每次发布通常有 20 到 40 个构件）。如果只想发布少量精选的构件，请使用 `--fused`。融合模式会跳过发布插件逐模块重新发布的循环，只产出 fat AAR sibling。由于没有默认值，始终需要指定仓库（`--repo`）或显式任务（`-t`）：

| Invocation | Coordinates published |
| --- | --- |
| `--fused --release --repo <name>` | `<group>:<libraryName>-fused-release:<version>` |
| `--fused --debug --repo <name>` | `<group>:<libraryName>-fused-debug:<version>` |
| `--fused --all --repo <name>`（`--fused` 下的默认值） | 以上两者（底层会执行两次 Gradle 调用，每个变体一次） |

这样每次发布最多只发布两个 Maven 坐标，与你的项目自动链接了多少个 Expo 模块无关。其他所有内容（逐模块的 AAR、传递性 Maven 依赖）都不会进入你的远程仓库。基础库（AndroidX、RN 运行时、Kotlin 标准库、宿主已有的 Glide 替代品）会作为外部依赖保留在 POM 中，而不是融合进 AAR。

### 融合模式

`--fused` 通过两个额外的 Gradle 子项目来发布，这两个子项目由 prebuild 始终生成 —— `:<libraryName>-fused-release` 和 `:<libraryName>-fused-debug` —— 各自通过 [AGP 的 Fused Library 插件](https://developer.android.com/build/publish-library/fused-library)产出一个 fat AAR（这是预览特性；对于这些构建，CLI 会临时强制使用 AGP 8.13）。这些子项目在常规构建中是不起作用的：只有当 CLI 传入 `-Pbrownfield.fused=true` 时它们的构建脚本才会启用，所以 `npx expo run:android` 和 IDE 同步不会付出额外的配置开销。如果你不通过 CLI 而是直接调用融合后的 Gradle 任务，请自行传入 `-Pbrownfield.fused=true`。

并非所有内容都会被融合进 AAR。构建会把三类依赖保留为外部依赖，并在发布的 POM 和 Gradle Module Metadata 中把它们声明为普通的 Maven 依赖，由宿主应用自行解析：

-   **brownfield 宿主基线** —— React Native 运行时（`react-android`、`hermes-android`、`fbjni`、`soloader`、`yoga`）、Kotlin 标准库，以及由宿主提供的基础库（Material Components、Guava、Fresco、OkHttp、Okio）。融合这些会重复宿主已经携带的类。
-   **`androidx.*` 库** —— AGP Fused Library 的类重写器无法解析它们 styleable 中的 `android:` 框架属性，因此除出于校验原因必须融合的链条之外（默认是 `androidx.camera`、`androidx.media3`），所有 AndroidX 都保持为外部依赖。
-   **自动检测到的 KMP 伞形模块** —— 仅为 pom 的坐标，其所有变体都重定向到某个平台模块。

发布的元数据还会给 `react-android` 和 `hermes-android` 依赖边标注上对应 sibling 的构建类型，这样无论何时宿主应用都会解析到与融合 AAR 的原生库所链接的同一个 React Native 变体，即使 debug 宿主消费的是 release AAR 也是如此。

当项目的依赖图需要时，可以用五个 Gradle 属性调整该行为：

| Property | Effect |
| --- | --- |
| `brownfield.fused.skip` | 逗号分隔的 Gradle 项目名，这些项目将被完全排除在 fat AAR 之外。 |
| `brownfield.fused.strip-packages` | 逗号分隔的包前缀，将从生成的 `ExpoModulesPackageList` 中移除。与 `skip` 搭配使用，可避免被跳过的模块在启动时抛出 `NoClassDefFoundError`。 |
| `brownfield.fused.androidx-fuse` | 额外的 `androidx.*` group 前缀，这些将被融合进 AAR 而不是保持为外部依赖。 |
| `brownfield.fused.exclude-transitive` | 额外的依赖 group，保持为外部依赖（在 POM 中声明而不是融合）。 |
| `brownfield.fused.host-provided` | 宿主应用已经携带的依赖 group（Glide、Compose 等）。它们与 `exclude-transitive` 一样被排除在 AAR 之外，但也不会在 POM 中声明，从而不影响宿主自己的版本。 |

在 **android** 目录中直接调用融合发布任务时，把它们作为 `-P` Gradle 属性传入：

```sh
./gradlew :brownfield-fused-release:publishBrownfieldReleasePublicationToMavenLocal \
-Pbrownfield.fused=true \
-Pbrownfield.fused.skip=expo-camera \
-Pbrownfield.fused.strip-packages=expo.modules.camera.
```

> **Note**：在融合之前，请检查宿主应用已经使用了哪些库。如果宿主自带了 Glide（`expo-image` 会融合 Glide）、Jetpack Compose（`@expo/ui`）或类似库，融合 AAR 中的副本会在构建时与宿主的副本冲突（重复类），或者通过 POM 强制升级宿主的版本。最好把这些 Expo 模块排除在项目之外，或者把共享的 group 标记为 `brownfield.fused.host-provided` 并手动对齐版本。

### GitHub Actions 工作流示例

```yaml .github/workflows/publish-brownfield.yml
name: Publish brownfield fused AAR

on:
  push:
    tags:
      - 'brownfield-v*'
  workflow_dispatch:

permissions:
  contents: read
  packages: write

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17
      - run: npm ci
      - run: npx expo prebuild --platform android
      - run: npx expo-brownfield build:android --fused --release --repo GitHubPackages
        env:
          GITHUB_ACTOR: ${{ github.actor }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

通过 `git tag brownfield-v1.0.0 && git push --tags` 触发（也可以在 Actions 标签页手动触发）。工作流内置的 `GITHUB_TOKEN` 只限定于该工作流自身的仓库，因此要发布到第三方仓库，需要在仓库 secret 中配置 PAT。

### 消费方设置（宿主 Android 应用）

宿主应用的 **settings.gradle.kts**（或各模块的 **build.gradle.kts**）需要声明相同的 GitHub Packages URL 和凭据。宿主应用的 CI/本地构建必须设置 `GITHUB_ACTOR` 和 `GITHUB_TOKEN` 环境变量，或从 **~/.gradle/gradle.properties** 中读取它们。

```kotlin android/settings.gradle.kts
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.pkg.github.com/<owner>/<repo>")
      credentials {
        username = providers.environmentVariable("GITHUB_ACTOR").orNull
          ?: providers.gradleProperty("gpr.user").orNull
        password = providers.environmentVariable("GITHUB_TOKEN").orNull
          ?: providers.gradleProperty("gpr.token").orNull
      }
    }
  }
}
```

```kotlin android/app/build.gradle.kts
dependencies {
  releaseImplementation("com.example:brownfield-fused-release:1.0.0")
  debugImplementation("com.example:brownfield-fused-debug:1.0.0")
}
```

`releaseImplementation`/`debugImplementation` 会自动配对变体。Gradle 会按宿主的构建类型选择匹配的 sibling。如果你的宿主只发布 release 构建，可以去掉 `debugImplementation` 这一行，只用 `--fused --release` 发布 release sibling。

宿主应用的若干要求和提示：

-   **`minSdk` 必须至少为 24**（React Native 的下限）。以更低 API 级别为目标的宿主在消费该 AAR 时会在 manifest 合并阶段失败。
-   **权限会从被融合的模块合并进来。** 例如，与媒体相关的 Expo 模块会声明存储权限。如果你的宿主强制实施权限白名单，请在宿主 manifest 中用 `tools:node="remove"` 删除不需要的条目（或用 `tools:replace` 处理属性冲突）。
-   **AAR 会携带发布时启用的所有 ABI 的原生库。** 如果不过滤，宿主 APK 会因四个 ABI 各自的 React Native 库而增大。请在发布时限制 ABI（在 Expo 项目的 **gradle.properties** 中设置 `reactNativeArchitectures=arm64-v8a`），或在宿主中用 `ndk.abiFilters`/APK 拆分进行过滤。

## CLI

`expo-brownfield` 库包含一个 CLI，用于构建并发布到 Maven 仓库（Android）和 XCFramework（iOS）。

```sh
npx expo-brownfield [command] [options]
```

### 命令

#### `build:android`

构建 brownfield 库及其依赖，并发布到 Maven 仓库。

```sh
npx expo-brownfield build:android [options]
```

| Option | Description |
| --- | --- |
| `-d, --debug` | 以 debug 模式构建 |
| `-r, --release` | 以 release 模式构建 |
| `-a, --all` | 同时以 debug 和 release 模式构建（默认） |
| `--fused` | 通过 AGP Fused Library 为每个变体发布单个 fat AAR。见[融合模式](./brownfield.md#fused-mode) |
| `-l, --library` | 指定 brownfield 库名称 |
| `--repo, --repository` | 指定要发布到的 Maven 仓库 |
| `-t, --task` | 指定要运行的 Gradle 发布任务 |
| `--verbose` | 包含子进程的全部日志 |

#### `build:ios`

构建 brownfield XCFramework，并把 Hermes XCFramework 复制到构件目录。

```sh
npx expo-brownfield build:ios [options]
```

| Option | Description |
| --- | --- |
| `-d, --debug` | 以 debug 模式构建 |
| `-r, --release` | 以 release 模式构建（默认） |
| `-a, --artifacts` | 构件目录的路径（默认：`./artifacts`） |
| `-s, --scheme` | 要构建的 Xcode scheme |
| `-x, --xcworkspace` | Xcode workspace 路径 |
| `-p, --package` | 将构件作为 Swift Package 交付（可带名称） |
| `--verbose` | 包含子进程的全部日志 |

#### `tasks:android`

列出所有可用的发布任务和 Maven 仓库。

```sh
npx expo-brownfield tasks:android
```

## API

```js
import * as Brownfield from 'expo-brownfield';
```

## Hooks

### `useSharedState(key, initialValue)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要获取其值的 key。 |
| `initialValue`(optional) | `T` | 当共享状态未设置时使用的初始值。 |

  

用于观察并设置给定 key 的共享状态值的 hook。它提供了类似 `useState` 的同步 API。

返回：`[T | undefined, (value: T | (prev: T | undefined) => T) => void]`

一个元组，包含该值以及用于设置该值的函数。

## 方法

### `Brownfield.deleteSharedState(key)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要删除其共享状态的 key。 |

  

删除给定 key 的共享状态。

返回：`void`

### `Brownfield.getMessageListenerCount()`

支持的平台：Android、iOS。

获取已注册的消息监听器数量。

返回：`number`

处于活动状态的消息监听器数量。

### `Brownfield.getSharedStateValue(key)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要获取其值的 key。 |

  

获取给定 key 的共享状态值。

返回：`T | undefined`

### `Brownfield.popToNative(animated)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `animated`(optional) | `boolean` | 是否对转场做动画（仅 iOS）。默认为 `false`。Default: `false` |

  

返回到应用的原生部分，关闭 React Native 视图。

返回：`void`

### `Brownfield.sendMessage(message)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `message` | `Record<string, any>` | 一个字典，包含要发送到原生端的消息载荷。 |

  

向应用的原生端发送一条消息。可以通过在原生代码中设置监听器来接收该消息。

返回：`void`

### `Brownfield.setNativeBackEnabled(enabled)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `enabled` | `boolean` | 是否启用原生返回按钮处理。 |

  

启用或禁用原生返回按钮行为。启用后，按下返回按钮会返回到应用的原生部分，而不是执行 React Navigation 的默认返回操作。

返回：`void`

### `Brownfield.setSharedStateValue(key, value)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要设置其值的 key。 |
| `value` | `T` | 要设置的值。 |

  

设置给定 key 的共享状态值。

返回：`void`

## 事件订阅

### `Brownfield.addMessageListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | Listener<[MessageEvent](./brownfield.md#messageevent)\> | 一个回调函数，用于接收来自原生端的消息事件。 |

  

添加一个监听器，用于接收应用原生端发送的消息。

返回：`EventSubscription`

一个订阅对象，可用于移除该监听器。

示例

```ts
const subscription = addMessageListener((event) => {
  console.log('Received message from native:', event);
});

// Later, to remove the listener:
subscription.remove();
```

### `Brownfield.addSharedStateListener(key, callback)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `key` | `string` | 要为其添加监听器的 key。 |
| `callback` | `(event: SharedStateChangeEvent<T> \| undefined) => void` | 共享状态变化时要调用的回调。 |

  

添加一个监听器，用于监听给定 key 的共享状态变化。

返回：`EventSubscription`

一个订阅对象，可用于移除该监听器。

### `Brownfield.removeAllMessageListeners()`

支持的平台：Android、iOS。

移除所有消息监听器。

返回：`void`

### `Brownfield.removeMessageListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | Listener<[MessageEvent](./brownfield.md#messageevent)\> | 要移除的监听器函数。 |

  

移除指定的消息监听器。

返回：`void`

## 接口

### `EventSubscription`

支持的平台：Android、iOS。

一个订阅对象，便于从事件发射器中移除事件监听器。

EventSubscription Methods

### `remove()`

支持的平台：Android、iOS。

移除创建该订阅时所对应的事件监听器。调用此函数后，该监听器将不再从事件发射器接收任何事件。

返回：`void`

## 类型

### `MessageEvent`

支持的平台：Android、iOS。

类型：`Record<string, any>`
