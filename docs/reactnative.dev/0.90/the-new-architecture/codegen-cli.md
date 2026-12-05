---
source_url: https://reactnative.dev/docs/the-new-architecture/codegen-cli
source_hash: sha256:d8c2868114c8871f200c4f248417260f4884c9ca2047de9d3ea709b70b9c025f
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Codegen CLI

调用 Gradle 或手动执行脚本可能很难记住，而且需要大量繁琐步骤。

为了简化这些操作，我们创建了一个 CLI 工具来帮你运行这些任务：**Codegen** CLI。该命令会为你的项目运行 [@react-native/codegen](https://www.npmjs.com/package/@react-native/codegen)。可用选项如下：

```sh
npx @react-native-community/cli codegen --help
Usage: rnc-cli codegen [options]

Options:
  --verbose            Increase logging verbosity
  --path <path>        Path to the React Native project root. (default: "/Users/MyUsername/projects/my-app")
  --platform <string>  Target platform. Supported values: "android", "ios", "all". (default: "all")
  --outputPath <path>  Path where generated artifacts will be output to.
  -h, --help           display help for command
```

## 示例

- 从当前工作目录读取 `package.json`，根据其中的 codegenConfig 生成代码。

```shell
npx @react-native-community/cli codegen
```

- 从当前工作目录读取 `package.json`，把 iOS 代码生成到 codegenConfig 中定义的位置。

```shell
npx @react-native-community/cli codegen --platform ios
```

- 从 `third-party/some-library` 读取 `package.json`，把 Android 代码生成到 `third-party/some-library/android/generated`。

```shell
npx @react-native-community/cli codegen \
    --path third-party/some-library \
    --platform android \
    --outputPath third-party/some-library/android/generated
```

## 把生成的代码包含进库中

Codegen CLI 对库开发者来说是个很棒的工具。可以用它先睹为快地查看生成的代码，看看需要实现哪些接口。

通常生成的代码不会被包含在库里，而是由使用该库的应用在构建时负责运行 Codegen。
对大多数情况来说这是不错的方案，但 Codegen 也提供了一种机制，可以通过 `includesGeneratedCode` 属性把生成的代码包含在库自身中。

理解使用 `includesGeneratedCode = true` 的影响很重要。包含生成的代码会带来若干好处，例如：

- 不需要依赖应用为你运行 **Codegen**，生成的代码始终都在。
- 实现文件始终与生成的接口保持一致（这使你的库代码更能抵御 codegen 中的 API 变化）。
- 在 Android 上支持两种架构时，不需要包含两套文件。你可以只保留新架构那一套，它保证向后兼容。
- 由于所有原生代码都在，可以把库的原生部分作为预构建产物分发。

另一方面，你还需要注意一个缺点：

- 生成的代码会使用你库中定义的 React Native 版本。因此，如果你的库随 React Native 0.76 发布，生成的代码就会基于该版本。这可能意味着生成的代码与应用使用的**先前** React Native 版本不兼容（例如运行在 React Native 0.75 上的应用）。

## 启用 `includesGeneratedCode`

要启用这套方案：

- 在 `package.json` 文件中库的 `codegenConfig` 字段里添加 `includesGeneratedCode` 属性，把它的值设为 `true`。
- 使用 codegen CLI 在本地运行 **Codegen**。
- 更新 `package.json`，把生成的代码包含进去。
- 更新 `podspec`，把生成的代码包含进去。
- 更新 `build.Gradle` 文件，把生成的代码包含进去。
- 更新 `react-native.config.js` 中的 `cmakeListsPath`，让 Gradle 不去构建目录里查找 CMakeLists 文件，而是在你的 outputDir 中查找。
