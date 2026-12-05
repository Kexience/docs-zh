---
source_url: https://reactnative.dev/docs/strict-typescript-api
source_hash: sha256:754797be4de055f13a82f29e1278fded555d212a9cc52bf50eb3bd318a83c46a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 严格 TypeScript API

:::info[0.87 新增]

**严格 API 现已默认启用**（此前在 0.80+ 中需要主动开启）。这是一个**破坏性变更**，详见下面的指南。

:::

严格 TypeScript API 是 React Native 的现代 TypeScript API，取代了此前各版本中手工维护的 TypeScript 类型定义。

### 关键变更（破坏性）

1. **不允许多层导入（deep import）。** API 被限制在 `react-native` 的索引文件所导出的范围内。这是一份更严格、更有意为之的公共 API 契约。它还能确保 React Native 源码中内部文件路径的变化不会造成破坏性变更。
2. **直接从源码生成。** 此前 React Native 使用的是单独维护的手工类型。现在从源码生成意味着我们能提升覆盖率、正确性和兼容性保证。

### 退出（自 0.87 起）

严格 API 是一个**破坏性变更**，并非所有应用和库都能立即完成迁移。

我们仍会继续发布此前的手工类型，你可以通过 `tsconfig.json` 配置回退到它们。请注意，在未来的版本中我们会移除这个退出方式。

```diff title="tsconfig.json"
  {
    "extends": "@react-native/typescript-config",
    "compilerOptions": {
      ...
+     "customConditions": ["react-native", "react-native-legacy-deep-imports"]
    }
  }
```

:::info[问题 / 反馈？]

0.87 默认启用严格 API 是一次覆盖整个生态的变更，为了在未来为 React Native 提供稳定的 API 保证，我们必须做出这次变更。

关于哪些 API 在根导出、以及对类型名称/形状的有意更新，这些设计选择自 0.80 预览版以来一直在与社区和合作伙伴共同推进。

