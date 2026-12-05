---
source_url: https://docs.expo.dev/workflow/logging
source_hash: sha256:f62891851253c0f901efd1bdea81c4df4104c0becf6cc6d7550685b7764fa2a0
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 查看日志

了解在使用 Expo CLI 时如何查看日志，以及 Android Studio 和 Xcode 中的原生日志、系统日志。

React Native 应用中的日志与浏览器中类似，你可以使用 `console.log`、`console.warn` 和 `console.error`。不过有时你可能想更深入地挖掘应用内部正在发生的事情，这时就可以使用**原生日志**和**系统日志**。

## 控制台日志

当你运行 `npx expo start` 并连接设备后，控制台日志会显示在终端进程中。这些日志通过 WebSocket 从运行时发送给 Expo CLI，因此保真度不如把开发者工具直接连接到引擎。

通过创建带 [Hermes](https://docs.expo.dev/guides/using-hermes.md) 的开发构建，并[连接检查器](https://docs.expo.dev/guides/using-hermes.md#javascript-debugger)，你可以查看**高保真**日志并使用 `console.table` 之类的高级日志函数。

### 在生产模式下查看控制台日志

当你用 [`npx expo start --no-dev`](./development-mode.md#production-mode) 启动应用时，控制台日志不会出现在 Expo CLI 终端里。把日志转发给 Expo CLI 的运行时代码只在开发模式下运行，且无法在生产模式下重新启用。不过 `console.log` 仍会写入设备上的原生日志。要查看这些日志，Android 上使用 `adb logcat`，iOS 上使用“控制台”应用。分步说明见[查看原生日志](../debugging/runtime-issues.md#viewing-native-logs)。

## 原生日志

在本地编译原生应用后，你可以在 Android Studio 和 Xcode 中查看原生运行时的日志。更多信息见[原生调试](../debugging/runtime-issues.md#native-debugging)。

## 系统日志

虽然通常没有必要，但如果你想查看设备上发生的一切日志，例如连其他应用和操作系统的日志都看，可以使用以下命令：

```sh
# npm
# Show system logs for an Android device with adb logcat
npx react-native log-android
# Show system logs for an iOS device
npx react-native log-ios

# yarn
# Show system logs for an Android device with adb logcat
yarn dlx react-native log-android
# Show system logs for an iOS device
yarn dlx react-native log-ios

# pnpm
# Show system logs for an Android device with adb logcat
pnpm dlx react-native log-android
# Show system logs for an iOS device
pnpm dlx react-native log-ios

# bun
# Show system logs for an Android device with adb logcat
bunx react-native log-android
# Show system logs for an iOS device
bunx react-native log-ios
```
