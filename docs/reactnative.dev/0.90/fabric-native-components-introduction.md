---
source_url: https://reactnative.dev/docs/fabric-native-components-introduction
source_hash: sha256:1bd3522e47060cc330b9f0e8a026d194d646718f3980aedd7440d4fdd6425d49
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生组件

如果你想构建包裹[宿主组件](https://reactnative.dev/architecture/glossary#host-view-tree-and-host-view)的*新* React Native 组件，例如 Android 上一种特殊的 [CheckBox](https://developer.android.com/reference/androidx/appcompat/widget/AppCompatCheckBox)，或 iOS 上的 [UIButton](https://developer.apple.com/documentation/uikit/uibutton?language=objc)，你就应该使用 Fabric 原生组件。

本指南将通过实现一个 web 视图组件，展示如何构建 Fabric 原生组件。具体步骤是：

1. 使用 Flow 或 TypeScript 定义 JavaScript 规格。
2. 配置依赖管理系统，使其从所提供的规格生成代码并自动链接。
3. 实现原生代码。
4. 在应用中使用该组件。

你将需要一个由纯模板生成的应用来使用该组件：

```bash
npx @react-native-community/cli@latest init Demo --install-pods false
```

## 创建一个 WebView 组件

本指南将展示如何创建一个 Web View 组件。我们将使用 Android 的 [`WebView`](https://developer.android.com/reference/android/webkit/WebView) 组件和 iOS 的 [`WKWebView`](https://developer.apple.com/documentation/webkit/wkwebview?language=objc) 组件来创建它。

我们先创建用于存放组件代码的文件夹结构：

```bash
mkdir -p Demo/{specs,android/app/src/main/java/com/webview}
```

这样你就有了如下将要使用的布局：

```
Demo
├── android/app/src/main/java/com/webview
└── ios
└── specs
```

- `android/app/src/main/java/com/webview` 文件夹将存放我们的 Android 代码。
- `ios` 文件夹将存放我们的 iOS 代码。
- `specs` 文件夹将存放 Codegen 的规格文件。

## 1. 为 Codegen 定义规格

你的规格必须用 [TypeScript](https://www.typescriptlang.org/) 或 [Flow](https://flow.org/) 定义（更多细节见 [Codegen](the-new-architecture/what-is-codegen.md) 文档）。Codegen 用它生成 C++、Objective-C++ 和 Java 代码，以便把你的平台代码连接到 React 所运行的 JavaScript 运行时。

规格文件必须命名为 `<MODULE_NAME>NativeComponent.{ts|js}` 才能与 Codegen 配合工作。后缀 `NativeComponent` 不只是约定，它实际上被 Codegen 用来识别规格文件。

为我们的 WebView 组件使用这份规格：

#### TypeScript

```typescript title="Demo/specs/WebViewNativeComponent.ts"
import type {
  CodegenTypes,
  HostComponent,
  ViewProps,
} from 'react-native';
import {codegenNativeComponent} from 'react-native';

type WebViewScriptLoadedEvent = {
  result: 'success' | 'error';
};

export interface NativeProps extends ViewProps {
  sourceURL?: string;
  onScriptLoaded?: CodegenTypes.BubblingEventHandler<WebViewScriptLoadedEvent> | null;
}

export default codegenNativeComponent<NativeProps>(
  'CustomWebView',
) as HostComponent<NativeProps>;
```

#### Flow

```ts title="Demo/RCTWebView/js/RCTWebViewNativeComponent.js":
// @flow strict-local

import type {CodegenTypes, HostComponent, ViewProps} from 'react-native';
import {codegenNativeComponent} from 'react-native';

type WebViewScriptLoadedEvent = $ReadOnly<{|
  result: "success" | "error",
|}>;

type NativeProps = $ReadOnly<{|
  ...ViewProps,
  sourceURL?: string;
  onScriptLoaded?: CodegenTypes.BubblingEventHandler<WebViewScriptLoadedEvent>?;
|}>;

export default (codegenNativeComponent<NativeProps>(
  'CustomWebView',
): HostComponent<NativeProps>);

```

这份规格除了 import 之外，由三个主要部分组成：

- `WebViewScriptLoadedEvent` 是一个辅助数据类型，用于描述事件需要从原生传给 JavaScript 的数据。
- `NativeProps` 定义了我们可以设置在组件上的 props。
- `codegenNativeComponent` 语句让我们能为自定义组件 codegen 生成代码，并定义了用于匹配原生实现的组件名称。

与原生模块一样，你可以在 `specs/` 目录中放置多个规格文件。关于你可以使用的类型以及它们对应的平台类型，见[附录](./appendix.md#ii-codegen-typings)。

## 2. 配置 Codegen 运行

React Native 的 Codegen 工具使用该规格为我们生成平台特定的接口和样板代码。为此，Codegen 需要知道在哪里找到我们的规格以及如何处理它。更新你的 `package.json`，加入：

```json package.json
    "start": "react-native start",
    "test": "jest"
  },
  // highlight-start
  "codegenConfig": {
    "name": "AppSpec",
    "type": "components",
    "jsSrcsDir": "specs",
    "android": {
      "javaPackageName": "com.webview"
    },
    "ios": {
      "componentProvider": {
        "CustomWebView": "RCTWebView"
      }
    }
  },
  // highlight-end
  "dependencies": {
```

Codegen 的一切都接好了，现在我们需要准备好原生代码以接入生成的代码。

注意，对于 iOS，我们以声明式的方式把规格导出的 JS 组件名称（`CustomWebView`）与将以原生方式实现该组件的 iOS 类进行映射。

## 2. 构建你的原生代码

现在是时候编写原生平台代码了，这样当 React 需要渲染视图时，平台就能创建正确的原生视图并把它渲染到屏幕上。

你应该把 Android 和 iOS 两个平台都做一遍。

:::note
本指南展示的是如何创建一个仅在新架构下工作的原生组件。如果你需要同时支持新架构和旧架构，请参考我们的[向后兼容指南](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/backwards-compat.md)。

:::

#### Android

#### iOS

## 3. 使用你的原生组件

最后，你可以在应用中使用这个新组件。把你生成的 `App.tsx` 更新为：

```javascript title="Demo/App.tsx"
import {Alert, StyleSheet, View} from 'react-native';
import WebView from './specs/WebViewNativeComponent';

function App(): React.JSX.Element {
  return (
    <View style={styles.container}>
      <WebView
        sourceURL="https://react.dev/"
        style={styles.webview}
        onScriptLoaded={() => {
          Alert.alert('Page Loaded');
        }}
      />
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
    height: '100%',
  },
});

export default App;
```

这段代码创建了一个应用，它使用我们新建的 `WebView` 组件来加载 `react.dev` 网站。

当网页加载完成时，应用还会显示一个警告框。

## 4. 使用 WebView 组件运行你的应用

#### Android

```bash
yarn run android
```

#### iOS

```bash
yarn run ios
```

|                                      Android                                      |                                     iOS                                      |
| :-------------------------------------------------------------------------------: | :--------------------------------------------------------------------------: |
|  |  |