我们相信所有粗糙之处都已打磨完毕，但可能仍存在边界情况。如果你选择在 0.87 或更高版本中退出严格 API，我们很想了解原因：[**讨论帖**](https://github.com/react-native-community/discussions-and-proposals/discussions/1015)。

:::

## 迁移指南

:::tip

使用 [**/migrate-to-strict-api**](https://www.skills.sh/react-native-community/skills/migrate-to-strict-api) skill 通过 agent 迁移你的代码库。

```sh
npx skills add react-native-community/skills --skill migrate-to-strict-api
```

:::

### 开始之前

启用严格 API —— 无论是升级到 0.87，还是在更早的版本中主动开启 —— 只会影响你自己项目的 TypeScript 分析，范围由其 `tsconfig.json` 界定。

大多数情况下，各个代码库可以独立迁移 —— 应用开发者不需要等特定依赖先迁移，库作者也不需要等用户先迁移。

#### 保持 `skipLibCheck` 开启

上述前提依赖于 `skipLibCheck`，而 `@react-native/typescript-config` 默认会开启它。这样第三方 `.d.ts` 文件内部产生的错误就不会出现在你的结果里。如果你的项目覆盖了这一设置，请在开始迁移前重新开启 —— 否则你会看到依赖中你无法修复的错误。

#### 更新你的依赖

有时你的依赖在严格 API 下会有粗糙之处。只要类型错误涉及某个库，就先检查并更新到已修复的版本。

一个具体的粗糙之处：有些库会发布原始 TypeScript 源码供你的项目导入，例如 Jest 的 setup 文件。这些文件会作为你项目的一部分被类型检查。流行的库已经重新打包了这类入口：

- `@expensify/react-native-live-markdown` —— 已在 [0.1.335](https://github.com/Expensify/react-native-live-markdown/pull/771) 修复
- `react-native-safe-area-context` —— 已在 [5.8.1](https://github.com/AppAndFlow/react-native-safe-area-context/pull/745) 修复

#### 进阶：排除不兼容的库

如果某个不兼容的库在 `node_modules` 下产生错误（通常是 `TS2307: Cannot find module 'react-native/Libraries/...'`），作为本地临时方案，你可以把所导入的子路径重定向到一个无类型的 stub，从而把它排除在 TypeScript 分析之外：

```json title="tsconfig.json"
{
  "compilerOptions": {
    "paths": {
      "some-library/jest/mock": ["./untyped-module.d.ts"]
    }
  }
}
```

```ts title="untyped-module.d.ts"
declare const anyExport: unknown;
export default anyExport;
```

同时请把不兼容情况报告给该库 —— 上面链接的修复是不错的模板。

### 新的 `CodegenTypes` 命名空间

用于 codegen 的类型，例如 `Int32`、`Double`、`WithDefault` 等，现在统一放在一个 `CodegenTypes` 命名空间下。同样，`codegenNativeComponent` 和 `codegenNativeCommands` 现在可以从 react-native 包导入，而不再需要深层导入。

为了方便第三方库采用，在未启用严格 API 时，命名空间化的 `CodegenTypes` 以及 `codegenNativeCommands` 和 `codegenNativeComponent` 也可以从 `react-native` 包中获取。

#### 迁移

#### 之前

```ts title=""
import codegenNativeComponent from 'react-native/Libraries/Utilities/codegenNativeComponent';
import type {
  Int32,
  WithDefault,
} from 'react-native/Libraries/Types/CodegenTypes';

interface NativeProps extends ViewProps {
  enabled?: WithDefault<boolean, true>;
  size?: Int32;
}

export default codegenNativeComponent<NativeProps>(
  'RNCustomComponent',
);
```

#### 之后

```ts title=""
import {CodegenTypes, codegenNativeComponent} from 'react-native';

interface NativeProps extends ViewProps {
  enabled?: CodegenTypes.WithDefault<boolean, true>;
  size?: CodegenTypes.Int32;
}

export default codegenNativeComponent<NativeProps>(
  'RNCustomComponent',
);
```

### ref 现在使用 `*Instance` 类型（自 0.87 起）

每个内置组件现在都有一个专用的 `*Instance` 类型用于 ref —— 例如 `ViewInstance`、`TextInputInstance`、`ScrollViewInstance`。在严格 TypeScript API 下，这些是**给 ref 标注类型的推荐方式**。

此前 `useRef<View>` 能用，是因为 `View` 等组件被标注为类。在严格 API 下，内置组件被标注为函数，因此 `View` 指的是函数本身 —— **组件类型名不再能用作 ref 类型**。

#### 之前

```tsx title=""
import {useRef} from 'react';
import {View, TextInput} from 'react-native';

function MyComponent() {
  const viewRef = useRef<View>(null);
  const inputRef = useRef<TextInput>(null);

  return (
    <>
      <View ref={viewRef} />
      <TextInput ref={inputRef} />
    </>
  );
}
```

#### 之后

```tsx title=""
import {useRef} from 'react';
import type {
  TextInput,
  TextInputInstance,
  View,
  ViewInstance,
} from 'react-native';

function MyComponent() {
  const viewRef = useRef<ViewInstance>(null);
  const inputRef = useRef<TextInputInstance>(null);

  return (
    <>
      <View ref={viewRef} />
      <TextInput ref={inputRef} />
    </>
  );
}
```

`*Instance` 类型也能与 `Animated` 的各种变体无缝配合 —— 不需要额外的类型：

```tsx title=""
const viewRef = useRef<ViewInstance>(null);

<View ref={viewRef} />
<Animated.View ref={viewRef} />
```

这也替代了被移除的 `Animated.LegacyRef` 类型。使用 `ref={ref as React.Ref<Animated.LegacyRef<View>>}` 的代码可以简化为 `ref={ref}`，只要 ref 用 `ViewInstance` 标注类型。

#### 可用的实例类型

| 组件                      | 实例类型                          |
| ------------------------- | --------------------------------- |
| `ActivityIndicator`       | `ActivityIndicatorInstance`       |
| `Button`                  | `ButtonInstance`                  |
| `DrawerLayoutAndroid`     | `DrawerLayoutAndroidInstance`     |
| `FlatList`                | `FlatListInstance`                |
| `Image`                   | `ImageInstance`                   |
| `ImageBackground`         | `ImageBackgroundInstance`         |
| `KeyboardAvoidingView`    | `KeyboardAvoidingViewInstance`    |
| `Modal`                   | `ModalInstance`                   |
| `Pressable`               | `PressableInstance`               |
| `ProgressBarAndroid`      | `ProgressBarAndroidInstance`      |
| `RefreshControl`          | `RefreshControlInstance`          |
| `SafeAreaView`            | `SafeAreaViewInstance`            |
| `ScrollView`              | `ScrollViewInstance`              |
| `SectionList`             | `SectionListInstance`             |
| `StatusBar`               | `StatusBarInstance`               |
| `Switch`                  | `SwitchInstance`                  |
| `Text`                    | `TextInstance`                    |
| `TextInput`               | `TextInputInstance`               |
| `TouchableHighlight`      | `TouchableHighlightInstance`      |
| `TouchableNativeFeedback` | `TouchableNativeFeedbackInstance` |
| `TouchableOpacity`        | `TouchableOpacityInstance`        |
| `View`                    | `ViewInstance`                    |
| `VirtualizedList`         | `VirtualizedListInstance`         |
| `VirtualizedSectionList`  | `VirtualizedSectionListInstance`  |

不支持 ref 的组件（`InputAccessoryView`、`TouchableWithoutFeedback`、`experimental_LayoutConformance`）没有实例类型。

**迁移**

| 之前                                                    | 之后                         |
| ------------------------------------------------------- | ---------------------------- |
| `useRef<View>(null)`                                    | `useRef<ViewInstance>(null)` |
| `useRef<React.ComponentRef<typeof View>>(null)`         | `useRef<ViewInstance>(null)` |
| `useRef<HostInstance>(null)`（针对某个特定组件）        | `useRef<ViewInstance>(null)` |
| `Ref<Animated.LegacyRef<View>>`                         | `Ref<ViewInstance>`          |

:::note

`React.ComponentRef<typeof View>` 依然有效，产生的类型与 `ViewInstance` 相同。`*Instance` 类型是方便的别名 —— 两种写法都可以。

:::

### 移除 `*Static` 类型

#### 迁移

#### 之前

```tsx title=""
import {Linking, LinkingStatic} from 'react-native';

function foo(linking: LinkingStatic) {}
foo(Linking);
```

#### 之后

```tsx title=""
import {Linking} from 'react-native';

function foo(linking: Linking) {}
foo(Linking);
```

以下 API 此前被命名为 `*Static`，并配有一个该类型的变量声明。大多数情况下有一个别名，使值和类型以同一个标识符导出，但有些缺失。

#### 受影响的 API

- `AlertStatic`
- `ActionSheetIOSStatic`
- `ToastAndroidStatic`
- `InteractionManagerStatic`（此处没有对应的 `InteractionManager` 类型别名）
- `UIManagerStatic`
- `PlatformStatic`
- `SectionListStatic`
- `PixelRatioStatic`（此处没有对应的 `PixelRatio` 类型别名）
- `AppStateStatic`
- `AccessibilityInfoStatic`
- `ImageResizeModeStatic`
- `BackHandlerStatic`
- `DevMenuStatic`（此处没有对应的 `DevMenu` 类型别名）
- `ClipboardStatic`
- `PermissionsAndroidStatic`
- `ShareStatic`
- `DeviceEventEmitterStatic`
- `LayoutAnimationStatic`
- `KeyboardStatic`（此处没有对应的 `Keyboard` 类型别名）
- `DevSettingsStatic`（此处没有对应的 `DevSettings` 类型别名）
- `I18nManagerStatic`
- `EasingStatic`
- `PanResponderStatic`
- `NativeModulesStatic`（此处没有对应的 `NativeModules` 类型别名）
- `LogBoxStatic`
- `PushNotificationIOSStatic`
- `SettingsStatic`
- `VibrationStatic`

### 更新测试 mock

在大多数项目中，这里不需要任何改动。针对 `react-native/*` 路径的现有 `jest.mock()` 调用仍然可用 —— 严格 API 不改变模块路径在 Jest 或 Metro 中的解析方式，而且 `jest.mock()` 的路径字符串不参与类型检查。

如果某个测试文件把深层路径当作模块导入（例如为了用 `jest.requireActual()` 包装真实实现），TypeScript 会把这个导入报告为无类型。如果没有根导出能覆盖该用例，你可以保留该导入并压制错误：

```ts
// @ts-expect-error - React Native internal, untyped under the Strict API
import NativeAppState from 'react-native/Libraries/AppState/NativeAppState';
```

另外，如果你的 Jest 配置导入了 `react-native/Libraries/Core/InitializeCore`，请更新它 —— 见 [`InitializeCore` 现在是 `react-native/setup-env`](#initializecore-is-now-react-native-setup-env-since-087)。

## 其他破坏性变更

### `InitializeCore` 现在是 `react-native/setup-env`（自 0.87 起）

与其他深层导入不同，这个模块是一个有副作用的入口，没有等价的 `react-native` 根导出。`InitializeCore` 自 0.87 起已弃用。

```diff title=""
- import 'react-native/Libraries/Core/InitializeCore';
+ import 'react-native/setup-env';
```

大多数应用从不直接导入它 —— 它通常出现在 Jest setup 文件和自定义入口中。

### Animated 类型的变更

Animated 节点此前是基于其插值输出的泛型类型。现在它们是非泛型类型，并带有一个泛型的 `interpolate` 方法。

`Animated.LegacyRef` 不再可用。请改用相应的 `*Instance` 类型（例如 `Animated.View` 用 `ViewInstance`）。

### 可选 prop 的类型统一

在新的类型中，每个可选 prop 都会被标注为 `type | undefined`。

### 移除部分已弃用的类型

长期弃用的 `*Properties` 别名在严格 API 下不可访问。它们源于早期把 props 类型重命名为现代的 `*Props` 名称，每个别名都有直接替代品：`ViewProperties` 变成 `ViewProps`，`TextInputProperties` 变成 `TextInputProps`，以此类推（另外 `ImagePropertiesSourceOptions` 变成 `ImageSourcePropType`）。

别名的完整列表见 [`DeprecatedPropertiesAlias.d.ts`](https://reactnative.dev/packages/react-native/types/public/DeprecatedPropertiesAlias.d.ts)。

### 移除遗留的组件 props

有些属性在类型定义中定义过，但组件并未使用，或者本就缺少定义，它们已被移除（例如：`Text` 上的 `lineBreakMode`、`ScrollView` 上的 `scrollWithoutAnimationTo`、定义在 transform 数组之外的 transform 样式）。

### 移除仅内部使用的辅助类型

由于此前类型定义的配置方式，每个已定义的类型都能从 `react-native` 包访问，其中包括没有显式导出的类型，以及本应只在内部使用的辅助类型。

值得注意的例子是与 StyleSheet 相关的类型（如 `RecursiveArray`、`RegisteredStyle` 和 `Falsy`）以及与 Animated 相关的类型（如 `WithAnimatedArray` 和 `WithAnimatedObject`）。

## 常见问题

#### 这会在运行时改变什么吗？

不会。严格 API 改变的是 TypeScript 解析哪份类型定义 —— 两种模式解析的都是同一份 JavaScript，你的 bundle 不受影响。

请注意，0.87 还单独从包的 exports 中移除了 `react-native/src/private/*`，这一项确实影响运行时。那个变更与严格 API 无关。

#### 我是一个库维护者。我需要在用户升级之前先迁移吗？

不需要 —— 库和应用可以各自独立迁移。严格 API 是按项目启用的，通过每个项目自己的 `tsconfig.json`：应用采用它不影响你的库，你的库采用它也不影响你的用户。消费方看到的始终只是你包中所发布的类型定义。

有两点需要注意：你发布的任何供消费方导入的原始 TypeScript 源码（例如 Jest mock 入口）都会在他们的项目中被类型检查，因此它不能依赖深层导入 —— 请改为发布带 `.d.ts` 文件的编译产物（见[更新你的依赖](#update-your-dependencies)）。另外你仍然应计划迁移自己的源码：旧类型的退出通道是临时的。

#### 我用到的某个 API 没有从 `react-native` 导出。这是 bug 吗？

大多数情况下这是有意为之，而不是疏忽。我们的 [RFC](https://github.com/react-native-community/discussions-and-proposals/pull/894) 把公共 API 限定在 `react-native` 索引文件导出的范围内，因此一些此前可达的内部实现现在是私有的。

如果你依赖的内容没有根导出等价物，请在[讨论帖](https://github.com/react-native-community/discussions-and-proposals/discussions/1015)中告诉我们。在有充分理由时，我们可能会把 API 提升到索引导出中。

#### 为什么要替换 React Native 的手工类型？

React Native 是用 [Flow](https://flow.org/) 编写的，而不是 TypeScript。它的 TypeScript 类型此前由社区贡献并手工维护（源自 DefinitelyTyped 上的 `@types/react-native`），留下了正确性缺口 —— 从我们的源码生成类型可确保类型始终与实现一致。

完整理由见[迈向稳定的 JavaScript API](https://reactnative.dev/blog/2025/06/12/moving-towards-a-stable-javascript-api)。

:::note[了解更多]

    <strong style={{display: 'block', marginBottom: 8}}>
      Watch the talk!

      We shared a deep dive into our motivations and the work
      behind the Strict TypeScript API at
      **App.js 2025**.

    [
      View on YouTube
    ](https://www.youtube.com/live/UTaJlqhTk2g?si=SDRmj80kss7hXuGG&t=6520)

![App.js 2025 Talk](https://reactnative.dev/blog/assets/0.80-js-stable-api-appjs.jpg)

:::
