---
source_url: https://reactnative.dev/docs/the-new-architecture/pure-cxx-modules
source_hash: sha256:ba7173209ae94f453165d5ace70babbfa6f28d49f442a2bc95cdde2fc6a87932
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 跨平台原生模块（C++）

用 C++ 编写模块是在 Android 和 iOS 之间共享与平台无关代码的最佳方式。借助纯 C++ 模块，你只需编写一次逻辑，就能立即在所有平台上复用，无需编写平台特定的代码。

在本指南中，我们将完整走一遍创建一个纯 C++ Turbo 原生模块的过程：

1. 创建 JS 规格
2. 配置 Codegen 以生成脚手架
3. 实现原生逻辑
4. 在 Android 和 iOS 应用中注册该模块
5. 在 JS 中测试你的改动

本指南的其余部分假设你的应用是通过以下命令创建出来的：

`shell`

```bash
npx @react-native-community/cli@latest init SampleApp --version "${getCurrentVersion()}"
```

## 1. 创建 JS 规格

纯 C++ Turbo 原生模块就是 Turbo 原生模块。它们需要一个规格文件（也叫 spec 文件），以便 Codegen 为我们生成脚手架代码。规格文件也是我们在 JS 中访问该 Turbo 原生模块时所用的东西。

规格文件需要用带类型的 JS 方言编写。React Native 目前支持 Flow 或 TypeScript。

1. 在你应用的根目录中新建一个名为 `specs` 的文件夹。
2. 新建一个名为 `NativeSampleModule.ts` 的文件，内容如下：

:::warning
所有原生 Turbo 模块的规格文件都必须以 `Native` 为前缀，否则 Codegen 会忽略它们。
:::

#### Flow

```ts title="specs/NativeSampleModule.ts"
// @flow
import type {TurboModule} from 'react-native'
import { TurboModuleRegistry } from "react-native";

export interface Spec extends TurboModule {
  +reverseString: (input: string) => string;
}

export default (TurboModuleRegistry.getEnforcing<Spec>(
  "NativeSampleModule"
): Spec);
```

#### TypeScript

```ts title="specs/NativeSampleModule.ts"
import {TurboModule, TurboModuleRegistry} from 'react-native';

export interface Spec extends TurboModule {
  readonly reverseString: (input: string) => string;
}

export default TurboModuleRegistry.getEnforcing<Spec>(
  'NativeSampleModule',
);
```

## 2. 配置 Codegen

