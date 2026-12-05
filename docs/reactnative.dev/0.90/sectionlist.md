---
source_url: https://reactnative.dev/docs/sectionlist
source_hash: sha256:96ff6664ccb175cb843d14982ef0accbaaa89bc95669256913b81b102bf6fada
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# SectionList

用于渲染分节列表的高性能接口，支持最实用的特性：

- 完全跨平台。
- 可配置的可见性回调。
- 支持列表头部。
- 支持列表尾部。
- 支持项目分隔符。
- 支持分节头部。
- 支持分节分隔符。
- 支持异构数据和项目渲染。
- 下拉刷新。
- 滚动加载。

如果你不需要分节支持、想要更简单的接口，请使用 [`<FlatList>`](./flatlist.md)。

## 示例

```tsx
import {StyleSheet, Text, View, SectionList, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DATA = [
  {
    title: 'Main dishes',
    data: ['Pizza', 'Burger', 'Risotto'],
  },
  {
    title: 'Sides',
    data: ['French Fries', 'Onion Rings', 'Fried Shrimps'],
  },
  {
    title: 'Drinks',
    data: ['Water', 'Coke', 'Beer'],
  },
  {
    title: 'Desserts',
    data: ['Cheese Cake', 'Ice Cream'],
  },
];

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container} edges={['top']}>
      <SectionList
        sections={DATA}
        keyExtractor={(item, index) => item + index}
        renderItem={({item}) => (
          <View style={styles.item}>
            <Text style={styles.title}>{item}</Text>
          </View>
        )}
        renderSectionHeader={({section: {title}}) => (
          <Text style={styles.header}>{title}</Text>
        )}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingTop: StatusBar.currentHeight,
    marginHorizontal: 16,
  },
  item: {
    backgroundColor: '#f9c2ff',
    padding: 20,
    marginVertical: 8,
  },
  header: {
    fontSize: 32,
    backgroundColor: '#fff',
  },
  title: {
    fontSize: 24,
  },
});

export default App;
```

这是 [`<VirtualizedList>`](./virtualizedlist.md) 的便捷包装，因此会继承此处未明确列出的那些 props（以及 [`<ScrollView>`](./scrollview.md) 的 props），并带有以下注意事项：

- 当内容滚出渲染窗口时，内部 state 不会被保留。请确保你的所有数据都记录在项目数据或外部存储（如 Flux、Redux 或 Relay）中。
- 这是一个 `PureComponent`，意味着如果 `props` 保持浅相等，它就不会重新渲染。请确保你的 `renderItem` 函数依赖的所有内容都作为 prop（例如 `extraData`）传入，并且在更新后不等于（`===`）之前的值，否则你的 UI 可能不会在变化时更新。这包括 `data` prop 和父组件的 state。
- 为了限制内存占用并实现平滑滚动，内容会在离屏状态下异步渲染。这意味着有可能滚动速度快于填充速度，从而短暂看到空白内容。这是一个可以根据每个应用需求调整的折中，我们正在幕后改进它。
- 默认情况下，列表会查找每个项目上的 `key` prop，并将其用作 React key。或者，你可以提供自定义的 `keyExtractor` prop。

# 参考

## Props

### [VirtualizedList Props](./virtualizedlist.md#props)

