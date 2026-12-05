---
source_url: https://reactnative.dev/docs/roottag
source_hash: sha256:a4298ea51ee8843ce468a1d6ca452848e0efc8a75d763ea15490d12db59bc472
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# RootTag

`RootTag` 是分配给 React Native 界面（surface）的原生根视图的一个不透明标识符——即 Android 上的 `ReactRootView` 或 iOS 上的 `RCTRootView` 实例。简而言之，它是一个界面标识符。

## 何时使用 RootTag？

对大多数 React Native 开发者来说，你很可能不需要处理 `RootTag`。

`RootTag` 适用于应用渲染**多个 React Native 根视图**、并且你需要根据不同的界面以不同方式处理原生 API 调用的情况。一个例子是应用使用原生导航，每个屏幕都是一个单独的 React Native 根视图。

在原生导航中，每个 React Native 根视图都渲染在平台的导航视图中（例如 Android 的 `Activity`，iOS 的 `UINavigationViewController`）。由此，你可以利用平台的导航范式，例如原生外观与体验以及导航转场。与原生导航 API 交互的功能可以通过[原生模块](https://reactnative.dev/docs/next/native-modules-intro)暴露给 React Native。

例如，要更新某个屏幕的标题栏，你会调用导航模块的 API `setTitle("Updated Title")`，但它需要知道要更新堆栈中的哪个屏幕。这里就需要 `RootTag` 来标识根视图及其宿主容器。

`RootTag` 的另一个用例是，当你的应用需要根据某个 JavaScript 调用所源自的根视图，把这个调用归属到对应的原生侧。`RootTag` 是区分来自不同界面的调用来源所必需的。

## 如何访问 RootTag……如果你需要的话

在 0.65 及以下版本中，RootTag 通过[旧版 context](https://github.com/react/react-native/blob/v0.64.1/Libraries/ReactNative/AppContainer.js#L56)访问。为了让 React Native 为 React 18 及以后引入的并发特性做好准备，我们在 0.66 中通过 `RootTagContext` 迁移到最新的 [Context API](https://react.dev/reference/react/createContext)。0.65 版本同时支持旧版 context 和推荐的 `RootTagContext`，以便开发者有时间迁移他们的调用点。见破坏性变更摘要。

如何通过 `RootTagContext` 访问 `RootTag`。

```js
import {RootTagContext} from 'react-native';
import NativeAnalytics from 'native-analytics';
import NativeNavigation from 'native-navigation';

function ScreenA() {
  const rootTag = useContext(RootTagContext);

  const updateTitle = title => {
    NativeNavigation.setTitle(rootTag, title);
  };

  const handleOneEvent = () => {
    NativeAnalytics.logEvent(rootTag, 'one_event');
  };

  // ...
}

class ScreenB extends React.Component {
  static contextType: typeof RootTagContext = RootTagContext;

  updateTitle(title) {
    NativeNavigation.setTitle(this.context, title);
  }

  handleOneEvent() {
    NativeAnalytics.logEvent(this.context, 'one_event');
  }

  // ...
}
```

从 React 文档了解关于 Context API 用于[类组件](https://react.dev/reference/react/Component#static-contexttype)和 [hook](https://react.dev/reference/react/useContext)的更多内容。

### 0.65 中的破坏性变更

`RootTagContext` 以前名为 `unstable_RootTagContext`，在 0.65 中改为 `RootTagContext`。请更新你代码库中任何对 `unstable_RootTagContext` 的使用。

### 0.66 中的破坏性变更

对 `RootTag` 的旧版 context 访问将被移除，并由 `RootTagContext` 取代。从 0.65 开始，我们鼓励开发者主动把 `RootTag` 的访问迁移到 `RootTagContext`。

## 未来计划

随着新 React Native 架构的推进，`RootTag` 未来还会有多次迭代，其意图是让 `RootTag` 类型保持不透明，并避免在 React Native 代码库中造成反复改动。请不要依赖 RootTag 目前等同于数字这一事实！如果你的应用依赖 RootTag，请关注我们的版本变更日志，你可以在[这里](https://github.com/react/react-native/blob/main/CHANGELOG.md)找到它。
