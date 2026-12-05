---
source_url: https://reactnative.dev/docs/using-a-listview
source_hash: sha256:3ddda0531eeab2353487f17b981710ca235358773eaa8014a98716061821c439
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用列表视图

React Native 提供了一套用于展示数据列表的组件。一般来说，你会用到 [FlatList](./flatlist.md) 或 [SectionList](./sectionlist.md)。

`FlatList` 组件用于展示一个滚动列表，其中的数据会变化，但结构相似。`FlatList` 很适合展示条目数量可能随时间变化的长列表。与更通用的 [`ScrollView`](./using-a-scrollview.md) 不同，`FlatList` 只渲染当前显示在屏幕上的元素，而不是一次性渲染全部元素。

`FlatList` 组件需要两个属性：`data` 和 `renderItem`。`data` 是列表的信息来源。`renderItem` 从数据源中取出一个条目，返回一个格式化好的组件用于渲染。

下面的示例用硬编码的数据创建了一个基础的 `FlatList`。`data` 属性中的每个条目都会渲染为一个 `Text` 组件。`FlatListBasics` 组件随后渲染 `FlatList` 以及所有的 `Text` 组件。

```tsx
import {FlatList, StyleSheet, Text, View} from 'react-native';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingTop: 22,
  },
  item: {
    padding: 10,
    fontSize: 18,
    height: 44,
  },
});

const FlatListBasics = () => {
  return (
    <View style={styles.container}>
      <FlatList
        data={[
          {key: 'Devin'},
          {key: 'Dan'},
          {key: 'Dominic'},
          {key: 'Jackson'},
          {key: 'James'},
          {key: 'Joel'},
          {key: 'John'},
          {key: 'Jillian'},
          {key: 'Jimmy'},
          {key: 'Julie'},
        ]}
        renderItem={({item}) => <Text style={styles.item}>{item.key}</Text>}
      />
    </View>
  );
};

export default FlatListBasics;
```

如果你想渲染一组按逻辑分节的数据，可能还带有分节标题，类似 iOS 上的 `UITableView`，那么[SectionList](./sectionlist.md) 就是合适的选择。

```tsx
import {SectionList, StyleSheet, Text, View} from 'react-native';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingTop: 22,
  },
  sectionHeader: {
    paddingTop: 2,
    paddingLeft: 10,
    paddingRight: 10,
    paddingBottom: 2,
    fontSize: 14,
    fontWeight: 'bold',
    backgroundColor: 'rgba(247,247,247,1.0)',
  },
  item: {
    padding: 10,
    fontSize: 18,
    height: 44,
  },
});

const SectionListBasics = () => {
  return (
    <View style={styles.container}>
      <SectionList
        sections={[
          {title: 'D', data: ['Devin', 'Dan', 'Dominic']},
          {
            title: 'J',
            data: [
              'Jackson',
              'James',
              'Jillian',
              'Jimmy',
              'Joel',
              'John',
              'Julie',
            ],
          },
        ]}
        renderItem={({item}) => <Text style={styles.item}>{item}</Text>}
        renderSectionHeader={({section}) => (
          <Text style={styles.sectionHeader}>{section.title}</Text>
        )}
        keyExtractor={item => `basicListEntry-${item}`}
      />
    </View>
  );
};

export default SectionListBasics;
```

列表视图最常见的用途之一是展示从服务器获取的数据。要做到这一点，你需要[了解 React Native 中的网络编程](./network.md)。
