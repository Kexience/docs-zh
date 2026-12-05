---
source_url: https://reactnative.dev/docs/debugging-native-code
source_hash: sha256:c7146b3fb2e1f19fc6a73ce9e968d5dc01db1cb415f9cf42987436d758a4df71
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 调试原生代码

### 仅适用于包含原生代码的项目
  以下部分仅适用于暴露了原生代码的项目。如果你使用的是托管式 Expo 工作流，请参见 [prebuild](https://docs.expo.dev/workflow/prebuild/) 指南来使用此 API。

## 访问日志

你可以在应用运行时在终端中使用以下命令显示 iOS 或 Android 应用的原生日志：

```shell
# For Android:
npx react-native log-android
# Or, for iOS:
npx react-native log-ios
```

你也可以在 iOS 模拟器中通过 Debug > Open System Log… 访问这些日志，或者在 Android 应用运行于设备或模拟器上时，在终端中运行 `adb logcat "*:S" ReactNative:V ReactNativeJS:V`。

#### 💡 自定义原生日志

如果你正在编写原生模块，并想为了调试给模块添加自定义日志，可以使用以下方法：

#### Android（Java/Kotlin）

在你的原生模块中，使用 `Log` 类添加可在 Logcat 中查看的日志：

```java
import android.util.Log;

private void log(String message) {
    Log.d("YourModuleName", message);
}
```

要在 Logcat 中查看这些日志，请使用以下命令，把 `YourModuleName` 替换为你的自定义标签：

```shell
adb logcat "*:S" ReactNative:V ReactNativeJS:V YourModuleName:D
```

#### iOS（Objective-C/Swift）

在你的原生模块中，使用 `NSLog` 记录自定义日志：

```objectivec
NSLog(@"YourModuleName: %@", message);
```

或者在 Swift 中：

```swift
print("YourModuleName: \(message)")
```

运行应用时，这些日志会出现在 Xcode 控制台中。

## 在原生 IDE 中调试

在处理原生代码时（例如编写原生模块），你可以从 Android Studio 或 Xcode 启动应用，并像构建标准原生应用那样使用原生调试功能（设置断点等）。

另一种选择是使用 React Native CLI 运行应用，并把原生 IDE（Android Studio 或 Xcode）的原生调试器附加到该进程。

### Android Studio

在 Android Studio 中，你可以通过菜单栏的“Run”选项、点击“Attach to Process...”并选择正在运行的 React Native 应用来实现。

### Xcode

在 Xcode 中点击顶部菜单栏的“Debug”，选择“Attach to process”选项，并在“Likely Targets”列表中选择该应用。
