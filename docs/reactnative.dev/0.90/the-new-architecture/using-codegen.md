---
source_url: https://reactnative.dev/docs/the-new-architecture/using-codegen
source_hash: sha256:b404d8272315783e5938968096b39ec2e39a9dd3aaeeeb22ffa56edc487374a8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用 Codegen

本指南讲解如何：

- 配置 **Codegen**。
- 针对各平台手动调用它。

本指南还会介绍生成的代码。

## 前置条件

即使你手动调用 **Codegen**，也始终需要一个 React Native 应用才能正确生成代码。

**Codegen** 过程与应用的构建紧密耦合，相关脚本位于 `react-native` NPM 包中。

为了本指南的目的，按如下方式用 React Native CLI 创建一个项目：

`shell`

```bash
npx @react-native-community/cli@latest init SampleApp --version "${getCurrentVersion()}"
```

**Codegen** 用于为你的自定义模块或组件生成胶水代码。关于如何创建它们，详见 Turbo 原生模块和 Fabric 原生组件的指南。

## 配置 **Codegen**

你可以通过修改 `package.json` 文件在应用中配置 **Codegen**。**Codegen** 由一个名为 `codegenConfig` 的自定义字段控制。

```json title="package.json"
  "codegenConfig": {
    "name": "<SpecName>",
    "type": "<types>",
    "jsSrcsDir": "<source_dir>",
    "android": {
      "javaPackageName": "<java.package.name>"
    },
    "ios": {
      "modules": {
        "TestModule": {
          "className": "<iOS-class-implementing-the-RCTModuleProvider-protocol>",
          "unstableRequiresMainQueueSetup": false,
          "conformsToProtocols": ["RCTImageURLLoader", "RCTURLRequestHandler", "RCTImageDataDecoder"],
        }
      },
      "components": {
        "TestComponent": {
          "className": "<iOS-class-implementing-the-component>"
        }
      }
    }
  },
```

你可以把这段配置加入应用并自定义各个字段：

- `name:` codegen 配置的名称。它会定制 codegen 的输出：文件名和代码。
- `type:`
  - `modules:` 只为模块生成代码。
  - `components:` 只为组件生成代码。
  - `all`：为所有内容生成代码。
- `jsSrcsDir`：存放所有规格文件的根目录。
- `android`：Android 的 Codegen 配置（均为可选）：
  - `.javaPackageName`：配置 Android Java codegen 输出的包名。
