---
source_url: https://reactnative.dev/docs/communication-ios
source_hash: sha256:ee0cba9423554bc52e7210a32dad8b4d0e196693daf51078988f4c743be34ee4
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生与 React Native 之间的通信

在[与已有应用集成指南](./integration-with-existing-apps.md)和[原生 UI 组件指南](legacy/native-components-ios.md)中，我们了解到如何把 React Native 嵌入原生组件，以及反过来如何操作。当我们将原生组件与 React Native 组件混合使用时，最终总会遇到在这两个世界之间通信的需求。其他指南中已经提到了一些实现方式。本文总结了可用的技术。

## 简介

React Native 受 React 启发，因此信息流的基本思路是相似的。React 中的是单向数据流。我们维护一个组件层级，其中每个组件只依赖它的父组件和自身的内部 state。我们通过 properties 来实现这一点：数据以自顶向下的方式从父组件传给子组件。如果某个祖先组件依赖其后代组件的 state，就应该向下传递一个回调，由后代组件调用它来更新祖先组件。

同样的概念也适用于 React Native。只要完全在框架内构建应用，我们就能用 properties 和回调驱动应用。但是，当我们将 React Native 与原生组件混合使用时，就需要一些特定的跨语言机制，以便在它们之间传递信息。

## Properties

Properties 是最直接的跨组件通信方式。因此我们需要一种方式，既能从原生向 React Native 传递 properties，也能从 React Native 向原生传递 properties。

### 从原生向 React Native 传递 properties

为了在原生组件中嵌入 React Native 视图，我们使用 `RCTRootView`。`RCTRootView` 是一个承载 React Native 应用的 `UIView`。它还提供了原生侧与被承载应用之间的接口。

`RCTRootView` 有一个初始化方法，允许你把任意 properties 向下传给 React Native 应用。`initialProperties` 参数必须是 `NSDictionary` 的实例。该字典会在内部被转换为一个 JSON 对象，顶层 JS 组件可以引用它。

```objectivec
NSArray *imageList = @[@"https://dummyimage.com/600x400/ffffff/000000.png",
                       @"https://dummyimage.com/600x400/000000/ffffff.png"];

NSDictionary *props = @{@"images" : imageList};

RCTRootView *rootView = [[RCTRootView alloc] initWithBridge:bridge
                                                 moduleName:@"ImageBrowserApp"
                                          initialProperties:props];
```

```tsx
import {View, Image} from 'react-native';

export default class ImageBrowserApp extends React.Component {
  renderImage(imgURI) {
    return <Image source={{uri: imgURI}} />;
  }
  render() {
    return <View>{this.props.images.map(this.renderImage)}</View>;
  }
}
```

`RCTRootView` 还提供了一个可读写的属性 `appProperties`。设置 `appProperties` 之后，React Native 应用会用新的 properties 重新渲染。只有当更新后的 properties 与之前的不同时才会执行更新。

```objectivec
NSArray *imageList = @[@"https://dummyimage.com/600x400/ff0000/000000.png",
                       @"https://dummyimage.com/600x400/ffffff/ff0000.png"];

rootView.appProperties = @{@"images" : imageList};
```

随时更新 properties 都是可以的。不过，更新必须在主线程上执行。getter 可以在任何线程使用。

:::note
目前存在一个已知问题：在桥启动期间设置 appProperties 时，改动可能会丢失。更多信息见 https://github.com/react/react-native/issues/20115。
:::

无法做到一次只更新少数几个 properties。我们建议你改为把这个能力构建到你自己的包装层中。

### 从 React Native 向原生传递 properties

