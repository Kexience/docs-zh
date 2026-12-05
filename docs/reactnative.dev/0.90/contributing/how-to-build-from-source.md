---
source_url: https://reactnative.dev/contributing/how-to-build-from-source
source_hash: sha256:6c6bc1c2cccc2c833ba7213988fcfc6447db6c872936b9410b9ecbecdb15cee0
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 如何从源码构建

如果你想开发新特性/修复 bug、尝鲜尚未发布的最新特性，或者维护一个带有无法合并进核心的补丁的自有 fork，就需要从源码构建 React Native。

## Android

### 前置条件

要从源码构建，你需要安装 Android SDK。如果你已经按[配置开发环境](../environment-setup.md)指南做过，就已经准备好了。

无需另外安装特定版本的 NDK 或 CMake 之类的工具，因为 Android SDK 会**自动下载**从源码构建所需的一切。

### 把项目指向每夜构建版本

要使用 React Native 最新的修复与特性，可以把项目更新为使用每夜构建（nightly）版本：

```
yarn add react-native@nightly
```

这会把你的项目更新为使用每晚发布、包含最新改动的 React Native 每夜构建版本。

### 把项目改为从源码构建

无论使用稳定版还是每夜构建版，你消费的都是**预编译**产物。如果你改为从源码构建，以便直接测试自己对框架的改动，需要按下面的方式编辑 `android/settings.gradle` 文件：

```diff
  // ...
  include ':app'
  includeBuild('../node_modules/@react-native/gradle-plugin')

+ includeBuild('../node_modules/react-native') {
+     dependencySubstitution {
+         substitute(module("com.facebook.react:react-android")).using(project(":packages:react-native:ReactAndroid"))
+         substitute(module("com.facebook.react:react-native")).using(project(":packages:react-native:ReactAndroid"))
+         substitute(module("com.facebook.react:hermes-android")).using(project(":packages:react-native:ReactAndroid:hermes-engine"))
+         substitute(module("com.facebook.react:hermes-engine")).using(project(":packages:react-native:ReactAndroid:hermes-engine"))
+     }
+ }
```

### 补充说明

从源码构建可能耗时很久，尤其是首次构建，因为它需要下载约 200 MB 的产物并编译原生代码。

每次你更新仓库中的 `react-native` 版本时，构建目录都可能被删除，所有文件都会被重新下载。
为避免这种情况，你可以通过编辑 `~/.gradle/init.gradle` 文件来改变构建目录路径：

```groovy
gradle.projectsLoaded {
    rootProject.allprojects {
        buildDir = "/path/to/build/directory/${rootProject.name}/${project.name}"
    }
}
```

## 理由

使用 React Native 的推荐方式是始终升级到最新版本。我们对旧版本提供的支持[见支持策略](https://github.com/reactwg/react-native-releases/#releases-support-policy)。

从源码构建的方式应当用于：在向 React Native 提交 pull request 之前做端到端的修复验证；我们并不鼓励长期这样使用。尤其是 fork React Native，或把环境改成始终从源码构建，会让项目更难升级，整体开发者体验也更差。
