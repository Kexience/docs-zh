---
source_url: https://docs.expo.dev/versions/latest/sdk/view-pager
source_hash: sha256:f77f9b80a752ca855dadf5d30f4ad3cf7948fabaedb9d6963be4510da58c1acb
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-pager-view

一个组件库，提供类似轮播的视图，可以滑动浏览分页内容。

Android、iOS，包含在 Expo Go 中

推荐版本：9.0.7

> [`@expo/ui` 提供了可直接替换的实现](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/pagerview.md)，在 Android 上由 Jetpack Compose 驱动，在 iOS 上由 SwiftUI 驱动，用于替代 `react-native-pager-view`。

`react-native-pager-view` 暴露一个组件，它提供在分页内容之间滚动的布局与手势，就像轮播一样。

## 安装

```sh
# npm
npx expo install react-native-pager-view

# yarn
yarn expo install react-native-pager-view

# pnpm
pnpm expo install react-native-pager-view

# bun
bun expo install react-native-pager-view
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/callstack/react-native-pager-view#linking)操作。

## 示例

```jsx App.js
import { StyleSheet, View, Text } from 'react-native';
import PagerView from 'react-native-pager-view';

export default function MyPager() {
  return (
    <View style={styles.container}>
      <PagerView style={styles.container} initialPage={0}>
        <View style={styles.page} key="1">
          <Text>First page</Text>
          <Text>Swipe ➡️</Text>
        </View>
        <View style={styles.page} key="2">
          <Text>Second page</Text>
        </View>
        <View style={styles.page} key="3">
          <Text>Third page</Text>
        </View>
      </PagerView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  page: {
    justifyContent: 'center',
    alignItems: 'center',
  },
});
```

## 了解更多

[访问官方文档](https://github.com/callstack/react-native-pager-view) — 获取 API 及其用法的完整信息。
