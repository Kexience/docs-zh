---
source_url: https://reactnative.dev/docs/drawerlayoutandroid
source_hash: sha256:2fcebd19c311b43a8f8e1f2e4422c501a42d2a4d4a06711bde09ba612adf888e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ DrawerLayoutAndroid

:::warning[已弃用]
请改用 [`react-native-drawer-layout`](https://reactnavigation.org/docs/drawer-layout/)。
:::

包装平台 `DrawerLayout` 的 React 组件（仅 Android）。抽屉（通常用于导航）由 `renderNavigationView` 渲染，其直接子元素是主视图（你的内容放在这里）。导航视图初始在屏幕上不可见，但可以从 `drawerPosition` prop 指定的窗口一侧拉入，其宽度可由 `drawerWidth` prop 设置。

## 示例

#### JavaScript

```tsx
import {useRef, useState} from 'react';
import {Button, DrawerLayoutAndroid, Text, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const drawer = useRef(null);
  const [drawerPosition, setDrawerPosition] = useState('left');
  const changeDrawerPosition = () => {
    if (drawerPosition === 'left') {
      setDrawerPosition('right');
    } else {
      setDrawerPosition('left');
    }
  };

  const navigationView = () => (
    <SafeAreaView style={[styles.container, styles.navigationContainer]}>
      <Text style={styles.paragraph}>I'm in the Drawer!</Text>
      <Button
        title="Close drawer"
        onPress={() => drawer.current.closeDrawer()}
      />
    </SafeAreaView>
  );

  return (
    <SafeAreaProvider>
      <DrawerLayoutAndroid
        ref={drawer}
        drawerWidth={300}
        drawerPosition={drawerPosition}
        renderNavigationView={navigationView}>
        <SafeAreaView style={styles.container}>
          <Text style={styles.paragraph}>Drawer on the {drawerPosition}!</Text>
          <Button
            title="Change Drawer Position"
            onPress={() => changeDrawerPosition()}
          />
          <Text style={styles.paragraph}>
            Swipe from the side or press button below to see it!
          </Text>
          <Button
            title="Open drawer"
            onPress={() => drawer.current.openDrawer()}
          />
        </SafeAreaView>
      </DrawerLayoutAndroid>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingHorizontal: 16,
  },
  navigationContainer: {
    backgroundColor: '#ecf0f1',
  },
  paragraph: {
    padding: 16,
    fontSize: 15,
    textAlign: 'center',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useRef, useState} from 'react';
import {
  Button,
  DrawerLayoutAndroid,
  Text,
  StyleSheet,
  View,
} from 'react-native';

type DrawerLayoutAndroidInstance = React.ComponentRef<
  typeof DrawerLayoutAndroid
>;

const App = () => {
  const drawer = useRef<DrawerLayoutAndroidInstance>(null);
  const [drawerPosition, setDrawerPosition] = useState<'left' | 'right'>(
    'left',
  );
  const changeDrawerPosition = () => {
    if (drawerPosition === 'left') {
      setDrawerPosition('right');
    } else {
      setDrawerPosition('left');
    }
  };

  const navigationView = () => (
    <View style={[styles.container, styles.navigationContainer]}>
      <Text style={styles.paragraph}>I'm in the Drawer!</Text>
      <Button
        title="Close drawer"
        onPress={() => drawer.current?.closeDrawer()}
      />
    </View>
  );

  return (
    <DrawerLayoutAndroid
      ref={drawer}
      drawerWidth={300}
      drawerPosition={drawerPosition}
      renderNavigationView={navigationView}>
      <View style={styles.container}>
        <Text style={styles.paragraph}>Drawer on the {drawerPosition}!</Text>
        <Button
          title="Change Drawer Position"
          onPress={() => changeDrawerPosition()}
        />
        <Text style={styles.paragraph}>
          Swipe from the side or press button below to see it!
        </Text>
        <Button
          title="Open drawer"
          onPress={() => drawer.current?.openDrawer()}
        />
      </View>
    </DrawerLayoutAndroid>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    padding: 16,
  },
  navigationContainer: {
    backgroundColor: '#ecf0f1',
  },
  paragraph: {
    padding: 16,
    fontSize: 15,
    textAlign: 'center',
  },
});

export default App;
```

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `drawerBackgroundColor`

指定抽屉的背景色。默认值为 `white`。如果你想设置抽屉的不透明度，请使用 rgba。例如：

```tsx
return (
  <DrawerLayoutAndroid drawerBackgroundColor="rgba(0,0,0,0.5)" />
);
```

| 类型               | 是否必填 |
| ------------------ | -------- |
| [color](./colors.md) | 否       |

### `drawerLockMode`

指定抽屉的锁定模式。抽屉可以锁定在 3 种状态：

- unlocked（默认），表示抽屉会响应触摸手势（打开/关闭）。
- locked-closed，表示抽屉将保持关闭，不响应手势。
- locked-open，表示抽屉将保持打开，不响应手势。抽屉仍然可以通过编程方式打开和关闭（`openDrawer`/`closeDrawer`）。

| 类型                                             | 是否必填 |
| ------------------------------------------------ | -------- |
| enum('unlocked', 'locked-closed', 'locked-open') | 否       |

### `drawerPosition`

指定抽屉将从屏幕的哪一侧滑入。默认设置为 `left`。

| 类型                  | 是否必填 |
| --------------------- | -------- |
| enum('left', 'right') | 否       |

### `drawerWidth`

指定抽屉的宽度，更准确地说，是从窗口边缘拉入的那个视图的宽度。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `keyboardDismissMode`

决定键盘是否会因拖拽而收起。

- 'none'（默认值），拖拽不会收起键盘。
- 'on-drag'，拖拽开始时键盘收起。

| 类型                    | 是否必填 |
| ----------------------- | -------- |
| enum('none', 'on-drag') | 否       |

### `onDrawerClose`

每当导航视图被关闭时调用的函数。

| 类型     | 是否必填 |
| -------- | -------- |
| function | 否       |

### `onDrawerOpen`

每当导航视图被打开时调用的函数。

| 类型     | 是否必填 |
| -------- | -------- |
| function | 否       |

### `onDrawerSlide`

每当与导航视图发生交互时调用的函数。

| 类型     | 是否必填 |
| -------- | -------- |
| function | 否       |

### `onDrawerStateChanged`

当抽屉状态发生变化时调用的函数。抽屉可以处于 3 种状态：

- idle，表示当前没有与导航视图的交互正在发生
- dragging，表示当前正在与导航视图交互
- settling，表示曾与导航视图发生交互，且导航视图正在完成其关闭或打开动画

| 类型     | 是否必填 |
| -------- | -------- |
| function | 否       |

### `renderNavigationView`

将被渲染到屏幕一侧且可以拉入的导航视图。

| 类型     | 是否必填 |
| -------- | -------- |
| function | 是       |

### `statusBarBackgroundColor`

让抽屉占据整个屏幕并绘制状态栏的背景，以便它能打开到状态栏之上。它只对 API 21+ 生效。

| 类型               | 是否必填 |
| ------------------ | -------- |
| [color](./colors.md) | 否       |

## 方法

### `closeDrawer()`

```tsx
closeDrawer();
```

关闭抽屉。

### `openDrawer()`

```tsx
openDrawer();
```

打开抽屉。