继承 [VirtualizedList Props](./virtualizedlist.md#props)。

### （必填）**`renderItem`**

每个分节中每个项目的默认渲染器。可以按分节分别覆盖。应返回一个 React 元素。

| 类型     |
| -------- |
| function |

渲染函数将接收一个带有以下键的对象：

- 'item'（object）——本节 `data` 键中指定的项目对象
- 'index'（number）——项目在分节内的索引。
- 'section'（object）——`sections` 中指定的完整分节对象。
- 'separators'（object）——一个带有以下键的对象：
  - 'highlight'（function）——`() => void`
  - 'unhighlight'（function）——`() => void`
  - 'updateProps'（function）——`(select, newProps) => void`
    - 'select'（enum）——可选值为 'leading'、'trailing'
    - 'newProps'（object）

### （必填）**`sections`**

要渲染的实际数据，类似 [`FlatList`](./flatlist.md) 中的 `data` prop。

| 类型                                        |
| ------------------------------------------- |
| array of [Section](./sectionlist.md#section)s |

### `extraData`

一个标记属性，用于告知列表重新渲染（因为它实现了 `PureComponent`）。如果你的 `renderItem`、Header、Footer 等任何函数依赖于 `data` prop 之外的内容，请把它放在这里并当作不可变数据处理。

| 类型 |
| ---- |
| any  |

### `initialNumToRender`

初始批次要渲染多少个项目。这应足以填满屏幕，但不要多太多。请注意，这些项目在窗口化渲染中永远不会被卸载，以提升滚动到顶部操作的感知性能。

| 类型   | 默认值 |
| ------ | ------ |
| number | `10`   |

### `inverted`

反转滚动方向。使用 -1 的缩放变换。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `ItemSeparatorComponent`

渲染在每个项目之间，但不在顶部或底部。默认提供 `highlighted`、`section` 以及 `[leading/trailing][Item/Section]` 这些 props。`renderItem` 提供 `separators.highlight`/`unhighlight`，它们会更新 `highlighted` prop，但你也可以用 `separators.updateProps` 添加自定义 props。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型                         |
| ---------------------------- |
| component, function, element |

### `keyExtractor`

用于为指定索引处的给定项目提取唯一 key。key 用于缓存，并作为 React key 跟踪项目的重新排序。默认提取器会检查 `item.key`，然后检查 `item.id`，最后像 React 那样回退到使用索引。请注意，这会为每个项目设置 key，但每个整体分节仍然需要自己的 key。

| 类型                                    |
| --------------------------------------- |
| (item: object, index: number) => string |

### `ListEmptyComponent`

在列表为空时渲染。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型               |
| ------------------ |
| component, element |

### `ListFooterComponent`

渲染在列表的最末尾。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型               |
| ------------------ |
| component, element |

### `ListHeaderComponent`

渲染在列表的最开头。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型               |
| ------------------ |
| component, element |

### `onRefresh`

如果提供，将添加一个标准的 RefreshControl 以实现“下拉刷新”功能。请确保同时正确设置 `refreshing` prop。要让 RefreshControl 从顶部偏移（例如偏移 100 pts），请使用 `progressViewOffset={100}`。

| 类型     |
| -------- |
| function |

### `onViewableItemsChanged`

当行的可见性发生变化时调用，可见性由 `viewabilityConfig` prop 定义。

| 类型                                                                                                  |
| ----------------------------------------------------------------------------------------------------- |
| `md (callback: {changed: [ViewToken](./viewtoken.md)[], viewableItems: [ViewToken](./viewtoken.md)[]}) => void` |

### `refreshing`

在等待刷新得到新数据期间将其设为 true。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `removeClippedSubviews`

:::warning
使用此属性在某些情况下可能导致 bug（内容缺失）——请自行承担风险。
:::

当为 `true` 时，离屏的子视图在离屏时会从其原生父视图（superview）中移除。这可能改善大型列表的滚动性能。在 Android 上默认值为 `true`。

| 类型    |
| ------- |
| boolean |

### `renderSectionFooter`

渲染在每个分节的底部。

| 类型                                                                      |
| ------------------------------------------------------------------------- |
| `md (info: {section: [Section](./sectionlist.md#section)}) => element ｜ null` |

### `renderSectionHeader`

渲染在每个分节的顶部。在 iOS 上，这些默认会吸附在 `ScrollView` 的顶部。参见 `stickySectionHeadersEnabled`。

| 类型                                                                      |
| ------------------------------------------------------------------------- |
| `md (info: {section: [Section](./sectionlist.md#section)}) => element ｜ null` |

### `SectionSeparatorComponent`

渲染在每个分节的顶部和底部（注意这与 `ItemSeparatorComponent` 不同，后者只在项目之间渲染）。它们用于把分节与其上下的头部区分开，通常与 `ItemSeparatorComponent` 具有相同的突出显示响应。它还会接收 `highlighted`、`[leading/trailing][Item/Section]` 以及来自 `separators.updateProps` 的任何自定义 props。

| 类型               |
| ------------------ |
| component, element |

### `stickySectionHeadersEnabled`

让分节头部吸附在屏幕顶部，直到下一个头部把它推走。仅在 iOS 上默认启用，因为那是该平台的标准做法。

| 类型    | 默认值                                                                                              |
| ------- | ---------------------------------------------------------------------------------------------------- |
| boolean | `false` Android`true` iOS |

## 方法

### `flashScrollIndicators()` （iOS）

```tsx
flashScrollIndicators();
```

短暂显示滚动指示器。

### `recordInteraction()`

```tsx
recordInteraction();
```

告知列表发生了一次交互，这应会触发可见性计算，例如当 `waitForInteractions` 为 true 且用户尚未滚动时。这通常由点按项目或导航操作调用。

### `scrollToLocation()`

```tsx
scrollToLocation(params: SectionListScrollParams);
```

滚动到位于可视区域中指定 `sectionIndex` 和 `itemIndex`（在分节内）的项目，其中 `viewPosition` 设为 `0` 时将其置于顶部（可能会被吸顶头部遮挡），`1` 置于底部，`0.5` 居中。

:::note
如果不指定 `getItemLayout` 或 `onScrollToIndexFailed` prop，你无法滚动到渲染窗口之外的位置。
:::

**参数：**

| 名称 | 类型 |
| --- | --- |
| params Required | object |

有效的 `params` 键为：

- 'animated'（boolean）——列表在滚动时是否应执行动画。默认为 `true`。
- 'itemIndex'（number）——要滚动到的项目在分节内的索引。必填。
- 'sectionIndex'（number）——包含要滚动到的项目的分节索引。必填。
- 'viewOffset'（number）——用于偏移最终目标位置的固定像素数，例如用于补偿吸顶头部。
- 'viewPosition'（number）——值为 `0` 时把索引指定的项目置于顶部，`1` 置于底部，`0.5` 居中。

## 类型定义

### Section

一个对象，用于指明给定分节要渲染的数据。

| 类型 |
| ---- |
| any  |

**属性：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| data Required | array | 用于在该分节中渲染项目的数据。对象数组，类似 [`FlatList` 的 data prop](./flatlist.md#required-data)。 |
| key | string | 可选 key，用于跟踪分节的重新排序。如果你不打算重新排序分节，默认会使用数组索引。 |
| renderItem | function | 可选，为该分节定义任意项目渲染器，覆盖列表默认的 [`renderItem`](./sectionlist.md#requiredrenderitem)。 |
| ItemSeparatorComponent | component, element | 可选，为该分节定义任意项目分隔符，覆盖列表默认的 [`ItemSeparatorComponent`](./sectionlist.md#itemseparatorcomponent)。 |
| keyExtractor | function | 可选，为该分节定义任意 key 提取器，覆盖默认的 [`keyExtractor`](./sectionlist.md#keyextractor)。 |
