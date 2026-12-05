---
source_url: https://reactnative.dev/docs/the-new-architecture/fabric-component-native-commands
source_hash: sha256:90ff8d99dd48f827be12198869ea0709ca67589ec4ba1dd8c52dce168c9f373d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 在你的原生组件上调用原生函数

在编写新原生组件的[基础指南](../fabric-native-components-introduction.md)中，你已经探索了如何创建新组件、如何把属性从 JS 侧传给原生侧，以及如何从原生侧向 JS 发出事件。

自定义组件还可以以命令式的方式调用原生代码中实现的一些函数，以实现一些更高级的功能，例如以编程方式重新加载网页。

在本指南中，你将通过一个新概念——原生命令（Native Commands）——来学习如何做到这一点。

本指南从[原生组件](../fabric-native-components-introduction.md)指南出发，假定你熟悉该指南，并且熟悉 [Codegen](https://reactnative.dev/docs/next/the-new-architecture/what-is-codegen)。

## 1. 更新你的组件规格

第一步是更新组件规格，以声明 `NativeCommand`。

#### TypeScript

按如下方式更新 `WebViewNativeComponent.ts`：

```diff title="Demo/specs/WebViewNativeComponent.ts"
import type {HostComponent, ViewProps} from 'react-native';
import type {BubblingEventHandler} from 'react-native/Libraries/Types/CodegenTypes';
import codegenNativeComponent from 'react-native/Libraries/Utilities/codegenNativeComponent';
+import codegenNativeCommands from 'react-native/Libraries/Utilities/codegenNativeCommands';

type WebViewScriptLoadedEvent = {
  result: 'success' | 'error';
};

export interface NativeProps extends ViewProps {
  sourceURL?: string;
  onScriptLoaded?: BubblingEventHandler<WebViewScriptLoadedEvent> | null;
}

+interface NativeCommands {
+    reload: (viewRef: React.ElementRef<HostComponent<NativeProps>>) => void;
+}

+export const Commands: NativeCommands = codegenNativeCommands<NativeCommands>({
+    supportedCommands: ['reload'],
+});

export default codegenNativeComponent<NativeProps>(
  'CustomWebView',
) as HostComponent<NativeProps>;
```

#### Flow

按如下方式更新 `WebViewNativeComponent.js`：

```diff title="Demo/specs/WebViewNativeComponent.js"
// @flow strict-local

import type {HostComponent, ViewProps} from 'react-native';
import type {BubblingEventHandler} from 'react-native/Libraries/Types/CodegenTypes';
import codegenNativeComponent from 'react-native/Libraries/Utilities/codegenNativeComponent';
+import codegenNativeCommands from 'react-native/Libraries/Utilities/codegenNativeCommands';

type WebViewScriptLoadedEvent = $ReadOnly<{|
  result: "success" | "error",
|}>;

type NativeProps = $ReadOnly<{|
  ...ViewProps,
  sourceURL?: string;
  onScriptLoaded?: BubblingEventHandler<WebViewScriptLoadedEvent>?;
|}>;

+interface NativeCommands {
+    reload: (viewRef: React.ElementRef<HostComponent<NativeProps>>) => void;
+}

+export const Commands: NativeCommands = codegenNativeCommands<NativeCommands>({
+    supportedCommands: ['reload'],
+});

export default (codegenNativeComponent<NativeProps>(
  'CustomWebView',
): HostComponent<NativeProps>);

```

这些改动要求你：

1. 从 `react-native` 导入 `codegenNativeCommands` 函数。这会指示 codegen 它需要为 `NativeCommands` 生成代码
2. 定义一个接口，其中包含我们想在原生侧调用的方法。所有原生命令的第一个参数都必须是 `React.ElementRef` 类型。
3. 导出 `Commands` 变量，它是调用 `codegenNativeCommands` 的结果，并传入受支持命令的列表。

:::warning
在 TypeScript 中，`React.ElementRef` 已弃用。正确应使用的类型实际上是 `React.ComponentRef`。不过由于 Codegen 的一个 bug，使用 `ComponentRef` 会导致应用崩溃。我们已经有了修复，但需要发布新版本的 React Native 才能应用它。
:::

## 2. 更新 App 代码以使用新命令

现在你可以在应用中使用该命令了。

#### TypeScript

打开 `App.tsx` 文件，按如下方式修改：

```diff title="App.tsx"
-import {Alert, StyleSheet, View} from 'react-native';
-import WebView from '../specs/WebViewNativeComponent';
+import {Alert, StyleSheet, Pressable, Text, View} from 'react-native';
+import WebView, {Commands} from '../specs/WebViewNativeComponent';

function App(): React.JSX.Element {
+    const webViewRef = React.useRef<React.ElementRef<typeof View> | null>(null);
+
+    const refresh = () => {
+        if (webViewRef.current) {
+            Commands.reload(webViewRef.current);
+        }
+    };

  return (
    <View style={styles.container}>
      <WebView
+       ref={webViewRef}
        sourceURL="https://react.dev/"
        style={styles.webview}
        onScriptLoaded={() => {
          Alert.alert('Page Loaded');
        }}
      />
+      <View style={styles.tabbar}>
+        <Pressable onPress={refresh} style={styles.button}>
+            {({pressed}) => (
+                !pressed ? <Text style={styles.buttonText}>Refresh</Text> : <Text style={styles.buttonTextPressed}>Refresh</Text>) }
+        </Pressable>
+      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    alignContent: 'center',
  },
  webview: {
    width: '100%',
-    height: '100%',
+    height: '90%',
  },
+  tabbar: {
+    flex: 1,
+    backgroundColor: 'gray',
+    width: '100%',
+    alignItems: 'center',
+    alignContent: 'center',
+  },
+  button: {
+    margin: 10,
+  },
+  buttonText: {
+    fontSize: 20,
+    fontWeight: 'bold',
+    color: '#00D6FF',
+    width: '100%',
+  },
+  buttonTextPressed: {
+    fontSize: 20,
+    fontWeight: 'bold',
+    color: '#00D6FF77',
+    width: '100%',
+  },
});

export default App;
```

#### Flow

打开 `App.tsx` 文件，按如下方式修改：

```diff title="App.jsx"
-import {Alert, StyleSheet, View} from 'react-native';
-import WebView from '../specs/WebViewNativeComponent';
+import {Alert, StyleSheet, Pressable, Text, View} from 'react-native';
+import WebView, {Commands} from '../specs/WebViewNativeComponent';

function App(): React.JSX.Element {
+    const webViewRef = React.useRef<React.ElementRef<typeof View> | null>(null);
+
+    const refresh = () => {
+        if (webViewRef.current) {
+            Commands.reload(webViewRef.current);
+        }
+    };

  return (
    <View style={styles.container}>
      <WebView
+       ref={webViewRef}
        sourceURL="https://react.dev/"
        style={styles.webview}
        onScriptLoaded={() => {
          Alert.alert('Page Loaded');
        }}
      />
+      <View style={styles.tabbar}>
+        <Pressable onPress={refresh} style={styles.button}>
+            {({pressed}) => (
+                !pressed ? <Text style={styles.buttonText}>Refresh</Text> : <Text style={styles.buttonTextPressed}>Refresh</Text>) }
+        </Pressable>
+      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    alignContent: 'center',
  },
  webview: {
    width: '100%',
-    height: '100%',
+    height: '90%',
  },
+  tabbar: {
+    flex: 1,
+    backgroundColor: 'gray',
+    width: '100%',
+    alignItems: 'center',
+    alignContent: 'center',
+  },
+  button: {
+    margin: 10,
+  },
+  buttonText: {
+    fontSize: 20,
+    fontWeight: 'bold',
+    color: '#00D6FF',
+    width: '100%',
+  },
+  buttonTextPressed: {
+    fontSize: 20,
+    fontWeight: 'bold',
+    color: '#00D6FF77',
+    width: '100%',
+  },
});

export default App;
```

这里相关的改动如下：

1. 从规格文件导入 `Commands` 常量。Command 是一个对象，让我们可以调用原生中已有的方法。
2. 使用 `useRef` 声明一个指向 `WebView` 自定义原生组件的 ref。你需要把这个 ref 传给原生命令。
3. 实现 `refresh` 函数。该函数检查 WebView 的 ref 不为 null，如果不是 null，就调用该命令。
4. 添加一个可按下元素，以便用户点按按钮时调用该命令。

其余改动是常规的 React 改动，用于添加一个 `Pressable` 并调整视图样式使其更好看。

## 3. 重新运行 Codegen

现在规格已更新、代码也准备好使用该命令，是时候实现原生代码了。不过在动手写原生代码之前，你必须重新运行 codegen，让它生成原生代码所需的新类型。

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

## 4. 实现原生代码

现在是时候实现原生改动了，它们将让你的 JS 能直接调用原生视图上的方法。

#### Android

要让你的视图响应原生命令，你只需要修改 ReactWebViewManager。

如果你现在就尝试构建，构建会失败，因为当前的 `ReactWebViewManager` 没有实现新的 `reload` 方法。
为了修复构建错误，我们来修改 `ReactWebViewManager` 并实现它。

#### Java

```diff title="ReactWebViewManager.java"

//...
  @ReactProp(name = "sourceUrl")
  @Override
  public void setSourceURL(ReactWebView view, String sourceURL) {
    if (sourceURL == null) {
      view.emitOnScriptLoaded(ReactWebView.OnScriptLoadedEventResult.error);
      return;
    }
    view.loadUrl(sourceURL, new HashMap<>());
  }

+  @Override
+  public void reload(ReactWebView view) {
+    view.reload();
+  }

  public static final String REACT_CLASS = "CustomWebView";
//...
```

#### Kotlin

```diff title="ReactWebViewManager.kt"
  @ReactProp(name = "sourceUrl")
  override fun setSourceURL(view: ReactWebView, sourceURL: String?) {
    if (sourceURL == null) {
      view.emitOnScriptLoaded(ReactWebView.OnScriptLoadedEventResult.error)
      return;
    }
    view.loadUrl(sourceURL, emptyMap())
  }

+  override fun reload(view: ReactWebView) {
+    view.reload()
+  }

  companion object {
    const val REACT_CLASS = "CustomWebView"
  }
```

在这种情况下，直接调用 `view.reload()` 方法就够了，因为我们的 ReactWebView 继承自 Android 的 `WebView`，它本身就直接提供了 reload 方法。如果你要实现的是自定义视图中没有的自定义函数，你可能还需要在被 React Native 的 `ViewManager` 管理的 Android View 中实现所需的方法。

#### iOS

要让你的视图响应原生命令，我们需要在 iOS 上实现几个方法。

我们打开 `RCTWebView.mm` 文件，按如下方式修改：

```diff title="RCTWebView.mm"
  // Event emitter convenience method
  - (const CustomWebViewEventEmitter &)eventEmitter
  {
  return static_cast<const CustomWebViewEventEmitter &>(*_eventEmitter);
  }

+  - (void)handleCommand:(const NSString *)commandName args:(const NSArray *)args
+  {
+  RCTCustomWebViewHandleCommand(self, commandName, args);
+  }
+
+  - (void)reload
+  {
+  [_webView reloadFromOrigin];
+  }

  + (ComponentDescriptorProvider)componentDescriptorProvider
  {
  return concreteComponentDescriptorProvider<CustomWebViewComponentDescriptor>();
  }
```

要让你的视图响应原生命令，你需要应用以下改动：

1. 添加 `handleCommand:args` 函数。该函数由组件基础设施调用，用于处理命令。该函数的实现对每个组件都类似：你需要调用 Codegen 为你生成的 `RCT<componentNameInJS>HandleCommand` 函数。`RCT<componentNameInJS>HandleCommand` 会执行一系列校验，验证我们需要调用的命令在受支持的列表之中，并且传入的参数与预期的一致。如果所有检查都通过，`RCT<componentNameInJS>HandleCommand` 就会调用正确的原生方法。
2. 实现 `reload` 方法。在这个示例中，`reload` 方法调用 WebKit 的 WebView 的 `reloadFromOrigin` 函数。

## 5. 运行你的应用

最后，你可以用常规命令运行你的应用。应用运行后，你可以点按刷新按钮，看看页面被重新加载。

| Android                                                                         | iOS                                                                         |
| ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
|  |  |
