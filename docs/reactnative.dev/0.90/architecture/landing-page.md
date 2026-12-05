---
source_url: https://reactnative.dev/architecture/landing-page
source_hash: sha256:c8cedf47fa11053e050fee9496be89f81e4e0be5ec417402628eb6a4ed31da19
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 关于新架构

自 2018 年起，React Native 团队一直在重新设计 React Native 的核心内部实现，让开发者能够创造更高质量的体验。到 2024 年，这个版本的 React Native 已在大规模场景中得到验证，并支撑着 Meta 的生产应用。

*新架构（New Architecture）* 一词既指新的框架架构，也指把它带到开源社区的工作。

从 [React Native 0.68](https://reactnative.dev/blog/2022/03/30/version-068#opting-in-to-the-new-architecture) 起，新架构就可以通过实验性开关启用，并在之后每个版本中持续改进。团队现在正努力让它成为 React Native 开源生态的默认体验。

## 为什么要新架构？

在用 React Native 构建多年之后，团队发现了一些限制，它们使开发者无法打造某些精致的体验。这些限制根植于框架既有的设计，因此新架构一开始就是对 React Native 未来的投入。

新架构解锁了旧架构中不可能实现的能力与改进。

### 同步的布局与副作用

构建自适应 UI 体验时，往往需要测量视图的尺寸与位置，并调整布局。

如今，你会用 [`onLayout`](../view.md#onlayout) 事件获取视图的布局信息并做相应调整。然而，`onLayout` 回调中的状态更新可能会在上一次渲染绘制之后才生效。这意味着用户可能会看到中间状态，或者在渲染初始布局与响应布局测量之间出现视觉跳动。

借助新架构，我们可以通过同步访问布局信息和合理调度的更新完全避免这个问题，让用户看不到任何中间状态。

#### 示例：渲染一个工具提示

测量并把工具提示（tooltip）放在某个视图上方，正好能展示同步渲染解锁了什么能力。工具提示需要知道目标视图的位置，才能决定自己应该渲染在哪里。

在当前架构中，我们用 `onLayout` 获取视图的测量值，然后根据视图的位置更新工具提示的位置。

```jsx
function ViewWithTooltip() {
  // ...

  // We get the layout information and pass to Tooltip to position itself
  const onLayout = React.useCallback(event => {
    targetRef.current?.measureInWindow((x, y, width, height) => {
      // This state update is not guaranteed to run in the same commit
      // This results in a visual "jump" as the Tooltip repositions itself
      setTargetRect({x, y, width, height});
    });
  }, []);

  return (
    <>
      <View ref={targetRef} onLayout={onLayout}>
        <Text>Some content that renders a tooltip above</Text>
      </View>
      <Tooltip targetRect={targetRect} />
    </>
  );
}
```

有了新架构，我们可以用 [`useLayoutEffect`](https://react.dev/reference/react/useLayoutEffect) 在同一次提交中同步完成测量并应用布局更新，从而避免视觉上的“跳动”。

```jsx
function ViewWithTooltip() {
  // ...

  useLayoutEffect(() => {
    // The measurement and state update for `targetRect` happens in a single commit
    // allowing Tooltip to position itself without intermediate paints
    targetRef.current?.measureInWindow((x, y, width, height) => {
      setTargetRect({x, y, width, height});
    });
  }, [setTargetRect]);

  return (
    <>
      <View ref={targetRef}>
        <Text>Some content that renders a tooltip above</Text>
      </View>
      <Tooltip targetRect={targetRect} />
    </>
  );
}
```

![一个视图移动到视口四角和中央，工具提示渲染在其上方或下方。工具提示在视图移动后稍作延迟才渲染](https://reactnative.dev/img/new-architecture/async-on-layout.gif)
  异步测量并渲染工具提示。[查看代码](https://gist.github.com/lunaleaps/eabd653d9864082ac1d3772dac217ab9)。

![一个视图移动到视口四角和中央，工具提示渲染在其上方或下方。视图与工具提示同步移动。](https://reactnative.dev/img/new-architecture/sync-use-layout-effect.gif)
  同步测量并渲染工具提示。[查看代码](https://gist.github.com/lunaleaps/148756563999c83220887757f2e549a3)。

### 支持并发渲染器与并发特性

新架构支持并发渲染，以及在 [React 18](https://react.dev/blog/2022/03/29/react-v18) 及更高版本中发布的特性。现在你可以在 React Native 代码里使用用于数据获取的 Suspense、Transitions 以及其他新的 React API，让 Web 与原生 React 开发的代码库和概念进一步趋同。

并发渲染器还带来开箱即用的改进，例如自动批处理（automatic batching），它能减少 React 中的重复渲染。

#### 示例：自动批处理

有了新架构，你就能用上 React 18 渲染器的自动批处理。

在这个示例中，滑块决定要渲染多少个方块。把滑块从 0 拖到 1000 会引发一连串快速的状态更新与重渲染。

对比[同一段代码](https://gist.github.com/lunaleaps/79bb6f263404b12ba57db78e5f6f28b2)在两种渲染器下的表现，你可以直观地看出新渲染器提供了更平滑的 UI，中间状态的更新更少。来自原生事件处理函数（例如这个原生 Slider 组件）的状态更新现在会被批处理。

![一段视频，演示应用根据滑块输入渲染大量视图。滑块值从 0 调整到 1000，UI 缓慢追上渲染 1000 个视图。](https://reactnative.dev/img/new-architecture/legacy-renderer.gif)
  用旧渲染器渲染频繁的状态更新。

![一段视频，演示应用根据滑块输入渲染大量视图。滑块值从 0 调整到 1000，UI 比上一个示例更快地达到 1000 个视图，中间状态更少。](https://reactnative.dev/img/new-architecture/react18-renderer.gif)
  用 React 18 渲染器渲染频繁的状态更新。

新的并发特性，例如 [Transitions](https://react.dev/reference/react/useTransition)，让你能够表达 UI 更新的优先级。把某个更新标记为较低优先级，就是告诉 React 它可以“中断”这个更新的渲染，去处理更高优先级的更新，从而在真正重要的地方保证用户界面的响应性。

#### 示例：使用 `startTransition`

我们可以在上一个示例的基础上，展示 transitions 如何中断正在进行的渲染，去处理更新的状态更新。

我们用 `startTransition` 包住方块数量的状态更新，表示渲染方块的过程可以被中断。`startTransition` 还会提供一个 `isPending` 标志，告诉我们 transition 何时完成。

```jsx
function TileSlider({value, onValueChange}) {
  const [isPending, startTransition] = useTransition();

  return (
    <>
      <View>
        <Text>
          Render {value} Tiles
        </Text>
        <ActivityIndicator animating={isPending} />
      </View>
      <Slider
        value={1}
        minimumValue={1}
        maximumValue={1000}
        step={1}
        onValueChange={newValue => {
          startTransition(() => {
            onValueChange(newValue);
          });
        }}
      />
    </>
  );
}

function ManyTiles() {
  const [value, setValue] = useState(1);
  const tiles = generateTileViews(value);
  return (
      <TileSlider onValueChange={setValue} value={value} />
      <View>
        {tiles}
      </View>
  )
}
```

你会注意到，在 transition 中频繁更新时，React 渲染的中间状态更少，因为一旦状态过期，它就会放弃渲染。相比之下，不使用 transition 时会渲染更多的中间状态。两个示例依然都使用自动批处理。不过，transitions 赋予开发者更多能力去批处理进行中的渲染。

![一段视频，演示应用根据滑块输入渲染大量视图（方块）。随着滑块从 0 快速调整到 1000，视图分批渲染。与下一个视频相比，分批渲染的次数更少。](https://reactnative.dev/img/new-architecture/with-transitions.gif)
  用 transitions 渲染方块，中断对过期状态进行中的渲染。[查看代码](https://gist.github.com/lunaleaps/eac391bf3fe4c85953cefeb74031bab0/revisions)。

![一段视频，演示应用根据滑块输入渲染大量视图（方块）。随着滑块从 0 快速调整到 1000，视图分批渲染。](https://reactnative.dev/img/new-architecture/without-transitions.gif)
  不标记为 transition 时渲染方块。[查看代码](https://gist.github.com/lunaleaps/eac391bf3fe4c85953cefeb74031bab0/revisions)。

### 快速的 JavaScript/原生接口

新架构移除了 JavaScript 与原生之间的[异步桥](https://reactnative.dev/blog/2018/06/14/state-of-react-native-2018#architecture)，代之以 JavaScript 接口（JSI）。JSI 是一套接口，让 JavaScript 可以持有对 C++ 对象的引用，反之亦然。有了内存引用，你就能直接调用方法，而无需承担序列化开销。

JSI 让 [VisionCamera](https://github.com/mrousavy/react-native-vision-camera)（一个流行的 React Native 相机库）能够实时处理帧。典型的帧缓冲约 30 MB，按帧率算大约每秒 2 GB 数据。与桥的序列化开销相比，JSI 轻松应对这样规模的接口数据。JSI 还能暴露其他复杂的、基于实例的类型，例如数据库、图片、音频采样等。

新架构采用 JSI 后，这类序列化工作从所有原生-JavaScript 互操作中消失了，包括初始化并重新渲染 `View`、`Text` 这样的原生核心组件。你可以进一步阅读我们对新架构中[渲染性能的调研](https://github.com/reactwg/react-native-new-architecture/discussions/123)，以及我们测得的基准改进。

## 启用新架构后我能期待什么？

虽然新架构带来了这些特性与改进，但为你的应用或库启用新架构，未必会立刻提升性能或用户体验。

例如，你的代码可能需要重构，才能用上同步布局副作用或并发特性这样的新能力。虽然 JSI 会把 JavaScript 与原生内存之间的开销降到最低，但数据序列化未必曾是你应用性能的瓶颈。

在应用或库中启用新架构，意味着选择拥抱 React Native 的未来。

团队正在积极研究并开发新架构解锁的新能力。例如，Web 对齐（web alignment）是 Meta 内部一个活跃的探索方向，将来会交付给 React Native 开源生态。

- [事件循环模型的更新](https://github.com/react-native-community/discussions-and-proposals/blob/main/proposals/0744-well-defined-event-loop.md)
- [节点与布局 API](https://github.com/react-native-community/discussions-and-proposals/blob/main/proposals/0607-dom-traversal-and-layout-apis.md)
- [样式与布局一致性](https://github.com/react/yoga/releases/tag/v2.0.0)

你可以在我们专门的[讨论与提案](https://github.com/react-native-community/discussions-and-proposals/discussions/651)仓库中跟进并参与贡献。

## 我现在就该用新架构吗？

从 0.76 起，所有 React Native 项目默认启用新架构。

如果你发现什么问题，请用[这个模板](https://github.com/react/react-native/issues/new?assignees=&labels=Needs%3A+Triage+%3Amag%3A%2CType%3A+New+Architecture&projects=&template=new_architecture_bug_report.yml)提交 issue。

如果因为任何原因你无法使用新架构，仍然可以退出启用：

### Android

1. 打开 `android/gradle.properties` 文件
2. 把 `newArchEnabled` 标志从 `true` 改为 `false`

```diff title="gradle.properties"
# Use this property to enable support to the new architecture.
# This will allow you to use TurboModules and the Fabric render in
# your application. You should enable this flag either if you want
# to write custom TurboModules/Fabric components OR use libraries that
# are providing them.
-newArchEnabled=true
+newArchEnabled=false
```

### iOS

1. 打开 `ios/Podfile` 文件
2. 在 Podfile 的主作用域中加上 `ENV['RCT_NEW_ARCH_ENABLED'] = '0'`（模板中的[参考 Podfile](https://github.com/react-native-community/template/blob/0.76-stable/template/ios/Podfile)）

```diff
+ ENV['RCT_NEW_ARCH_ENABLED'] = '0'
# Resolve react_native_pods.rb with node to allow for hoisting
require Pod::Executable.execute_command('node', ['-p',
  'require.resolve(
```

3. 用下面的命令安装 CocoaPods 依赖：

```shell
bundle exec pod install
```
