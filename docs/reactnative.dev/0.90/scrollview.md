---
source_url: https://reactnative.dev/docs/scrollview
source_hash: sha256:59784cd8028d9737e1705bd727946000de2aa1cee2454b61eb80dd55f9cb0349
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ScrollView

包装平台 ScrollView 的组件，同时提供与触摸锁定"响应者"系统的集成。

请记住，ScrollView 必须有受限的高度才能工作，因为它要在受限的容器中容纳高度不受限的子视图（通过滚动交互实现）。要限制 ScrollView 的高度，要么直接设置视图的高度（不推荐），要么确保所有父视图都有受限的高度。忘记沿视图层级向下传递 `{flex: 1}` 会导致这里出现问题，而元素检查器可以让你很快调试出来。

目前尚不支持其他内含的响应者阻止该滚动视图成为响应者。

`<ScrollView>` 与 [`<FlatList>`](./flatlist.md)——该用哪一个？

`ScrollView` 会一次性渲染它所有的 React 子组件，但这有性能上的劣势。

设想你要显示一个很长的项目列表，内容可能有好几屏那么多。一次性为所有项目创建 JS 组件和原生视图，而其中很多甚至可能不会被显示，会导致渲染变慢、内存占用增加。

这正是 `FlatList` 的用武之地。`FlatList` 会延迟渲染项目，在即将出现时才渲染，并移除滚动到屏幕外很远的项目，以节省内存和处理时间。

如果你希望在各项目之间渲染分隔线、使用多列、无限滚动加载，或使用它开箱即支持的其他任意数量的功能，`FlatList` 同样很方便。

## 示例

```tsx
import {StyleSheet, Text, ScrollView, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['top']}>
      <ScrollView style={styles.scrollView}>
        <Text style={styles.text}>
          Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do
          eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad
          minim veniam, quis nostrud exercitation ullamco laboris nisi ut
          aliquip ex ea commodo consequat. Duis aute irure dolor in
          reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla
          pariatur. Excepteur sint occaecat cupidatat non proident, sunt in
          culpa qui officia deserunt mollit anim id est laborum.
        </Text>
      </ScrollView>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingTop: StatusBar.currentHeight,
  },
  scrollView: {
    backgroundColor: 'pink',
  },
  text: {
    fontSize: 42,
    padding: 12,
  },
});

export default App;
```

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `StickyHeaderComponent`

用于渲染粘性表头的 React 组件，应与 `stickyHeaderIndices` 配合使用。如果你的粘性表头使用自定义变换（例如你希望列表有可动画且可隐藏的表头），你可能需要设置该组件。如果没有提供组件，会使用默认的 [`ScrollViewStickyHeader`](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Components/ScrollView/ScrollViewStickyHeader.js) 组件。

| 类型 |
| ------------------ |
| component, element |

### `alwaysBounceHorizontal` （iOS）

为 true 时，即使内容小于滚动视图本身，滚动视图到达末尾时也会水平回弹。

| 类型 | 默认值 |
| ---- | ----------------------------------------------------- |
| bool | `true` when `horizontal={true}``false` otherwise |

### `alwaysBounceVertical` （iOS）

为 true 时，即使内容小于滚动视图本身，滚动视图到达末尾时也会垂直回弹。

| 类型 | 默认值 |
| ---- | ----------------------------------------------------- |
| bool | `false` when `horizontal={true}``true` otherwise |

### `automaticallyAdjustContentInsets` （iOS）

控制 iOS 是否应自动调整位于导航栏或标签栏/工具栏后方的滚动视图的内容内边距。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `automaticallyAdjustKeyboardInsets` （iOS）

控制当键盘改变尺寸时，ScrollView 是否应自动调整其 `contentInset` 和 `scrollViewInsets`。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `automaticallyAdjustsScrollIndicatorInsets` （iOS）

