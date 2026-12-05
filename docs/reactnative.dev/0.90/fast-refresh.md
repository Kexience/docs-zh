---
source_url: https://reactnative.dev/docs/fast-refresh
source_hash: sha256:f679e1e1f740845b92aad968d5b82aaac76b5a18dfca77d443b6a40c561bbac0
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Fast Refresh

Fast Refresh 是 React Native 的一项功能，让你在改动 React 组件后几乎立刻看到反馈。Fast Refresh 默认启用，你可以在 [React Native 开发者菜单](./debugging.md#opening-the-dev-menu)中切换 "Enable Fast Refresh"。启用 Fast Refresh 后，大多数改动应在一两秒内可见。

## 工作原理

- 如果你编辑的模块**只导出 React 组件**，Fast Refresh 只会更新该模块的代码，并重新渲染你的组件。文件里的任何内容都可以改，包括样式、渲染逻辑、事件处理函数或副作用。
- 如果你编辑的模块的导出内容**不是** React 组件，Fast Refresh 会重新执行该模块，以及所有引入它的其他模块。所以如果 `Button.js` 和 `Modal.js` 都引入了 `Theme.js`，那么编辑 `Theme.js` 会同时更新这两个组件。
- 最后，如果你**编辑的文件**被 **React 树之外的模块引入**，Fast Refresh **会退化为完整重载**。你可能有一个文件既渲染 React 组件，又导出一个被**非 React 组件**引入的值。例如，你的组件还导出了一个常量，而某个非 React 工具模块引入了它。这种情况下，可以考虑把这个常量迁移到单独的文件中，再在两个文件里分别引入。这样就能让 Fast Refresh 重新工作。其他情形通常也可以用类似办法解决。

## 错误容错

如果你在 Fast Refresh 会话中写错了**语法**，修正后再次保存文件即可。红屏（redbox）会消失。有语法错误的模块会被阻止运行，因此你不需要重载应用。

如果你在**模块初始化期间产生运行时错误**（例如把 `StyleSheet.create` 敲成了 `Style.create`），修正错误后 Fast Refresh 会话会继续。红屏会消失，模块会被更新。

如果你犯的错误导致**组件内部产生运行时错误**，修正后 Fast Refresh 会话**同样**会继续。这种情况下，React 会用更新后的代码重新挂载你的应用。

如果你的应用里有[错误边界](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)（为了让生产环境中的失败更优雅，这是个好主意），它们会在红屏之后的下一次编辑时重试渲染。从这个意义上说，有了错误边界，你就不会每次都被踢回应用的根屏幕。不过要记住，错误边界的粒度不应**太细**。它们在生产环境中会被 React 使用，设计时应当始终是有意为之的。

## 限制

Fast Refresh 会尽量保留你正在编辑的组件中的本地 React state，但仅在安全的前提下。以下是一些你可能看到本地 state 在每次编辑文件时被重置的原因：

- 类组件不会保留本地 state（只有函数组件和 Hook 会保留 state）。
- 你正在编辑的模块除了 React 组件之外，可能还有**其他**导出。
- 有时模块会导出调用高阶组件的结果，例如 `createNavigationContainer(MyScreen)`。如果返回的组件是类组件，state 就会被重置。

从长远来看，随着代码库更多地转向函数组件和 Hook，可以预期 state 在更多情况下能被保留。

## 小技巧

- Fast Refresh 默认会保留函数组件（以及 Hook）中的 React 本地 state。
- 有时你可能想**强制**重置 state，让组件重新挂载。例如，当你在调整一个只在挂载时播放的动画时，这会很有用。为此，可以在你正在编辑的文件中的任意位置加上 `// @refresh reset`。这条指令只对该文件生效，它告诉 Fast Refresh 在每次编辑时重新挂载该文件中定义的组件。

## Fast Refresh 与 Hook

只要有可能，Fast Refresh 都会尝试在编辑之间保留组件的 state。特别是，只要你不改变参数或 Hook 调用的顺序，`useState` 和 `useRef` 都会保留之前的值。

带依赖的 Hook——例如 `useEffect`、`useMemo` 和 `useCallback`——在 Fast Refresh 期间**始终**会更新。Fast Refresh 进行时，它们的依赖列表会被忽略。

例如，当你把 `useMemo(() => x * 2, [x])` 改成 `useMemo(() => x * 10, [x])` 时，即使 `x`（依赖项）没有变化，它也会重新执行。如果 React 不这么做，你的修改就不会反映到屏幕上！

有时这可能导致意外结果。例如，即使是依赖数组为空的 `useEffect`，在 Fast Refresh 期间也会重新执行一次。不过，写出能容忍 `useEffect` 偶尔重跑的代码是个好习惯，即使没有 Fast Refresh 也是如此。这能让你之后更容易给它添加新的依赖。
