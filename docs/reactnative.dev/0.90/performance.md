---
source_url: https://reactnative.dev/docs/performance
source_hash: sha256:f1457447d4f5d324e01a8ff8f5910f288e57e34e9901c30ac483c311feebe577
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 性能概览

使用 React Native 而非基于 WebView 的工具的一个有力理由，是达到至少每秒 60 帧，并为你的应用提供原生观感。在可行的情况下，我们的目标是让 React Native 自动处理优化，让你能专注于应用本身而无需担心性能。然而，有些领域我们尚未完全达到这种程度，另一些领域则因为（与直接编写原生代码类似）React Native 无法为你判断出最佳优化方式。在这些情况下，就需要人工介入。我们努力默认提供丝般顺滑的 UI 性能，但也可能有些场景无法做到。

本指南旨在教你一些基础知识，帮助你[排查性能问题](./profiling.md)，并讨论[常见的问题来源及其建议的解决方案](./performance.md#common-sources-of-performance-problems)。

## 关于帧你需要了解什么

你的祖辈把电影称为[“活动图画”](https://www.youtube.com/watch?v=F1i40rnpOsA)是有原因的：视频中逼真的运动是一种错觉，它由以一致速度快速切换的静态图像创造。我们把其中每一幅图像称为一帧。每秒显示的帧数直接影响视频（或用户界面）看起来有多流畅、多逼真。iOS 和 Android 设备至少以每秒 60 帧显示，这最多给你和 UI 系统 16.67ms 的时间来完成生成用户在该时间段内于屏幕上看到的静态图像（帧）所需的所有工作。如果你无法在分配的时间段内完成生成该帧所需的工作，你就会“掉一帧”，UI 会显得无响应。

现在，为了让事情稍微复杂一点，打开你应用中的[开发者菜单](./debugging.md#opening-the-dev-menu)并切换 `Show Perf Monitor`。你会注意到有两种不同的帧率。

![性能监视器截图](https://reactnative.dev/docs/assets/PerfUtil.png)

### JS 帧率（JavaScript 线程）

对大多数 React Native 应用来说，你的业务逻辑会在 JavaScript 线程上运行。你的 React 应用就运行在这里，这里会发起 API 调用、处理触摸事件等等。对原生支持视图的更新会被批处理，并在事件循环每次迭代结束时（如果一切顺利，会在帧截止时间之前）发送到原生侧。如果 JavaScript 线程在一帧期间无响应，就会被视为掉了一帧。例如，如果你在某个复杂应用的根组件上设置新的 state，导致计算量很大的组件子树重新渲染，可以想象这可能需要 200ms，导致掉落 12 帧。在这段时间里，任何由 JavaScript 控制的动画都会看起来停滞。如果掉的帧足够多，用户会感觉得到。

一个例子是响应触摸：如果你在 JavaScript 线程上跨多帧做工作，你可能会注意到响应 `TouchableOpacity` 时有延迟。这是因为 JavaScript 线程正忙，无法处理从主线程发送过来的原始触摸事件。结果，`TouchableOpacity` 无法对触摸事件做出反应，也无法命令原生视图调整其透明度。

### UI 帧率（主线程）

你可能注意到了，原生栈导航器（例如 React Navigation 提供的 [@react-navigation/native-stack](https://reactnavigation.org/docs/native-stack-navigator)）开箱即用的性能比基于 JavaScript 的栈导航器更好。这是因为过渡动画在原生主 UI 线程上执行，因此不会被 JavaScript 线程上的掉帧打断。

类似地，当 JavaScript 线程被锁住时，你仍然可以愉快地用 `ScrollView` 上下滚动，因为 `ScrollView` 位于主线程上。滚动事件会被派发到 JS 线程，但滚动本身并不依赖于接收这些事件。

## 性能问题的常见来源

### 在开发模式下运行（`dev=true`）

在开发模式下运行时，JavaScript 线程的性能会大幅下降。这是不可避免的：为了给你提供良好的警告和错误消息，运行时需要做多得多的工作。请始终在[发布构建](./running-on-device.md#building-your-app-for-production)中测试性能。

### 使用 `console.log` 语句

在运行打包后的应用时，这些语句可能在 JavaScript 线程上造成很大的瓶颈。这包括来自 [redux-logger](https://github.com/evgenyrodionov/redux-logger) 之类调试库的调用，所以请确保在打包前移除它们。你也可以使用这个[ babel 插件](https://babeljs.io/docs/plugins/transform-remove-console/)，它会移除所有 `console.*` 调用。你需要先用 `npm i babel-plugin-transform-remove-console --save-dev` 安装它，然后编辑你项目目录下的 `.babelrc` 文件，如下所示：

```json
{
  "env": {
    "production": {
      "plugins": ["transform-remove-console"]
    }
  }
}
```

这会自动移除你项目发布（生产）版本中的所有 `console.*` 调用。

即使你的项目中没有任何 `console.*` 调用，也建议使用该插件。第三方库也可能调用它们。

### `FlatList` 渲染太慢，或大型列表滚动性能差

如果你的 [`FlatList`](./flatlist.md) 渲染缓慢，请确保你已实现 [`getItemLayout`](./flatlist.md#getitemlayout) 来通过跳过已渲染项目的测量来优化渲染速度。

还有其他一些为性能优化过的第三方列表库，包括 [FlashList](https://github.com/shopify/flash-list) 和 [Legend List](https://github.com/legendapp/legend-list)。

### 由于同时在 JavaScript 线程上做大量工作而导致 JS 线程 FPS 下降

“导航器过渡缓慢”是这种情况最常见的表现，但也有其他时候会发生。把工作推迟到 JS 线程空闲时（例如使用 `requestIdleCallback`）可能是个好办法，但如果延迟工作在动画期间的体验代价太高，那么你可能需要考虑 [`LayoutAnimation`](./layoutanimation.md)。

[`Animated API`](./animated.md) 目前除非你[设置 `useNativeDriver: true`](https://reactnative.dev/blog/2017/02/14/using-native-driver-for-animated#how-do-i-use-this-in-my-app)，否则会在 JavaScript 线程上按需计算每个关键帧；而 [`LayoutAnimation`](./layoutanimation.md) 利用 Core Animation，不受 JS 线程和主线程掉帧的影响。

使用它的一个场景是：在为若干网络请求做初始化并可能接收响应、渲染模态框内容、更新打开模态框的视图的同时，为模态框做动画（从顶部滑下，并淡化一个半透明浮层）。关于如何使用 `LayoutAnimation` 的更多信息，请参见[动画指南](./animations.md)。

**注意事项：**

- `LayoutAnimation` 只适用于“发射后不管”的动画（“静态”动画）——如果动画必须可中断，你需要使用 [`Animated`](./animated.md)。

### 在屏幕上移动视图（滚动、平移、旋转）导致 UI 线程 FPS 下降

在 Android 上，当你有背景透明的文本位于图片之上，或任何其他每帧重绘视图都需要 alpha 合成的情况时，这一点尤其明显。你会发现启用 `renderToHardwareTextureAndroid` 能显著改善这一点。在 iOS 上，`shouldRasterizeIOS` 已经默认启用。

注意不要过度使用，否则你的内存占用可能会飙升。使用这些 props 时请对你的性能和内存占用进行分析。如果你不打算再移动某个视图，请关闭此属性。

### 为图片尺寸做动画导致 UI 线程 FPS 下降

在 iOS 上，每次你调整 [`Image` 组件](./image.md) 的宽度或高度时，它都会从原始图像重新裁剪和缩放。这可能非常昂贵，尤其是对大型图像。请改用 `transform: [{scale}]` 样式属性来做尺寸动画。你可能这样做的例子是：点按一张图片并将其放大到全屏。

### 我的 TouchableX 视图响应不太灵敏

有时，如果我们在调整某个响应触摸的组件的不透明度或高亮的同一帧中执行某个操作，我们要等到 `onPress` 函数返回后才会看到该效果。如果 `onPress` 设置了会导致大量重新渲染的 state，并因此掉落几帧，就可能出现这种情况。解决办法是把 `onPress` 处理器中的任何操作包在 `requestAnimationFrame` 里：

```tsx
function handleOnPress() {
  requestAnimationFrame(() => {
    this.doExpensiveAction();
  });
}
```