暴露原生组件 properties 的问题在[这篇文章](legacy/native-components-ios.md#properties)中有详细讨论。简而言之，在你的自定义原生组件中用 `RCT_CUSTOM_VIEW_PROPERTY` 宏导出 properties，然后在 React Native 中像使用普通 React Native 组件一样使用它们。

### Properties 的局限

跨语言 properties 的主要缺点是不支持回调，而回调本可以让我们处理自底向上的数据绑定。设想你有一个小的 RN 视图，希望它因为某个 JS 操作而从原生父视图中被移除。用 props 无法做到这一点，因为信息需要自底向上传递。

尽管我们有一种跨语言回调的形式（[此处有描述](legacy/native-modules-ios.md#callbacks)），但这些回调并不总是我们所需的东西。主要问题是它们并非设计为作为 properties 传递。相反，该机制允许我们从 JS 触发原生操作，并在 JS 中处理该操作的结果。

## 其他跨语言交互方式（事件与原生模块）

如上一章所述，使用 properties 有一些限制。有时 properties 不足以驱动应用的逻辑，我们需要一种更灵活的方案。本章介绍 React Native 中其他可用的通信技术。它们既可用于内部通信（RN 中 JS 层与原生层之间），也可用于外部通信（RN 与应用中"纯原生"部分之间）。

React Native 让你可以执行跨语言的函数调用。你可以从 JS 执行自定义原生代码，反之亦然。遗憾的是，取决于我们所处的一侧，达成同一目标的方式是不同的。对于原生侧——我们使用事件机制来安排 JS 中处理函数的执行；而对于 React Native 侧——我们直接调用原生模块导出的方法。

### 从原生调用 React Native 函数（事件）

事件在[这篇文章](legacy/native-components-ios.md#events)中有详细描述。注意使用事件无法保证执行时间，因为事件是在单独的线程上处理的。

事件很强大，因为它们允许我们改变 React Native 组件而无需持有其引用。不过，使用时也有一些可能陷入的陷阱：

- 由于事件可以从任何地方发送，它们可能在项目中引入意面式的依赖关系。
- 事件共享命名空间，这意味着你可能会遇到名称冲突。冲突不会被静态检测出来，这使得它们难以调试。
- 如果你使用了同一个 React Native 组件的多个实例，并且希望从事件的角度区分它们，你很可能需要引入标识符并把它们随事件一起传递（你可以用原生视图的 `reactTag` 作为标识符）。

当在 React Native 中嵌入原生组件时，我们常用的模式是让原生组件的 RCTViewManager 成为视图的委托，通过桥把事件发回 JavaScript。这样可以把相关的事件调用集中在一处。

### 从 React Native 调用原生函数（原生模块）

原生模块是在 JS 中可用的 Objective-C 类。通常每个 JS 桥会为每个模块创建一个实例。它们可以向 React Native 导出任意函数和常量。它们在[这篇文章](legacy/native-modules-ios.md)中有详细介绍。

原生模块是单例这一事实，在嵌入场景中会限制该机制。假设我们在原生视图中嵌入了一个 React Native 组件，并希望更新原生的父视图。使用原生模块机制，我们会导出一个函数，它不仅接受预期参数，还接受父原生视图的标识符。该标识符将用于获取要更新的父视图的引用。也就是说，我们需要在模块中维护标识符到原生视图的映射。

尽管这个方案比较复杂，但它被用在 `RCTUIManager` 中，这是 React Native 中管理所有 React Native 视图的一个内部类。

原生模块也可以用来把已有的原生库暴露给 JS。[Geolocation 库](https://github.com/michalchudziak/react-native-geolocation)就是这一思路的现成例子。

:::caution
所有原生模块共享同一个命名空间。创建新模块时要注意名称冲突。
:::

## 布局计算流程

在集成原生与 React Native 时，我们还需要一种方式来统合两种不同的布局系统。本节介绍常见的布局问题，并简要描述解决这些问题的机制。

### 嵌入 React Native 中的原生组件的布局

这种情况在[这篇文章](legacy/native-components-ios.md#styles)中有介绍。概括地说，由于我们所有的原生 React 视图都是 `UIView` 的子类，大多数样式和尺寸属性开箱就会按你预期的方式工作。

### 嵌入原生中的 React Native 组件的布局

#### 固定尺寸的 React Native 内容

常见场景是我们有一个尺寸固定的 React Native 应用，且原生侧已知该尺寸。特别是全屏的 React Native 视图就属于这种情况。如果希望根视图更小，我们可以显式设置 RCTRootView 的 frame。

例如，要让 RN 应用高 200（逻辑）像素、宽度与承载视图同宽，可以这样做：

```objectivec title='SomeViewController.m'
- (void)viewDidLoad
{
  [...]
  RCTRootView *rootView = [[RCTRootView alloc] initWithBridge:bridge
                                                   moduleName:appName
                                            initialProperties:props];
  rootView.frame = CGRectMake(0, 0, self.view.width, 200);
  [self.view addSubview:rootView];
}
```

当根视图尺寸固定时，我们需要在 JS 侧遵守它的边界。换句话说，我们需要确保 React Native 内容能够容纳在固定尺寸的根视图之内。最简单的保证方式是使用 Flexbox 布局。如果你使用绝对定位，且 React 组件在根视图边界之外可见，就会与原生视图重叠，导致某些特性出现意外行为。例如，'TouchableHighlight' 不会高亮根视图边界之外的触摸。

通过重新设置 frame 属性动态更新根视图尺寸是完全可以的。React Native 会负责内容的布局。

#### 尺寸灵活的 React Native 内容

有时我们希望渲染初始尺寸未知的内容。假设尺寸将由 JS 动态确定。这个问题有两种解决方案。

1. 你可以把 React Native 视图包在 `ScrollView` 组件中。这能保证你的内容始终可用，也不会与原生视图重叠。
2. React Native 允许你在 JS 中确定 RN 应用的尺寸，并把它提供给承载 `RCTRootView` 的所有者。所有者随后负责重新布局子视图并保持 UI 一致。我们通过 `RCTRootView` 的灵活性模式来实现这一点。

`RCTRootView` 支持 4 种不同的尺寸灵活性模式：

```objectivec title='RCTRootView.h'
typedef NS_ENUM(NSInteger, RCTRootViewSizeFlexibility) {
  RCTRootViewSizeFlexibilityNone = 0,
  RCTRootViewSizeFlexibilityWidth,
  RCTRootViewSizeFlexibilityHeight,
  RCTRootViewSizeFlexibilityWidthAndHeight,
};
```

`RCTRootViewSizeFlexibilityNone` 是默认值，它让根视图的尺寸固定（但仍可通过 `setFrame:` 更新）。其他三种模式允许我们追踪 React Native 内容的尺寸变化。例如，把模式设为 `RCTRootViewSizeFlexibilityHeight` 会让 React Native 测量内容的高度，并把该信息回传给 `RCTRootView` 的委托。在委托中可以执行任意操作，包括设置根视图的 frame，使内容得以适配。只有内容尺寸发生变化时才会调用委托。

:::caution
在 JS 和原生两侧同时让某个维度变得灵活会导致未定义行为。例如——当你在承载的 `RCTRootView` 上使用 `RCTRootViewSizeFlexibilityWidth` 时，不要让顶层 React 组件的宽度变得灵活（通过 `flexbox`）。
:::

我们来看一个示例。

```objectivec title='FlexibleSizeExampleView.m'
- (instancetype)initWithFrame:(CGRect)frame
{
  [...]

  _rootView = [[RCTRootView alloc] initWithBridge:bridge
  moduleName:@"FlexibilityExampleApp"
  initialProperties:@{}];

  _rootView.delegate = self;
  _rootView.sizeFlexibility = RCTRootViewSizeFlexibilityHeight;
  _rootView.frame = CGRectMake(0, 0, self.frame.size.width, 0);
}

#pragma mark - RCTRootViewDelegate
- (void)rootViewDidChangeIntrinsicSize:(RCTRootView *)rootView
{
  CGRect newFrame = rootView.frame;
  newFrame.size = rootView.intrinsicContentSize;

  rootView.frame = newFrame;
}
```

在示例中，我们有一个持有根视图的 `FlexibleSizeExampleView` 视图。我们创建根视图、初始化它并设置委托。委托将处理尺寸更新。然后，我们把根视图的尺寸灵活性设为 `RCTRootViewSizeFlexibilityHeight`，这意味着每当 React Native 内容的高度变化时都会调用 `rootViewDidChangeIntrinsicSize:` 方法。最后，我们设置根视图的宽度和位置。注意我们也设置了高度，但由于高度已交由 RN 决定，该设置没有效果。

你可以在[这里](https://github.com/react/react-native/blob/main/packages/rn-tester/RNTester/NativeExampleViews/FlexibleSizeExampleView.mm)查看该示例的完整源码。

动态改变根视图的尺寸灵活性模式是完全可以的。改变根视图的灵活性模式会安排一次布局重新计算，内容尺寸已知后会调用委托的 `rootViewDidChangeIntrinsicSize:` 方法。

:::note
React Native 的布局计算在单独的线程上执行，而原生 UI 视图的更新在主线程上完成。
这可能导致原生与 React Native 之间出现临时的 UI 不一致。这是一个已知问题，我们的团队正在努力同步来自不同来源的 UI 更新。
:::

:::note
在根视图成为其他某个视图的子视图之前，React Native 不会执行任何布局计算。
如果你希望在 React Native 视图的尺寸已知之前隐藏它，请把根视图添加为子视图并让它初始处于隐藏状态（使用 `UIView` 的 `hidden` 属性）。然后在委托方法中改变它的可见性。
:::
