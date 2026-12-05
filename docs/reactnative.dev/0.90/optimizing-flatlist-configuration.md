---
source_url: https://reactnative.dev/docs/optimizing-flatlist-configuration
source_hash: sha256:7af7484f45e6aef53d6e2fd16b9227be21147b27b78c3c1c61a2612ac35ae1b8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 优化 FlatList 配置

## 术语

- **VirtualizedList：**`FlatList` 背后的组件（React Native 对 [`Virtual List`](https://bvaughn.github.io/react-virtualized/#/components/List) 概念的实现。）

- **内存占用：** 关于你的列表有多少信息被存储在内存中，这可能最终导致应用崩溃。

- **响应性：** 应用对交互做出响应的能力。例如响应性低是指你点按了一个组件，它要等一会儿才响应，而不是像预期那样立即响应。

- **空白区域：** 当 `VirtualizedList` 无法足够快地渲染你的项目时，你可能会进入列表中尚未渲染组件的那部分，它们表现为空白区域。

- **视口：** 被渲染为像素的内容可见区域。

- **窗口：** 项目应被挂载的区域，它通常远大于视口。

## Props

下面这些 props 有助于提升 `FlatList` 性能：

### `removeClippedSubviews`

| 类型    | 默认值                                 |
| ------- | -------------------------------------- |
| Boolean | 在 Android 上为 `true`，其他情况下为 `false` |

如果为 `true`，视口之外的视图会自动从原生视图层级中分离。

**优点：** 通过把视口之外的视图排除在原生渲染和绘制遍历之外，减少主线程上花费的时间，从而降低掉帧的风险。

**缺点：** 请注意这种实现可能有 bug，例如内容缺失（主要在 iOS 上观察到），尤其是在你用变换和/或绝对定位做复杂操作时。另外请注意这并不会节省多少内存，因为视图并未被释放，只是被分离。

### `maxToRenderPerBatch`

| 类型   | 默认值 |
| ------ | ------ |
| Number | 10     |

这是一个 `VirtualizedList` prop，可以通过 `FlatList` 传入。它控制每批渲染的项目数量，即每次滚动时渲染的下一块项目。

**优点：** 设置更大的数字意味着滚动时视觉空白区域更少（提高填充率）。

**缺点：** 每批项目更多意味着 JavaScript 执行的时间段更长，可能阻塞其他事件处理（例如按下操作），从而损害响应性。

### `updateCellsBatchingPeriod`

| 类型   | 默认值 |
| ------ | ------ |
| Number | 50     |

`maxToRenderPerBatch` 告知每批渲染的项目数量，而设置 `updateCellsBatchingPeriod` 则告知你的 `VirtualizedList` 批渲染之间的延迟（毫秒），即你的组件渲染窗口化项目的频率。

**优点：** 把这个 prop 与 `maxToRenderPerBatch` 结合使用，你就能例如在频率更低的批次中渲染更多项目，或在频率更高的批次中渲染更少项目。

**缺点：** 批次频率更低可能导致空白区域，批次频率更高可能导致响应性问题。

### initialNumToRender

| 类型   | 默认值 |
| ------ | ------ |
| Number | 10     |

初始要渲染的项目数量。

**优点：** 为每种设备定义刚好覆盖屏幕的项目数量。这能给初始渲染带来很大的性能提升。

**缺点：** 把 `initialNumToRender` 设得太低可能导致空白区域，尤其是在初始渲染时不足以覆盖视口的情况下。

### `windowSize`

| 类型   | 默认值 |
| ------ | ------ |
| Number | 21     |

这里传入的数字是一个测量单位，其中 1 等于你的视口高度。默认值为 21（上方 10 个视口、下方 10 个视口，中间 1 个）。

**优点：** 更大的 `windowSize` 会降低滚动时看到空白区域的可能性。另一方面，更小的 `windowSize` 会减少同时挂载的项目数量，从而节省内存。

**缺点：** 更大的 `windowSize` 意味着更高的内存占用。更小的 `windowSize` 意味着看到空白区域的概率更高。

## 列表项目

下面是一些关于列表项目组件的提示。它们是列表的核心，因此必须够快。

### 使用基础组件

你的组件越复杂，渲染就越慢。尽量在列表项目中避免大量逻辑和嵌套。如果你在应用中大量复用这个列表项目组件，请为你的大型列表单独创建一个组件，并让它尽可能少逻辑、少嵌套。

### 使用轻量组件

你的组件越重，渲染就越慢。避免使用大图片（为列表项目使用裁剪后的版本或缩略图，并尽可能小）。与你的设计团队沟通，在列表中尽可能少用效果、交互和信息。把它们放到项目的详情中展示。

### 使用 `memo()`

`React.memo()` 创建一个记忆化组件，只有在传给组件的 props 发生变化时才会重新渲染。我们可以用这个函数来优化 FlatList 中的组件。

```tsx
import {memo} from 'react';
import {View, Text} from 'react-native';

const MyListItem = memo(
  ({title}: {title: string}) => (
    <View>
      <Text>{title}</Text>
    </View>
  ),
  (prevProps, nextProps) => {
    return prevProps.title === nextProps.title;
  },
);

export default MyListItem;
```

在这个例子中，我们确定 MyListItem 只应在 title 发生变化时重新渲染。我们把比较函数作为第二个参数传给 React.memo()，这样组件只在指定的 prop 变化时才重新渲染。如果比较函数返回 true，组件将不会重新渲染。

### 使用带缓存的优化图片

你可以使用社区包（例如来自 [Dream11](https://github.com/ds-horizon) 的 [@d11/react-native-fast-image](https://github.com/ds-horizon/react-native-fast-image)）来获得性能更好的图片。你列表中的每张图片都是一个 `new Image()` 实例。它越快到达 `loaded` 钩子，你的 JavaScript 线程就能越快重新空闲。

### 使用 `getItemLayout`

如果你所有的列表项目组件高度相同（对于水平列表则是宽度相同），那么提供 [getItemLayout](./flatlist.md#getitemlayout) prop 就能让你的 `FlatList` 无需管理异步布局计算。这是一种非常值得采用的优化技术。

如果你的组件尺寸是动态的，而你确实需要性能，可以考虑询问你的设计团队是否可以进行重新设计以获得更好的性能。

### 使用 `keyExtractor` 或 `key`

你可以为 `FlatList` 组件设置 [`keyExtractor`](./flatlist.md#keyextractor)。这个 prop 用于缓存，并作为 React 的 `key` 跟踪项目的重新排序。

你也可以在项目组件中使用 `key` prop。

### 避免在 `renderItem` 上使用匿名函数

对于函数组件，把 `renderItem` 函数移到返回的 JSX 之外。同时确保它被包在 `useCallback` Hook 中，以防止它在每次渲染时被重新创建。

对于类组件，把 `renderItem` 函数移到 render 函数之外，这样它就不会在每次调用 render 函数时重新创建。

```tsx
const renderItem = useCallback(({item}) => (
   <View key={item.key}>
      <Text>{item.title}</Text>
   </View>
 ), []);

return (
  // ...
  <FlatList data={items} renderItem={renderItem} />;
  // ...
);
```
