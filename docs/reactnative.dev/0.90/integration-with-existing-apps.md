---
source_url: https://reactnative.dev/docs/integration-with-existing-apps
source_hash: sha256:f9803a9fd271b95124350b58597d1c1f900642c668bb9e49b6f57cbee73b8f3b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 与现有应用集成

当你要从零开始构建一个新的移动应用时，React Native 非常合适。不过，它同样适合向已有的原生应用中加入单个视图或用户流程。只需几个步骤，你就能添加基于 React Native 的新功能、屏幕、视图等。

具体步骤因目标平台而异。

#### Kotlin

## 关键概念

将 React Native 组件集成到你的 Android 应用中的关键步骤是：

1. 设置正确的目录结构。
2. 安装必要的 NPM 依赖。
3. 将 React Native 添加到你的 Gradle 配置中。
4. 为你的第一个 React Native 屏幕编写 TypeScript 代码。
5. 使用 ReactActivity 将 React Native 与你的 Android 代码集成。
6. 通过运行打包器并查看应用运行效果来测试集成。

## 使用社区模板

在跟随本指南操作时，我们建议你以 [React Native 社区模板](https://github.com/react-native-community/template/) 作为参考。该模板包含一个**最小化的 Android 应用**，可帮助你理解如何将 React Native 集成到已有的 Android 应用中。

## 前置条件

请按照[搭建开发环境](./set-up-your-environment.md)以及[不使用框架使用 React Native](./getting-started-without-a-framework.md) 中的指南，为构建 Android 版 React Native 应用配置好开发环境。
本指南还假定你熟悉 Android 开发的基础知识，例如创建 Activity 和编辑 `AndroidManifest.xml` 文件。

## 1. 设置目录结构

为确保流程顺畅，请为集成后的 React Native 项目新建一个文件夹，然后**把你现有的 Android 项目**移动到 `/android` 子文件夹中。

## 2. 安装 NPM 依赖

进入根目录并运行以下命令：

`shell`

```bash
curl -O https://raw.githubusercontent.com/react-native-community/template/refs/heads/${getTemplateBranchNameForCurrentVersion()}/template/package.json
```

这会把[社区模板中的 `package.json` 文件](https://reactnative.dev/docs/template/package.json)复制到你的项目中。

接下来，运行以下命令安装 NPM 包：

#### npm

```shell
npm install
```

#### Yarn

```shell
yarn install
```

安装过程会创建一个新的 `node_modules` 文件夹。该文件夹存放构建项目所需的全部 JavaScript 依赖。

把 `node_modules/` 添加到你的 `.gitignore` 文件中（这里是[社区默认文件](https://reactnative.dev/docs/template/_gitignore)）。

## 3. 将 React Native 添加到你的应用

### 配置 Gradle

React Native 使用 React Native Gradle Plugin 来配置你的依赖和项目设置。

首先，我们通过添加以下几行来编辑你的 `settings.gradle` 文件（参考[社区模板](https://reactnative.dev/docs/template/android/settings.gradle)中的建议）：

```groovy
// Configures the React Native Gradle Settings plugin used for autolinking
pluginManagement { includeBuild("../node_modules/@react-native/gradle-plugin") }
plugins { id("com.facebook.react.settings") }
extensions.configure(com.facebook.react.ReactSettingsExtension){ ex -> ex.autolinkLibrariesFromCommand() }
// If using .gradle.kts files:
// extensions.configure<com.facebook.react.ReactSettingsExtension> { autolinkLibrariesFromCommand() }
includeBuild("../node_modules/@react-native/gradle-plugin")

// Include your existing Gradle modules here.
// include(":app")
```

然后你需要打开顶层的 `build.gradle`，加入这一行（参考[社区模板](https://reactnative.dev/docs/template/android/build.gradle)中的建议）：

```diff
buildscript {
    repositories {
        google()
        mavenCentral()
    }
    dependencies {
        classpath("com.android.tools.build:gradle:7.3.1")
+       classpath("com.facebook.react:react-native-gradle-plugin")
    }
}
```

这样可以确保 React Native Gradle Plugin（RNGP）在你的项目中可用。
最后，在你的应用的 `build.gradle` 文件中加入以下几行（这是另一个 `build.gradle` 文件，通常位于 `app` 文件夹内，你可以[参考社区模板文件](https://reactnative.dev/docs/template/android/build.gradle)）：

```diff
apply plugin: "com.android.application"
+apply plugin: "com.facebook.react"

repositories {
    mavenCentral()
}

dependencies {
    // Other dependencies here
+   // Note: we intentionally don't specify the version number here as RNGP will take care of it.
+   // If you don't use the RNGP, you'll have to specify version manually.
+   implementation("com.facebook.react:react-android")
+   implementation("com.facebook.react:hermes-android")
}

+react {
+   // Needed to enable Autolinking - https://github.com/react-native-community/cli/blob/master/docs/autolinking.md
+   autolinkLibrariesWithApp()
+}
```

最后，打开你的应用的 `gradle.properties` 文件并添加以下行（这里是[社区模板文件作为参考](https://reactnative.dev/docs/template/android/gradle.properties)）：

```diff
+reactNativeArchitectures=armeabi-v7a,arm64-v8a,x86,x86_64
+newArchEnabled=true
+hermesEnabled=true
```

### 配置你的清单文件

首先，确保你的 `AndroidManifest.xml` 中拥有 Internet 权限：

```diff
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

+   <uses-permission android:name="android.permission.INTERNET" />

    <application
      android:name=".MainApplication">
    </application>
</manifest>
```

然后你需要在 **debug** 的 `AndroidManifest.xml` 中启用[明文流量（cleartext traffic）](https://developer.android.com/training/articles/security-config#CleartextTrafficPermitted)：

```diff
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <application
+       android:usesCleartextTraffic="true"
+       tools:targetApi="28"
    />
</manifest>
```

和往常一样，这里附上社区模板中的 AndroidManifest.xml 文件作为参考：[main](https://reactnative.dev/docs/template/android/app/src/main/AndroidManifest.xml) 与 [debug](https://reactnative.dev/docs/template/android/app/src/debug/AndroidManifest.xml)。

这之所以必要，是因为你的应用会通过 HTTP 与本地的打包器 [Metro](https://metrobundler.dev/) 通信。

请确保只把这项配置加到 **debug** 清单中。

## 4. 编写 TypeScript 代码

现在我们将实际修改原生 Android 应用以集成 React Native。

我们要写的第一段代码，是将要集成到应用中的新屏幕的实际 React Native 代码。

### 创建 `index.js` 文件

首先，在 React Native 项目的根目录下创建一个空的 `index.js` 文件。

`index.js` 是 React Native 应用的起点，它始终是必需的。它可以是一个小文件，只 `import` 属于你的 React Native 组件或应用的其他文件；也可以包含全部所需代码。

我们的 index.js 应该如下所示（这里是[社区模板文件作为参考](https://reactnative.dev/docs/template/index.js)）：

```js
import {AppRegistry} from 'react-native';
import App from './App';

AppRegistry.registerComponent('HelloWorld', () => App);
```

### 创建 `App.tsx` 文件

我们来创建一个 `App.tsx` 文件。这是一个 [TypeScript](https://www.typescriptlang.org/) 文件，可以包含 [JSX](https://reactnative.dev/docs/<https:/en.wikipedia.org/wiki/JSX_(JavaScript)>) 表达式。它包含我们将集成到 Android 应用中的根 React Native 组件（[链接](https://reactnative.dev/docs/template/App.tsx)）：

```tsx
import {type JSX} from 'react';
import {
  SafeAreaView,
  ScrollView,
  StatusBar,
  StyleSheet,
  Text,
  useColorScheme,
  View,
} from 'react-native';
import {
  Colors,
  DebugInstructions,
  Header,
  ReloadInstructions,
} from 'react-native/Libraries/NewAppScreen';

function App(): JSX.Element {
  const isDarkMode = useColorScheme() === 'dark';

  const backgroundStyle = {
    backgroundColor: isDarkMode ? Colors.darker : Colors.lighter,
  };

  return (
    <SafeAreaView style={backgroundStyle}>
      <StatusBar
        barStyle={isDarkMode ? 'light-content' : 'dark-content'}
        backgroundColor={backgroundStyle.backgroundColor}
      />
      <ScrollView
        contentInsetAdjustmentBehavior="automatic"
        style={backgroundStyle}>
        <Header />
        <View
          style={{
            backgroundColor: isDarkMode
              ? Colors.black
              : Colors.white,
            padding: 24,
          }}>
          <Text style={styles.title}>Step One</Text>
          <Text>
            Edit <Text style={styles.bold}>App.tsx</Text> to
            change this screen and see your edits.
          </Text>
          <Text style={styles.title}>See your changes</Text>
          <ReloadInstructions />
          <Text style={styles.title}>Debug</Text>
          <DebugInstructions />
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  title: {
    fontSize: 24,
    fontWeight: '600',
  },
  bold: {
    fontWeight: '700',
  },
});

export default App;
```

这里是[社区模板文件作为参考](https://reactnative.dev/docs/template/App.tsx)。

## 5. 与你的 Android 代码集成

现在我们需要添加一些原生代码，以启动 React Native 运行时并让它渲染我们的 React 组件。

### 更新你的 Application 类

首先，我们需要更新你的 `Application` 类，按如下方式正确初始化 React Native：

#### Java

```diff
package <your-package-here>;

import android.app.Application;
+import com.facebook.react.PackageList;
+import com.facebook.react.ReactApplication;
+import com.facebook.react.ReactHost;
+import com.facebook.react.ReactNativeHost;
+import com.facebook.react.ReactPackage;
+import com.facebook.react.defaults.DefaultNewArchitectureEntryPoint;
+import com.facebook.react.defaults.DefaultReactHost;
+import com.facebook.react.defaults.DefaultReactNativeHost;
+import com.facebook.soloader.SoLoader;
+import com.facebook.react.soloader.OpenSourceMergedSoMapping
+import java.util.List;

-class MainApplication extends Application {
+class MainApplication extends Application implements ReactApplication {
+ @Override
+ public ReactNativeHost getReactNativeHost() {
+   return new DefaultReactNativeHost(this) {
+     @Override
+     protected List<ReactPackage> getPackages() { return new PackageList(this).getPackages(); }
+     @Override
+     protected String getJSMainModuleName() { return "index"; }
+     @Override
+     public boolean getUseDeveloperSupport() { return BuildConfig.DEBUG; }
+     @Override
+     protected boolean isNewArchEnabled() { return BuildConfig.IS_NEW_ARCHITECTURE_ENABLED; }
+     @Override
+     protected Boolean isHermesEnabled() { return BuildConfig.IS_HERMES_ENABLED; }
+   };
+ }

+ @Override
+ public ReactHost getReactHost() {
+   return DefaultReactHost.getDefaultReactHost(getApplicationContext(), getReactNativeHost());
+ }

  @Override
  public void onCreate() {
    super.onCreate();
+   SoLoader.init(this, OpenSourceMergedSoMapping);
+   if (BuildConfig.IS_NEW_ARCHITECTURE_ENABLED) {
+     DefaultNewArchitectureEntryPoint.load();
+   }
  }
}
```

#### Kotlin

```diff
// package <your-package-here>

import android.app.Application
+import com.facebook.react.PackageList
+import com.facebook.react.ReactApplication
+import com.facebook.react.ReactHost
+import com.facebook.react.ReactNativeHost
+import com.facebook.react.ReactPackage
+import com.facebook.react.defaults.DefaultNewArchitectureEntryPoint.load
+import com.facebook.react.defaults.DefaultReactHost.getDefaultReactHost
+import com.facebook.react.defaults.DefaultReactNativeHost
+import com.facebook.soloader.SoLoader
+import com.facebook.react.soloader.OpenSourceMergedSoMapping

-class MainApplication : Application() {
+class MainApplication : Application(), ReactApplication {

+ override val reactNativeHost: ReactNativeHost =
+      object : DefaultReactNativeHost(this) {
+        override fun getPackages(): List<ReactPackage> = PackageList(this).packages
+        override fun getJSMainModuleName(): String = "index"
+        override fun getUseDeveloperSupport(): Boolean = BuildConfig.DEBUG
+        override val isNewArchEnabled: Boolean = BuildConfig.IS_NEW_ARCHITECTURE_ENABLED
+        override val isHermesEnabled: Boolean = BuildConfig.IS_HERMES_ENABLED
+      }

+ override val reactHost: ReactHost
+   get() = getDefaultReactHost(applicationContext, reactNativeHost)

  override fun onCreate() {
    super.onCreate()
+   SoLoader.init(this, OpenSourceMergedSoMapping)
+   if (BuildConfig.IS_NEW_ARCHITECTURE_ENABLED) {
+     load()
+   }
  }
}
```

和往常一样，这里是 [`MainApplication.kt` 社区模板文件作为参考](https://reactnative.dev/docs/template/android/app/src/main/java/com/helloworld/MainApplication.kt)。

#### 创建 `ReactActivity`

最后，我们需要创建一个新的 `Activity`，让它继承 `ReactActivity` 并承载 React Native 代码。该 activity 负责启动 React Native 运行时并渲染 React 组件。

#### Java

```java
// package <your-package-here>;

import com.facebook.react.ReactActivity;
import com.facebook.react.ReactActivityDelegate;
import com.facebook.react.defaults.DefaultNewArchitectureEntryPoint;
import com.facebook.react.defaults.DefaultReactActivityDelegate;

public class MyReactActivity extends ReactActivity {

    @Override
    protected String getMainComponentName() {
        return "HelloWorld";
    }

    @Override
    protected ReactActivityDelegate createReactActivityDelegate() {
        return new DefaultReactActivityDelegate(this, getMainComponentName(), DefaultNewArchitectureEntryPoint.getFabricEnabled());
    }
}
```

#### Kotlin

```kotlin
// package <your-package-here>

import com.facebook.react.ReactActivity
import com.facebook.react.ReactActivityDelegate
import com.facebook.react.defaults.DefaultNewArchitectureEntryPoint.fabricEnabled
import com.facebook.react.defaults.DefaultReactActivityDelegate

class MyReactActivity : ReactActivity() {

    override fun getMainComponentName(): String = "HelloWorld"

    override fun createReactActivityDelegate(): ReactActivityDelegate =
        DefaultReactActivityDelegate(this, mainComponentName, fabricEnabled)
}
```

和往常一样，这里是 [`MainActivity.kt` 社区模板文件作为参考](https://reactnative.dev/docs/template/android/app/src/main/java/com/helloworld/MainActivity.kt)。

每当你创建新的 Activity 时，都需要把它添加到 `AndroidManifest.xml` 文件中。你还需要把 `MyReactActivity` 的主题设置为 `Theme.AppCompat.Light.NoActionBar`（或任何非 ActionBar 主题），否则应用会在你的 React Native 屏幕之上渲染一个 ActionBar：

```diff
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />

    <application
      android:name=".MainApplication">

+     <activity
+       android:name=".MyReactActivity"
+       android:label="@string/app_name"
+       android:theme="@style/Theme.AppCompat.Light.NoActionBar">
+     </activity>
    </application>
</manifest>
```

现在你的 activity 已准备好运行一些 JavaScript 代码了。

## 6. 测试你的集成

你已经完成了将 React Native 与你的应用集成的所有基本步骤。现在我们将启动 [Metro 打包器](https://metrobundler.dev/)，把你的 TypeScript 应用代码构建成一个 bundle。Metro 的 HTTP 服务器会把 bundle 从你开发环境中的 `localhost` 共享给模拟器或设备。这样就能实现[热重载](https://reactnative.dev/blog/2016/03/24/introducing-hot-reloading)。

首先，你需要在项目根目录下创建 `metro.config.js` 文件，内容如下：

```js
const {getDefaultConfig} = require('@react-native/metro-config');
module.exports = getDefaultConfig(__dirname);
```

你可以查看社区模板中的 [`metro.config.js` 文件](https://reactnative.dev/docs/template/metro.config.js)作为参考。

配置文件就位后，就可以运行打包器了。在项目的根目录下运行以下命令：

#### npm

```shell
npm start
```

#### Yarn

```shell
yarn start
```

现在像往常一样构建并运行你的 Android 应用。

进入应用中由 React 驱动的 Activity 后，它应该会从开发服务器加载 JavaScript 代码并显示：

### 在 Android Studio 中创建 release 构建

你也可以用 Android Studio 创建 release 构建！这和你为原有的原生 Android 应用创建 release 构建一样快捷。

React Native Gradle Plugin 会负责把 JS 代码打包进你的 APK/App Bundle。

如果你不使用 Android Studio，可以用以下命令创建 release 构建：

```
cd android
# For a Release APK
./gradlew :app:assembleRelease
# For a Release AAB
./gradlew :app:bundleRelease
```

### 接下来做什么？

到这里你可以像往常一样继续开发你的应用。参考我们的[调试](./debugging.md)和[部署](./running-on-device.md)文档，了解有关使用 React Native 的更多内容。

#### Apple

## 关键概念

将 React Native 组件集成到你的 iOS 应用中的关键步骤是：

1. 设置正确的目录结构。
2. 安装必要的 NPM 依赖。
3. 将 React Native 添加到你的 Podfile 配置中。
4. 为你的第一个 React Native 屏幕编写 TypeScript 代码。
5. 使用 `RCTRootView` 将 React Native 与你的 iOS 代码集成。
6. 通过运行打包器并查看应用运行效果来测试集成。

## 使用社区模板

在跟随本指南操作时，我们建议你以 [React Native 社区模板](https://github.com/react-native-community/template/) 作为参考。该模板包含一个**最小化的 iOS 应用**，可帮助你理解如何将 React Native 集成到已有的 iOS 应用中。

## 前置条件

请按照[搭建开发环境](./set-up-your-environment.md)以及[不使用框架使用 React Native](./getting-started-without-a-framework.md) 中的指南，为构建 iOS 版 React Native 应用配置好开发环境。
本指南还假定你熟悉 iOS 开发的基础知识，例如创建 `UIViewController` 和编辑 `Podfile` 文件。

### 1. 设置目录结构

为确保流程顺畅，请为集成后的 React Native 项目新建一个文件夹，然后**把你现有的 iOS 项目**移动到 `/ios` 子文件夹中。

## 2. 安装 NPM 依赖

进入根目录并运行以下命令：

`shell`

```bash
curl -O https://raw.githubusercontent.com/react-native-community/template/refs/heads/${getTemplateBranchNameForCurrentVersion()}/template/package.json
```

这会把[社区模板中的 `package.json` 文件](https://reactnative.dev/docs/template/package.json)复制到你的项目中。

接下来，运行以下命令安装 NPM 包：

#### npm

```shell
npm install
```

#### Yarn

```shell
yarn install
```

安装过程会创建一个新的 `node_modules` 文件夹。该文件夹存放构建项目所需的全部 JavaScript 依赖。

把 `node_modules/` 添加到你的 `.gitignore` 文件中（这里是[社区默认文件](https://reactnative.dev/docs/template/_gitignore)）。

### 3. 安装开发工具

### Xcode 命令行工具

安装 Command Line Tools。在 Xcode 菜单中选择 **Settings...（或 Preferences...）**。进入 Locations 面板，在 Command Line Tools 下拉菜单中选择最新版本以安装这些工具。

![Xcode Command Line Tools 配置](https://reactnative.dev/docs/assets/GettingStartedXcodeCommandLineTools.png)

### CocoaPods

[CocoaPods](https://cocoapods.org) 是用于 iOS 和 macOS 开发的包管理工具。我们用它把实际的 React Native 框架代码本地添加到你的当前项目中。

我们推荐使用 [Homebrew](https://brew.sh/) 安装 CocoaPods：

```shell
brew install cocoapods
```

## 4. 将 React Native 添加到你的应用

### 配置 CocoaPods

要配置 CocoaPods，我们需要两个文件：

- 一个 **Gemfile**，用于定义我们需要哪些 Ruby 依赖。
- 一个 **Podfile**，用于定义如何正确安装我们的依赖。

对于 **Gemfile**，进入项目的根目录并运行以下命令

`shell`

```bash
curl -O https://raw.githubusercontent.com/react-native-community/template/refs/heads/${getTemplateBranchNameForCurrentVersion()}/template/Gemfile
```

这会从模板下载 Gemfile。

:::note
如果你是用 Xcode 16 创建的项目，需要按如下方式更新 Gemfile：

```diff
-gem 'cocoapods', '>= 1.13', '!= 1.15.0', '!= 1.15.1'
+gem 'cocoapods', '1.16.2'
gem 'activesupport', '>= 6.1.7.5', '!= 7.1.0'
-gem 'xcodeproj', '< 1.26.0'
+gem 'xcodeproj', '1.27.0'
```

Xcode 16 生成项目的方式与之前的 Xcode 版本略有不同，你需要最新的 CocoaPods 和 Xcodeproj gem 才能让它正常工作。
:::

同样，对于 **Podfile**，进入项目的 `ios` 文件夹并运行

`shell`

```bash
curl -O https://raw.githubusercontent.com/react-native-community/template/refs/heads/${getTemplateBranchNameForCurrentVersion()}/template/ios/Podfile
```

请以社区模板作为 [Gemfile](https://reactnative.dev/docs/template/Gemfile) 和 [Podfile](https://reactnative.dev/docs/template/ios/Podfile) 的参考。

:::note
记得修改[这一行](https://reactnative.dev/docs/template/ios/Podfile#L17)。
:::

现在，我们需要运行几条额外命令来安装 Ruby gems 和 Pods。
进入 `ios` 文件夹并运行以下命令：

```sh
bundle install
bundle exec pod install
```

第一条命令会安装 Ruby 依赖，第二条命令会真正把 React Native 代码集成到你的应用中，这样你的 iOS 文件就可以导入 React Native 的头文件了。

## 5. 编写 TypeScript 代码

现在我们将实际修改原生 iOS 应用以集成 React Native。

我们要写的第一段代码，是将要集成到应用中的新屏幕的实际 React Native 代码。

### 创建 `index.js` 文件

首先，在 React Native 项目的根目录下创建一个空的 `index.js` 文件。

`index.js` 是 React Native 应用的起点，它始终是必需的。它可以是一个小文件，只 `import` 属于你的 React Native 组件或应用的其他文件；也可以包含全部所需代码。

我们的 `index.js` 应该如下所示（这里是[社区模板文件作为参考](https://reactnative.dev/docs/template/index.js)）：

```js
import {AppRegistry} from 'react-native';
import App from './App';

AppRegistry.registerComponent('HelloWorld', () => App);
```

### 创建 `App.tsx` 文件

我们来创建一个 `App.tsx` 文件。这是一个 [TypeScript](https://www.typescriptlang.org/) 文件，可以包含 [JSX](https://reactnative.dev/docs/<https:/en.wikipedia.org/wiki/JSX_(JavaScript)>) 表达式。它包含我们将集成到 iOS 应用中的根 React Native 组件（[链接](https://reactnative.dev/docs/template/App.tsx)）：

```tsx
import {type JSX} from 'react';
import {
  SafeAreaView,
  ScrollView,
  StatusBar,
  StyleSheet,
  Text,
  useColorScheme,
  View,
} from 'react-native';

import {
  Colors,
  DebugInstructions,
  Header,
  ReloadInstructions,
} from 'react-native/Libraries/NewAppScreen';

function App(): JSX.Element {
  const isDarkMode = useColorScheme() === 'dark';

  const backgroundStyle = {
    backgroundColor: isDarkMode ? Colors.darker : Colors.lighter,
  };

  return (
    <SafeAreaView style={backgroundStyle}>
      <StatusBar
        barStyle={isDarkMode ? 'light-content' : 'dark-content'}
        backgroundColor={backgroundStyle.backgroundColor}
      />
      <ScrollView
        contentInsetAdjustmentBehavior="automatic"
        style={backgroundStyle}>
        <Header />
        <View
          style={{
            backgroundColor: isDarkMode
              ? Colors.black
              : Colors.white,
            padding: 24,
          }}>
          <Text style={styles.title}>Step One</Text>
          <Text>
            Edit <Text style={styles.bold}>App.tsx</Text> to
            change this screen and see your edits.
          </Text>
          <Text style={styles.title}>See your changes</Text>
          <ReloadInstructions />
          <Text style={styles.title}>Debug</Text>
          <DebugInstructions />
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  title: {
    fontSize: 24,
    fontWeight: '600',
  },
  bold: {
    fontWeight: '700',
  },
});

export default App;
```

这里是[社区模板文件作为参考](https://reactnative.dev/docs/template/App.tsx)。

## 5. 与你的 iOS 代码集成

现在我们需要添加一些原生代码，以启动 React Native 运行时并让它渲染我们的 React 组件。

### 要求

现在 React Native 的初始化不再绑定到 iOS 应用的任何特定部分。

可以使用一个名为 `RCTReactNativeFactory` 的类来初始化 React Native，它会为你处理 React Native 的生命周期。

:::note[`RCTAppDelegate` 已弃用]
`RCTAppDelegate` 已弃用，并将在未来版本的 React Native 中被移除。新应用应通过应用自有的 `SceneDelegate` 启动（见[使用 SceneDelegate 启动](#6-bootstrapping-with-scenedelegate)）。继承了 `RCTAppDelegate` 的现有应用应直接迁移到 `RCTReactNativeFactory`。
:::

该类初始化之后，你可以选择：

- 从你的 `SceneDelegate` 启动完整应用（见[使用 SceneDelegate 启动](#6-bootstrapping-with-scenedelegate)），或者
- 从工厂生成一个 `UIView`，并在任意 `UIViewController` 中加载它（即下面的做法）。

在下面的示例中，我们将创建一个 ViewController，它可以加载一个 React Native 视图作为它的 `view`。

#### 创建 ReactViewController

从模板新建一个文件（`⌘`+`N`），选择 Cocoa Touch Class 模板。

确保在 "Subclass of" 一栏中选择 `UIViewController`。

#### Objective-C

现在打开 `ReactViewController.m` 文件并应用以下修改

```diff title="ReactViewController.m"
#import "ReactViewController.h"
+#import <React/RCTBundleURLProvider.h>
+#import <RCTReactNativeFactory.h>
+#import <RCTDefaultReactNativeFactoryDelegate.h>
+#import <ReactAppDependencyProvider/RCTAppDependencyProvider.h>


@interface ReactViewController ()

@end

+@interface ReactNativeFactoryDelegate: RCTDefaultReactNativeFactoryDelegate
+@end

-@implementation ReactViewController
+@implementation ReactViewController {
+  RCTReactNativeFactory *_factory;
+  id<RCTReactNativeFactoryDelegate> _factoryDelegate;
+}

 - (void)viewDidLoad {
     [super viewDidLoad];
     // Do any additional setup after loading the view.
+    _factoryDelegate = [ReactNativeFactoryDelegate new];
+    _factoryDelegate.dependencyProvider = [RCTAppDependencyProvider new];
+    _factory = [[RCTReactNativeFactory alloc] initWithDelegate:_factoryDelegate];
+    self.view = [_factory.rootViewFactory viewWithModuleName:@"HelloWorld"];
 }

@end

+@implementation ReactNativeFactoryDelegate
+
+- (NSURL *)sourceURLForBridge:(RCTBridge *)bridge
+{
+  return [self bundleURL];
+}
+
+- (NSURL *)bundleURL
+{
+#if DEBUG
+  return [RCTBundleURLProvider.sharedSettings jsBundleURLForBundleRoot:@"index"];
+#else
+  return [NSBundle.mainBundle URLForResource:@"main" withExtension:@"jsbundle"];
+#endif
+}

@end

```

#### Swift

现在打开 `ReactViewController.swift` 文件并应用以下修改

```diff title="ReactViewController.swift"
import UIKit
+import React
+import React_RCTAppDelegate
+import ReactAppDependencyProvider

class ReactViewController: UIViewController {
+  var reactNativeFactory: RCTReactNativeFactory?
+  var reactNativeFactoryDelegate: RCTReactNativeFactoryDelegate?

  override func viewDidLoad() {
    super.viewDidLoad()
+    reactNativeFactoryDelegate = ReactNativeDelegate()
+    reactNativeFactoryDelegate!.dependencyProvider = RCTAppDependencyProvider()
+    reactNativeFactory = RCTReactNativeFactory(delegate: reactNativeFactoryDelegate!)
+    view = reactNativeFactory!.rootViewFactory.view(withModuleName: "HelloWorld")

  }
}

+class ReactNativeDelegate: RCTDefaultReactNativeFactoryDelegate {
+    override func sourceURL(for bridge: RCTBridge) -> URL? {
+      self.bundleURL()
+    }
+
+    override func bundleURL() -> URL? {
+      #if DEBUG
+      RCTBundleURLProvider.sharedSettings().jsBundleURL(forBundleRoot: "index")
+      #else
+      Bundle.main.url(forResource: "main", withExtension: "jsbundle")
+      #endif
+    }
+
+}
```

#### 在 rootViewController 中呈现 React Native 视图

最后，我们可以呈现我们的 React Native 视图了。为此，我们需要一个新的 View Controller，它承载一个视图，我们可以在其中加载 JS 内容。
我们已经有了初始的 `ViewController`，可以让它来呈现 `ReactViewController`。根据你的应用情况，有多种方式可以做到这一点。在本例中，我们假设你有一个以模态方式呈现 React Native 的按钮。

#### Objective-C

```diff title="ViewController.m"
#import "ViewController.h"
+#import "ReactViewController.h"

@interface ViewController ()

@end

- @implementation ViewController
+@implementation ViewController {
+  ReactViewController *reactViewController;
+}

 - (void)viewDidLoad {
   [super viewDidLoad];
   // Do any additional setup after loading the view.
   self.view.backgroundColor = UIColor.systemBackgroundColor;
+  UIButton *button = [UIButton new];
+  [button setTitle:@"Open React Native" forState:UIControlStateNormal];
+  [button setTitleColor:UIColor.systemBlueColor forState:UIControlStateNormal];
+  [button setTitleColor:UIColor.blueColor forState:UIControlStateHighlighted];
+  [button addTarget:self action:@selector(presentReactNative) forControlEvents:UIControlEventTouchUpInside];
+  [self.view addSubview:button];

+  button.translatesAutoresizingMaskIntoConstraints = NO;
+  [NSLayoutConstraint activateConstraints:@[
+    [button.leadingAnchor constraintEqualToAnchor:self.view.leadingAnchor],
+    [button.trailingAnchor constraintEqualToAnchor:self.view.trailingAnchor],
+    [button.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor],
+    [button.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor],
+  ]];
 }

+- (void)presentReactNative
+{
+  if (reactViewController == NULL) {
+    reactViewController = [ReactViewController new];
+  }
+  [self presentViewController:reactViewController animated:YES];
+}

@end
```

#### Swift

```diff title="ViewController.swift"
import UIKit

class ViewController: UIViewController {

+  var reactViewController: ReactViewController?

  override func viewDidLoad() {
    super.viewDidLoad()
    // Do any additional setup after loading the view.
    self.view.backgroundColor = .systemBackground

+    let button = UIButton()
+    button.setTitle("Open React Native", for: .normal)
+    button.setTitleColor(.systemBlue, for: .normal)
+    button.setTitleColor(.blue, for: .highlighted)
+    button.addAction(UIAction { [weak self] _ in
+      guard let self else { return }
+      if reactViewController == nil {
+       reactViewController = ReactViewController()
+      }
+      present(reactViewController!, animated: true)
+    }, for: .touchUpInside)
+    self.view.addSubview(button)
+
+    button.translatesAutoresizingMaskIntoConstraints = false
+    NSLayoutConstraint.activate([
+      button.leadingAnchor.constraint(equalTo: self.view.leadingAnchor),
+      button.trailingAnchor.constraint(equalTo: self.view.trailingAnchor),
+      button.centerXAnchor.constraint(equalTo: self.view.centerXAnchor),
+      button.centerYAnchor.constraint(equalTo: self.view.centerYAnchor),
+    ])
  }
}
```

请务必禁用 Sandbox 脚本。为此，在 Xcode 中点击你的应用，然后进入 build settings，筛选 script，把 `User Script Sandboxing` 设为 `NO`。这一步是必要的，以便在随 React Native 一同发布的 [Hermes 引擎](https://github.com/meta/hermes/blob/main/README.md)的 Debug 版和 Release 版之间正确切换。

![禁用 Sandboxing](https://reactnative.dev/docs/assets/disable-sandboxing.png)

最后，确保在你的 `Info.plist` 文件中添加 `UIViewControllerBasedStatusBarAppearance` 键，其值为 `NO`。

![禁用 UIViewControllerBasedStatusBarAppearance](https://reactnative.dev/docs/assets/disable-UIViewControllerBasedStatusBarAppearance.png)

## 6. 使用 SceneDelegate 启动

:::info[需要 React Native 0.88 或更高版本]
本节介绍的 `SceneDelegate` API 需要 React Native 0.88 或更高版本。更早的版本不提供 `startReactNative` 的 `connectionOptions:` 重载，也不提供 `RCTLinkingManager` 上的 `SceneDelegate` 方法。
:::

如果你的应用使用 UIScene 生命周期（用较新版本 Xcode 创建的应用默认如此），React Native 的启动会发生在应用自有的 `SceneDelegate` 中。你的 `AppDelegate` 仍作为进程入口（`@main`），处理 `UIApplication` 级别的回调，例如推送通知。

要使用 SceneDelegate 启动 React Native：

1. 在 `Info.plist` 中声明 `UIApplicationSceneManifest`，并把它指向你的 `SceneDelegate` 类。
2. 保持 `UIApplicationSupportsMultipleScenes` 为 `false`。React Native 尚不支持多窗口/多实例应用。
3. 继承 `RCTDefaultReactNativeFactoryDelegate`，遵循 `UIWindowSceneDelegate`，创建一个 `RCTReactNativeFactory`，并在 `scene:willConnectToSession:options:` 中调用 `startReactNativeWithModuleName:inWindow:connectionOptions:`。
4. 把来自 `SceneDelegate` 的深度链接转发给 `RCTLinkingManager`。
5. 把推送通知和其他 `UIApplicationDelegate` 回调保留在你的 `AppDelegate` 上。

### Info.plist

添加一个与社区模板类似的 scene 清单。至少需要：

```xml
<key>UIApplicationSceneManifest</key>
<dict>
  <key>UIApplicationSupportsMultipleScenes</key>
  <false/>
  <key>UISceneConfigurations</key>
  <dict>
    <key>UIWindowSceneSessionRoleApplication</key>
    <array>
      <dict>
        <key>UISceneConfigurationName</key>
        <string>Default Configuration</string>
        <key>UISceneDelegateClassName</key>
        <string>$(PRODUCT_MODULE_NAME).SceneDelegate</string>
      </dict>
    </array>
  </dict>
</dict>
```

对于 Objective-C 应用，请直接使用你的 SceneDelegate 类名，而不是 `$(PRODUCT_MODULE_NAME).SceneDelegate`。

### 创建 SceneDelegate

#### Objective-C

创建 `SceneDelegate.h`：

```objc title="SceneDelegate.h"
#import <RCTDefaultReactNativeFactoryDelegate.h>
#import <RCTReactNativeFactory.h>
#import <UIKit/UIKit.h>

@interface SceneDelegate : RCTDefaultReactNativeFactoryDelegate <UIWindowSceneDelegate>

@property (nonatomic, strong, nullable) UIWindow *window;
@property (nonatomic, strong, nullable) RCTReactNativeFactory *reactNativeFactory;

@end
```

创建 `SceneDelegate.m`：

```objc title="SceneDelegate.m"
#import "SceneDelegate.h"

#import <React/RCTBundleURLProvider.h>
#import <React/RCTLinkingManager.h>
#import <ReactAppDependencyProvider/RCTAppDependencyProvider.h>

@implementation SceneDelegate

- (void)scene:(UIScene *)scene
    willConnectToSession:(UISceneSession *)session
                 options:(UISceneConnectionOptions *)connectionOptions
{
  if (![scene isKindOfClass:[UIWindowScene class]]) {
    return;
  }

  self.dependencyProvider = [RCTAppDependencyProvider new];
  self.reactNativeFactory = [[RCTReactNativeFactory alloc] initWithDelegate:self];

  UIWindowScene *windowScene = (UIWindowScene *)scene;
  self.window = [[UIWindow alloc] initWithWindowScene:windowScene];

  [self.reactNativeFactory startReactNativeWithModuleName:@"HelloWorld"
                                                 inWindow:self.window
                                        connectionOptions:connectionOptions];
}

- (void)scene:(UIScene *)scene openURLContexts:(NSSet<UIOpenURLContext *> *)URLContexts
{
  [RCTLinkingManager scene:scene openURLContexts:URLContexts];
}

- (void)scene:(UIScene *)scene continueUserActivity:(NSUserActivity *)userActivity
{
  [RCTLinkingManager scene:scene continueUserActivity:userActivity];
}

- (NSURL *)bundleURL
{
#if DEBUG
  return [RCTBundleURLProvider.sharedSettings jsBundleURLForBundleRoot:@"index"];
#else
  return [NSBundle.mainBundle URLForResource:@"main" withExtension:@"jsbundle"];
#endif
}

@end
```

#### Swift

创建 `SceneDelegate.swift`：

```swift title="SceneDelegate.swift"
import React
import React_RCTAppDelegate
import ReactAppDependencyProvider
import UIKit

class SceneDelegate: RCTDefaultReactNativeFactoryDelegate, UIWindowSceneDelegate {
  var window: UIWindow?
  var reactNativeFactory: RCTReactNativeFactory?

  func scene(
    _ scene: UIScene,
    willConnectTo session: UISceneSession,
    options connectionOptions: UIScene.ConnectionOptions
  ) {
    guard let windowScene = scene as? UIWindowScene else {
      return
    }

    dependencyProvider = RCTAppDependencyProvider()
    reactNativeFactory = RCTReactNativeFactory(delegate: self)
    window = UIWindow(windowScene: windowScene)

    reactNativeFactory?.startReactNative(
      withModuleName: "HelloWorld",
      in: window,
      connectionOptions: connectionOptions
    )
  }

  func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
    RCTLinkingManager.scene(scene, openURLContexts: URLContexts)
  }

  func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
    RCTLinkingManager.scene(scene, continue: userActivity)
  }

  override func bundleURL() -> URL? {
    #if DEBUG
    RCTBundleURLProvider.sharedSettings().jsBundleURL(forBundleRoot: "index")
    #else
    Bundle.main.url(forResource: "main", withExtension: "jsbundle")
    #endif
  }
}
```

### 应用代理的职责

你的 `AppDelegate` 可以保持精简，只处理属于应用对象的回调，例如推送通知：

#### Objective-C

```objc title="AppDelegate.m"
#import "AppDelegate.h"

@implementation AppDelegate

- (BOOL)application:(UIApplication *)application
    didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  return YES;
}

@end
```

#### Swift

```swift title="AppDelegate.swift"
import UIKit

@main
class AppDelegate: UIResponder, UIApplicationDelegate {
  func application(
    _ application: UIApplication,
    didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]? = nil
  ) -> Bool {
    true
  }
}
```

:::note
React Native 目前每个进程只支持一个实例，因此不支持多个 scene。请保持 `UIApplicationSupportsMultipleScenes` 为 `false`。
:::

:::tip[`reactNativeFactory` 字段]
请把 `RCTReactNativeFactory` 存到 `SceneDelegate` 的某个属性上，使其在 scene 的整个生命周期内被持有。如果它只由局部变量持有，那么在 `scene:willConnectToSession:options:` 返回时它就会被释放，React Native 也随之销毁。
:::

## 7. 测试你的集成

你已经完成了将 React Native 与你的应用集成的所有基本步骤。现在我们将启动 [Metro 打包器](https://metrobundler.dev/)，把你的 TypeScript 应用代码构建成一个 bundle。Metro 的 HTTP 服务器会把 bundle 从你开发环境中的 `localhost` 共享给模拟器或设备。这样就能实现[热重载](https://reactnative.dev/blog/2016/03/24/introducing-hot-reloading)。

首先，你需要在项目根目录下创建 `metro.config.js` 文件，内容如下：

```js
const {getDefaultConfig} = require('@react-native/metro-config');
module.exports = getDefaultConfig(__dirname);
```

你可以查看社区模板中的 [`metro.config.js` 文件](https://reactnative.dev/docs/template/metro.config.js)作为参考。

然后，你需要在项目根目录下创建 `.watchmanconfig` 文件。该文件必须包含一个空的 json 对象：

```sh
echo {} > .watchmanconfig
```

配置文件就位后，就可以运行打包器了。在项目的根目录下运行以下命令：

#### npm

```shell
npm start
```

#### Yarn

```shell
yarn start
```

现在像往常一样构建并运行你的 iOS 应用。

进入应用中由 React 驱动的 Activity 后，它应该会从开发服务器加载 JavaScript 代码并显示：

### 在 Xcode 中创建 release 构建

你也可以用 Xcode 创建 release 构建！唯一额外的步骤是添加一个在应用构建时执行的脚本，把你的 JS 和图片打包进 iOS 应用。

1. 在 Xcode 中选择你的应用
2. 点击 `Build Phases`
3. 点击左上角的 `+`，选择 `New Run Script Phase`
4. 点击 `Run Script` 那一行，把 Script 重命名为 `Bundle React Native code and images`
5. 在文本框中粘贴以下脚本

```sh title="Build React Native code and image"
set -e

WITH_ENVIRONMENT="$REACT_NATIVE_PATH/scripts/xcode/with-environment.sh"
REACT_NATIVE_XCODE="$REACT_NATIVE_PATH/scripts/react-native-xcode.sh"

/bin/sh -c "$WITH_ENVIRONMENT $REACT_NATIVE_XCODE"
```

6. 把这个脚本拖放到名为 `[CP] Embed Pods Frameworks` 的脚本之前。

现在，如果你为 Release 构建应用，它就能按预期工作了。

## 8. 向 React Native 视图传递初始 props

在某些情况下，你希望从原生应用向 JavaScript 传递一些信息。例如，你可能想把当前登录用户的 user id 以及一个可用于从数据库读取信息的 token 传给 React Native。

这可以通过 `RCTReactNativeFactory` 类的 `view(withModuleName:initialProperty)` 重载的 `initialProperties` 参数实现。以下步骤展示了具体做法。

### 更新 App.tsx 文件以读取初始属性。

打开 `App.tsx` 文件并添加以下代码：

```diff title="App.tsx"
import {
  Colors,
  DebugInstructions,
  Header,
  ReloadInstructions,
} from 'react-native/Libraries/NewAppScreen';

-function App(): React.JSX.Element {
+function App(props): React.JSX.Element {
  const isDarkMode = useColorScheme() === 'dark';

  const backgroundStyle = {
    backgroundColor: isDarkMode ? Colors.darker : Colors.lighter,
  };

  return (
    <SafeAreaView style={backgroundStyle}>
      <StatusBar
        barStyle={isDarkMode ? 'light-content' : 'dark-content'}
        backgroundColor={backgroundStyle.backgroundColor}
      />
      <ScrollView
        contentInsetAdjustmentBehavior="automatic"
        style={backgroundStyle}>
        <Header />
-       <View
-         style={{
-           backgroundColor: isDarkMode
-             ? Colors.black
-             : Colors.white,
-           padding: 24,
-         }}>
-         <Text style={styles.title}>Step One</Text>
-         <Text>
-           Edit <Text style={styles.bold}>App.tsx</Text> to
-           change this screen and see your edits.
-         </Text>
-         <Text style={styles.title}>See your changes</Text>
-         <ReloadInstructions />
-         <Text style={styles.title}>Debug</Text>
-         <DebugInstructions />
+         <Text style={styles.title}>UserID: {props.userID}</Text>
+         <Text style={styles.title}>Token: {props.token}</Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  title: {
    fontSize: 24,
    fontWeight: '600',
+   marginLeft: 20,
  },
  bold: {
    fontWeight: '700',
  },
});

export default App;
```

这些改动告诉 React Native，你的 App 组件现在会接收一些属性。`RCTreactNativeFactory` 会在渲染组件时负责把它们传给组件。

### 更新原生代码以把初始属性传给 JavaScript。

#### SceneDelegate 启动方式

#### Objective-C

修改 `SceneDelegate.m`，在启动 React Native 时传递初始属性：

```diff title="SceneDelegate.m"
  [self.reactNativeFactory startReactNativeWithModuleName:@"HelloWorld"
                                                 inWindow:self.window
+                                       initialProperties:@{
+                                         @"userID": @"12345678",
+                                         @"token": @"secretToken"
+                                       }
                                        connectionOptions:connectionOptions];
```

#### Swift

修改 `SceneDelegate.swift`，在启动 React Native 时传递初始属性：

```diff title="SceneDelegate.swift"
    reactNativeFactory?.startReactNative(
      withModuleName: "HelloWorld",
      in: window,
+     initialProperties: [
+       "userID": "12345678",
+       "token": "secretToken"
+     ],
      connectionOptions: connectionOptions
    )
```

#### 嵌入式视图控制器

#### Objective-C

修改 `ReactViewController.mm`，把初始属性传给 JavaScript。

```diff title="ReactViewController.mm"
 - (void)viewDidLoad {
   [super viewDidLoad];
   // Do any additional setup after loading the view.

   _factoryDelegate = [ReactNativeFactoryDelegate new];
   _factoryDelegate.dependencyProvider = [RCTAppDependencyProvider new];
   _factory = [[RCTReactNativeFactory alloc] initWithDelegate:_factoryDelegate];
-  self.view = [_factory.rootViewFactory viewWithModuleName:@"HelloWorld"];
+  self.view = [_factory.rootViewFactory viewWithModuleName:@"HelloWorld" initialProperties:@{
+    @"userID": @"12345678",
+    @"token": @"secretToken"
+  }];
}
```

#### Swift

修改 `ReactViewController.swift`，把初始属性传给 React Native 视图。

```diff title="ReactViewController.swift"
  override func viewDidLoad() {
    super.viewDidLoad()
    reactNativeFactoryDelegate = ReactNativeDelegate()
    reactNativeFactoryDelegate!.dependencyProvider = RCTAppDependencyProvider()
    reactNativeFactory = RCTReactNativeFactory(delegate: reactNativeFactoryDelegate!)
-   view = reactNativeFactory!.rootViewFactory.view(withModuleName: "HelloWorld")
+   view = reactNativeFactory!.rootViewFactory.view(withModuleName: "HelloWorld" initialProperties: [
+     "userID": "12345678",
+     "token": "secretToken"
+])

  }
}
```

3. 再次运行你的应用。在呈现 `ReactViewController` 之后，你应该会看到如下屏幕：

## 接下来做什么？

到这里你可以像往常一样继续开发你的应用。参考我们的[调试](./debugging.md)和[部署](./running-on-device.md)文档，了解有关使用 React Native 的更多内容。
