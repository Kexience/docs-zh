---
source_url: https://reactnative.dev/docs/flatlist
source_hash: sha256:56924415663d7c498fd2ce63225b73328f0c30912439a461abf954e247e149ec
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# FlatList

用于渲染基础平面列表的高性能接口，支持以下最便捷的特性：

- 完全跨平台。
- 可选的横向模式。
- 可配置的可视性回调。
- 支持头部。
- 支持尾部。
- 支持分隔线。
- 下拉刷新。
- 滚动加载。
- 支持 ScrollToIndex。
- 支持多列。

如果你需要分节支持，请使用 [`<SectionList>`](./sectionlist.md)。

## 示例

#### JavaScript

```tsx
import {View, FlatList, StyleSheet, Text, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DATA = [
  {
    id: 'bd7acbea-c1b1-46c2-aed5-3ad53abb28ba',
    title: 'First Item',
  },
  {
    id: '3ac68afc-c605-48d3-a4f8-fbd91aa97f63',
    title: 'Second Item',
  },
  {
    id: '58694a0f-3da1-471f-bd96-145571e29d72',
    title: 'Third Item',
  },
];

const Item = ({title}) => (
  <View style={styles.item}>
    <Text style={styles.title}>{title}</Text>
  </View>
);

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <FlatList
        data={DATA}
        renderItem={({item}) => <Item title={item.title} />}
        keyExtractor={item => item.id}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight || 0,
  },
  item: {
    backgroundColor: '#f9c2ff',
    padding: 20,
    marginVertical: 8,
    marginHorizontal: 16,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

#### TypeScript

```tsx
import {View, FlatList, StyleSheet, Text, StatusBar} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DATA = [
  {
    id: 'bd7acbea-c1b1-46c2-aed5-3ad53abb28ba',
    title: 'First Item',
  },
  {
    id: '3ac68afc-c605-48d3-a4f8-fbd91aa97f63',
    title: 'Second Item',
  },
  {
    id: '58694a0f-3da1-471f-bd96-145571e29d72',
    title: 'Third Item',
  },
];

type ItemProps = {title: string};

