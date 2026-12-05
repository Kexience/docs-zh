---
source_url: https://reactnative.dev/docs/dimensions
source_hash: sha256:1f90e495d5cb389b317c41bd86e8a6e2d620e7ec201b6dbb155cbbf92993953c
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Dimensions

:::info
[`useWindowDimensions`](./usewindowdimensions.md)是 React 组件的首选 API。与 `Dimensions` 不同，它会在窗口尺寸更新时随之更新。这与 React 的理念配合得很好。
:::

```tsx
import {Dimensions} from 'react-native';
```

你可以使用以下代码获取应用窗口的宽度和高度：

```tsx
const windowWidth = Dimensions.get('window').width;
const windowHeight = Dimensions.get('window').height;
```

:::note
尽管尺寸可以立即获取，但它们可能会变化（例如由于设备旋转、可折叠设备等），所以任何依赖这些常量的渲染逻辑或样式都应尽量在每次渲染时调用此函数，而不是缓存该值（例如使用内联样式，而不是在 `StyleSheet` 中设置值）。
:::

如果你的目标设备是可折叠设备或可以改变屏幕尺寸或应用窗口尺寸的设备，你可以使用 Dimensions 模块中可用的事件监听器，如下面的示例所示。

## 示例

```tsx
import {useState, useEffect} from 'react';
import {
  StyleSheet,
  Text,
  Dimensions,
  type DimensionsPayload,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const windowDimensions = Dimensions.get('window');
const screenDimensions = Dimensions.get('screen');

const App = () => {
  const [dimensions, setDimensions] = useState({
    window: windowDimensions,
    screen: screenDimensions,
  });

  useEffect(() => {
    const subscription = Dimensions.addEventListener(
      'change',
      ({window, screen}: DimensionsPayload) => {
        if (window && screen) {
          setDimensions({window, screen});
        }
      },
    );
    return () => subscription?.remove();
  });

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.header}>Window Dimensions</Text>
        {Object.entries(dimensions.window).map(([key, value]) => (
          <Text>
            {key} - {value}
          </Text>
        ))}
        <Text style={styles.header}>Screen Dimensions</Text>
        {Object.entries(dimensions.screen).map(([key, value]) => (
          <Text>
            {key} - {value}
          </Text>
        ))}
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  header: {
    fontSize: 16,
    marginVertical: 10,
  },
});

export default App;
```

# 参考

## 方法

### `addEventListener()`

```tsx
static addEventListener(
  type: 'change',
  handler: ({
    window,
    screen,
  }: DimensionsPayload) => void,
): EventSubscription;
```

添加事件处理器。支持的事件：

- `change`：当 `Dimensions` 对象中的某个属性变化时触发。事件处理器的参数是一个 [`DimensionsPayload`](#dimensionspayload) 对象。

### `get()`

```tsx
static get(dim: string): DisplayMetrics | DisplayMetricsAndroid;
```

初始尺寸在调用 `runApplication` 之前就已设置，因此它们应该在任何其他 require 运行之前就可用，但之后可能会被更新。

示例：`const {height, width} = Dimensions.get('window');`

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| dim Required | string | 调用 `set` 时定义的尺寸名称。返回该尺寸的值。 |

:::note
在 Android 上，`window` 尺寸会减去状态栏（如果非透明）和底部导航栏的大小。
:::

## 类型定义

### DimensionsPayload

**属性：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| window | [DisplayMetrics](./dimensions.md#displaymetrics) | 可见应用窗口的尺寸。 |
| screen | [DisplayMetrics](./dimensions.md#displaymetrics) | 设备屏幕的尺寸。 |
| windowPhysicalPixels | [DisplayMetricsAndroid](./dimensions.md#displaymetricsandroid) | Android 窗口的物理像素。 |
| screenPhysicalPixels | [DisplayMetricsAndroid](./dimensions.md#displaymetricsandroid) | Android 屏幕的物理像素。 |

### DisplayMetrics

| 类型   |
| ------ |
| object |

**属性：**

| 名称      | 类型   |
| --------- | ------ |
| width     | number |
| height    | number |
| scale     | number |
| fontScale | number |

### DisplayMetricsAndroid

`DisplayMetricsAndroid` 包含所有 [`DisplayMetrics`](./dimensions.md#displaymetrics) 属性以及以下属性：

| 名称       | 类型   |
| ---------- | ------ |
| densityDpi | number |