控制 iOS 是否应自动调整滚动指示器的内边距。参见 Apple 关于该属性的[文档](https://developer.apple.com/documentation/uikit/uiscrollview/3198043-automaticallyadjustsscrollindica)。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `bounces` （iOS）

为 true 时，如果内容沿滚动方向大于滚动视图，滚动视图在到达内容末尾时会回弹。设为 `false` 时，即使 `alwaysBounce*` props 为 `true` 也会禁用所有回弹。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `bouncesZoom` （iOS）

为 `true` 时，手势可以把缩放推过最小/最大值，手势结束时缩放会动画回到最小/最大值；否则缩放不会超出限制。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `canCancelContentTouches` （iOS）

为 `false` 时，一旦开始追踪，触摸移动就不会尝试拖拽。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `centerContent` （iOS）

为 `true` 时，当内容小于滚动视图边界，滚动视图会自动把内容居中；当内容大于滚动视图时，该属性没有效果。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `contentContainerStyle`

应用于包裹所有子视图的内容容器的样式。示例：

```
return (
  <ScrollView contentContainerStyle={styles.contentContainer}>
  </ScrollView>
);
...
const styles = StyleSheet.create({
  contentContainer: {
    paddingVertical: 20
  }
});
```

**与 `contentInsetAdjustmentBehavior`（iOS）的交互**

通常，`contentContainerStyle` 用来让条目与屏幕边缘或滚动指示器保持间距。当设置了 [`contentInsetAdjustmentBehavior`](#contentinsetadjustmentbehavior-ios)（推荐）时，`padding` 的应用方式与普通的 `<View>` 略有不同：

- **像素值：** 如果某条边应用了安全区内边距，则取 `padding` 与该内边距中**较大的那个**。没有内边距的边（例如表头下方的滚动视图顶部）会保留完整的 `padding`。
- **百分比值：** 在可滚动轴方向上，`padding` 会被直接使用，取代安全区内边距。垂直于可滚动轴的方向上，安全区内边距仍然生效，`padding` 会叠加在它之上。

| 类型 |
| ------------------------------ |
| [View Style](./view-style-props.md) |

### `contentInset` （iOS）

滚动视图内容相对滚动视图边缘的内边距量。

| 类型 | 默认值 |
| -------------------------------------------------------------------- | ---------------------------------------- |
| object: `{top: number, left: number, bottom: number, right: number}` | `{top: 0, left: 0, bottom: 0, right: 0}` |

### `contentInsetAdjustmentBehavior` （iOS）

安全区内边距如何修改滚动视图的内容区域。

- **沿可滚动轴方向**，内边距会变成内容内边距，于是内容会滚动到系统 UI（例如状态栏或主屏幕指示条）之下。
- **垂直于可滚动轴的方向**，除 `'never'` 之外的每个取值都会用内边距为内容容器留白，使内容布局避开系统 UI，例如 iPhone Duo 上的侧栏或横屏时的摄像头挖孔。容器的背景和滚动指示器仍会延伸到屏幕边缘。

在每条边上，来自 [`contentContainerStyle`](#contentcontainerstyle) 的 padding 都会计入内边距，因此内容会位于两者中较大的那个位置。

| 类型 | 默认值 |
| -------------------------------------------------------------- | --------- |
| enum(`'automatic'`, `'scrollableAxes'`, `'never'`, `'always'`) | `'never'` |

### `contentOffset`

用于手动设置起始滚动偏移。

| 类型 | 默认值 |
| ----- | -------------- |
| Point | `{x: 0, y: 0}` |

### `decelerationRate`

一个浮点数，决定用户抬起手指后滚动视图减速的快慢。你也可以使用字符串简写 `"normal"` 和 `"fast"`，它们分别对应 iOS 底层的 `UIScrollViewDecelerationRateNormal` 和 `UIScrollViewDecelerationRateFast` 设置。

- `'normal'` 在 iOS 上为 0.998，在 Android 上为 0.985。
- `'fast'`，在 iOS 上为 0.99，在 Android 上为 0.9。

| 类型 | 默认值 |
| ---------------------------------- | ---------- |
| enum(`'fast'`, `'normal'`), number | `'normal'` |

### `directionalLockEnabled` （iOS）

为 true 时，拖拽过程中 ScrollView 会尝试只锁定为垂直或水平滚动。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `disableIntervalMomentum`

为 true 时，无论手势多快，滚动视图都会停在下一个索引处（相对于释放时的滚动位置）。当页面小于水平 ScrollView 的宽度或垂直 ScrollView 的高度时，这可用于分页。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `disableScrollViewPanResponder`

为 true 时，ScrollView 上默认的 JS 平移响应者会被禁用，ScrollView 内部触摸的完全控制权交给它的子组件。如果启用了 `snapToInterval`，这尤其有用，因为它不遵循常规的触摸模式。在没有 `snapToInterval` 的常规 ScrollView 用例中不要使用它，否则滚动时可能发生意外的触摸。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `endFillColor` （Android）

有时滚动视图占据的空间大于其内容所填充的部分。这种情况下，该 prop 会用一种颜色填充滚动视图的剩余部分，以避免设置背景并产生不必要的过度绘制。这是一项进阶优化，一般场景下并不需要。

| 类型 |
| --------------- |
| [color](./colors.md) |

### `fadingEdgeLength` （Android）

让滚动内容的边缘渐隐。

如果该值大于 `0`，渐隐边缘会根据当前滚动方向和位置相应设置，以指示是否还有更多内容可显示。

| 类型 | 默认值 |
| -------------------------------------------------- | ------- |
| numberobject: `{start: number, end: number}` | `0` |

### `horizontal`

为 `true` 时，滚动视图的子视图会水平排成一行，而不是垂直排成一列。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `indicatorStyle` （iOS）

滚动指示器的样式。

- `'default'` 与 `black` 相同。
- `'black'`，滚动指示器为 `black`。该样式在浅色背景上效果较好。
- `'white'`，滚动指示器为 `white`。该样式在深色背景上效果较好。

| 类型 | 默认值 |
| --------------------------------------- | ----------- |
| enum(`'default'`, `'black'`, `'white'`) | `'default'` |

### `invertStickyHeaders`

粘性表头是否应吸附在 ScrollView 的底部而不是顶部。通常与反转的 ScrollView 配合使用。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `keyboardDismissMode`

决定拖拽时键盘是否被收起。

- `'none'`，拖拽不会收起键盘。
- `'on-drag'`，开始拖拽时收起键盘。

**仅 iOS**

- `'interactive'`，键盘随拖拽交互式收起并与触摸同步移动，向上拖拽会取消收起。Android 不支持该取值，其行为与 `'none'` 相同。

| 类型 | 默认值 |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| enum(`'none'`, `'on-drag'`) Androidenum(`'none'`, `'on-drag'`, `'interactive'`) iOS | `'none'` |

### `keyboardShouldPersistTaps`

决定点按之后键盘应在何时保持可见。

- `'never'`，当键盘已弹出时，点按获得焦点的文本输入框之外会收起键盘。此时子视图不会收到该点按。
- `'always'`，键盘不会自动收起，滚动视图也不会捕获点按，但滚动视图的子视图可以捕获点按。
- `'handled'`，当点按被子视图处理（或被祖先捕获）时，键盘不会自动收起。

| 类型 | 默认值 |
| ---------------------------------------- | --------- |
| enum(`'always'`, `'never'`, `'handled'`) | `'never'` |

### `maintainVisibleContentPosition`

设置后，滚动视图会调整滚动位置，使当前可见且位置在 `minIndexForVisible` 或其之后的第一个子视图位置不变。这对同时向两个方向加载内容的列表很有用，例如聊天会话，否则新消息进来可能导致滚动位置跳动。取值 0 很常见，但也可以用 1 之类的值来跳过加载中的 spinner 或其他不应保持位置的内容。

可选的 `autoscrollToTopThreshold` 可用于：如果在做调整之前用户位于顶部该阈值范围内，则在调整后让内容自动滚动到顶部。这也适用于类似聊天的应用，你希望新消息滚动到位，但如果用户已经往上滚了一段距离，就不希望突然大幅滚动干扰用户。

注意事项 1：在此启用的情况下重排滚动视图中的元素，很可能导致跳动和卡顿。这个问题可以修复，但目前没有相关计划。就目前而言，不要重排使用了该特性的任何 ScrollView 或 List 的内容。

注意事项 2：这依赖原生代码中的 `contentOffset` 和 `frame.origin` 来计算可见性。遮挡、变换以及其他复杂情况不会被纳入内容是否"可见"的判断。

| 类型 |
| ------------------------------------------------------------------------ |
| object: `{minIndexForVisible: number, autoscrollToTopThreshold: number}` |

### `maximumZoomScale` （iOS）

允许的最大缩放比例。

| 类型 | 默认值 |
| ------ | ------- |
| number | `1.0` |

### `minimumZoomScale` （iOS）

允许的最小缩放比例。

| 类型 | 默认值 |
| ------ | ------- |
| number | `1.0` |

### `nestedScrollEnabled` （Android）

为 Android API level 21+ 启用嵌套滚动。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `onContentSizeChange`

当 ScrollView 的可滚动内容视图发生变化时调用。

处理函数会收到两个参数：内容宽度和内容高度 `(contentWidth, contentHeight)`。

它是通过附加到该 ScrollView 所渲染的内容容器上的 onLayout 处理函数实现的。

| 类型 |
| -------- |
| function |

### `onMomentumScrollBegin`

当惯性滚动开始时调用（即 ScrollView 开始滑行时发生的滚动）。

| 类型 |
| -------- |
| function |

### `onMomentumScrollEnd`

当惯性滚动结束时调用（即 ScrollView 滑行至停止时发生的滚动）。

| 类型 |
| -------- |
| function |

### `onScroll`

滚动过程中每帧最多触发一次。事件形状如下（所有未指定类型的值都是数字）：

```js
{
  nativeEvent: {
    contentInset: {bottom, left, right, top},
    contentOffset: {x, y},
    contentSize: {height, width},
    layoutMeasurement: {height, width},
    velocity: {x, y},
    responderIgnoreScroll: boolean,
    zoomScale,
    // iOS only
    targetContentOffset: {x, y}
  }
}
```

| 类型 |
| -------- |
| function |

### `onScrollBeginDrag`

当用户开始拖拽滚动视图时调用。

| 类型 |
| -------- |
| function |

### `onScrollEndDrag`

当用户停止拖拽滚动视图，且视图停止或开始滑行时调用。

| 类型 |
| -------- |
| function |

### `onScrollToTop` （iOS）

当状态栏被点按后滚动视图滚动到顶部时触发。

| 类型 |
| -------- |
| function |

### `overScrollMode` （Android）

用于覆盖 overScroll 模式的默认值。

可能取值：

- `'auto'` - 仅当内容足够大、有意义地滚动时，才允许用户过度滚动该视图。
- `'always'` - 始终允许用户过度滚动该视图。
- `'never'` - 从不允许用户过度滚动该视图。

| 类型 | 默认值 |
| ------------------------------------- | -------- |
| enum(`'auto'`, `'always'`, `'never'`) | `'auto'` |

### `pagingEnabled`

为 true 时，滚动时滚动视图会停在滚动视图尺寸的整数倍处。这可用于水平分页。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `persistentScrollbar` （Android）

使得滚动条在不使用时不会变为透明。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `pinchGestureEnabled` （iOS）

为 true 时，ScrollView 允许使用双指缩放手势进行放大和缩小。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `refreshControl`

一个 RefreshControl 组件，用于为 ScrollView 提供下拉刷新功能。仅适用于垂直的 ScrollView（`horizontal` prop 必须为 `false`）。

参见 [RefreshControl](./refreshcontrol.md)。

| 类型 |
| ------- |
| element |

### `removeClippedSubviews`

:::warning
在某些情况下使用该属性可能导致 bug（内容缺失）——请自行承担风险。
:::

为 `true` 时，屏幕外的子视图会在离屏时从其原生承载的父视图中移除。这可以提升大列表的滚动性能。在 Android 上默认值为 `true`。

| 类型 |
| ------- |
| boolean |

### `scrollEnabled`

为 false 时，视图无法通过触摸交互滚动。

注意，调用 `scrollTo` 始终可以滚动该视图。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `scrollEventThrottle`

限制滚动时滚动事件的触发频率，以毫秒为单位的时间间隔表示。当响应滚动要执行开销较大的工作时，这可能有用。无论设备刷新率如何，小于等于 `16` 的值都会禁用节流。

| 类型 | 默认值 |
| ------ | ------- |
| number | `0` |

### `scrollIndicatorInsets` （iOS）

滚动视图指示器相对滚动视图边缘的内边距量。通常应设为与 `contentInset` 相同的值。

| 类型 | 默认值 |
| -------------------------------------------------------------------- | ---------------------------------------- |
| object: `{top: number, left: number, bottom: number, right: number}` | `{top: 0, left: 0, bottom: 0, right: 0}` |

### `scrollPerfTag` （Android）

用于在该滚动视图上记录滚动性能的标签。它会强制开启惯性事件（参见 sendMomentumEvents）。这开箱并不会做任何事，你需要实现自定义的原生 FpsListener 才有用。

| 类型 |
| ------ |
| string |

### `scrollsChildToFocus` （Android）

为 `true` 时，ScrollView 会自动滚动以把获得焦点的子视图带入可视区域。设为 `false` 可禁用该行为，在焦点变化时手动控制滚动位置。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `scrollToOverflowEnabled` （iOS）

为 `true` 时，可以通过编程方式把滚动视图滚过其内容尺寸。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `scrollsToTop` （iOS）

为 `true` 时，点按状态栏会让滚动视图滚动到顶部。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `showsHorizontalScrollIndicator`

为 `true` 时，显示水平滚动指示器。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `showsVerticalScrollIndicator`

为 `true` 时，显示垂直滚动指示器。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `snapToAlignment`

设置 `snapToInterval` 后，`snapToAlignment` 将定义吸附与滚动视图的对齐关系。

可能取值：

- `'start'` 会把吸附对齐到左侧（水平）或顶部（垂直）。
- `'center'` 会把吸附对齐到中间。
- `'end'` 会把吸附对齐到右侧（水平）或底部（垂直）。

| 类型 | 默认值 |
| ------------------------------------ | --------- |
| enum(`'start'`, `'center'`, `'end'`) | `'start'` |

### `snapToEnd`

与 `snapToOffsets` 配合使用。默认情况下，列表末尾会被视为一个吸附偏移点。把 `snapToEnd` 设为 false 可禁用该行为，允许列表在末尾与最后一个 `snapToOffsets` 偏移点之间自由滚动。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `snapToInterval`

设置后，会使滚动视图停在 `snapToInterval` 值的整数倍处。这可用于对长度小于滚动视图的子视图进行分页。通常与 `snapToAlignment` 和 `decelerationRate="fast"` 组合使用。会覆盖可配置性较低的 `pagingEnabled` prop。

| 类型 |
| ------ |
| number |

### `snapToOffsets`

设置后，会使滚动视图停在指定的偏移点处。这可用于对长度小于滚动视图、尺寸各异的子视图进行分页。通常与 `decelerationRate="fast"` 组合使用。会覆盖可配置性较低的 `pagingEnabled` 和 `snapToInterval` props。

| 类型 |
| --------------- |
| array of number |

### `snapToStart`

与 `snapToOffsets` 配合使用。默认情况下，列表开头会被视为一个吸附偏移点。把 `snapToStart` 设为 `false` 可禁用该行为，允许列表在开头与第一个 `snapToOffsets` 偏移点之间自由滚动。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `stickyHeaderHiddenOnScroll`

设为 `true` 时，向下滚动列表时粘性表头会被隐藏，向上滚动时它会吸附在列表顶部。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `stickyHeaderIndices`

一个子视图索引数组，决定滚动时哪些子视图会吸附在屏幕顶部。例如传入 `stickyHeaderIndices={[0]}` 会使第一个子视图固定在滚动视图顶部。你也可以像 [x,y,z] 那样使用，让多个条目在到达顶部时保持粘性。该属性与 `horizontal={true}` 不兼容。

| 类型 |
| --------------- |
| array of number |

### `zoomScale` （iOS）

滚动视图内容的当前缩放比例。

| 类型 | 默认值 |
| ------ | ------- |
| number | `1.0` |

## 方法

### `flashScrollIndicators()`

```tsx
flashScrollIndicators();
```

短暂显示滚动指示器。

### `scrollTo()`

```tsx
scrollTo(
  options?: {x?: number, y?: number, animated?: boolean} | number,
  deprecatedX?: number,
  deprecatedAnimated?: boolean,
);
```

滚动到给定的 x、y 偏移位置，可以立即滚动，也可以带平滑动画滚动。

**示例：**

`scrollTo({x: 0, y: 0, animated: true})`

:::note
这个怪异的函数签名是因为历史上该函数也接受分开的参数，作为 options 对象的替代方式。由于存在歧义（y 在 x 之前），该用法已被弃用，且不应该使用。
:::

### `scrollToEnd()`

```tsx
scrollToEnd(options?: {animated?: boolean});
```

如果是垂直的 ScrollView，则滚动到底部。如果是水平的 ScrollView，则滚动到右侧。

使用 `scrollToEnd({animated: true})` 获得平滑的动画滚动，使用 `scrollToEnd({animated: false})` 获得立即滚动。如果不传任何 options，`animated` 默认为 `true`。
