---
source_url: https://reactnative.dev/docs/touchablenativefeedback
source_hash: sha256:0fca34af98b9a33d0a34d9541843ab6e564af5a844023e9843efd7b4a736e7c2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TouchableNativeFeedback

:::tip
如果你在寻找更全面、更面向未来的触摸输入处理方式，请看 [Pressable](./pressable.md) API。
:::

一个让视图正确响应触摸的包装器（仅 Android）。在 Android 上，该组件使用原生 state drawable 来显示触摸反馈。

目前它只支持有一个 View 实例作为子节点，因为它的实现方式是用另一个设置了额外属性的 RCTView 节点实例替换该 View。

原生反馈可触摸组件的背景 drawable 可以通过 `background` 属性自定义。

## 示例

```tsx
import {useState} from 'react';
import {Text, View, StyleSheet, TouchableNativeFeedback} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [rippleColor, setRippleColor] = useState(randomHexColor());
  const [rippleOverflow, setRippleOverflow] = useState(false);
  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <TouchableNativeFeedback
          onPress={() => {
            setRippleColor(randomHexColor());
            setRippleOverflow(!rippleOverflow);
          }}
          background={TouchableNativeFeedback.Ripple(
            rippleColor,
            rippleOverflow,
          )}>
          <View style={styles.touchable}>
            <Text style={styles.text}>TouchableNativeFeedback</Text>
          </View>
        </TouchableNativeFeedback>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const randomHexColor = () => {
  return '#000000'.replace(/0/g, function () {
    return Math.round(Math.random() * 16).toString(16);
  });
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    backgroundColor: 'black',
    paddingHorizontal: 20,
  },
  touchable: {
    flex: 0.33,
    justifyContent: 'center',
    backgroundColor: '#eeeeee',
    borderColor: 'black',
    borderWidth: 1,
  },
  text: {
    alignSelf: 'center',
  },
});

export default App;
```

# 参考

## Props

### [TouchableWithoutFeedback Props](./touchablewithoutfeedback.md#props)

继承 [TouchableWithoutFeedback Props](./touchablewithoutfeedback.md#props)。

### `background`

决定用于显示反馈的背景 drawable 类型。它接受一个带有 `type` 属性的对象，并根据 `type` 携带额外数据。建议使用某个静态方法来生成该字典。

| 类型 |
| ------------------ |
| backgroundPropType |

### `useForeground`

设为 true 可把涟漪效果添加到视图的前景而非背景。当你的某个子视图有自己的背景，或者你正在显示图片且不希望涟漪被它们遮挡时，这很有用。

请先检查 TouchableNativeFeedback.canUseNativeForeground()，因为这仅在 Android 6.0 及以上可用。如果你在更旧的版本上使用它，会收到警告并回退到背景。

| 类型 |
| ---- |
| bool |

### `nextFocusDown` （Android）

TV 下一个焦点向下（参见 View 组件的文档）。

| 类型 |
| ------ |
| number |

### `nextFocusForward` （Android）

TV 下一个焦点向前（参见 View 组件的文档）。

| 类型 |
| ------ |
| number |

### `nextFocusLeft` （Android）

TV 下一个焦点向左（参见 View 组件的文档）。

| 类型 |
| ------ |
| number |

### `nextFocusRight` （Android）

TV 下一个焦点向右（参见 View 组件的文档）。

| 类型 |
| ------ |
| number |

### `nextFocusUp` （Android）

TV 下一个焦点向上（参见 View 组件的文档）。

| 类型 |
| ------ |
| number |

## 方法

### `SelectableBackground()`

```tsx
static SelectableBackground(
  rippleRadius: number | null,
): ThemeAttributeBackgroundPropType;
```

创建一个表示 Android 主题中可选中元素默认背景（`?android:attr/selectableItemBackground`）的对象。`rippleRadius` 参数控制涟漪效果的半径。

### `SelectableBackgroundBorderless()`

```tsx
static SelectableBackgroundBorderless(
  rippleRadius: number | null,
): ThemeAttributeBackgroundPropType;
```

创建一个表示 Android 主题中无边框可选中元素默认背景（`?android:attr/selectableItemBackgroundBorderless`）的对象。在 Android API level 21+ 可用。`rippleRadius` 参数控制涟漪效果的半径。

### `Ripple()`

```tsx
static Ripple(
  color: ColorValue,
  borderless: boolean,
  rippleRadius?: number | null,
): RippleBackgroundPropType;
```

创建一个表示具有指定颜色（作为字符串）的涟漪 drawable 的对象。如果属性 `borderless` 求值为 true，涟漪会渲染到视图边界之外（可参考原生 actionbar 按钮的这种行为）。该背景类型在 Android API level 21+ 可用。

**参数：**

| 名称 | 类型 | 必填 | 描述 |
| ------------ | ------- | -------- | ------------------------------------------- |
| color | string | 是 | 涟漪颜色 |
| borderless | boolean | 是 | 涟漪是否可以渲染到其边界之外 |
| rippleRadius | ?number | 否 | 控制涟漪效果的半径 |

### `canUseNativeForeground()`

```tsx
static canUseNativeForeground(): boolean;
```
