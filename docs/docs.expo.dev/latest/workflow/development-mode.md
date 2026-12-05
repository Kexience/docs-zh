---
source_url: https://docs.expo.dev/workflow/development-mode
source_hash: sha256:52c81fcddbf0473cd4efcaace6f64639c04028adb853c4bbad62b87681409bcf
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 开发模式与生产模式

了解如何以开发模式或生产模式运行项目。

你的项目始终运行在**开发**模式或**生产**模式下。默认情况下，用 `npx expo start` 在本地运行项目处于开发模式；而发布的项目（通过 `eas update`）以及任何独立应用都运行在生产模式下。

**开发模式**会给出有用的警告，并提供让开发和调试更轻松的工具。**生产模式**会[压缩你的代码](https://docs.expo.dev/guides/customizing-metro.md#minification)，更接近应用在最终用户设备上的真实性能表现。下面我们逐一细看这两种模式，并了解如何在它们之间切换。

## 开发模式

React Native 提供了一些非常有用的开发工具：Chrome 中的远程 JavaScript 调试、实时重载、热重载，以及与你熟悉的 Chrome 检查器类似的元素检查器。关于如何使用这些工具，见[调试](../debugging/runtime-issues.md)。

开发模式还会在应用运行时执行校验并给出警告，例如你使用了已废弃的属性，或者忘了给组件传入必需的属性。下面的视频演示了 Android Emulator 和 iOS Simulator 上元素检查器与性能监视器的实际效果：

> **这是有代价的：应用在开发模式下运行更慢。**  
> 你可以通过 Expo CLI 开关它，参见[生产模式](./development-mode.md#production-mode)。切换之后要关闭并重新打开应用才会生效。**任何时候测试应用性能，都务必关闭开发模式**。

### 查看开发者菜单

该菜单集中提供大量功能，让开发和调试轻松得多。关于在 Android 和 iOS 上如何打开它，见[开发者菜单](../debugging/tools.md#developer-menu)。

## 生产模式

生产模式在两种场景下最有用：

-   测试应用性能，因为开发模式会让应用明显变慢。
-   捕捉只在生产环境出现的 bug。

模拟项目在最终用户设备上运行效果的最简单方式，是使用以下命令：

```sh
# npm
npx expo start --no-dev --minify

# yarn
yarn expo start --no-dev --minify

# pnpm
pnpm expo start --no-dev --minify

# bun
bun expo start --no-dev --minify
```

它会以生产模式运行应用的 JavaScript（这会告诉 Metro bundler 把 `__DEV__` 环境变量设为 `false`，另外还做了一些其他处理）。`--minify` 标志会压缩应用，同时去掉注释、格式化和未使用代码之类的冗余数据。如果你的独立应用出现错误或崩溃，用这个命令运行项目可以帮你省下大量排查根因的时间。

> 在生产模式下，控制台日志不会出现在 Expo CLI 终端中。要通过设备上的原生日志查看它们，见[在生产模式下查看控制台日志](./logging.md#view-console-logs-in-production-mode)。

要完全编译生产版应用，见[编译 Android](https://docs.expo.dev/more/expo-cli.md#compiling-android) 和[编译 iOS](https://docs.expo.dev/more/expo-cli.md#compiling-ios)。
