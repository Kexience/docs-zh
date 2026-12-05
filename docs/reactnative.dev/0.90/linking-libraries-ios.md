---
source_url: https://reactnative.dev/docs/linking-libraries-ios
source_hash: sha256:f49f94e0b4aba27d433c7b93255846a84fbeca0e7ccc4c7572fc84d522c8af06
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 链接库

并非每个应用都会用到全部原生能力，而把所有支持这些特性的代码都包含进来会影响二进制体积……但我们仍然希望支持你在需要时随时添加这些特性。

基于这一思路，我们把其中许多特性以独立静态库的形式开放出来。

对于大多数库来说，操作就像拖入两个文件一样快，有时还需要第三步，但不会更多了。

:::note
我们随 React Native 一起发布的所有库都位于仓库根目录的 `Libraries` 文件夹中。其中一些是纯 JavaScript 的，你只需要 `require` 它即可。
其他库还依赖一些原生代码，这种情况下你必须把这些文件添加到你的应用中，否则应用一旦尝试使用该库就会抛出错误。
:::

## 下面是链接包含原生代码的库所需的几个步骤

### 自动链接

安装一个带原生依赖的库：

```shell
npm install <library-with-native-dependencies> --save
```

:::info
`--save` 或 `--save-dev` 标志在这一步非常重要。React Native 会根据你 `package.json` 文件中的 `dependencies` 和 `devDependencies` 来链接你的库。
:::

就这么简单！下次构建应用时，原生代码就会借助[自动链接](https://github.com/react-native-community/cli/blob/main/docs/autolinking.md)机制被链接进去。

### 手动链接

#### 第 1 步

如果该库含有原生代码，它的文件夹里一定有一个 `.xcodeproj` 文件。把这个文件拖到 Xcode 中的项目里（通常在 Xcode 的 `Libraries` 分组下）；

![](https://reactnative.dev/docs/assets/AddToLibraries.png)

#### 第 2 步

点击你的主项目文件（即代表 `.xcodeproj` 的那个），选择 `Build Phases`，然后从你所导入库的 `Products` 文件夹中把静态库拖到 `Link Binary With Libraries`

![](https://reactnative.dev/docs/assets/AddToBuildPhases.png)

#### 第 3 步

并非每个库都需要这一步，你需要考虑的是：

_我在编译时是否需要知道该库的内容？_

也就是说，你是在原生侧使用这个库，还是只在 JavaScript 中使用？如果只在 JavaScript 中使用，那就大功告成了！

如果你确实需要从原生侧调用它，那么我们需要知道该库的头文件。为此，你要打开项目的文件，选择 `Build Settings` 并搜索 `Header Search Paths`。在那里你应该包含该库的路径。（本文档过去建议使用 `recursive`，但现在不再推荐这样做，因为它可能导致难以察觉的构建失败，尤其是在使用 CocoaPods 时。）

![](https://reactnative.dev/docs/assets/AddToSearchPaths.png)
