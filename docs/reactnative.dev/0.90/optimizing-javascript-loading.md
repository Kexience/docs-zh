---
source_url: https://reactnative.dev/docs/optimizing-javascript-loading
source_hash: sha256:09a9d91f617aaa412fed976be8f989b0f2f5c40e753cda2a4adebf4f22cd0008
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 优化 JavaScript 加载

解析和运行 JavaScript 代码需要内存和时间。因此，随着应用不断变大，通常有用的是把代码加载推迟到第一次需要它时。React Native 自带一些默认开启的标准优化，你也可以在自己的代码中采用一些技巧，帮助 React 更高效地加载你的应用。此外还有一些适合超大型应用的进阶自动优化（各自带有取舍）。

## 推荐：使用 Hermes

Hermes 是新 React Native 应用的默认引擎，并针对高效的代码加载做了高度优化。在发布构建中，JavaScript 代码会完全提前编译为字节码。字节码按需加载到内存中，不需要像普通 JavaScript 那样解析。

:::info
在[这里](./hermes.md)了解更多关于在 React Native 中使用 Hermes 的信息。
:::

## 推荐：惰性加载大型组件

如果某个包含大量代码/依赖的组件在应用初次渲染时不太可能被用到，你可以使用 React 的 [`lazy`](https://react.dev/reference/react/lazy) API，把它的代码加载推迟到第一次渲染时。通常，你应该考虑对应用中的页面级组件做惰性加载，这样向应用中添加新页面就不会增加启动时间。

:::info
在 React 文档中了解更多关于[使用 Suspense 惰性加载组件
](https://react.dev/reference/react/lazy#suspense-for-code-splitting)的内容，包括代码示例。
:::

### 提示：避免模块副作用

如果你的组件模块（或其依赖）带有_副作用_，例如修改全局变量或在组件之外订阅事件，那么惰性加载组件可能会改变应用的行为。React 应用中的大多数模块都不应带有任何副作用。

```tsx title="SideEffects.tsx"
import Logger from './utils/Logger';

//  🚩 🚩 🚩 Side effect! This must be executed before React can even begin to
// render the SplashScreen component, and can unexpectedly break code elsewhere
// in your app if you later decide to lazy-load SplashScreen.
global.logger = new Logger();

export function SplashScreen() {
  // ...
}
```

## 进阶：内联调用 `require`

有时你可能想把某些代码的加载推迟到第一次使用时，而不使用 `lazy` 或异步的 `import()`。你可以这样做：在原本会在文件顶部写静态 `import` 的地方，改用 [`require()`](https://metrobundler.dev/docs/module-api/#require) 函数。

```tsx title="VeryExpensive.tsx"
import {Component} from 'react';
import {Text} from 'react-native';
// ... import some very expensive modules

export default function VeryExpensive() {
  // ... lots and lots of rendering logic
  return <Text>Very Expensive Component</Text>;
}
```

```tsx title="Optimized.tsx"
import {useCallback, useState} from 'react';
import {TouchableOpacity, View, Text} from 'react-native';
// Usually we would write a static import:
// import VeryExpensive from './VeryExpensive';

let VeryExpensive = null;

export default function Optimize() {
  const [needsExpensive, setNeedsExpensive] = useState(false);
  const didPress = useCallback(() => {
    if (VeryExpensive == null) {
      VeryExpensive = require('./VeryExpensive').default;
    }

    setNeedsExpensive(true);
  }, []);

  return (
    <View style={{marginTop: 20}}>
      <TouchableOpacity onPress={didPress}>
        <Text>Load</Text>
      </TouchableOpacity>
      {needsExpensive ? <VeryExpensive /> : null}
    </View>
  );
}
```

## 进阶：自动内联 `require` 调用

如果你使用 React Native CLI 构建应用，`require` 调用（不是 `import`）会被自动内联，既包括你自己的代码，也包括你用到的任何第三方包（`node_modules`）。

```tsx
import {useCallback, useState} from 'react';
import {TouchableOpacity, View, Text} from 'react-native';

// This top-level require call will be evaluated lazily as part of the component below.
const VeryExpensive = require('./VeryExpensive').default;

export default function Optimize() {
  const [needsExpensive, setNeedsExpensive] = useState(false);
  const didPress = useCallback(() => {
    setNeedsExpensive(true);
  }, []);

  return (
    <View style={{marginTop: 20}}>
      <TouchableOpacity onPress={didPress}>
        <Text>Load</Text>
      </TouchableOpacity>
      {needsExpensive ? <VeryExpensive /> : null}
    </View>
  );
}
```

:::info
一些 React Native 框架会禁用这一行为。特别是在 Expo 项目中，`require` 调用默认不会被内联。你可以编辑项目的 Metro 配置，在 [`getTransformOptions`](https://metrobundler.dev/docs/configuration#gettransformoptions) 中设置 `inlineRequires: true` 来启用这项优化。
:::

### 内联 `require` 的陷阱

内联 `require` 调用会改变模块的求值顺序，甚至可能导致某些模块_永远_不会被求值。通常自动这么做是安全的，因为 JavaScript 模块往往被写成无副作用的。

如果你的某个模块确实带有副作用 —— 例如它初始化某种日志机制，或修补了代码其他部分使用的全局 API —— 那么你可能会看到意外行为甚至崩溃。这种情况下，你可能想把某些模块排除在这项优化之外，或者完全禁用它。

要**禁用所有 `require` 调用的自动内联：**

更新你的 `metro.config.js`，把 `inlineRequires` 转换器选项设为 `false`：

```tsx title="metro.config.js"
module.exports = {
  transformer: {
    async getTransformOptions() {
      return {
        transform: {
          inlineRequires: false,
        },
      };
    },
  },
};
```

要只**把某些模块排除在 `require` 内联之外：**

有两个相关的转换器选项：`inlineRequires.blockList` 和 `nonInlinedRequires`。参见代码片段了解各自的用法示例。

```tsx title="metro.config.js"
module.exports = {
  transformer: {
    async getTransformOptions() {
      return {
        transform: {
          inlineRequires: {
            blockList: {
              // require() calls in `DoNotInlineHere.js` will not be inlined.
              [require.resolve('./src/DoNotInlineHere.js')]: true,

              // require() calls anywhere else will be inlined, unless they
              // match any entry nonInlinedRequires (see below).
            },
          },
          nonInlinedRequires: [
            // require('react') calls will not be inlined anywhere
            'react',
          ],
        },
      };
    },
  },
};
```

更多关于配置和微调内联 `require` 的信息，见 [Metro 中 `getTransformOptions`](https://metrobundler.dev/docs/configuration#gettransformoptions)的文档。

## 进阶：使用随机访问模块 bundle（非 Hermes）

:::tip
**[使用 Hermes 时](#recommended-use-hermes)不支持。** Hermes 字节码与 RAM bundle 格式不兼容，并在所有使用场景中提供相同（或更好）的性能。
:::

随机访问模块 bundle（也称为 RAM bundle）与上面提到的技术配合工作，用于限制需要解析并加载到内存中的 JavaScript 代码量。每个模块都被存为一个单独的字符串（或文件），只有当该模块需要被执行时才会被解析。

RAM bundle 可以在物理上拆分成多个文件，也可以使用_索引式_格式，即在单个文件中包含一个多模块查找表。

#### Android

在 Android 上，通过编辑 `android/app/build.gradle` 文件来启用 RAM 格式。在 `apply from: "../../node_modules/react-native/react.gradle"` 这一行之前，添加或修改 `project.ext.react` 块：

```
project.ext.react = [
  bundleCommand: "ram-bundle",
]
```

如果你想使用单个索引文件，在 Android 上使用以下代码：

```
project.ext.react = [
  bundleCommand: "ram-bundle",
  extraPackagerArgs: ["--indexed-ram-bundle"]
]
```

#### iOS

在 iOS 上，RAM bundle 始终是索引式的（= 单个文件）。

在 Xcode 中通过编辑构建阶段 "Bundle React Native code and images" 来启用 RAM 格式。在 `../node_modules/react-native/scripts/react-native-xcode.sh` 之前添加 `export BUNDLE_COMMAND="ram-bundle"`：

```
export BUNDLE_COMMAND="ram-bundle"
export NODE_BINARY=node
../node_modules/react-native/scripts/react-native-xcode.sh
```

更多关于配置和微调 RAM bundle 构建的信息，见 [Metro 中 `getTransformOptions`](https://metrobundler.dev/docs/configuration#gettransformoptions)的文档。
