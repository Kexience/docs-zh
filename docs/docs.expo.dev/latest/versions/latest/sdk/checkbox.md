---
source_url: https://docs.expo.dev/versions/latest/sdk/checkbox
source_hash: sha256:f077abfd6459b2fda84a207400d7d6b6336449a41cb9722e9875035412641844
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Checkbox

一个提供基本复选框功能的跨平台 React 组件。

Android、iOS、tvOS、Web，包含在 Expo Go 中

推荐版本：~58.0.2

`expo-checkbox` 为所有平台提供了一个基础的 `boolean` 输入元素。

## 安装

```sh
# npm
npx expo install expo-checkbox

# yarn
yarn expo install expo-checkbox

# pnpm
pnpm expo install expo-checkbox

# bun
bun expo install expo-checkbox
```

## 用法

```tsx Basic Checkbox usage
import { Checkbox } from 'expo-checkbox';
import { useState } from 'react';
import { StyleSheet, Text, View } from 'react-native';

export default function App() {
  const [isChecked, setChecked] = useState(false);

  return (
    <View style={styles.container}>
      <View style={styles.section}>
        <Checkbox style={styles.checkbox} value={isChecked} onValueChange={setChecked} />
        <Text style={styles.paragraph}>Normal checkbox</Text>
      </View>
      <View style={styles.section}>
        <Checkbox
          style={styles.checkbox}
          value={isChecked}
          onValueChange={setChecked}
          color={isChecked ? '#4630EB' : undefined}
        />
        <Text style={styles.paragraph}>Custom colored checkbox</Text>
      </View>
      <View style={styles.section}>
        <Checkbox style={styles.checkbox} disabled value={isChecked} onValueChange={setChecked} />
        <Text style={styles.paragraph}>Disabled checkbox</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginHorizontal: 16,
    marginVertical: 32,
  },
  section: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  paragraph: {
    fontSize: 15,
  },
  checkbox: {
    margin: 8,
  },
});
```

下面展示了 `expo-checkbox` 在 Android 和 iOS 上的外观示例：

图片：Android 和 iOS 上的 Checkbox 组件。

## API

```js
import { Checkbox } from 'expo-checkbox';
```

## 组件

### `Checkbox`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[CheckboxProps](./checkbox.md#checkboxprops)\>

CheckboxProps

### `color`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

复选框的着色或颜色。这会覆盖禁用状态下的不透明样式。

### `disabled`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

如果复选框被禁用，它会变为不透明且无法勾选。

### `onChange`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：(event: NativeSyntheticEvent<[CheckboxEvent](./checkbox.md#checkboxevent)\> | [SyntheticEvent](https://react.dev/reference/react-dom/components/common#react-event-object)<[HTMLInputElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement), [CheckboxEvent](./checkbox.md#checkboxevent)\>) => void

当用户按下复选框时调用的回调。

event: NativeSyntheticEvent<[CheckboxEvent](./checkbox.md#checkboxevent)\> | [SyntheticEvent](https://react.dev/reference/react-dom/components/common#react-event-object)<[HTMLInputElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement), [CheckboxEvent](./checkbox.md#checkboxevent)\>

包含复选框变更的原生事件。

### `onValueChange`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`(value: boolean) => void`

当用户按下复选框时调用的回调。

`value: boolean`

一个布尔值，表示复选框新的选中状态。

### `value`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

表示复选框应渲染为选中还是未选中的值。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 类型

### `CheckboxEvent`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| target | `any` | 在原生平台上，表示事件发生所在元素的 `NodeHandle`。在 Web 上，表示事件发生所在的 DOM 节点。 |
| value | `boolean` | 一个布尔值，表示复选框的当前值。 |
