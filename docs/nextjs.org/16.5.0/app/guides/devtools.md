---
source_url: https://nextjs.org/docs/app/guides/devtools
source_hash: sha256:fa0190957c81eea3078ac9a9c356ec9f6c274dc253fd1e12a314a00a1b45b96a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 Next.js DevTools

Next.js DevTools 帮助你在运行 `next dev` 时检查错误、路由信息和加载状态。它的开发指示器默认显示在应用左下角。

## 打开 DevTools

启动 `next dev` 后，**Next.js DevTools 按钮**会以一个圆形 **N** 标志出现：

![默认的 Next.js 开发指示器，一个圆形 N 按钮](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-idle.png)

点击 Next.js DevTools 按钮打开菜单；如果徽标遮住了应用里的控件，可以把它拖到其他角落。当 Next.js 正在编译或渲染时，按钮旁会显示状态文字。

## 浏览菜单

DevTools 菜单让你访问路由信息、调试工具和 Preferences：

![DevTools 菜单，从上到下依次为：Bundler、Cache Components、Navigation Inspector、Route Info 和 Preferences](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-menu.png)

上面展示的条目，从上到下依次为：

| 条目                     | 作用                                                                                                                                                                                                    |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Bundler**              | 显示正在运行你应用的打包器，例如 [Turbopack](../api-reference/config/next-config-js/turbopack.md)。                                                                                                 |
| **Cache Components**     | 确认是否启用了 [Cache Components](../getting-started/caching.md)。                                                                                                                                  |
| **Navigation Inspector** | 暂停页面加载和导航，以便你检查加载状态。参见 [Navigation Inspector 演练](./instant-navigation.md#visualize-loading-states-with-the-nextjs-devtools)。                                        |
| **Route Info**           | 显示当前路由的布局和页面。在编辑器中打开文件，或预览现有的 loading、error 和 not-found 边界。清除预览即可恢复正常渲染。                                                                                  |
| **Preferences**          | 打开外观、指示器可见性和开发服务器设置。要隐藏指示器，请在这里使用 **Show indicator**。                                                                                                                 |

有些条目只在相关时出现，顺序如下：

- 顶部的 **Diagnostics** 显示红色的 Issue 和琥珀色的 Insight 数量。有错误时它打开 Issues，否则打开 Insights。参见 [Issues 和 Insights](#issues-and-insights)。
- **Bundler** 上方的 **Route**，在 Cache Components 关闭时显示 Static 或 Dynamic。参见 [路由信息](#route-information)。
- **Navigation Inspector** 下方的 **Request Insights**，在启用 `experimental.requestInsights` 时显示请求时间线、服务器 fetch 和缓存活动。代理可以通过 [MCP 运行时工具](./mcp.md#runtime-tools)读取这些数据。
- **Route Info** 上方的 **Cache**，用于说明 **Disabled** 或 **Cold** 缓存状态。Disabled 表示这次加载绕过了缓存，例如强制刷新之后。Cold 表示这次加载填充了空缓存；重新加载即可看到缓存预热后的加载顺序。

Navigation Inspector、Request Insights 和 Route Info 在 App Router 中可用。Navigation Inspector 需要 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md)。

### 路由信息

未启用 Cache Components 时，**Route** 对[预渲染](../glossary.md#prerendering)路由显示 **Static**，对[在请求时渲染](../glossary.md#dynamic-rendering)的路由显示 **Dynamic**。点击该条目可查看说明，或运行 [`next build --debug`](../api-reference/cli/next.md#next-build-options)检查构建输出。

如果你预期这是个静态路由：

- **App Router**：检查是否存在[请求时 API](../glossary.md#request-time-apis)和[未缓存的数据请求](../getting-started/fetching-data.md)。当路由需要请求时渲染时，使用 [`loading.js`](../api-reference/file-conventions/loading.md)或 [`Suspense`](https://react.dev/reference/react/Suspense)来[流式渲染其内容](../getting-started/linking-and-navigating.md#streaming)。
- **Pages Router**：使用 [`getServerSideProps`](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-server-side-props)或 [`getInitialProps`](https://nextjs.org/docs/pages/api-reference/functions/get-initial-props)的页面是动态的。

启用 [Cache Components](../getting-started/caching.md)后，Static/Dynamic 条目会被隐藏，因为一个路由可以同时包含预渲染内容和请求时内容。使用 Navigation Inspector 检查其加载状态。

## Issues 和 Insights

当 Next.js 有需要报告的内容时，指示器会展开。**Issues** 显示应用中的错误。**Insights** 显示指导建议，例如在启用了 [Cache Components](../getting-started/caching.md)的应用中，未缓存数据阻塞了导航。

![DevTools 徽标，从左到右：DevTools 按钮、2 个 Issue、1 个 Insight 以及折叠箭头](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-badge.png)

选择某个数字即可在诊断面板中打开对应标签页。你也可以从 DevTools 菜单中的 **Diagnostics** 打开该面板。

> **Good to know:**
>
> Next.js 会在后台[校验导航](./instant-navigation.md#validate-instant-navigation)，因此 Insight 可能在页面可见之后才出现。如果你正在测试某个预期的 Insight，请等待 **Insights** 徽标或浏览器控制台中的消息。运行 `next dev` 的终端也会记录该消息。

### 诊断面板内部

使用面板顶部的箭头，或左右方向键，在报告之间切换。右上角显示 Next.js 版本和打包器。

![一个 Issue，失败的行被高亮，带有 Open in Editor 按钮，以及隐藏了 ignore-list 帧的调用栈](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-diagnostics.png)

DevTools 按接收顺序列出运行时 Issues，包括浏览器中未处理的 Promise 拒绝。如果同时出现多个 Issue，你看到的第一个可能只是症状。例如在出现[水合不匹配](https://nextjs.org/docs/messages/react-hydration-error)之后，React 可能会在客户端重新渲染受影响的树，并给出一段关于内联 `<script>` 的警告。修复该不匹配即可清除这两条消息。

- **错误消息与工具栏：** **Copy Error Info** 会复制消息以及可用的调用栈和代码片段。有相关文档时，书本图标会打开该文档。要在 Chrome 中[调试服务器](./debugging.md#inspect-server-errors-with-browser-devtools)，使用 Node.js 图标附加检查器，然后点击它复制 DevTools URL。
- **Source：** 当 DevTools 能定位到源码时，它会高亮相关行。选择 **Open in Editor** 可跳转到项目中的该行。Navigation Insights 还可以在代码片段下方显示[修复卡片](#fix-cards-in-navigation-insights)。
- **Call Stack：** 每一帧代表一次函数调用。使用其编辑器图标打开源码，或选择帧数旁的 **Show**，把依赖中被 ignore-list 的调用也包含进来。如果某个错误通过 `cause` 包裹了另一个错误，可在 **Caused by** 下查看原始消息和调用栈。

#### 导航 Insights 中的修复卡片

当[即时导航校验](./instant-navigation.md#validate-instant-navigation)发现阻塞操作时，查看源码下方的 **Ways to fix this**。这些卡片取决于阻塞该路由的原因。例如，如果某个请求需要最新数据，**Stream** 允许页面其余部分在它加载时先渲染。如果结果可以复用，选择 **Cache**。

Stream：[包装进 Suspense 或移入 Suspense](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

Cache：[缓存该组件或数据](https://nextjs.org/docs/messages/blocking-prerender-dynamic#cache-the-component-or-data)

```
async function Posts() {
  "use cache"
  return <List items={…} />
```

点击卡片可阅读其操作指南。在面板中，**Copy prompt** 会复制该修复的说明以及诊断详情，以便交给编码代理。参见[即时导航演练](./instant-navigation.md#fixing-a-navigation-that-blocks)了解同时使用流式渲染和缓存的示例，或浏览[校验消息](https://nextjs.org/docs/messages/instant-navigation-validation)。

### 折叠徽标

点击徽标末尾的箭头（‹），即可将其折叠为带诊断计数的 DevTools 按钮：

![折叠后的红色 N 徽标，带有诊断计数](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-collapsed.png)

折叠后的计数同时包含 Issues 和 Insights。例如一个 Issue 加一个 Insight 显示为 **2**。点击 Next.js DevTools 按钮可再次展开徽标，然后点击 **Issues** 或 **Insights** 重新打开其标签页。

当空闲指示器被[隐藏](#show-indicator)时，**×** 会取代箭头，用于关闭诊断徽标，直到出现新的诊断。构建错误会一直保留，直到你修复它们。

## 移动徽标

关闭所有已打开的 DevTools 面板，然后把徽标拖到另一个角落。你也可以在 Preferences 中的 [**Position**](#position) 下选择角落。要设置项目的起始角落，请配置 [`devIndicators.position`](../api-reference/config/next-config-js/devIndicators.md#position)。

进行浏览器自动化时，应折叠或移动挡住界面的徽标，而不是设置 `instant = false`，因为后者会禁用该路由的即时导航校验。例如在 Playwright 中：

```ts title="tests/navigation.spec.ts"
const collapse = page.getByRole('button', { name: 'Collapse badge' })
if (await collapse.isVisible()) {
  await collapse.click()
}
```

## Preferences

从菜单打开 **Preferences**。每个 **?** 都链接到本指南对应的章节。

![Preferences 面板，包含外观、指示器和开发服务器设置](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-preferences.png)

下面的设置与面板自上而下对应。

### 主题

在 **Appearance** 下，为 DevTools 选择 **System**、**Light** 或 **Dark**。

### 位置

为徽标选择四个角落之一。拖动徽标会更新同一项设置。参见 [`devIndicators.position`](../api-reference/config/next-config-js/devIndicators.md#position)了解如何在 `next.config` 中配置起始角落。

### 尺寸

选择 **Small**、**Medium** 或 **Large** 来缩放徽标和 DevTools 面板。

### 显示指示器

在 **Indicator** 下关闭 **Show indicator** 可隐藏空闲徽标并关闭当前诊断。新的错误和 Insights 仍会出现，构建错误也仍然可用。

![隐藏指示器的确认提示，带有一个 Undo 按钮以及重启开发服务器的说明](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/devtools-guide-hidden.png)

点击临时确认提示中的 **Undo** 可恢复指示器。你也可以使用[已录制的快捷键](#keyboard-shortcut)或重启开发服务器。如果出现新的诊断，打开 **DevTools → Preferences** 并重新开启 **Show indicator**。

隐藏状态会持续到开发服务器重启或一天过去为止。超过该时间后重新加载页面即可再次显示指示器。要通过配置隐藏空闲指示器，请设置 [`devIndicators: false`](../api-reference/config/next-config-js/devIndicators.md#hide-the-indicator)。把该设置改回来即可恢复项目的空闲指示器。

### 键盘快捷键

使用 **Shortcut** 显示或隐藏指示器。浏览器会为此应用保存该快捷键。如果升级 Next.js 后快捷键失效，请在 **DevTools → Preferences** 中重新录制。

1. 点击 **Record shortcut**。该字段变为 **Press shortcut…**。
2. 按下你想要的组合键。字段会显示这些按键，并短暂显示 **Saved**。
3. 点击字段外部。按下录制的按键可隐藏指示器，再次按下可显示它。

点击已保存的组合键可录制替代快捷键，点击其 **×** 可清除。没有录制快捷键时，隐藏确认提示会告诉你重启开发服务器以恢复指示器。

### 重启开发服务器

在 **Dev server** 下点击 **Restart**，即可从浏览器重启服务器。这会保留打包器缓存。

### 重置打包器缓存

点击 **Reset** 可清除打包器的文件系统缓存并重启开发服务器。当陈旧错误持续存在或更改没有生效时使用。该选项仅对支持持久化缓存的打包器可用。

## 下一步

配置开发指示器并检查应用的行为。

- [devIndicators](../api-reference/config/next-config-js/devIndicators.md)：使用 devIndicators 配置 Next.js 开发指示器的位置和可见性。
- [即时导航](./instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而实现即时页面加载和客户端导航。
- [调试](./debugging.md)：了解如何使用 VS Code、Chrome DevTools 或 Firefox DevTools 调试 Next.js 应用。
