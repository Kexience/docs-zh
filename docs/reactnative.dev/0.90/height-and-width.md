---
source_url: https://reactnative.dev/docs/height-and-width
source_hash: sha256:82f3c4b62ee324239a6624e6ba977cf68c18da6ff6c3d22e4f6cdca184bdc97c
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 高度与宽度

组件的高度和宽度决定了它在屏幕上的尺寸。

## 固定尺寸

设置组件尺寸的通用做法，是在样式中加上固定的 `width` 和 `height`。React Native 中的所有尺寸都没有单位，代表的是与密度无关的像素。

```tsx
import {View} from 'react-native';

const FixedDimensionsBasics = () => {
  return (
    <View>
      <View
        style={{
          width: 50,
          height: 50,
          backgroundColor: 'powderblue',
        }}
      />
      <View
        style={{
          width: 100,
          height: 100,
          backgroundColor: 'skyblue',
        }}
      />
      <View
        style={{
          width: 150,
          height: 150,
          backgroundColor: 'steelblue',
        }}
      />
    </View>
  );
};

export default FixedDimensionsBasics;
```

对于尺寸应始终固定为若干点（point）、而不根据屏幕大小计算的组件，这种设置方式很常见。

:::caution
从点到物理测量单位并没有通用的换算关系。这意味着固定尺寸的组件在不同设备和屏幕尺寸上，物理尺寸可能并不相同。不过在大多数使用场景中，这种差异是察觉不到的。
:::

## Flex 尺寸

在组件的样式中使用 `flex`，组件就会根据可用空间动态地伸缩。通常你会用 `flex: 1`，它告诉组件填满所有可用空间，并与同一父元素下的其他组件平均分配。给定的 `flex` 越大，组件相对于其兄弟元素所占的空间比例就越高。

:::info
只有当父元素有大于 `0` 的尺寸时，组件才能扩展填满可用空间。如果父元素既没有固定的 `width` 和 `height`，也没有 `flex`，那么父元素的尺寸会是 `0`，`flex` 子元素也就不可见。
:::

```tsx
import {View} from 'react-native';

const FlexDimensionsBasics = () => {
  return (
    // Try removing the `flex: 1` on the parent View.
    // The parent will not have dimensions, so the children can't expand.
    // What if you add `height: 300` instead of `flex: 1`?
    <View style={{flex: 1}}>
      <View style={{flex: 1, backgroundColor: 'powderblue'}} />
      <View style={{flex: 2, backgroundColor: 'skyblue'}} />
      <View style={{flex: 3, backgroundColor: 'steelblue'}} />
    </View>
  );
};

export default FlexDimensionsBasics;
```

掌握组件的尺寸之后，下一步就是[学习如何把它布局到屏幕上](./flexbox.md)。

## 百分比尺寸

如果你想填满屏幕的某个比例区域，但又**不想**使用 `flex` 布局，那么**可以**在组件样式中使用**百分比值**。与 flex 尺寸类似，百分比尺寸也要求父元素有明确的尺寸。

```tsx
import {View} from 'react-native';

const PercentageDimensionsBasics = () => {
  // Try removing the `height: '100%'` on the parent View.
  // The parent will not have dimensions, so the children can't expand.
  return (
    <View style={{height: '100%'}}>
      <View
        style={{
          height: '15%',
          backgroundColor: 'powderblue',
        }}
      />
      <View
        style={{
          width: '66%',
          height: '35%',
          backgroundColor: 'skyblue',
        }}
      />
      <View
        style={{
          width: '33%',
          height: '50%',
          backgroundColor: 'steelblue',
        }}
      />
    </View>
  );
};

export default PercentageDimensionsBasics;
```