const Item = ({title}: ItemProps) => (
  <View style={styles.item}>
    <Text style={styles.title}>{title}</Text>
  </View>
);

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <FlatList
        data={DATA}
        renderItem={({item}) => <Item title={item.title} />}
        keyExtractor={item => item.id}
      />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight || 0,
  },
  item: {
    backgroundColor: '#f9c2ff',
    padding: 20,
    marginVertical: 8,
    marginHorizontal: 16,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

要渲染多列，请使用 [`numColumns`](./flatlist.md#numcolumns) prop。用这种方式替代 `flexWrap` 布局可以避免与条目高度逻辑发生冲突。

下面是更复杂、可选择的示例。

- 向 `FlatList` 传入 `extraData={selectedId}` 可以确保 `selectedId` 变化时 `FlatList` 会重新渲染。由于 `FlatList` 实现了 `PureComponent`，只有当它的 props 变化时才会重新渲染。在这个示例中 `renderItem` 因为是在内联定义的，每次渲染都会重新创建，但只要 `renderItem` 有一个稳定的引用（例如被 memo 化或定义在组件外部），传入 `extraData` 就是必不可少的，这样才能让 `FlatList` 知道某个外部依赖已更新。
- `keyExtractor` 告知列表使用 `id` 作为 React key，而不是默认的 `key` 属性。

#### JavaScript

```tsx
import {useState} from 'react';
import {
  FlatList,
  StatusBar,
  StyleSheet,
  Text,
  TouchableOpacity,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const DATA = [
  {
    id: 'bd7acbea-c1b1-46c2-aed5-3ad53abb28ba',
    title: 'First Item',
  },
  {
    id: '3ac68afc-c605-48d3-a4f8-fbd91aa97f63',
    title: 'Second Item',
  },
  {
    id: '58694a0f-3da1-471f-bd96-145571e29d72',
    title: 'Third Item',
  },
];

const Item = ({item, onPress, backgroundColor, textColor}) => (
  <TouchableOpacity onPress={onPress} style={[styles.item, {backgroundColor}]}>
    <Text style={[styles.title, {color: textColor}]}>{item.title}</Text>
  </TouchableOpacity>
);

const App = () => {
  const [selectedId, setSelectedId] = useState();

  const renderItem = ({item}) => {
    const backgroundColor = item.id === selectedId ? '#6e3b6e' : '#f9c2ff';
    const color = item.id === selectedId ? 'white' : 'black';

    return (
      <Item
        item={item}
        onPress={() => setSelectedId(item.id)}
        backgroundColor={backgroundColor}
        textColor={color}
      />
    );
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <FlatList
          data={DATA}
          renderItem={renderItem}
          keyExtractor={item => item.id}
          extraData={selectedId}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight || 0,
  },
  item: {
    padding: 20,
    marginVertical: 8,
    marginHorizontal: 16,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

#### TypeScript

```tsx
import {useState} from 'react';
import {
  FlatList,
  StatusBar,
  StyleSheet,
  Text,
  TouchableOpacity,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

type ItemData = {
  id: string;
  title: string;
};

const DATA: ItemData[] = [
  {
    id: 'bd7acbea-c1b1-46c2-aed5-3ad53abb28ba',
    title: 'First Item',
  },
  {
    id: '3ac68afc-c605-48d3-a4f8-fbd91aa97f63',
    title: 'Second Item',
  },
  {
    id: '58694a0f-3da1-471f-bd96-145571e29d72',
    title: 'Third Item',
  },
];

type ItemProps = {
  item: ItemData;
  onPress: () => void;
  backgroundColor: string;
  textColor: string;
};

const Item = ({item, onPress, backgroundColor, textColor}: ItemProps) => (
  <TouchableOpacity onPress={onPress} style={[styles.item, {backgroundColor}]}>
    <Text style={[styles.title, {color: textColor}]}>{item.title}</Text>
  </TouchableOpacity>
);

const App = () => {
  const [selectedId, setSelectedId] = useState<string>();

  const renderItem = ({item}: {item: ItemData}) => {
    const backgroundColor = item.id === selectedId ? '#6e3b6e' : '#f9c2ff';
    const color = item.id === selectedId ? 'white' : 'black';

    return (
      <Item
        item={item}
        onPress={() => setSelectedId(item.id)}
        backgroundColor={backgroundColor}
        textColor={color}
      />
    );
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <FlatList
          data={DATA}
          renderItem={renderItem}
          keyExtractor={item => item.id}
          extraData={selectedId}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: StatusBar.currentHeight || 0,
  },
  item: {
    padding: 20,
    marginVertical: 8,
    marginHorizontal: 16,
  },
  title: {
    fontSize: 32,
  },
});

export default App;
```

这是 [`<VirtualizedList>`](./virtualizedlist.md) 的一层便捷包装，因此它继承了此处未明确列出的那些 props（以及 [`<ScrollView>`](./scrollview.md) 的 props），并附带以下注意事项：

- 内容滚出渲染窗口后，内部 state 不会被保留。请确保所有数据都记录在条目数据中，或记录在 Flux、Redux、Relay 之类的外部 store 中。
- 这是一个 `PureComponent`，意味着只要 `props` 保持浅相等就不会重新渲染。请确保 `renderItem` 函数依赖的所有内容都作为 prop（例如 `extraData`）传入，且在更新后不满足 `===`，否则你的 UI 可能不会随变化更新。这包括 `data` prop 和父组件的 state。
- 为了限制内存占用并实现流畅滚动，内容会在屏幕外异步渲染。这意味着你可能滚动得比填充速度更快，从而短暂看到空白内容。这是一个可以按各应用需求调整的取舍，我们正在幕后努力改进。
- 默认情况下，列表会查找每个条目上的 `key` prop，并用它作为 React key。你也可以提供自定义的 `keyExtractor` prop。

# 参考

## Props

### [VirtualizedList Props](./virtualizedlist.md#props)

继承 [VirtualizedList Props](./virtualizedlist.md#props)。

### （必填） **`renderItem`**

```tsx
renderItem({
  item: ItemT,
  index: number,
  separators: {
    highlight: () => void;
    unhighlight: () => void;
    updateProps: (select: 'leading' | 'trailing', newProps: any) => void;
  }
}): JSX.Element;
```

从 `data` 中取出一个条目并渲染到列表中。

如果你需要，它会提供 `index` 之类的额外元数据，以及一个更通用的 `separators.updateProps` 函数，让你可以设置任意 props 来改变前导分隔线或尾随分隔线的渲染，以应对更常见的 `highlight` 和 `unhighlight`（它们设置 `highlighted: boolean` prop）不足以满足需求的情况。

| 类型 |
| -------- |
| function |

- `item`（Object）：正在渲染的、来自 `data` 的条目。
- `index`（number）：该条目在 `data` 数组中对应的索引。
- `separators`（Object）
  - `highlight`（Function）
  - `unhighlight`（Function）
  - `updateProps`（Function）
    - `select`（enum('leading', 'trailing')）
    - `newProps`（Object）

用法示例：

```tsx
<FlatList
  ItemSeparatorComponent={
    Platform.OS !== 'android' &&
    (({highlighted}) => (
      <View
        style={[style.separator, highlighted && {marginLeft: 0}]}
      />
    ))
  }
  data={[{title: 'Title Text', key: 'item1'}]}
  renderItem={({item, index, separators}) => (
    <TouchableHighlight
      key={item.key}
      onPress={() => this._onPress(item)}
      onShowUnderlay={separators.highlight}
      onHideUnderlay={separators.unhighlight}>
      <View style={{backgroundColor: 'white'}}>
        <Text>{item.title}</Text>
      </View>
    </TouchableHighlight>
  )}
/>
```

### （必填） **`data`**

要渲染的条目数组（或类数组列表）。如果使用其他数据类型，可以直接针对 [`VirtualizedList`](./virtualizedlist.md) 操作。

| 类型 |
| --------- |
| ArrayLike |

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

### `ListFooterComponent`

渲染在所有条目的底部。可以是 React 组件（例如 `SomeComponent`），也可以是 React 元素（例如 `<SomeComponent />`）。

| 类型 |
| ------------------ |
| component, element |

### `ListFooterComponentStyle`

`ListFooterComponent` 内部 View 的样式。

| 类型 |
| ------------------------------ |
| [View Style](./view-style-props.md) |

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

### `ListItemComponent`

每个数据条目都用该元素渲染，作为 `renderItem` 的替代方案。它接收相同的 props，两者都提供时优先于 `renderItem`。

| 类型 |
| ------------------ |
| component, element |

### `columnWrapperStyle`

当 `numColumns > 1` 时，为生成的多条目行提供的可选自定义样式。

| 类型 |
| ------------------------------ |
| [View Style](./view-style-props.md) |

### `extraData`

一个标记属性，用于告知列表重新渲染（因为它实现了 `PureComponent`）。如果你的 `renderItem`、Header、Footer 等函数依赖 `data` prop 之外的任何内容，请把它放在这里，并以不可变的方式对待它。

| 类型 |
| ---- |
| any |

### `getItemLayout`

```tsx
(data, index) => {length: number, offset: number, index: number}
```

`getItemLayout` 是一项可选的优化，如果你提前知道条目的尺寸（高度或宽度），它可以跳过对动态内容的测量。如果你有固定尺寸的条目，`getItemLayout` 会很高效，例如：

```tsx
  getItemLayout={(data, index) => (
    {length: ITEM_HEIGHT, offset: ITEM_HEIGHT * index, index}
  )}
```

对几百个条目的列表来说，加上 `getItemLayout` 可以带来很大的性能提升。如果你设置了 `ItemSeparatorComponent`，记得在偏移量计算中计入分隔线的长度（高度或宽度）。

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
(item: ItemT, index: number) => string;
```

用于为指定索引处的条目提取唯一 key。key 用于缓存，并作为 React key 来追踪条目的重排。默认的提取器会检查 `item.key`，然后检查 `item.id`，最后退回到像 React 那样使用索引。

| 类型 |
| -------- |
| function |

### `numColumns`

只有在 `horizontal={false}` 时才能渲染多列，并且会像 `flexWrap` 布局那样呈之字形排列。所有条目应具有相同高度——不支持瀑布流布局。

| 类型 |
| ------ |
| number |

### `onRefresh`

```tsx
() => void;
```

如果提供，会添加一个标准的 RefreshControl 以实现"下拉刷新"功能。请同时正确设置 `refreshing` prop。

| 类型 |
| -------- |
| function |

### `onViewableItemsChanged`

当行的可视性发生变化时调用，具体由 `viewabilityConfig` prop 定义。

| 类型 |
| ----------------------------------------------------------------------------------------------------- |
| `md (callback: {changed: [ViewToken](./viewtoken.md)[], viewableItems: [ViewToken](./viewtoken.md)[]} => void;` |

### `progressViewOffset`

当需要偏移量才能让加载指示器正确显示时，设置该项。

| 类型 |
| ------ |
| number |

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

### `viewabilityConfig`

关于 flow 类型和更多文档，请参见 [`ViewabilityHelper.js`](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Lists/ViewabilityHelper.js)。

| 类型 |
| ----------------- |
| ViewabilityConfig |

`viewabilityConfig` 接受一个类型为 `ViewabilityConfig` 的对象，它具有以下属性

| 属性 | 类型 |
| -------------------------------- | ------- |
| minimumViewTime | number |
| viewAreaCoveragePercentThreshold | number |
| itemVisiblePercentThreshold | number |
| waitForInteraction | boolean |

`viewAreaCoveragePercentThreshold` 或 `itemVisiblePercentThreshold` 至少需要提供一个。这必须在 `constructor` 中完成，以避免出现以下错误（[参考](https://github.com/react/react-native/issues/17408)）：

```
  Error: Changing viewabilityConfig on the fly is not supported
```

```tsx
constructor (props) {
  super(props)

  this.viewabilityConfig = {
      waitForInteraction: true,
      viewAreaCoveragePercentThreshold: 95
  }
}
```

```tsx
<FlatList
    viewabilityConfig={this.viewabilityConfig}
  ...
```

#### minimumViewTime

触发可视性回调之前，条目必须实际可见的最短时间（毫秒）。数值较大意味着不停下地滚动经过内容不会把该内容标记为可见。

#### viewAreaCoveragePercentThreshold

被部分遮挡的条目要被算作"可见"所必须覆盖的视口百分比，取值 0-100。完全可见的条目始终被视为可见。值为 0 意味着视口中的单个像素就能让条目可见，值为 100 意味着条目必须完全可见或覆盖整个视口才算可见。

#### itemVisiblePercentThreshold

与 `viewAreaCoveragePercentThreshold` 类似，但它考虑的是条目自身可见的百分比，而不是条目所覆盖的可视区域比例。

#### waitForInteraction

在渲染之后用户滚动或调用 `recordInteraction` 之前，没有任何内容被视为可见。

### `viewabilityConfigCallbackPairs`

`ViewabilityConfig`/`onViewableItemsChanged` 对的列表。当其对应的 `ViewabilityConfig` 条件满足时，会调用特定的 `onViewableItemsChanged`。关于 flow 类型和更多文档，请参见 `ViewabilityHelper.js`。

| 类型 |
| -------------------------------------- |
| array of ViewabilityConfigCallbackPair |

## 方法

### `flashScrollIndicators()`

```tsx
flashScrollIndicators();
```

短暂显示滚动指示器。

### `getNativeScrollRef()`

```tsx
getNativeScrollRef(): React.ElementRef<typeof ScrollViewComponent>;
```

提供对底层滚动组件的引用

### `getScrollResponder()`

```tsx
getScrollResponder(): ScrollResponderMixin;
```

提供底层滚动响应者的句柄。

### `getScrollableNode()`

```tsx
getScrollableNode(): any;
```

提供底层滚动节点的句柄。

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

- 'animated'（boolean）- 列表滚动时是否执行动画。默认为 `true`。

### `scrollToIndex()`

```tsx
scrollToIndex: (params: {
  index: number;
  animated?: boolean;
  viewOffset?: number;
  viewPosition?: number;
});
```

滚动到指定索引处的条目，使其定位在可视区域中：`viewPosition` 为 0 时位于顶部，为 1 时位于底部，为 0.5 时居中。

:::note
如果不指定 `getItemLayout` prop，就无法滚动到渲染窗口之外的位置。
:::

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ------ |
| params Required | object |

`params` 的可用键：

- 'animated'（boolean）- 列表滚动时是否执行动画。默认为 `true`。
- 'index'（number）- 要滚动到的索引。必填。
- 'viewOffset'（number）- 用于偏移最终目标位置的固定像素数。
- 'viewPosition'（number）- 值为 `0` 时把 index 指定的条目放在顶部，`1` 放在底部，`0.5` 居中。

### `scrollToItem()`

```tsx
scrollToItem(params: {
  animated?: ?boolean,
  item: Item,
  viewPosition?: number,
});
```

需要对数据做线性扫描——如果可能，请改用 `scrollToIndex`。

:::note
如果不指定 `getItemLayout` prop，就无法滚动到渲染窗口之外的位置。
:::

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ------ |
| params Required | object |

`params` 的可用键：

- 'animated'（boolean）- 列表滚动时是否执行动画。默认为 `true`。
- 'item'（object）- 要滚动到的条目。必填。
- 'viewPosition'（number）

### `scrollToOffset()`

```tsx
scrollToOffset(params: {
  offset: number;
  animated?: boolean;
});
```

滚动到列表中特定的内容像素偏移位置。

**参数：**

| 名称 | 类型 |
| ----------------------------------------------------------- | ------ |
| params Required | object |

`params` 的可用键：

- 'offset'（number）- 要滚动到的偏移量。当 `horizontal` 为 true 时，偏移量是 x 值，其他情况下偏移量是 y 值。必填。
- 'animated'（boolean）- 列表滚动时是否执行动画。默认为 `true`。
