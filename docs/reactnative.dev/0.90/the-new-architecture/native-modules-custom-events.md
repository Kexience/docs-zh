---
source_url: https://reactnative.dev/docs/the-new-architecture/native-modules-custom-events
source_hash: sha256:95cf4cc1ea807feee097245b18df39caa40ccde3b9f8923f53ff8c0ac36a3766
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 在原生模块中发出事件

在某些情况下，你可能希望让原生模块监听平台层中的某些事件，然后将它们发送到 JavaScript 层，让你的应用能对这些原生事件做出响应。在另一些情况下，你可能有一些长时间运行的操作，它们可以发出事件，以便在这些事件发生时更新 UI。

两者都是原生模块发出事件的良好用例。在本指南中，你将学习如何做到这一点。

## 当存储中新增一个 key 时发出事件

在这个例子中，你将学习如何在存储中新增 key 时发出事件。更改 key 的值不会发出事件，但新增 key 会。

本指南以[原生模块](https://reactnative.dev/docs/next/turbo-native-modules-introduction)指南为基础。
在深入阅读本指南之前，请确保你熟悉那份指南，最好还实现过那份指南中的示例。

## 步骤 1：更新 NativeLocalStorage 的规格

第一步是更新 `NativeLocalStorage` 的规格，让 React Native 知道该模块可以发出事件。

#### TypeScript

打开 `NativeLocalStorage.ts` 文件，按如下方式更新：

```diff title="NativeLocalStorage.ts"
+import type {TurboModule, CodegenTypes} from 'react-native';
import {TurboModuleRegistry} from 'react-native';

+export type KeyValuePair = {
+  key: string,
+  value: string,
+}

export interface Spec extends TurboModule {
  setItem(value: string, key: string): void;
  getItem(key: string): string | null;
  removeItem(key: string): void;
  clear(): void;

+ readonly onKeyAdded: CodegenTypes.EventEmitter<KeyValuePair>;
}

export default TurboModuleRegistry.getEnforcing<Spec>(
  'NativeLocalStorage',
);
```

#### Flow

打开 `NativeLocalStorage.js` 文件，按如下方式更新：

```diff title="NativeLocalStorage.js"

// @flow
+import type {TurboModule, CodegenTypes} from 'react-native';
import {TurboModule, TurboModuleRegistry} from 'react-native';

+export type KeyValuePair = {
+  key: string,
+  value: string,
+}

export interface Spec extends TurboModule {
  setItem(value: string, key: string): void;
  getItem(key: string): ?string;
  removeItem(key: string): void;
  clear(): void;
+ onKeyAdded: CodegenTypes.EventEmitter<KeyValuePair>
}
export default (TurboModuleRegistry.get<Spec>(
  'NativeLocalStorage'
): ?Spec);
```

通过 `import type` 语句，你从 `react-native` 导入了 `CodegenTypes`，其中包含 `EventEmitter` 类型。这让你可以使用 `CodegenTypes.EventEmitter<KeyValuePair>` 来定义 `onKeyAdded` 属性，指明该事件将发出 `KeyValuePair` 类型的 payload。

当事件被发出时，你期望它接收一个 `KeyValuePair` 类型的参数。

## 步骤 2：生成 Codegen

既然你已经更新了原生模块的规格，现在必须重新运行 Codegen 以在原生代码中生成产物。

这与原生模块指南中介绍的流程相同。

#### Android

Codegen 通过 `generateCodegenArtifactsFromSchema` Gradle 任务执行：

```bash
cd android
./gradlew generateCodegenArtifactsFromSchema

BUILD SUCCESSFUL in 837ms
14 actionable tasks: 3 executed, 11 up-to-date
```

这会在你构建 Android 应用时自动运行。

#### iOS

Codegen 作为脚本阶段的一部分运行，该脚本阶段会自动添加到由 CocoaPods 生成的项目中。

```bash
cd ios
bundle install
bundle exec pod install
```

输出将类似这样：

```shell
...
Framework build type is static library
[Codegen] Adding script_phases to ReactCodegen.
[Codegen] Generating ./build/generated/ios/ReactCodegen.podspec.json
[Codegen] Analyzing /Users/me/src/TurboModuleExample/package.json
[Codegen] Searching for Codegen-enabled libraries in the app.
[Codegen] Found TurboModuleExample
[Codegen] Searching for Codegen-enabled libraries in the project dependencies.
[Codegen] Found react-native
...
```

## 步骤 3：更新 App 代码

现在该更新 App 的代码以处理这个新事件了。

打开 `App.tsx` 文件，按如下方式修改：

```diff title="App.tsx"
import {
+ Alert,
+ EventSubscription,
  SafeAreaView,
  StyleSheet,
  Text,
  TextInput,
  Button,
} from 'react-native';

import NativeLocalStorage from './specs/NativeLocalStorage';

const EMPTY = '<empty>';

function App(): React.JSX.Element {
  const [value, setValue] = React.useState<string | null>(null);
+ const [key, setKey] = React.useState<string | null>(null);
+ const listenerSubscription = React.useRef<null | EventSubscription>(null);

+ React.useEffect(() => {
+   listenerSubscription.current = NativeLocalStorage?.onKeyAdded((pair) => Alert.alert(`New key added: ${pair.key} with value: ${pair.value}`));

+   return  () => {
+     listenerSubscription.current?.remove();
+     listenerSubscription.current = null;
+   }
+ }, [])

  const [editingValue, setEditingValue] = React.useState<
    string | null
  >(null);

- React.useEffect(() => {
-   const storedValue = NativeLocalStorage?.getItem('myKey');
-   setValue(storedValue ?? '');
- }, []);

  function saveValue() {
+   if (key == null) {
+     Alert.alert('Please enter a key');
+     return;
+   }
    NativeLocalStorage?.setItem(editingValue ?? EMPTY, key);
    setValue(editingValue);
  }

  function clearAll() {
    NativeLocalStorage?.clear();
    setValue('');
  }

  function deleteValue() {
+   if (key == null) {
+     Alert.alert('Please enter a key');
+     return;
+   }
    NativeLocalStorage?.removeItem(key);
    setValue('');
  }

+ function retrieveValue() {
+   if (key == null) {
+     Alert.alert('Please enter a key');
+     return;
+   }
+   const val = NativeLocalStorage?.getItem(key);
+   setValue(val);
+ }

  return (
    <SafeAreaView style={{flex: 1}}>
      <Text style={styles.text}>
        Current stored value is: {value ?? 'No Value'}
      </Text>
+     <Text>Key:</Text>
+      <TextInput
+       placeholder="Enter the key you want to store"
+       style={styles.textInput}
+       onChangeText={setKey}
+     />
+     <Text>Value:</Text>
      <TextInput
        placeholder="Enter the text you want to store"
        style={styles.textInput}
        onChangeText={setEditingValue}
      />
      <Button title="Save" onPress={saveValue} />
+     <Button title="Retrieve" onPress={retrieveValue} />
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

有几点相关改动值得注意：

1. 你需要从 `react-native` 导入 `EventSubscription` 类型来处理 `EventSubscription`
2. 你需要使用 `useRef` 来跟踪 `EventSubscription` 引用
3. 你使用 `useEffect` Hook 注册监听器。`onKeyAdded` 函数接受一个回调，其函数参数是 `KeyValuePair` 类型的对象。
4. 添加到 `onKeyAdded` 的回调会在每次事件从原生发送到 JS 时执行。
5. 在 `useEffect` 的清理函数中，你 `remove` 事件订阅并把 ref 设为 `null`。

其余的改动是常规的 React 改动，用于为这个新特性改进 App。

## 步骤 4：编写原生代码

一切就绪，让我们开始编写原生平台代码。

#### Android

假设你已经按照[原生模块指南](https://reactnative.dev/docs/turbo-native-modules-introduction?platforms=android&language=typescript#3-write-application-code-using-the-turbo-native-module)中描述的 Android 部分操作，那么剩下的就是在你的应用中接入发出事件的代码。

为此，你需要：

1. 打开 `NativeLocalStorage.kt` 文件
2. 按如下方式修改它：

```diff title="NativeLocalStorage"
package com.nativelocalstorage

import android.content.Context
import android.content.SharedPreferences
import com.nativelocalstorage.NativeLocalStorageSpec
+import com.facebook.react.bridge.Arguments
import com.facebook.react.bridge.ReactApplicationContext
+import com.facebook.react.bridge.WritableMap

class NativeLocalStorageModule(reactContext: ReactApplicationContext) : NativeLocalStorageSpec(reactContext) {

  override fun getName() = NAME

  override fun setItem(value: String, key: String) {
+   var shouldEmit = false
+   if (getItem(key) != null) {
+       shouldEmit = true
+   }
    val sharedPref = getReactApplicationContext().getSharedPreferences("my_prefs", Context.MODE_PRIVATE)
    val editor = sharedPref.edit()
    editor.putString(key, value)
    editor.apply()

+   if (shouldEmit == true) {
+       val eventData = Arguments.createMap().apply {
+           putString("key", key)
+           putString("value", value)
+       }
+       emitOnKeyAdded(eventData)
+   }
  }

  override fun getItem(key: String): String? {
    val sharedPref = getReactApplicationContext().getSharedPreferences("my_prefs", Context.MODE_PRIVATE)
    val username = sharedPref.getString(key, null)
    return username.toString()
  }
```

首先，你需要导入几个类型，用于创建需要从原生发送到 JS 的 eventData。这些导入是：

- `import com.facebook.react.bridge.Arguments`
- `import com.facebook.react.bridge.WritableMap`

其次，你需要实现真正向 JS 发出事件的逻辑。对于复杂类型（例如规格中定义的 `KeyValuePair`），Codegen 会生成一个以 `ReadableMap` 为参数的函数。你可以使用 `Arguments.createMap()` 工厂方法创建 `ReadableMap`，并使用 `apply` 函数填充该 map。你需要负责确保 map 中使用的键与 JS 中规格类型定义的属性相同。

#### iOS

假设你已经按照[原生模块指南](https://reactnative.dev/docs/turbo-native-modules-introduction?platforms=ios&language=typescript#3-write-application-code-using-the-turbo-native-module)中描述的 iOS 部分操作，那么剩下的就是在你的应用中接入发出事件的代码。

为此，你需要：

1. 打开 `RCTNativeLocalStorage.h` 文件。
2. 把基类从 `NSObject` 改为 `NativeLocalStorageSpecBase`

```diff title="RCTNativeLocalStorage.h"
#import <Foundation/Foundation.h>
#import <NativeLocalStorageSpec/NativeLocalStorageSpec.h>

NS_ASSUME_NONNULL_BEGIN

-@interface RCTNativeLocalStorage : NSObject <NativeLocalStorageSpec>
+@interface RCTNativeLocalStorage : NativeLocalStorageSpecBase <NativeLocalStorageSpec>

@end

NS_ASSUME_NONNULL_END
```

3. 打开 `RCTNativeLocalStorage.mm` 文件。
4. 修改它以便在需要时发出事件，例如：

```diff title="RCTNativeLocalStorage.mm"
 - (void)setItem:(NSString *)value key:(NSString *)key {
+  BOOL shouldEmitEvent = NO;
+  if (![self getItem:key]) {
+    shouldEmitEvent = YES;
+  }
   [self.localStorage setObject:value forKey:key];

+  if (shouldEmitEvent) {
+    [self emitOnKeyAdded:@{@"key": key, @"value": value}];
+  }
}
```

`NativeLocalStorageSpecBase` 是一个基类，提供 `emitOnKeyAdded` 方法及其基础实现和样板代码。借助这个类，你无需处理向 JS 发送事件所需的全部 Objective-C 与 JSI 之间的转换。

对于复杂类型（例如规格中定义的 `KeyValuePair`），Codegen 会生成一个通用字典，你可以在原生侧填充它。你需要负责确保字典中使用的键与 JS 中规格类型定义的属性相同。

## 步骤 5：运行你的应用

如果你现在尝试运行应用，应该会看到这样的行为。

| Android                                                                                    | iOS                                                                                    |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
|  |  |
