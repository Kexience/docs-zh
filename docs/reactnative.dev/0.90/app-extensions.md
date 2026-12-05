---
source_url: https://reactnative.dev/docs/app-extensions
source_hash: sha256:06dd9e2d505485e73a221eb6f47c1391b68c685f873390a9d4e5ef53c8d3334e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# App 扩展

App 扩展让你可以在主应用之外提供自定义功能和内容。iOS 上有不同类型的 app 扩展，它们都在 [App Extension Programming Guide](https://developer.apple.com/library/archive/documentation/General/Conceptual/ExtensibilityPG/index.html) 中有所介绍。在本指南中，我们将简要介绍如何在 iOS 上利用 app 扩展。

## 扩展中的内存使用

由于这些扩展是在常规应用沙箱之外加载的，很可能会有多个这样的 app 扩展同时被加载。如你所料，这些扩展的内存使用上限很小。在开发 app 扩展时请牢记这一点。始终强烈建议你在真实设备上测试应用，在开发 app 扩展时更是如此：开发者常常发现自己的扩展在 iOS 模拟器上工作正常，却收到用户反馈说他们的扩展在真实设备上无法加载。

### 今天小组件（Today widget）

今天小组件的内存限制是 16 MB。实际情况是，使用 React Native 实现的今天小组件可能运行不稳定，因为内存使用量往往过高。如果你的今天小组件超出了内存限制，你会看到 'Unable to Load' 的提示：

![](https://reactnative.dev/docs/assets/TodayWidgetUnableToLoad.jpg)

务必在真实设备上测试你的 app 扩展，但要注意这可能还不够，尤其是在处理今天小组件时。debug 配置的构建更容易超出内存限制，而 release 配置的构建不会立刻失败。我们强烈建议你使用 [Xcode 的 Instruments](https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/InstrumentsUserGuide/index.html) 分析你的真实内存使用情况，因为你 release 配置的构建很可能已经非常接近 16 MB 的限制。在这种情况下，执行一些常见操作（例如从 API 获取数据）就可能迅速超出 16 MB 的限制。

想试验 React Native 今天小组件实现的上限，可以试着扩展 [react-native-today-widget](https://github.com/matejkriz/react-native-today-widget/) 中的示例项目。

### 其他 app 扩展

其他类型的 app 扩展拥有比今天小组件更大的内存限制。例如，自定义键盘扩展限制为 48 MB，分享扩展限制为 120 MB。用 React Native 实现这类 app 扩展更为可行。一个概念验证示例是 [react-native-ios-share-extension](https://github.com/andrewsardone/react-native-ios-share-extension)。
