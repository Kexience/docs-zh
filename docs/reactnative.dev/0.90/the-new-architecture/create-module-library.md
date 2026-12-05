---
source_url: https://reactnative.dev/docs/the-new-architecture/create-module-library
source_hash: sha256:f4a4914321b867919dd40a2854a42a8beea7ab3319700ac7e883275d04bad4ef
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 为你的模块创建库

React Native 拥有丰富的库生态，可用来解决常见问题。我们在 [reactnative.directory](https://reactnative.directory) 网站收集 React Native 库，这是每位 React Native 开发者都值得收藏的好资源。

有时你正在开发的模块值得抽取成一个独立的库以便代码复用。这个库可能是你想在所有应用中复用的，可能是你想作为开源组件分发给生态的，甚至可能是你想出售的。

在本指南中，你将学到：

- 如何把模块抽取成库
- 如何使用 NPM 分发该库

## 把模块抽取成库

你可以使用 [`create-react-native-library`](https://callstack.github.io/react-native-builder-bob/create) 工具创建一个新库。这个工具会用所需的所有样板代码搭建一个新库：所有配置文件以及各平台所需的全部文件。它还自带一个友好的交互式菜单，引导你完成库的创建。

要把模块抽取成独立的库，可以按以下步骤操作：

1. 创建新库
2. 把代码从应用移到库中
3. 更新代码以反映新的结构
4. 发布它。

### 1. 创建库

1. 通过运行以下命令开始创建过程：

```sh
npx create-react-native-library@latest <Name of Your Library>
```

2. 为你的模块起一个名字。它必须是合法的 npm 名称，因此应全部小写。可以用 `-` 分隔单词。
3. 为包添加一段描述。
4. 继续填写表单，直到看到问题 _"What type of library do you want to develop?"_
![What type of Library](https://reactnative.dev/docs/assets/what-library.png)
5. 就本指南而言，选择 _Turbo module_ 选项。注意你既可以创建适用于新架构的库，也可以创建适用于旧架构的库。
6. 然后，你可以选择是要一个访问平台能力的库（Kotlin 与 Objective-C），还是一个共享的 C++ 库（Android 和 iOS 都用 C++）。
7. 最后，把 `Test App` 选为最后一个选项。这个选项会在库文件夹内创建一个已配置好的独立应用。

交互式提示完成后，工具会创建一个文件夹，在 Visual Studio Code 中它的结构大致如下：

你可以随意探索为你生成的代码。不过最重要的部分是：

- `android` 文件夹：Android 代码所在的位置
- `cpp` 文件夹：C++ 代码所在的位置
- `ios` 文件夹：iOS 代码所在的位置
- `src` 文件夹：JS 代码所在的位置。

`package.json` 已经配置好了我们提供给 `create-react-native-library` 工具的所有信息，包括包的名称和描述。注意 `package.json` 也已经配置好可以运行 Codegen。

```json
  "codegenConfig": {
    "name": "RN<your module name>Spec",
    "type": "all",
    "jsSrcsDir": "src",
    "outputDir": {
      "ios": "ios/generated",
      "android": "android/generated"
    },
    "android": {
      "javaPackageName": "com.<name-of-the-module>"
    }
  },
```

最后，库中已经包含了让库与 iOS 和 Android 链接所需的全部基础设施。

### 2. 从应用中复制代码过来

本指南的其余部分假设你的应用中有一个本地 Turbo 原生模块，它是按本站其他指南中的说明创建的：平台特定的 Turbo 原生模块，或[跨平台 Turbo 原生模块](./pure-cxx-modules.md)。但它同样适用于组件以及旧架构的模块和组件。你需要自行调整要复制和更新的文件。

1. **[旧架构的模块和组件不需要此步]** 把你的应用中 `specs` 文件夹里的代码移到 `create-react-native-library` 创建的 `src` 文件夹中。
2. 更新 `index.ts` 文件，正确导出 Turbo 原生模块规格，使其可以从库中访问。例如：

```ts
import NativeSampleModule from './NativeSampleModule';

export default NativeSampleModule;
```

3. 把原生模块复制过来：
   - 用你为原生模块在应用中编写的代码（如果有）替换 `android/src/main/java/com/<name-of-the-module>` 中的代码。
   - 用你为原生模块在应用中编写的代码（如果有）替换 `ios` 文件夹中的代码。
   - 用你为原生模块在应用中编写的代码（如果有）替换 `cpp` 文件夹中的代码。

4. **[旧架构的模块和组件不需要此步]** 把所有对旧规格名的引用更新为新规格名，即在库的 `package.json` 的 `codegenConfig` 字段中定义的那个。例如，如果在应用的 `package.json` 中你把 `codegenConfig.name` 设为 `AppSpecs`，而在库中它叫 `RNNativeSampleModuleSpec`，那么你必须把每一处 `AppSpecs` 都替换为 `RNNativeSampleModuleSpec`。

就是这样！你已经把所有必需的代码从应用中移出，放到了一个独立的库里。

## 测试你的库

`create-react-native-library` 附带一个实用的示例应用，它已经配置好可以正常使用该库。这是测试库的好方法！

如果你查看 `example` 文件夹，会发现它的结构与用 [`react-native-community/template`](https://github.com/react-native-community/template) 创建的新 React Native 应用相同。

要测试你的库：

1. 进入 `example` 文件夹。
2. 运行 `yarn install` 安装所有依赖。
3. 仅 iOS 需要安装 CocoaPods：`cd ios && pod install`。
4. 在 `example` 文件夹中运行 `yarn android` 构建并运行 Android。
5. 在 `example` 文件夹中运行 `yarn ios` 构建并运行 iOS。

## 把库作为本地模块使用

有些场景下，你可能想把库当作应用的本地模块复用，而不发布到 NPM。

这种情况下，你可能会遇到库与应用位于同一层级的情形。

```shell
Development
├── App
└── Library
```

在这种情况下，你同样可以使用 `create-react-native-library` 创建的库。

1. 把库添加到你的应用：进入 `App` 文件夹并运行 `yarn add ../Library`。
2. 仅 iOS 需要：进入 `App/ios` 文件夹并运行 `bundle exec pod install` 来安装依赖。
3. 更新 `App.tsx` 代码，导入库中的代码。例如：

```tsx
import NativeSampleModule from '../Library/src/index';
```

如果此时运行你的应用，Metro 会找不到它需要提供给应用的 JS 文件。这是因为 Metro 会从 `App` 文件夹开始运行，因而无法访问位于 `Library` 文件夹中的 JS 文件。要解决这个问题，我们按如下方式更新 `metro.config.js` 文件

```diff
const {getDefaultConfig, mergeConfig} = require('@react-native/metro-config');

/**
 * Metro configuration
 * https://reactnative.dev/docs/metro
 *
 * @type {import('metro-config').MetroConfig}
 */
+ const path = require('path');

- const config = {}
+ const config = {
+  // Make Metro able to resolve required external dependencies
+  watchFolders: [
+    path.resolve(__dirname, '../Library'),
+  ],
+  resolver: {
+    extraNodeModules: {
+      'react-native': path.resolve(__dirname, 'node_modules/react-native'),
+    },
+  },
+};

module.exports = mergeConfig(getDefaultConfig(__dirname), config);
```

`watchFolders` 配置告诉 Metro 额外监视某些路径中的文件和变化，这里是 `../Library` 路径，它包含你需要的 `src/index` 文件。
`resolver` 属性用于把应用所用的 React Native 代码提供给库。库可能会引用并导入 React Native 的代码：没有额外的 resolver，库中的导入就会失败。

此时，你就可以像往常一样构建并运行应用了：

- 在 `example` 文件夹中运行 `yarn android` 构建并运行 Android。
- 在 `example` 文件夹中运行 `yarn ios` 构建并运行 iOS。

## 在 NPM 上发布库

多亏 `create-react-native-library`，把所有内容发布到 NPM 的配置已经就绪。

1. 在模块中安装依赖：`yarn install`。
2. 运行 `yarn prepare` 构建库。
3. 用 `yarn release` 发布它。

过一会儿，你就能在 NPM 上找到你的库。要验证这一点，运行：

```bash
npm view <package.name>
```

其中 `package.name` 是你在初始化库时于 `package.json` 文件中设置的 `name`。

现在，你可以通过运行以下命令在应用中安装该库：

```bash
yarn add <package.name>
```

:::note
仅 iOS 需要：每当你安装带有原生代码的新模块时，都必须重新安装 CocoaPods，可运行 `bundle exec pod install`（推荐），如果你没有使用 Ruby 的 Bundler，则运行 `pod install`（不推荐）。
:::

恭喜！你发布了你的第一个 React Native 库。