- `ios`：iOS 的 Codegen 配置（均为可选）：
  - `.modules[moduleName]:`
    - `.className`：该模块的 ObjC 类。或者，如果它是[纯 C++ 模块](https://reactnative.dev/docs/next/the-new-architecture/pure-cxx-modules)，则为它的 `RCTModuleProvider` 类。
    - `.unstableRequiresMainQueueSetup`：在 UI 线程上初始化该模块，早于任何 JavaScript 运行。
    - `.conformsToProtocols`：标注该模块符合下列协议中的哪些：[`RCTImageURLLoader`](https://github.com/react/react-native/blob/00d5caee9921b6c10be8f7d5b3903c6afe8dbefa/packages/react-native/Libraries/Image/RCTImageURLLoader.h#L26-L81)、[`RCTURLRequestHandler`](https://github.com/react/react-native/blob/00d5caee9921b6c10be8f7d5b3903c6afe8dbefa/packages/react-native/React/Base/RCTURLRequestHandler.h#L11-L52)、[`RCTImageDataDecoder`](https://github.com/react/react-native/blob/00d5caee9921b6c10be8f7d5b3903c6afe8dbefa/packages/react-native/Libraries/Image/RCTImageDataDecoder.h#L15-L53)。
  - `.components[componentName]:`
    - `.className`：该组件的 ObjC 类（例如：`TextInput` -> `RCTTextInput`）。

**Codegen** 运行时，会搜索应用的所有依赖，寻找符合某些特定约定的 JS 文件，并生成所需的代码：

- Turbo 原生模块要求规格文件以 `Native` 为前缀。例如 `NativeLocalStorage.ts` 是合法的规格文件名。
- 原生 Fabric 组件要求规格文件以 `NativeComponent` 为后缀。例如 `WebViewNativeComponent.ts` 是合法的规格文件名。

## 运行 **Codegen**

本指南余下的内容假设你已经在项目中配置好了原生 Turbo 模块、原生 Fabric 组件，或两者都有。我们还假设在 `package.json` 中指定的 `jsSrcsDir` 里有合法的规格文件。

### Android

Android 的 **Codegen** 与 React Native Gradle 插件（RNGP）集成。RNGP 包含一个任务，可以读取 `package.json` 文件中定义的配置并执行 **Codegen**。要运行该 gradle 任务，首先进入项目的 `android` 目录。然后运行：

```bash
./gradlew generateCodegenArtifactsFromSchema
```

该任务会在应用所有被导入的项目（应用本身以及所有链接到它的 node module）上调用 `generateCodegenArtifactsFromSchema` 命令。它会把代码生成到对应的 `node_modules/<dependency>` 目录中。例如，如果你有一个 Node 模块名为 `my-fabric-component` 的 Fabric 原生组件，生成的代码位于 `SampleApp/node_modules/my-fabric-component/android/build/generated/source/codegen` 路径下。对于应用本身，代码生成在 `android/app/build/generated/source/codegen` 目录中。

#### 生成的代码

运行上面的 gradle 命令后，你会在 `SampleApp/android/app/build` 目录中找到 codegen 代码。结构如下：

```
build
└── generated
    └── source
        └── codegen
            ├── java
            │   └── com
            │       ├── facebook
            │       │   └── react
            │       │       └── viewmanagers
            │       │           ├── <nativeComponent>ManagerDelegate.java
            │       │           └── <nativeComponent>ManagerInterface.java
            │       └── sampleapp
            │           └── NativeLocalStorageSpec.java
            ├── jni
            │   ├── <codegenConfig.name>-generated.cpp
            │   ├── <codegenConfig.name>.h
            │   ├── CMakeLists.txt
            │   └── react
            │       └── renderer
            │           └── components
            │               └── <codegenConfig.name>
            │                   ├── <codegenConfig.name>JSI-generated.cpp
            │                   ├── <codegenConfig.name>.h
            │                   ├── ComponentDescriptors.cpp
            │                   ├── ComponentDescriptors.h
            │                   ├── EventEmitters.cpp
            │                   ├── EventEmitters.h
            │                   ├── Props.cpp
            │                   ├── Props.h
            │                   ├── ShadowNodes.cpp
            │                   ├── ShadowNodes.h
            │                   ├── States.cpp
            │                   └── States.h
            └── schema.json
```

生成的代码分为两个目录：

- `java`，包含平台相关的代码
- `jni`，包含让 JS 与 Java 正确交互所需的 C++ 代码。

在 `java` 目录中，你可以在 `com/facebook/viewmanagers` 子目录里找到 Fabric 原生组件生成的代码。

- `<nativeComponent>ManagerDelegate.java` 包含 `ViewManager` 可以在自定义原生组件上调用的方法
- `<nativeComponent>ManagerInterface.java` 包含 `ViewManager` 的接口。

而在以 `codegenConfig.android.javaPackageName` 配置的名称命名的目录中，你可以找到 Turbo 原生模块为完成其任务必须实现的抽象类。

最后，在 `jni` 目录中有连接 JS 与 Android 的全部样板代码。

- `<codegenConfig.name>.h` 包含你的自定义 C++ Turbo 原生模块的接口。
- `<codegenConfig.name>-generated.cpp` 包含你的自定义 C++ Turbo 原生模块的胶水代码。
- `react/renderer/components/<codegenConfig.name>`：该目录包含你的自定义组件所需的全部胶水代码。

这一结构是使用 `all` 作为 `codegenConfig.type` 字段的值生成的。如果你使用 `modules`，就不会看到 `react/renderer/components/` 目录。如果你使用 `components`，就不会看到其他那些文件。

### iOS

iOS 的 **Codegen** 依赖一些在构建过程中被调用的 Node 脚本。这些脚本位于 `SampleApp/node_modules/react-native/scripts/` 目录中。

主脚本是 `generate-codegen-artifacts.js`。要调用该脚本，你可以在应用的根目录运行以下命令：

```bash
node node_modules/react-native/scripts/generate-codegen-artifacts.js

Usage: generate-codegen-artifacts.js -p [path to app] -t [target platform] -o [output path]

Options:
      --help            Show help                                      [boolean]
      --version         Show version number                            [boolean]
  -p, --path            Path to the React Native project root.        [required]
  -t, --targetPlatform  Target platform. Supported values: "android", "ios",
                        "all".                                        [required]
  -o, --outputPath      Path where generated artifacts will be output to.
```

其中：

- `--path` 是应用根目录的路径。
- `--outputPath` 是 **Codegen** 写入生成文件的目标位置。
- `--targetPlatform` 是你希望为其生成代码的平台。

#### 生成的代码

用以下参数运行该脚本：

```shell
node node_modules/react-native/scripts/generate-codegen-artifacts.js \
    --path . \
    --outputPath ios/ \
    --targetPlatform ios
```

会在 `ios/build` 目录中生成以下文件：

```
build
└── generated
    └── ios
        ├── <codegenConfig.name>
        │   ├── <codegenConfig.name>-generated.mm
        │   └── <codegenConfig.name>.h
        ├── <codegenConfig.name>JSI-generated.cpp
        ├── <codegenConfig.name>JSI.h
        ├── FBReactNativeSpec
        │   ├── FBReactNativeSpec-generated.mm
        │   └── FBReactNativeSpec.h
        ├── FBReactNativeSpecJSI-generated.cpp
        ├── FBReactNativeSpecJSI.h
        ├── RCTModulesConformingToProtocolsProvider.h
        ├── RCTModulesConformingToProtocolsProvider.mm
        └── react
            └── renderer
                └── components
                    └── <codegenConfig.name>
                        ├── ComponentDescriptors.cpp
                        ├── ComponentDescriptors.h
                        ├── EventEmitters.cpp
                        ├── EventEmitters.h
                        ├── Props.cpp
                        ├── Props.h
                        ├── RCTComponentViewHelpers.h
                        ├── ShadowNodes.cpp
                        ├── ShadowNodes.h
                        ├── States.cpp
                        └── States.h
```

这些生成文件中的一部分会被 React Native 在 Core 中使用。然后还有一组文件，其名称与你先前在 package.json 的 `codegenConfig.name` 字段中指定的名称相同。

- `<codegenConfig.name>/<codegenConfig.name>.h`：包含你的自定义 iOS Turbo 原生模块的接口。
- `<codegenConfig.name>/<codegenConfig.name>-generated.mm`：包含你的自定义 iOS Turbo 原生模块的胶水代码。
- `<codegenConfig.name>JSI.h`：包含你的自定义 C++ Turbo 原生模块的接口。
- `<codegenConfig.name>JSI-generated.h`：包含你的自定义 C++ Turbo 原生模块的胶水代码。
- `react/renderer/components/<codegenConfig.name>`：该目录包含你的自定义组件所需的全部胶水代码。

这一结构是使用 `all` 作为 `codegenConfig.type` 字段的值生成的。如果你使用 `modules`，就不会看到 `react/renderer/components/` 目录。如果你使用 `components`，就不会看到其他那些文件。
