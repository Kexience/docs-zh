---
source_url: https://reactnative.dev/docs/out-of-tree-platforms
source_hash: sha256:6ec0a78cd8bdeb7e3f88e235ac0ac2ec84d672173c8c91514f85151d7ae7353f
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 独立于代码树的平台

React Native 不只适用于 Android 和 iOS 设备——我们的合作伙伴和社区维护着把 React Native 带到其他平台的项目，例如：

**来自合作伙伴**

- [React Native macOS](https://github.com/microsoft/react-native-macos) - 面向 macOS 和 Cocoa 的 React Native。
- [React Native Windows](https://github.com/microsoft/react-native-windows) - 面向 Microsoft 通用 Windows 平台（UWP）的 React Native。
- [React Native visionOS](https://github.com/callstack/react-native-visionos) - 面向 Apple visionOS 的 React Native。
- [React Native OpenHarmony](https://atomgit.com/CPF-RN/ohos_react_native) - 面向 OpenHarmony 的 React Native。

**来自社区**

- [React Native tvOS](https://github.com/react-native-tvos/react-native-tvos) - 面向 Apple TV 和 Android TV 设备的 React Native。
- [React Native Web](https://github.com/necolas/react-native-web) - 使用 React DOM 在 Web 上运行 React Native。
- [React Native Skia](https://github.com/react-native-skia/react-native-skia) - 使用 [Skia](https://skia.org/) 作为渲染器的 React Native。目前支持 Linux 和 macOS。

## 创建你自己的 React Native 平台

从零创建一个 React Native 平台的过程目前还没有很好的文档——新架构和 [Fabric](architecture/fabric-renderer.md)的目标之一就是让维护平台变得更容易。

### 打包

从 React Native 0.57 起，你可以向 React Native 的 JavaScript 打包器 [Metro](https://metrobundler.dev/) 注册你的 React Native 平台。这意味着你可以把 `--platform example` 传给 `npx react-native bundle`，它会查找后缀为 `.example.js` 的 JavaScript 文件。

要用 RNPM 注册你的平台，你的模块名必须匹配以下模式之一：

- `react-native-example` - 它会搜索所有以 `react-native-` 开头的顶层模块
- `@org/react-native-example` - 它会在任何 scope 下搜索以 `react-native-` 开头的模块
- `@react-native-example/module` - 它会在名称以 `@react-native-` 开头的 scope 下的所有模块中搜索

你的 `package.json` 中还必须有这样一条记录：

```json
{
  "rnpm": {
    "haste": {
      "providesModuleNodeModules": ["react-native-example"],
      "platforms": ["example"]
    }
  }
}
```

`"providesModuleNodeModules"` 是一个会被添加到 Haste 模块搜索路径的模块数组，而 `"platforms"` 是一个会被添加为有效平台的后缀数组。
