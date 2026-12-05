---
source_url: https://reactnative.dev/docs/debugging-release-builds
source_hash: sha256:60de37cf8e4bd984e67df183c6a29f89b11de43d7bd55e6f722d6e095090a5b5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 调试 release 构建

## 符号化堆栈跟踪

如果 React Native 应用在 release 构建中抛出未处理的异常，输出可能会被混淆且难以阅读。

```shell
07-15 10:58:25.820 18979 18998 E AndroidRuntime: FATAL EXCEPTION: mqt_native_modules
07-15 10:58:25.820 18979 18998 E AndroidRuntime: Process: com.awesomeproject, PID: 18979 07-15 10:58:25.820 18979 18998 E AndroidRuntime: com.facebook.react.common.JavascriptException: Failed, js engine: hermes, stack:
07-15 10:58:25.820 18979 18998 E AndroidRuntime: p@1:132161
07-15 10:58:25.820 18979 18998 E AndroidRuntime: p@1:132084
07-15 10:58:25.820 18979 18998 E AndroidRuntime: f@1:131854
07-15 10:58:25.820 18979 18998 E AndroidRuntime: anonymous@1:131119
```

在上面的堆栈跟踪中，像 `p@1:132161` 这样的条目是被压缩的函数名和字节码偏移量。要调试这些调用，我们想把它们转换为文件、行号和函数名，例如 `AwesomeProject/App.js:54:initializeMap`。这被称为**符号化（symbolication）**。

你可以通过把堆栈跟踪和生成的 source map 传给 [`metro-symbolicate`](https://www.npmjs.com/package/metro-symbolicate) 来符号化像上面这样的被压缩的函数名和字节码。

### 启用 source map

符号化堆栈跟踪需要 source map。请确保在目标平台的构建配置中启用了 source map。

#### Android

:::info
在 Android 上，source map 默认是**启用**的。
:::

要启用 source map 生成，请确保 `android/app/build.gradle` 中存在以下 `hermesFlags`。

```groovy
react {
    hermesFlags = ["-O", "-output-source-map"]
}
```

如果操作正确，你应该会在 Metro 构建输出中看到 source map 的输出位置。

```text
Writing bundle output to:, android/app/build/generated/assets/react/release/index.android.bundle
Writing sourcemap output to:, android/app/build/intermediates/sourcemaps/react/release/index.android.bundle.packager.map
```

#### iOS

:::info
在 iOS 上，source map 默认是**禁用**的。请使用以下说明来启用它们。
:::

要启用 source map 生成：

- 打开 Xcode 并编辑构建阶段 "Bundle React Native code and images"。
- 在其他 export 之上，添加一个 `SOURCEMAP_FILE` 条目，指定所需的输出路径。

```diff
+ export SOURCEMAP_FILE="$(pwd)/../main.jsbundle.map"
  WITH_ENVIRONMENT="../node_modules/react-native/scripts/xcode/with-environment.sh"
```

如果操作正确，你应该会在 Metro 构建输出中看到 source map 的输出位置。

```text
Writing bundle output to:, Build/Intermediates.noindex/ArchiveIntermediates/application/BuildProductsPath/Release-iphoneos/main.jsbundle
Writing sourcemap output to:, Build/Intermediates.noindex/ArchiveIntermediates/application/BuildProductsPath/Release-iphoneos/main.jsbundle.map
```

### 使用 `metro-symbolicate`

生成了 source map 之后，我们现在就可以转换堆栈跟踪了。

```shell
# Print usage instructions
npx metro-symbolicate

# From a file containing the stack trace
npx metro-symbolicate android/app/build/generated/sourcemaps/react/release/index.android.bundle.map < stacktrace.txt

# From adb logcat (Android)
adb logcat -d | npx metro-symbolicate android/app/build/generated/sourcemaps/react/release/index.android.bundle.map
```

### 关于 source map 的说明

- 构建过程可能会生成多个 source map。请确保使用示例所示位置中的那一个。
- 请确保你使用的 source map 与崩溃应用的准确提交相对应。源代码中的细微改动可能导致偏移量出现很大差异。
- 如果 `metro-symbolicate` 立即以成功状态退出，请确保输入来自管道或重定向，而不是来自终端。
