---
source_url: https://docs.expo.dev/versions/latest/sdk/ui/universal
source_hash: sha256:20ac59e7bba54f11acfd6ae783b908ae6dc9c9b2c36585b8bbeb153deb1ed4b7
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Universal

用 @expo/ui 在 Android、iOS 和 web 上构建共享 UI 的跨平台组件。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.1.0

`@expo/ui` 中的通用组件是面向平台原生 UI 工具包的一层单一 API。在 Android 上，它们委托给 [`@expo/ui/jetpack-compose`](./jetpack-compose.md)。在 iOS 上，它们委托给 [`@expo/ui/swift-ui`](./swift-ui.md)。在 web 上，它们是使用 `react-dom` 或 `react-native-web` 的 JS 实现，并按组件挑选以适配相应控件的实现方式。

## 安装

```sh
# npm
npx expo install @expo/ui

# yarn
yarn expo install @expo/ui

# pnpm
pnpm expo install @expo/ui

# bun
bun expo install @expo/ui
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

通用组件仍然必须包在 [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/universal/host.md) 中，但你从包根导入所有内容，包括 `Host`。通用的 `Host` 在 Android 和 iOS 上会分派到平台原生的 host，因此无需直接使用 [`@expo/ui/swift-ui`](./swift-ui.md) 或 [`@expo/ui/jetpack-compose`](./jetpack-compose.md)。

```tsx UniversalExample.tsx
import { useColorScheme } from 'react-native';
import { Host, Column, Button, Text } from '@expo/ui';

export default function UniversalExample() {
  const colorScheme = useColorScheme();

  return (
    <Host style={{ flex: 1 }}>
      <Column spacing={12} alignment="center">
        <Text textStyle={{ color: colorScheme === 'dark' ? '#FFFFFF' : '#000000' }}>
          Hello, world!
        </Text>
        <Button label="Press me" onPress={() => alert('Pressed')} />
      </Column>
    </Host>
  );
}
```

## 可用组件

| 组件 | 说明 |
| --- | --- |
| [`BottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/universal/bottomsheet.md) | 从屏幕底部向上滑出的模态面板。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/universal/button.md) | 具有多种视觉变体的可按压按钮。 |
| [`Checkbox`](https://docs.expo.dev/versions/latest/sdk/ui/universal/checkbox.md) | 表示选中或未选中状态的切换控件。 |
| [`Collapsible`](https://docs.expo.dev/versions/latest/sdk/ui/universal/collapsible.md) | 带标签的可点击标题，用于切换其内容的可见性。 |
| [`Column`](https://docs.expo.dev/versions/latest/sdk/ui/universal/column.md) | 用于通用 @expo/ui 组件的垂直布局容器。 |
| [`FieldGroup`](https://docs.expo.dev/versions/latest/sdk/ui/universal/fieldgroup.md) | 由分组设置风格行组成的可滚动容器。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/universal/host.md) | 包裹通用 @expo/ui 内容的跨平台 Host 组件。 |
| [`Icon`](https://docs.expo.dev/versions/latest/sdk/ui/universal/icon.md) | 平台原生图标——iOS 上为 SF Symbol，Android 上为 Material Symbol。 |
| [`List`](https://docs.expo.dev/versions/latest/sdk/ui/universal/list.md) | 虚拟化的垂直行容器，配合可点击的 ListItem 基础组件使用。 |
| [`Picker`](https://docs.expo.dev/versions/latest/sdk/ui/universal/picker.md) | 具有菜单和滚轮外观的单选输入。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/universal/rnhostview.md) | 用于在 @expo/ui 视图中承载 React Native 视图的跨平台组件。 |
| [`Row`](https://docs.expo.dev/versions/latest/sdk/ui/universal/row.md) | 用于通用 @expo/ui 组件的水平布局容器。 |
| [`ScrollView`](https://docs.expo.dev/versions/latest/sdk/ui/universal/scrollview.md) | 支持垂直或水平滚动的可滚动容器。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/universal/slider.md) | 用于在连续或分步范围内选择数值的控件。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/universal/spacer.md) | 在相邻元素之间产生空白空间的布局间隔组件。 |
| [`Switch`](https://docs.expo.dev/versions/latest/sdk/ui/universal/switch.md) | 在开和关状态之间切换的切换控件。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/universal/text.md) | 用于显示带样式文本内容的组件。 |
| [`TextInput`](https://docs.expo.dev/versions/latest/sdk/ui/universal/textinput.md) | 由原生 SwiftUI 和 Jetpack Compose 组件支持的文本输入，具有与 React Native 兼容的 API。 |

## 何时使用它而不是 `jetpack-compose`/`swift-ui`

-   当你希望同一棵组件树在 Android、iOS 和 web 上无需修改即可运行时，请使用**通用**组件。在 Android 和 iOS 上平台原生的外观与体验得以保留，因为这些组件在底层委托给 Jetpack Compose/SwiftUI。
-   当你需要通用 API 未暴露的平台特定控件、修饰符或行为时，请直接使用 **[`@expo/ui/jetpack-compose`](./jetpack-compose.md)** 或 **[`@expo/ui/swift-ui`](./swift-ui.md)**。
