---
source_url: https://reactnative.dev/docs/profiling
source_hash: sha256:6f108fca8e6806b2efc8040282bb9c198ba96d588fc67c93993c8f43177628a3
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 性能分析

性能分析是指分析应用的性能、资源占用和行为，以找出潜在瓶颈或低效之处。值得使用性能分析工具，以确保你的应用在不同设备和条件下都能流畅运行。

在 iOS 上，Instruments 是不可或缺的工具；在 Android 上，你应该学会使用 [Android Studio Profiler](./profiling.md#profiling-android-ui-performance-with-system-tracing)。

但首先，[**请确保开发模式已关闭！**](./performance.md#running-in-development-mode-devtrue)。

## 使用系统跟踪分析 Android UI 性能

Android 支持 1 万多种不同的手机，并且做了泛化以支持软件渲染：框架架构以及需要跨众多硬件目标泛化的现实，不幸地意味着相比 iOS，你能免费获得的东西更少。但有时，有些地方是可以改进的——而且很多时候这根本不是原生代码的错！

调试这种卡顿的第一步，是回答一个基本问题：在每个 16ms 的帧里，你的时间都花在哪里了。为此，我们将使用 [Android Studio 内置的系统跟踪（System Tracing）性能分析器](https://developer.android.com/studio/profile)。

:::note
独立的 `systrace` 工具已从 Android platform-tools 中移除。请改用 Android Studio Profiler，它以更好的用户界面提供相同的功能。
:::

### 1. 收集一条跟踪记录

首先，通过 USB 将出现你想调查的卡顿现象的设备的连接到电脑。在 Android Studio 中打开项目的 `android` 文件夹，在右上窗格中选择你的设备，然后[以可分析（profileable）模式运行你的项目](https://developer.android.com/studio/profile#build-and-run)。

当你的应用以可分析模式构建并在设备上运行时，把应用操作到你想分析的导航/动画之前的状态，然后在 Android Studio Profiler 窗格中启动[“Capture System Activities”任务](https://developer.android.com/studio/profile#start-profiling)。

一旦跟踪开始收集，就执行你关心的动画或交互。然后按下“Stop recording”。现在你可以[直接在 Android Studio 中检查跟踪记录](https://developer.android.com/studio/profile/jank-detection)。或者，你可以在“Past Recordings”窗格中选择它，按下“Export recording”，然后在 [Perfetto](https://perfetto.dev/) 之类的工具中打开它。

### 2. 阅读跟踪记录

在 Android Studio 或 Perfetto 中打开跟踪记录后，你应该会看到类似这样的内容：

![示例](https://reactnative.dev/docs/assets/SystraceExample.png)

:::note[提示]
使用 WASD 键平移和缩放。
:::

具体界面可能不同，但下面的说明在你使用的任何工具中都适用。

:::info[启用 VSync 高亮]
勾选屏幕右上角的这个复选框以高亮 16ms 的帧边界：

![启用 VSync 高亮](https://reactnative.dev/docs/assets/SystraceHighlightVSync.png)

你应该会看到如上方截图中的斑马纹。如果没有，请尝试在其他设备上进行性能分析：已知三星设备在显示 vsync 时存在问题，而 Nexus 系列通常相当可靠。
:::

### 3. 找到你的进程

滚动直到看到你的包名（的一部分）。在这个例子中，我正在分析 `com.facebook.adsmanager`，由于内核中线程名长度的愚蠢限制，它显示为 `book.adsmanager`。

在左侧，你会看到一组线程，它们与右侧的时间线行相对应。就我们的目的而言，有几个线程值得关注：UI 线程（其名称为你的包名或 UI Thread）、`mqt_js` 和 `mqt_native_modules`。如果你运行在 Android 5+ 上，我们还会关注 Render Thread。

- **UI 线程。** 这是标准 Android measure/layout/draw 发生的地方。右侧的线程名将是你的包名（在我的例子中是 book.adsmanager）或 UI Thread。你在该线程上看到的事件应该类似下面这样，与 `Choreographer`、`traversals` 和 `DispatchUI` 有关：

![UI 线程示例](https://reactnative.dev/docs/assets/SystraceUIThreadExample.png)

- **JS 线程。** 这是执行 JavaScript 的地方。线程名将是 `mqt_js` 或 `<...>`，取决于你设备上的内核配合程度。如果没有名称，要识别它，可以寻找 `JSCall`、`Bridge.executeJSCall` 之类的内容：

![JS 线程示例](https://reactnative.dev/docs/assets/SystraceJSThreadExample.png)

- **原生模块线程。** 这是执行原生模块调用（例如 `UIManager`）的地方。线程名将是 `mqt_native_modules` 或 `<...>`。在后一种情况下，要识别它，可以寻找 `NativeCall`、`callJavaModuleMethod` 和 `onBatchComplete` 之类的内容：

![原生模块线程示例](https://reactnative.dev/docs/assets/SystraceNativeModulesThreadExample.png)

- **附加：Render 线程。** 如果你使用 Android L（5.0）及以上版本，你的应用中还会有一个 render 线程。该线程生成用于绘制 UI 的实际 OpenGL 命令。线程名将是 `RenderThread` 或 `<...>`。在后一种情况下，要识别它，可以寻找 `DrawFrame` 和 `queueBuffer` 之类的内容：

![Render 线程示例](https://reactnative.dev/docs/assets/SystraceRenderThreadExample.png)

## 找出罪魁祸首

一个流畅的动画应该类似下面这样：

![流畅的动画](https://reactnative.dev/docs/assets/SystraceWellBehaved.png)

每一次颜色变化都是一帧——请记住，要显示一帧，我们所有的 UI 工作都必须在该 16ms 周期结束前完成。注意没有任何线程工作到接近帧边界。这样渲染的应用正以 60 FPS 渲染。

然而，如果你注意到卡顿，可能会看到类似这样的内容：

![来自 JS 的卡顿动画](https://reactnative.dev/docs/assets/SystraceBadJS.png)

注意 JS 线程几乎一直在执行，而且跨越了帧边界！这个应用没有以 60 FPS 渲染。在这种情况下，**问题出在 JS 上**。

你也可能看到类似这样的内容：

![来自 UI 的卡顿动画](https://reactnative.dev/docs/assets/SystraceBadUI.png)

在这种情况下，是 UI 线程和 render 线程的工作跨越了帧边界。我们每帧尝试渲染的 UI 需要完成的工作太多。在这种情况下，**问题出在正在渲染的原生视图上**。

到这一步，你已经掌握了一些非常有用的信息，可以指导你接下来的步骤。

## 解决 JavaScript 问题

如果你确定是 JS 问题，请在你执行的具体 JS 中寻找线索。在上面的场景中，我们看到 `RCTEventEmitter` 每帧被调用多次。下面是上面跟踪记录中 JS 线程的放大图：

![过多 JS](https://reactnative.dev/docs/assets/SystraceBadJS2.png)

这看起来不太对。为什么它被调用得如此频繁？它们真的是不同的事件吗？这些问题的答案可能取决于你的产品代码。而且很多时候，你会想研究 [shouldComponentUpdate](https://react.dev/reference/react/Component#shouldcomponentupdate)。

## 解决原生 UI 问题

如果你确定是原生 UI 问题，通常有两种情况：

1. 你每帧尝试绘制的 UI 在 GPU 上涉及太多工作，或者
2. 你在动画/交互期间构建新的 UI（例如在滚动期间加载新内容）。

### GPU 工作过多

在第一种情况中，你会看到 UI 线程和/或 Render 线程的跟踪记录类似这样：

![GPU 过载](https://reactnative.dev/docs/assets/SystraceBadUI.png)

注意 `DrawFrame` 中花费的长时间跨越了帧边界。这是等待 GPU 排空上一帧命令缓冲所花的时间。

为缓解这一点，你应该：

- 研究对正在被动画/变换的复杂静态内容（例如 `Navigator` 的滑动/alpha 动画）使用 `renderToHardwareTextureAndroid`
- 确保你**没有**使用 `needsOffscreenAlphaCompositing`，它默认是禁用的，因为在大多数情况下它会大幅增加 GPU 的每帧负载。

### 在 UI 线程上创建新视图

在第二种情况中，你会看到更类似这样的内容：

![创建视图](https://reactnative.dev/docs/assets/SystraceBadCreateUI.png)

注意，先是 JS 线程思考了一会儿，然后在原生模块线程上做一些工作，接着在 UI 线程上一次昂贵的遍历。

除非你能把创建新 UI 推迟到交互之后，或者能简化你正在创建的 UI，否则没有快速的缓解办法。React Native 团队正在研究一个基础设施层面的解决方案，它将允许在主线程之外创建和配置新 UI，让交互能够继续流畅进行。

### 查找原生 CPU 热点

如果问题似乎出在原生侧，你可以使用 [CPU 热点分析器](https://developer.android.com/studio/profile/record-java-kotlin-methods)获取更多关于正在发生什么的细节。打开 Android Studio Profiler 面板并选择“Find CPU Hotspots (Java/Kotlin Method Recording)”。

:::info[选择 Java/Kotlin 录制]

请确保你选择的是“Find CPU Hotspots **(Java/Kotlin Recording)**”而不是“Find CPU Hotspots (Callstack Sample)”。它们图标相似，但做的事情不同。
:::

执行交互并按下“Stop recording”。录制非常消耗资源，所以请保持交互简短。然后你可以在 Android Studio 中检查生成的跟踪记录，或者导出它并在 [Firefox Profiler](https://profiler.firefox.com/) 之类的在线工具中打开。

与 System Trace 不同，CPU 热点分析很慢，因此不会给你准确的测量结果。不过，它应该能让你了解调用了哪些原生方法，以及每帧中时间大致按比例花在哪里。
