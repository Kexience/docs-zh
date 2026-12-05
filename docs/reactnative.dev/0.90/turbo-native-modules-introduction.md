---
source_url: https://reactnative.dev/docs/turbo-native-modules-introduction
source_hash: sha256:3967c3868621012d3218e6ad3c5744b504985943948149c9809b4fa7ae552212
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生模块

你的 React Native 应用代码可能需要与 React Native 或现有库未提供的原生平台 API 交互。你可以使用 **Turbo 原生模块**自己编写集成代码。本指南将展示如何编写一个。

基本步骤是：

1. **定义一个带类型的 JavaScript 规格**，使用最流行的 JavaScript 类型标注语言之一：Flow 或 TypeScript；
2. **配置你的依赖管理系统以运行 Codegen**，它会把该规格转换为原生语言接口；
3. **使用你的规格编写应用代码**；以及
4. **使用生成的接口编写原生平台代码**，把你的原生代码编写并接入 React Native 运行时环境。

让我们通过构建一个示例 Turbo 原生模块来逐步走完这些步骤。本指南的其余部分假定你已通过以下命令创建了应用：

`shell`

```bash
npx @react-native-community/cli@latest init TurboModuleExample --version "${getCurrentVersion()}"
```

## 原生持久化存储

本指南将展示如何实现 [Web Storage API](https://html.spec.whatwg.org/multipage/webstorage.html#dom-localstorage-dev) 的一个实现：`localStorage`。这个 API 对可能正在为你的项目编写应用代码的 React 开发者来说很容易理解。

要让它能在移动端工作，我们需要使用 Android 和 iOS 的 API：

- Android：[SharedPreferences](https://developer.android.com/reference/android/content/SharedPreferences)，以及
- iOS：[NSUserDefaults](https://developer.apple.com/documentation/foundation/nsuserdefaults)。

### 1. 声明带类型的规格

React Native 提供了一个名为 [Codegen](the-new-architecture/what-is-codegen.md) 的工具，它接受用 TypeScript 或 Flow 编写的规格，并为 Android 和 iOS 生成平台特定的代码。该规格声明了将在你的原生代码与 React Native JavaScript 运行时之间来回传递的方法和数据类型。Turbo 原生模块既是你的规格、你编写的原生代码，也是由你的规格生成的 Codegen 接口。

要创建一个规格文件：

1. 在你应用的根文件夹内，创建一个名为 `specs` 的新文件夹。
2. 创建一个名为 `NativeLocalStorage.ts` 的新文件。

:::info
你可以在[附录](./appendix.md)文档中看到规格里可以使用的所有类型以及所生成的原生类型。
:::

:::info
如果你想更改模块名称及相关的规格文件名，请务必始终使用 'Native' 作为前缀（例如 `NativeStorage` 或 `NativeUsersDefault`）。
:::

下面是 `localStorage` 规格的一个实现：

#### TypeScript

```typescript title="specs/NativeLocalStorage.ts"
import type {TurboModule} from 'react-native';
import {TurboModuleRegistry} from 'react-native';

export interface Spec extends TurboModule {
  setItem(value: string, key: string): void;
  getItem(key: string): string | null;
  removeItem(key: string): void;
  clear(): void;
}

export default TurboModuleRegistry.getEnforcing<Spec>(
  'NativeLocalStorage',
);
```

#### Flow

```flow title="NativeLocalStorage.js"
import type {TurboModule} from 'react-native';
import {TurboModule, TurboModuleRegistry} from 'react-native';

export interface Spec extends TurboModule {
  setItem(value: string, key: string): void;
  getItem(key: string): ?string;
  removeItem(key: string): void;
  clear(): void;
}
```

### 2. 配置 Codegen 运行

React Native 的 Codegen 工具使用该规格为我们生成平台特定的接口和样板代码。为此，Codegen 需要知道在哪里找到我们的规格以及如何处理它。更新你的 `package.json`，加入：

```json title="package.json"
     "start": "react-native start",
     "test": "jest"
   },
   // highlight-add-start
   "codegenConfig": {
     "name": "NativeLocalStorageSpec",
     "type": "modules",
     "jsSrcsDir": "specs",
     "android": {
       "javaPackageName": "com.nativelocalstorage"
     }
   },
   // highlight-add-end
   "dependencies": {
```

Codegen 的一切都接好了，现在我们需要准备好原生代码以接入生成的代码。

#### Android

Codegen 通过 `generateCodegenArtifactsFromSchema` Gradle 任务执行：

```bash
cd android
./gradlew generateCodegenArtifactsFromSchema

BUILD SUCCESSFUL in 837ms
14 actionable tasks: 3 executed, 11 up-to-date
```

当你构建 Android 应用时，这会自动运行。

#### iOS

Codegen 作为脚本阶段的一部分运行，该脚本阶段会被自动添加到 CocoaPods 生成的项目中。

```bash
cd ios
bundle install
bundle exec pod install
```

输出将如下所示：

```shell
...
Framework build type is static library
[Codegen] Adding script_phases to ReactCodegen.
[Codegen] Generating ./build/generated/ios/ReactCodegen.podspec.json
[Codegen] Analyzing /Users/me/src/TurboModuleExample/package.json
[Codegen] Searching for codegen-enabled libraries in the app.
[Codegen] Found TurboModuleExample
[Codegen] Searching for codegen-enabled libraries in the project dependencies.
[Codegen] Found react-native
...
```

### 3. 使用 Turbo 原生模块编写应用代码

使用 `NativeLocalStorage`，下面是一个修改过的 `App.tsx`，它包含一些我们想持久化的文本、一个输入框以及一些用于更新该值的按钮。

`TurboModuleRegistry` 支持两种获取 Turbo 原生模块的模式：

- `get<T>(name: string): T | null`，如果该 Turbo 原生模块不可用，它会返回 `null`。
- `getEnforcing<T>(name: string): T`，如果该 Turbo 原生模块不可用，它会抛出异常。这假定该模块始终可用。

```tsx title="App.tsx"
import {useEffect, useState, type JSX} from 'react';
import {
  SafeAreaView,
  StyleSheet,
  Text,
  TextInput,
  Button,
} from 'react-native';

import NativeLocalStorage from './specs/NativeLocalStorage';

const EMPTY = '<empty>';

function App(): JSX.Element {
  const [value, setValue] = useState<string | null>(null);

  const [editingValue, setEditingValue] = useState<string | null>(
    null,
  );

  useEffect(() => {
    const storedValue = NativeLocalStorage?.getItem('myKey');
    setValue(storedValue ?? '');
  }, []);

  function saveValue() {
    NativeLocalStorage?.setItem(editingValue ?? EMPTY, 'myKey');
    setValue(editingValue);
  }

  function clearAll() {
    NativeLocalStorage?.clear();
    setValue('');
  }

  function deleteValue() {
    NativeLocalStorage?.removeItem('myKey');
    setValue('');
  }

  return (
    <SafeAreaView style={{flex: 1}}>
      <Text style={styles.text}>
        Current stored value is: {value ?? 'No Value'}
      </Text>
      <TextInput
        placeholder="Enter the text you want to store"
        style={styles.textInput}
        onChangeText={setEditingValue}
      />
      <Button title="Save" onPress={saveValue} />
      <Button title="Delete" onPress={deleteValue} />
      <Button title="Clear" onPress={clearAll} />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  text: {
    margin: 10,
    fontSize: 20,
  },
  textInput: {
    margin: 10,
    height: 40,
    borderColor: 'black',
    borderWidth: 1,
    paddingLeft: 5,
    paddingRight: 5,
    borderRadius: 5,
  },
});

export default App;
```

### 4. 编写你的原生平台代码

一切准备就绪，我们开始编写原生平台代码。我们分两部分来做：

:::note
本指南展示的是如何创建一个仅在新架构下工作的 Turbo 原生模块。如果你需要同时支持新架构和旧架构，请参考我们的[向后兼容指南](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/backwards-compat.md)。
:::

#### Android

#### iOS
