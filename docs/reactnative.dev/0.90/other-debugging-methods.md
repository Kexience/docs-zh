---
source_url: https://reactnative.dev/docs/other-debugging-methods
source_hash: sha256:b6148ad289d48d67536217a311e3251cdf045d08304958ec72092dada9bc5df1
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 其他调试方法

本页介绍如何使用旧版的 JavaScript 调试方法。如果你刚开始使用新的 React Native 或 Expo 应用，我们建议使用 [React Native DevTools](./react-native-devtools.md)。

## Safari 开发者工具（直接调试 JSC）

当你的应用运行时是 [JavaScriptCore](https://trac.webkit.org/wiki/JavaScriptCore)（JSC）时，你可以用 Safari 调试应用的 iOS 版本。

1. **仅限真机**：打开「设置」应用，进入 Safari > 高级，并确保打开「Web 检查器」。
2. 在你的 Mac 上打开 Safari 并启用「开发」菜单。可以在 Safari > 设置... 中找到，然后进入「高级」标签页，再选择「显示网页开发者功能」。
3. 在「开发」菜单下找到你的设备，从子菜单中选择「JSContext」项。这会打开 Safari 的 Web 检查器，其中包含与 Chrome DevTools 类似的「控制台」和「源」面板。

![打开 Safari Web 检查器](https://reactnative.dev/docs/assets/debugging-safari-developer-tools.jpg)

:::tip
源码映射可能默认未启用，你可以按照[这份指南](https://blog.nparashuram.com/2019/10/debugging-react-native-ios-apps-with.html)或[视频](https://www.youtube.com/watch?v=GrGqIIz51k4)启用它们，并在源码中的合适位置设置断点。
:::

:::tip
每次应用重新加载时，都会创建一个新的 JSContext。选择「自动为 JSContext 显示 Web 检查器」可以省去手动选择最新 JSContext 的麻烦。
:::

## 远程 JavaScript 调试（已移除）

:::warning[重要]
自 React Native 0.79 起，远程 JavaScript 调试已被移除。参见最初的[弃用公告](https://github.com/react-native-community/discussions-and-proposals/discussions/734)。

如果你使用的是较旧版本的 React Native，请查阅[你所用版本](https://reactnative.dev/versions)的文档。
:::

![Chrome 中的远程调试器窗口](https://reactnative.dev/docs/assets/debugging-chrome-remote-debugger.jpg)
