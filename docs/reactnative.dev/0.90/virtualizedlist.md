---
source_url: https://reactnative.dev/docs/virtualizedlist
source_hash: sha256:74b7ceecd7b50a0ed61c7184c5d750fc29aa4e6dd03075da3278412bde4829f6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# VirtualizedList

更为便捷的 [`<FlatList>`](./flatlist.md) 和 [`<SectionList>`](./sectionlist.md) 组件的基础实现，这两个组件的文档也更完善。一般而言，只有在你需要比 [`FlatList`](./flatlist.md) 提供的更多灵活性时才真正需要用它，例如配合不可变数据而不是普通数组使用。

虚拟化通过维护一个只包含活动条目的有限渲染窗口，并用尺寸合适的空白替换渲染窗口之外的所有条目，从而大幅改善大列表的内存占用和性能。窗口会根据滚动行为自适应，条目会增量渲染：如果离可见区域较远，则以低优先级渲染（在任何进行中的交互之后），否则以高优先级渲染，以尽量减少看到空白的可能。

## 示例

#### JavaScript

```tsx
import {View, VirtualizedList, StyleSheet, Text, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const getItem = (_data, index) => ({
  id: Math.random().toString(12).substring(0),
  title: `Item ${index + 1}`,
});

const getItemCount = _data => 50;

const Item = ({title}) => (
  <View style={styles.item}>
    <Text style={styles.title}>{title}</Text>
  </View>
);

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['top']}>
      <VirtualizedList
        initialNumToRender={4}
        renderItem={({item}) => <Item title={item.title} />}
        keyExtractor={item => item.id}
        getItemCount={getItemCount}
        getItem={getItem}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight,
  },
  item: {
    backgroundColor: '#f9c2ff',
    height: 150,
    justifyContent: 'center',
    marginVertical: 8,
    marginHorizontal: 16,
    padding: 20,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

#### TypeScript

```tsx
import {View, VirtualizedList, StyleSheet, Text, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

type ItemData = {
  id: string;
  title: string;
};

const getItem = (_data: unknown, index: number): ItemData => ({
  id: Math.random().toString(12).substring(0),
  title: `Item ${index + 1}`,
});

const getItemCount = (_data: unknown) => 50;

type ItemProps = {
  title: string;
};

const Item = ({title}: ItemProps) => (
  <View style={styles.item}>
    <Text style={styles.title}>{title}</Text>
  </View>
);

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['top']}>
      <VirtualizedList
        initialNumToRender={4}
        renderItem={({item}) => <Item title={item.title} />}
        keyExtractor={item => item.id}
        getItemCount={getItemCount}
        getItem={getItem}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight,
  },
  item: {
    backgroundColor: '#f9c2ff',
    height: 150,
    justifyContent: 'center',
    marginVertical: 8,
    marginHorizontal: 16,
    padding: 20,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

一些注意事项：

- 内容滚出渲染窗口后，内部 state 不会被保留。请确保所有数据都记录在条目数据中，或记录在 Flux、Redux、Relay 之类的外部 store 中。
- 这是一个 `PureComponent`，意味着只要 `props` 保持浅相等就不会重新渲染。请确保 `renderItem` 函数依赖的所有内容都作为 prop（例如 `extraData`）传入，且在更新后不满足 `===`，否则你的 UI 可能不会随变化更新。这包括 `data` prop 和父组件的 state。
- 为了限制内存占用并实现流畅滚动，内容会在屏幕外异步渲染。这意味着你可能滚动得比填充速度更快，从而短暂看到空白内容。这是一个可以按各应用需求调整的取舍，我们正在幕后努力改进。
- 默认情况下，列表会查找每个条目上的 `key` prop，并用它作为 React key。你也可以提供自定义的 `keyExtractor` prop。

# 参考

## Props

### [ScrollView Props](./scrollview.md#props)

继承 [ScrollView Props](./scrollview.md#props)。

### `data`

传给 `getItem` 和 `getItemCount` 以获取条目的不透明数据类型。

| 类型 |
| ---- |
| any |

### （必填） **`getItem`**

```tsx
(data: any, index: number) => any;
```

用于从任意数据 blob 中提取条目的通用访问器。

| 类型 |
| -------- |
| function |

### （必填） **`getItemCount`**

```tsx
(data: any) => number;
```

确定数据 blob 中有多少个条目。

| 类型 |
| -------- |
| function |

### （必填） **`renderItem`**

```tsx
(info: any) => ?React.Element<any>
```

从 `data` 中取出一个条目并渲染到列表中

| 类型 |
| -------- |
| function |

### `CellRendererComponent`

CellRendererComponent 允许自定义 `renderItem`/`ListItemComponent` 渲染出的单元格在放入底层 ScrollView 时的包装方式。该组件必须接受能向 VirtualizedList 通知单元格内部变化的事件处理函数。

| 类型 |
| ---------------------------------------- |
| `React.ComponentType<CellRendererProps>` |

### `ItemSeparatorComponent`

渲染在每个条目之间，但不在顶部或底部。默认会提供 `highlighted` 和 `leadingItem` props。`renderItem` 提供 `separators.highlight`/`unhighlight` 来更新 `highlighted` prop，但你也可以用 `separators.updateProps` 添加自定义 props。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型 |
| ---------------------------- |
| component, function, element |

### `ListEmptyComponent`

列表为空时渲染。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型 |
| ------------------ |
| component, element |

### `ListItemComponent`

每个数据条目都用该元素渲染。可以是 React 组件类，也可以是渲染函数。

| 类型 |
| ------------------- |
| component, function |

### `ListFooterComponent`

渲染在所有条目的底部。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型 |
| ------------------ |
| component, element |

### `ListFooterComponentStyle`

`ListFooterComponent` 内部 View 的样式。

| 类型 | 必填 |
| ------------- | -------- |
| ViewStyleProp | 否 |

### `ListHeaderComponent`

渲染在所有条目的顶部。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型 |
| ------------------ |
| component, element |

### `ListHeaderComponentStyle`

`ListHeaderComponent` 内部 View 的样式。

| 类型 |
| ------------------------------ |
| [View Style](./view-style-props.md) |

### `debug`

`debug` 会开启额外的日志和可视化覆盖层，帮助调试用法和实现，但会有明显的性能损失。

| 类型 |
| ------- |
| boolean |

### 🗑️ `disableVirtualization`

:::warning[已弃用]
虚拟化提供了显著性能与内存优化，但会完全卸载渲染窗口之外的 React 实例。你只应在调试时禁用它。
:::

| 类型 |
| ------- |
| boolean |

### `extraData`

一个标记属性，用于告知列表重新渲染（因为它实现了 `PureComponent`）。如果你的 `renderItem`、Header、Footer 等函数依赖 `data` prop 之外的任何内容，请把它放在这里，并以不可变的方式对待它。

| 类型 |
| ---- |
| any |

### `getItemLayout`

```tsx
(
  data: any,
  index: number,
) => {length: number, offset: number, index: number}
```

| 类型 |
| -------- |
| function |

### `horizontal`

若为 `true`，条目会水平并排渲染，而不是垂直堆叠。

| 类型 |
| ------- |
| boolean |

### `initialNumToRender`

初始批次要渲染多少个条目。这个数量应足以填满屏幕，但不宜多太多。注意这些条目永远不会作为窗口化渲染的一部分被卸载，以提升滚动到顶部操作的感知性能。

| 类型 | 默认值 |
| ------ | ------- |
| number | `10` |

### `initialScrollIndex`

不从第一个条目开始从顶部渲染，而是从 `initialScrollIndex` 开始。这会禁用"滚动到顶部"优化（该优化让前 `initialNumToRender` 个条目始终渲染），并立即从该初始索引开始渲染条目。需要实现 `getItemLayout`。

| 类型 |
| ------ |
| number |

### `inverted`

反转滚动方向。使用 `-1` 的缩放变换实现。

| 类型 |
| ------- |
| boolean |

### `keyExtractor`

```tsx
(item: any, index: number) => string;
```

用于为指定索引处的条目提取唯一 key。key 用于缓存，并作为 React key 来追踪条目的重排。默认的提取器会检查 `item.key`，然后检查 `item.id`，最后退回到像 React 那样使用索引。

| 类型 |
| -------- |
| function |

### `maxToRenderPerBatch`

每个增量渲染批次最多渲染多少个条目。一次渲染的越多，填充率越好，但响应性可能变差，因为渲染内容可能干扰对按钮点按或其他交互的响应。

| 类型 |
| ------ |
| number |

### `onEndReached`

当滚动位置距离列表的逻辑末尾在 `onEndReachedThreshold` 以内时调用一次。

| 类型 |
| ------------------------------------------- |
| `(info: {distanceFromEnd: number}) => void` |

### `onEndReachedThreshold`

列表尾部边缘与内容末尾之间的距离（以列表可见长度的单位计）需要多近才触发 `onEndReached` 回调。因此，值为 0.5 时，当内容末尾位于列表可见长度的一半以内，就会触发 `onEndReached`。

| 类型 | 默认值 |
| ------ | ------- |
| number | `2` |

### `onRefresh`

```tsx
() => void;
```

如果提供，会添加一个标准的 `RefreshControl` 以实现"下拉刷新"功能。请同时正确设置 `refreshing` prop。

| 类型 |
| -------- |
| function |

### `onScrollToIndexFailed`

```tsx
(info: {
  index: number,
  highestMeasuredFrameIndex: number,
  averageItemLength: number,
}) => void;
```

用于处理滚动到尚未测量的索引时的失败。推荐做法是自行计算偏移量并用 `scrollTo` 滚动，或者尽可能滚远一些，等更多条目渲染后再重试。

| 类型 |
| -------- |
| function |

### `onStartReached`

当滚动位置距离列表的逻辑开头在 `onStartReachedThreshold` 以内时调用一次。

| 类型 |
| --------------------------------------------- |
| `(info: {distanceFromStart: number}) => void` |

### `onStartReachedThreshold`

列表前导边缘与内容开头之间的距离（以列表可见长度的单位计）需要多近才触发 `onStartReached` 回调。因此，值为 0.5 时，当内容开头位于列表可见长度的一半以内，就会触发 `onStartReached`。

| 类型 | 默认值 |
| ------ | ------- |
| number | `2` |

### `onViewableItemsChanged`

当行的可视性发生变化时调用，具体由 `viewabilityConfig` prop 定义。

| 类型 |
| ----------------------------------------------------------------------------------------------------- |
| `md (callback: {changed: [ViewToken](./viewtoken.md)[], viewableItems: [ViewToken](./viewtoken.md)[]}) => void` |

### `persistentScrollbar`

| 类型 |
| ---- |
| bool |

### `progressViewOffset`

当需要偏移量才能让加载指示器正确显示时，设置该项。

| 类型 |
| ------ |
| number |

### `refreshControl`

自定义的刷新控件元素。设置后会覆盖内部构建的默认 `<RefreshControl>` 组件。onRefresh 和 refreshing props 也会被忽略。仅适用于垂直的 VirtualizedList。

| 类型 |
| ------- |
| element |

### `refreshing`

在等待刷新带来的新数据时，把它设为 true。

| 类型 |
| ------- |
| boolean |

### `removeClippedSubviews`

:::warning
在某些情况下使用该属性可能导致 bug（内容缺失）——请自行承担风险。
:::

为 `true` 时，屏幕外的子视图会在离屏时从其原生承载的父视图中移除。这可以提升大列表的滚动性能。在 Android 上默认值为 `true`。

| 类型 |
| ------- |
| boolean |

### `renderScrollComponent`

```tsx
(props: object) => element;
```

渲染自定义的滚动组件，例如使用样式不同的 `RefreshControl`。

| 类型 |
| -------- |
| function |

### `viewabilityConfig`

关于 flow 类型和更多文档，请参见 `ViewabilityHelper.js`。

| 类型 |
| ----------------- |
| ViewabilityConfig |

### `viewabilityConfigCallbackPairs`

`ViewabilityConfig`/`onViewableItemsChanged` 对的列表。当其对应的 `ViewabilityConfig` 条件满足时，会调用特定的 `onViewableItemsChanged`。关于 flow 类型和更多文档，请参见 `ViewabilityHelper.js`。

| 类型 |
| -------------------------------------- |
| array of ViewabilityConfigCallbackPair |

### `updateCellsBatchingPeriod`

低优先级条目渲染批次之间的时间间隔，例如用于渲染离屏幕相当远的条目。填充率与响应性之间的取舍与 `maxToRenderPerBatch` 类似。

| 类型 |
| ------ |
| number |

### `windowSize`

以可见长度为单位，确定在可见区域之外最多渲染多少个条目的长度。因此，如果你的列表填满屏幕，那么 `windowSize={21}`（默认值）会渲染可见屏幕区域，以及视口上下各最多 10 屏的内容。减小该数值会降低内存占用并可能提升性能，但会增加快速滚动时短暂出现未渲染内容空白区域的可能。

| 类型 |
| ------ |
| number |

## 方法

### `flashScrollIndicators()`

```tsx
flashScrollIndicators();
```

### `getScrollableNode()`

```tsx
getScrollableNode(): any;
```

### `getScrollRef()`

```tsx
getScrollRef():
  | React.ElementRef<typeof ScrollView>
  | React.ElementRef<typeof View>
  | null;
```

### `getScrollResponder()`

```tsx
getScrollResponder () => ScrollResponderMixin | null;
```

提供底层滚动响应者的句柄。注意 `this._scrollRef` 可能不是 `ScrollView`，因此在调用前我们需要检查它是否响应 `getScrollResponder`。

### `scrollToEnd()`

```tsx
scrollToEnd(params?: {animated?: boolean});
```

滚动到内容末尾。如果没有 `getItemLayout` prop，可能会出现卡顿。

**参数：**

| 名称 | 类型 |
| ------ | ------ |
| params | object |

`params` 的可用键：

- `'animated'`（boolean）- 列表滚动时是否执行动画。默认为 `true`。

### `scrollToIndex()`

```tsx
scrollToIndex(params: {
  index: number;
  animated?: boolean;
  viewOffset?: number;
  viewPosition?: number;
});
```

可用的 `params` 包括：

- 'index'（number）。必填。
- 'animated'（boolean）。可选。
- 'viewOffset'（number）。可选。
- 'viewPosition'（number）。可选。

### `scrollToItem()`

```tsx
scrollToItem(params: {
  item: ItemT;
  animated?: boolean;
  viewOffset?: number;
  viewPosition?: number;
);
```

可用的 `params` 包括：

- 'item'（Item）。必填。
- 'animated'（boolean）。可选。
- 'viewOffset'（number）。可选。
- 'viewPosition'（number）。可选。

### `scrollToOffset()`

```tsx
scrollToOffset(params: {
  offset: number;
  animated?: boolean;
});
```

滚动到列表中特定的内容像素偏移位置。

参数 `offset` 表示要滚动到的偏移量。当 `horizontal` 为 true 时，偏移量是 x 值，其他情况下偏移量是 y 值。

参数 `animated`（默认 `true`）定义列表滚动时是否执行动画。
