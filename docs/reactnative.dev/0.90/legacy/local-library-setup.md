---
source_url: https://reactnative.dev/docs/legacy/local-library-setup
source_hash: sha256:089541127023d789cfdc89bc43d4bbc29573495da192317eb0e54cbcfff3b178
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 本地库（local library）搭建

本地库是包含视图或模块的库，它存在于你的应用本地，不发布到任何注册表。与视图和模块的传统搭建方式不同，本地库与你的应用原生代码是解耦的。

本地库创建在 `android/` 和 `ios/` 文件夹之外，并利用自动链接来与应用集成。使用本地库后的结构可能如下：

```plaintext
MyApp
├── node_modules
├── modules <-- folder for your local libraries
│ └── awesome-module <-- your local library
├── android
├── ios
├── src
├── index.js
└── package.json
```

由于本地库的代码位于 `android/` 和 `ios/` 文件夹之外，将来升级 React Native 版本、复制到其他项目等都会更容易。

创建本地库我们会使用 [create-react-native-library](https://callstack.github.io/react-native-builder-bob/create)。这个工具包含所有必需的模板。

### 入门

在你的 React Native 应用根目录内运行以下命令：

```shell
npx create-react-native-library@latest awesome-module
```

其中 `awesome-module` 是你给新模块起的名字。走完提示流程后，你的项目根目录下会多出一个名为 `modules` 的文件夹，里面就是新模块。

### 链接

默认情况下，生成的库会自动链接到项目中：使用 Yarn 时通过 `link:` 协议，使用 npm 时通过 `file:`：

#### npm

```json
"dependencies": {
  "awesome-module": "file:./modules/awesome-module"
}
```

#### Yarn

```json
"dependencies": {
  "awesome-module": "link:./modules/awesome-module"
}
```

这会在 `node_modules` 下为库创建一个符号链接，从而使自动链接生效。

### 安装依赖

要链接该模块，你需要安装依赖：

#### npm

```shell
npm install
```

#### Yarn

```shell
yarn install
```

### 在应用中使用模块

要在应用中使用该模块，可以按名称导入它：

```js
import {multiply} from 'awesome-module';
```