下一步是在 `package.json` 中配置 [Codegen](https://reactnative.dev/docs/the-new-architecture/what-is-codegen.mdx)。更新该文件以包含：

```json title="package.json"
     "start": "react-native start",
     "test": "jest"
   },
   // highlight-add-start
   "codegenConfig": {
     "name": "AppSpecs",
     "type": "modules",
     "jsSrcsDir": "specs",
     "android": {
       "javaPackageName": "com.sampleapp.specs"
     }
   },
   // highlight-add-end
   "dependencies": {
```

这份配置告诉 Codegen 去 `specs` 文件夹中查找规格文件。它还指示 Codegen 只为 `modules` 生成代码，并把生成的代码放在名为 `AppSpecs` 的命名空间下。

## 3. 编写原生代码

编写 C++ Turbo 原生模块让你可以在 Android 和 iOS 之间共享代码。因此我们只会写一次代码，然后研究需要在各平台上做哪些改动才能让 C++ 代码被纳入构建。

1. 在 `android` 和 `ios` 文件夹所在的同一层级新建一个名为 `shared` 的文件夹。
2. 在 `shared` 文件夹内新建一个名为 `NativeSampleModule.h` 的文件。

   ```cpp title="shared/NativeSampleModule.h"
   #pragma once

   #include <AppSpecsJSI.h>

   #include <memory>
   #include <string>

   namespace facebook::react {

   class NativeSampleModule : public NativeSampleModuleCxxSpec<NativeSampleModule> {
   public:
     NativeSampleModule(std::shared_ptr<CallInvoker> jsInvoker);

     std::string reverseString(jsi::Runtime& rt, std::string input);
   };

   } // namespace facebook::react

   ```

3. 在 `shared` 文件夹内新建一个名为 `NativeSampleModule.cpp` 的文件。

   ```cpp title="shared/NativeSampleModule.cpp"
   #include "NativeSampleModule.h"

   namespace facebook::react {

   NativeSampleModule::NativeSampleModule(std::shared_ptr<CallInvoker> jsInvoker)
       : NativeSampleModuleCxxSpec(std::move(jsInvoker)) {}

   std::string NativeSampleModule::reverseString(jsi::Runtime& rt, std::string input) {
     return std::string(input.rbegin(), input.rend());
   }

   } // namespace facebook::react
   ```

让我们看看创建的两个文件：

- `NativeSampleModule.h` 文件是纯 C++ TurboModule 的头文件。其中的 `include` 语句确保我们引入由 Codegen 生成、包含我们需要实现的接口和基类的规格。
- 该模块位于 `facebook::react` 命名空间中，以便使用该命名空间中的所有类型。
- `NativeSampleModule` 类就是实际的 Turbo 原生模块类，它继承自 `NativeSampleModuleCxxSpec` 类，后者包含一些胶水代码和样板代码，使这个类能表现得像一个 Turbo 原生模块。
- 最后是构造函数，它接受一个指向 `CallInvoker` 的指针以便在需要时与 JS 通信，以及我们必须实现的函数原型。

`NativeSampleModule.cpp` 文件是我们 Turbo 原生模块的实际实现，实现了构造函数以及我们在规格中声明的方法。

## 4. 在平台中注册模块

接下来的步骤将让我们在平台中注册该模块。这一步把原生代码暴露给 JS，使 React Native 应用终于可以从 JS 层调用原生方法。

这是我们唯一需要编写平台特定代码的地方。

### Android

为了确保 Android 应用能有效构建 C++ Turbo 原生模块，我们需要：

1. 创建一个 `CMakeLists.txt` 来访问我们的 C++ 代码。
2. 修改 `build.gradle` 指向新建的 `CMakeLists.txt` 文件。
3. 在我们的 Android 应用中创建一个 `OnLoad.cpp` 文件来注册新的 Turbo 原生模块。

#### 1. 创建 `CMakeLists.txt` 文件

Android 使用 CMake 构建。CMake 需要能访问我们在 shared 文件夹中定义的文件才能构建它们。

1. 新建文件夹 `SampleApp/android/app/src/main/jni`。Android 的 C++ 部分就在 `jni` 文件夹中。
2. 创建一个 `CMakeLists.txt` 文件并加入以下内容：

```shell title="CMakeLists.txt"
cmake_minimum_required(VERSION 3.13)

# Define the library name here.
project(appmodules)

# This file includes all the necessary to let you build your React Native application
include(${REACT_ANDROID_DIR}/cmake-utils/ReactNative-application.cmake)

# Define where the additional source code lives. We need to crawl back the jni, main, src, app, android folders
target_sources(${CMAKE_PROJECT_NAME} PRIVATE ../../../../../shared/NativeSampleModule.cpp)

# Define where CMake can find the additional header files. We need to crawl back the jni, main, src, app, android folders
target_include_directories(${CMAKE_PROJECT_NAME} PUBLIC ../../../../../shared)
```

这个 CMake 文件做了以下几件事：

- 定义了 `appmodules` 库，所有应用的 C++ 代码都会包含在其中。
- 加载 React Native 的基础 CMake 文件。
- 通过 `target_sources` 指令加入我们需要构建的模块 C++ 源码。默认情况下 React Native 已经会用默认源码填充 `appmodules` 库，这里我们把自己的源码加进去。可以看到我们需要从 `jni` 文件夹往回爬到 `shared` 文件夹，也就是我们的 C++ Turbo 模块所在的位置。
- 指定 CMake 可以在哪里找到模块的头文件。这种情况下同样需要从 `jni` 文件夹往回爬。

#### 2. 修改 `build.gradle` 以包含自定义 C++ 代码

Gradle 是编排 Android 构建的工具。我们需要告诉它在哪里找到用于构建 Turbo 原生模块的 `CMake` 文件。

1. 打开 `SampleApp/android/app/build.gradle` 文件。
2. 在 Gradle 文件中现有的 `android` 块内添加以下代码块：

```diff title="android/app/build.gradle"
    buildTypes {
        debug {
            signingConfig signingConfigs.debug
        }
        release {
            // Caution! In production, you need to generate your own keystore file.
            // see https://reactnative.dev/docs/signed-apk-android.
            signingConfig signingConfigs.debug
            minifyEnabled enableProguardInReleaseBuilds
            proguardFiles getDefaultProguardFile("proguard-android.txt"), "proguard-rules.pro"
        }
    }

+   externalNativeBuild {
+       cmake {
+           path "src/main/jni/CMakeLists.txt"
+       }
+   }
}
```

这个代码块告诉 Gradle 文件到哪里去找 CMake 文件。该路径是相对于 `build.gradle` 文件所在文件夹的，因此我们需要加上 `jni` 文件夹中 `CMakeLists.txt` 文件的路径。

#### 3. 注册新的 Turbo 原生模块

最后一步是在运行时中注册新的 C++ Turbo 原生模块，这样当 JS 请求该 C++ Turbo 原生模块时，应用知道去哪里找到它并返回它。

1. 在 `SampleApp/android/app/src/main/jni` 文件夹中运行以下命令：

`shell`

```sh
curl -O https://raw.githubusercontent.com/react/react-native/${getCoreBranchNameForCurrentVersion()}/packages/react-native/ReactAndroid/cmake-utils/default-app-setup/OnLoad.cpp
```

2. 然后，按如下方式修改这个文件：

```diff title="android/app/src/main/jni/OnLoad.cpp"
#include <DefaultComponentsRegistry.h>
#include <DefaultTurboModuleManagerDelegate.h>
#include <autolinking.h>
#include <fbjni/fbjni.h>
#include <react/renderer/componentregistry/ComponentDescriptorProviderRegistry.h>
#include <rncore.h>

+ // Include the NativeSampleModule header
+ #include <NativeSampleModule.h>

//...

std::shared_ptr<TurboModule> cxxModuleProvider(
    const std::string& name,
    const std::shared_ptr<CallInvoker>& jsInvoker) {
  // Here you can provide your CXX Turbo Modules coming from
  // either your application or from external libraries. The approach to follow
  // is similar to the following (for a module called `NativeCxxModuleExample`):
  //
  // if (name == NativeCxxModuleExample::kModuleName) {
  //   return std::make_shared<NativeCxxModuleExample>(jsInvoker);
  // }

+  // This code registers the module so that when the JS side asks for it, the app can return it
+  if (name == NativeSampleModule::kModuleName) {
+    return std::make_shared<NativeSampleModule>(jsInvoker);
+  }

  // And we fallback to the CXX module providers autolinked
  return autolinking_cxxModuleProvider(name, jsInvoker);
}

// leave the rest of the file
```

这些步骤会从 React Native 下载原始的 `OnLoad.cpp` 文件，这样我们就能安全地覆盖它，以在应用中加载 C++ Turbo 原生模块。

下载完该文件后，我们可以通过以下方式修改它：

- 引入指向我们模块的头文件
- 注册该 Turbo 原生模块，这样当 JS 请求它时，应用能返回它。

现在，你可以在项目根目录运行 `yarn android`，看看应用能成功构建。

### iOS

为了确保 iOS 应用能有效构建 C++ Turbo 原生模块，我们需要：

1. 安装 pod 并运行 Codegen。
2. 把 `shared` 文件夹添加到我们的 iOS 项目中。
3. 在应用中注册该 C++ Turbo 原生模块。

#### 1. 安装 Pod 并运行 Codegen。

我们需要运行的第一个步骤，是每次准备 iOS 应用时都要运行的常规步骤。CocoaPods 是我们用来配置和安装 React Native 依赖的工具，在这个过程中它还会为我们运行 Codegen。

```bash
cd ios
bundle install
bundle exec pod install
```

#### 2. 把 shared 文件夹添加到 iOS 项目

这一步把 `shared` 文件夹添加到项目中，使 Xcode 能看到它。

1. 打开 CocoaPods 生成的 Xcode Workspace。

```bash
cd ios
open SampleApp.xcworkspace
```

2. 点击左侧的 `SampleApp` 项目，选择 `Add files to "Sample App"...`。

![Add Files to Sample App...](https://reactnative.dev/docs/assets/AddFilesToXcode1.png)

3. 选中 `shared` 文件夹并点击 `Add`。

![Add Files to Sample App...](https://reactnative.dev/docs/assets/AddFilesToXcode2.png)

如果你一切操作正确，左侧的项目应该看起来像这样：

![Xcode Project](https://reactnative.dev/docs/assets/CxxTMGuideXcodeProject.png)

#### 3. 在你的应用中注册 Cxx Turbo 原生模块

要在你的应用中注册纯 Cxx Turbo 原生模块，你需要：

1. 为该原生模块创建一个 `ModuleProvider`
2. 配置 `package.json`，把 JS 模块名与 ModuleProvider 类关联起来。

ModuleProvider 是一段 Objective-C++ 代码，它把纯 C++ 模块与你的 iOS 应用的其余部分粘合在一起。

##### 3.1 创建 ModuleProvider

1. 在 Xcode 中选中 `SampleApp` 项目，按 `⌘` + `N` 新建文件。
2. 选择 `Cocoa Touch Class` 模板
3. 把名称设为 `NativeSampleModuleProvider`（其他字段保持 `Subclass of: NSObject` 和 `Language: Objective-C`）
4. 点击 Next 生成文件。
5. 把 `NativeSampleModuleProvider.m` 重命名为 `NativeSampleModuleProvider.mm`。`.mm` 扩展名表示 Objective-C++ 文件。
6. 用以下内容实现 `NativeSampleModuleProvider.h`：

```objc title="NativeSampleModuleProvider.h"

#import <Foundation/Foundation.h>
#import <ReactCommon/RCTTurboModule.h>

NS_ASSUME_NONNULL_BEGIN

@interface NativeSampleModuleProvider : NSObject <RCTModuleProvider>

@end

NS_ASSUME_NONNULL_END
```

这声明了一个遵循 `RCTModuleProvider` 协议的 `NativeSampleModuleProvider` 对象。

7. 用以下内容实现 `NativeSampleModuleProvider.mm`：

```objc title="NativeSampleModuleProvider.mm"

#import "NativeSampleModuleProvider.h"
#import <ReactCommon/CallInvoker.h>
#import <ReactCommon/TurboModule.h>
#import "NativeSampleModule.h"

@implementation NativeSampleModuleProvider

- (std::shared_ptr<facebook::react::TurboModule>)getTurboModule:
    (const facebook::react::ObjCTurboModule::InitParams &)params
{
  return std::make_shared<facebook::react::NativeSampleModule>(params.jsInvoker);
}

@end
```

这段代码实现了 `RCTModuleProvider` 协议，在 `getTurboModule:` 方法被调用时创建纯 C++ 的 `NativeSampleModule`。

##### 3.2 更新 package.json

最后一步是更新 `package.json`，告诉 React Native 该原生模块的 JS 规格与其原生代码中的具体实现之间的关联。

按如下方式修改 `package.json`：

```json title="package.json"
     "start": "react-native start",
     "test": "jest"
   },
   "codegenConfig": {
     "name": "AppSpecs",
     "type": "modules",
     "jsSrcsDir": "specs",
     "android": {
       "javaPackageName": "com.sampleapp.specs"
     // highlight-add-start
     },
     "ios": {
        "modulesProvider": {
          "NativeSampleModule":  "NativeSampleModuleProvider"
        }
     }
     // highlight-add-end
   },

   "dependencies": {
```

此时，你需要重新安装 pod，以确保 codegen 再次运行、生成新的文件：

```bash
# from the ios folder
bundle exec pod install
open SampleApp.xcworkspace
```

如果你现在从 Xcode 构建应用，应该能够构建成功。

## 5. 测试你的代码

现在该从 JS 访问我们的 C++ Turbo 原生模块了。为此，我们必须修改 `App.tsx` 文件，导入该 Turbo 原生模块并在代码中调用它。

1. 打开 `App.tsx` 文件。
2. 用以下代码替换模板内容：

```tsx title="App.tsx"
import {type JSX, useState} from 'react';
import {
  Button,
  SafeAreaView,
  StyleSheet,
  Text,
  TextInput,
  View,
} from 'react-native';
import SampleTurboModule from './specs/NativeSampleModule';

function App(): JSX.Element {
  const [value, setValue] = useState('');
  const [reversedValue, setReversedValue] = useState('');

  const onPress = () => {
    const revString = SampleTurboModule.reverseString(value);
    setReversedValue(revString);
  };

  return (
    <SafeAreaView style={styles.container}>
      <View>
        <Text style={styles.title}>
          Welcome to C++ Turbo Native Module Example
        </Text>
        <Text>Write down here the text you want to reverse</Text>
        <TextInput
          style={styles.textInput}
          placeholder="Write your text here"
          onChangeText={setValue}
          value={value}
        />
        <Button title="Reverse" onPress={onPress} />
        <Text>Reversed text: {reversedValue}</Text>
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  title: {
    fontSize: 18,
    marginBottom: 20,
  },
  textInput: {
    borderColor: 'black',
    borderWidth: 1,
    borderRadius: 5,
    padding: 10,
    marginTop: 10,
  },
});

export default App;
```

这个应用中值得关注的几行是：

- `import SampleTurboModule from './specs/NativeSampleModule';`：这一行把 Turbo 原生模块导入应用中，
- `onPress` 回调中的 `const revString = SampleTurboModule.reverseString(value);`：这就是在应用中使用 Turbo 原生模块的方式。

:::warning
为了这个示例足够简短，我们直接在应用中导入了规格文件。
这种情况下最佳实践是另外建一个文件来包装规格，并在应用中使用那个文件。
这样可以让你为规格准备输入，并在 JS 中对它们有更多控制。
:::

恭喜，你编写了你的第一个 C++ Turbo 原生模块！

| Android                                                                             | iOS                                                                          |
| ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| ![Android Video](https://reactnative.dev/docs/assets/CxxGuideAndroidVideo.gif) | ![iOS video](https://reactnative.dev/docs/assets/CxxGuideIOSVideo.gif) |
