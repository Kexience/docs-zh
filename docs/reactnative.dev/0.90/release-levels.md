---
source_url: https://reactnative.dev/docs/release-levels
source_hash: sha256:d9e9a640f178bcf015659c9bb09a39924eef724b8824e38d976b10a7d4d8b6a8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 发布级别

React Native 让社区可以在新特性的设计和实现接近完成时，甚至在它们进入稳定版本之前，就单独采用这些特性。这种做法称为**发布级别（release levels）**。

你可以配置 React Native 的发布级别，使你的 React Native 实例在初始化时把功能开关设为 `EXPERIMENTAL`、`CANARY` 或 `STABLE` 模式。

:::note
这种做法类似 [React 的 Canary 与 Experimental 发布](https://react.dev/blog/2023/05/03/react-canaries)，但有一个关键区别：无论发布级别如何，使用的都是同一版本的 React JS 与 React Native 代码。
React Native 也不使用 `@canary` 或 `@experimental` 的 NPM 标签，因为发布级别对 React Native 的稳定版和每夜构建都可用。
:::

此外，把发布级别设为 `EXPERIMENTAL` 或 `CANARY`，并**不会**导致使用 `react@nightly` 或 `react@canary`，这取决于 react-native 使用 React 版本的方式（[你可以在这里了解更多](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Renderer/README.md#react--react-native-versions)）。

## 何时使用各级别

- **`STABLE`**：
  - 用于所有生产应用，以及不需要提前使用未发布特性的库。
  - 这是稳定版和每夜构建的默认级别。
- **`CANARY`：**
  - 如果你是框架作者、进阶的应用开发者，或需要在新特性进入稳定版之前测试或采用它们，请使用它。
  - 不建议用于生产环境或面向用户的应用。
- **`EXPERIMENTAL`：**
  - 仅用于在开发早期阶段测试新特性并给出反馈。
  - 不建议用于生产环境或面向用户的应用。

## 如何使用 Canary 与 Experimental 初始化 React Native

### Android

`DefaultNewArchitectureEntryPoint` 类现在有 `releaseLevel` 属性（默认值：`STABLE`）。
功能开关系统使用该属性，为所选发布级别挑选合适的功能开关集合。

```kotlin title="Example usage"
DefaultNewArchitectureEntryPoint.releaseLevel = ReleaseLevel.CANARY
DefaultNewArchitectureEntryPoint.load()
```

构建系统会为每个发布级别生成不同的功能开关覆盖类，确保每个阶段启用正确的特性。

### iOS

`RCTReactNativeFactory` 类现在有一个接受 `releaseLevel` 参数的初始化方法。功能开关的配置使用该参数来选择正确的功能开关覆盖。请在你的 `SceneDelegate` 中创建工厂（如果你没有使用 UIScene 生命周期，则在 `AppDelegate` 中）。

#### Objective-C

```objc title="SceneDelegate.m"
self.reactNativeFactory = [[RCTReactNativeFactory alloc] initWithDelegate:self releaseLevel:Canary];
```

#### Swift

```swift title="SceneDelegate.swift"
reactNativeFactory = RCTReactNativeFactory(delegate: self, releaseLevel: RCTReleaseLevel.Canary)
```

#### 不使用 UIScene 生命周期的应用

#### Objective-C

```objc title="AppDelegate.mm"
[[RCTReactNativeFactory alloc] initWithDelegate:delegate releaseLevel:Canary];
```

#### Swift

```swift title="AppDelegate.swift"
let factory = RCTReactNativeFactory(delegate: delegate, releaseLevel: RCTReleaseLevel.Canary)
```

系统确保每个应用实例只有一个发布级别处于激活状态，如果创建了多个发布级别不同的工厂，就会崩溃。
