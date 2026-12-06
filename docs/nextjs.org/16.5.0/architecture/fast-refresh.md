---
source_url: https://nextjs.org/docs/architecture/fast-refresh
source_hash: sha256:d3208a92c34603b541833e64986cef69f3819126dc8c190c8c2cfa0ffe47425b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 快速刷新（Fast Refresh）

Fast Refresh 是集成在 Next.js 中的一项 React 特性，它能让你在保存文件改动时实时刷新浏览器页面，同时保留临时的客户端状态。所有 **9.4 及更高版本**的 Next.js 应用都默认启用它。启用 Fast Refresh 后，大多数改动都应在一秒内可见。

## 工作原理

- 如果你编辑的文件**只导出 React 组件**，Fast Refresh 只会为该文件更新代码，并重新渲染你的组件。你可以编辑该文件中的任何内容，包括样式、渲染逻辑、事件处理器或副作用。
- 如果你编辑的文件包含*不是* React 组件的导出项，Fast Refresh 会重新运行该文件以及所有导入它的其他文件。因此，如果 `Button.js` 和 `Modal.js` 都导入了 `theme.js`，编辑 `theme.js` 会同时更新这两个组件。
- 最后，如果你**编辑的文件**被**React 树之外的文件导入**，Fast Refresh **会退回到执行完整刷新**。你可能有一个文件既渲染 React 组件，又导出一个被**非 React 组件**导入的值。例如，你的组件可能还导出了一个常量，而某个非 React 的工具文件导入了它。此时，可以考虑把这个常量迁移到单独的文件，再分别导入到这两个文件中。这样就能重新让 Fast Refresh 正常工作。其他情况通常也可以用类似方式解决。

## 错误恢复能力

### 语法错误

如果你在开发过程中出现语法错误，可以修复它并再次保存文件。错误会自动消失，你无需重新加载应用。**你不会丢失组件状态**。

### 运行时错误

如果你犯下的错误导致组件内部出现运行时错误，你会看到一个上下文覆盖层。修复错误后，覆盖层会自动关闭，无需重新加载应用。

如果错误不是在渲染期间发生的，组件状态将被保留。如果错误确实发生在渲染期间，React 会使用更新后的代码重新挂载你的应用。

如果你的应用中包含[错误边界](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)（为了在生产环境中优雅地处理失败，这是一个好主意），它们会在渲染错误发生后的下一次编辑时重试渲染。这意味着错误边界可以避免你总是被重置回应用的根状态。但请记住，错误边界不应*过于*细粒度。它们会被 React 用于生产环境，应当始终有意识地设计。

## 限制

Fast Refresh 会尝试保留你正在编辑的组件中的本地 React 状态，但前提是这样做是安全的。以下是每次编辑文件时本地状态可能被重置的一些原因：

- 类组件不会保留本地状态（只有函数组件和 Hook 会保留状态）。
- 你编辑的文件除了 React 组件之外，可能还有*其他*导出项。
- 有时，一个文件会导出调用高阶组件的结果，例如 `HOC(WrappedComponent)`。如果返回的组件是类组件，其状态将被重置。
- 像 `export default () => <div />;` 这样的匿名箭头函数会导致 Fast Refresh 无法保留本地组件状态。对于大型代码库，你可以使用我们的 [`name-default-component` codemod](https://nextjs.org/docs/pages/guides/upgrading/codemods#name-default-component)。

随着代码库越来越多地转向函数组件和 Hook，你可以预期在更多情况下状态会被保留。

## 提示

- Fast Refresh 默认会保留函数组件（以及 Hook）中的 React 本地状态。
- 有时你可能想要*强制*重置状态并重新挂载组件。例如，当你正在调整一个仅在挂载时触发的动画时，这会很有用。为此，你可以在正在编辑的文件中的任意位置添加 `// @refresh reset`。该指令仅作用于该文件，指示 Fast Refresh 在每次编辑时重新挂载该文件中定义的组件。
- 开发期间，你可以在正在编辑的组件中放入 `console.log` 或 `debugger;`。
- 请记住导入是区分大小写的。当你的导入语句与实际文件名不匹配时，快速刷新和完整刷新都可能失败。例如 `'./header'` 与 `'./Header'`。

## Fast Refresh 与 Hook

在可能的情况下，Fast Refresh 会尝试在编辑之间保留组件的状态。特别是，只要你没有改变 `useState` 和 `useRef` 的参数或 Hook 调用的顺序，它们就会保留之前的值。

带依赖的 Hook——例如 `useEffect`、`useMemo` 和 `useCallback`——在 Fast Refresh 期间*总是*会更新。Fast Refresh 进行时，它们的依赖列表会被忽略。

例如，当你把 `useMemo(() => x * 2, [x])` 改成 `useMemo(() => x * 10, [x])` 时，即使 `x`（依赖项）没有变化，它也会重新运行。如果 React 不这样做，你的改动就不会反映到屏幕上！

有时，这可能导致意外的结果。例如，即使是一个依赖数组为空的 `useEffect`，在 Fast Refresh 期间仍会重新运行一次。

不过，即便没有 Fast Refresh，编写能够容忍 `useEffect` 偶尔重新运行的代码也是一种好实践。这能让你日后更容易为它引入新的依赖，而且[React 严格模式](https://nextjs.org/docs/pages/api-reference/config/next-config-js/reactStrictMode)也会强制这一点，我们强烈建议启用它。
