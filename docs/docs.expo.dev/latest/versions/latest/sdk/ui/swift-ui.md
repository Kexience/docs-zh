---
source_url: https://docs.expo.dev/versions/latest/sdk/ui/swift-ui
source_hash: sha256:90f0559d05f3b97dc51bae01f56b7fe78c8d414225d9861076a70c072f5adda0
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# SwiftUI

用 @expo/ui 构建原生 iOS 界面的 SwiftUI 组件。

iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.1.0

`@expo/ui/swift-ui` 中的 SwiftUI 组件让你可以从 React Native 使用 SwiftUI 构建完全原生的 iOS 界面。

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

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

Expo UI 提供了若干可用的 SwiftUI 组件。你可以从 `@expo/ui/swift-ui` 导入它们并在应用中使用。不过，要从 React Native（UIKit）跨越边界进入 SwiftUI，你需要使用 [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/host.md) 组件。[`Host`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/host.md) 是 SwiftUI 视图的容器。可以把它类比为 DOM 中的 [`<svg>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/svg)，或 [`react-native-skia`](https://shopify.github.io/react-native-skia/) 中的 [`<Canvas>`](https://shopify.github.io/react-native-skia/docs/canvas/overview/)。在底层，它使用 [`UIHostingController`](https://developer.apple.com/documentation/swiftui/uihostingcontroller) 在 UIKit 中渲染 SwiftUI 视图。

```tsx
import { Host, Button } from '@expo/ui/swift-ui';

export function SaveButton() {
  return (
    <Host style={{ flex: 1 }}>
      <Button label="Save changes" />
    </Host>
  );
}
```

[使用 SwiftUI 扩展](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/extending.md) — 创建可与 Expo UI 集成的自定义 SwiftUI 组件与修饰符。

[Expo UI iOS Liquid Glass 教程](https://www.youtube.com/watch?v=2wXYLWz3YEQ) — 学习如何使用全新的 Expo UI 在 React Native 应用中构建真正的 SwiftUI 视图。

## 可用组件

| 组件 | 说明 |
| --- | --- |
| [`AccessoryWidgetBackground`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/accessorywidgetbackground.md) | 自适应背景视图，根据 widget 的环境提供标准外观。 |
| [`Alert`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/alert.md) | 用于呈现原生 iOS 警告对话框的 Alert 组件。 |
| [`ArrangementView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/arrangementview.md) | 以自适应布局安排一个主视图和一个次要视图。 |
| [`BottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/bottomsheet.md) | 从屏幕底部呈现内容的 BottomSheet 组件。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/button.md) | 用于显示原生按钮的 Button 组件。 |
| [`ColorPicker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/colorpicker.md) | 用于选择颜色的 ColorPicker 组件。 |
| [`ConfirmationDialog`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/confirmationdialog.md) | 用于呈现确认提示的 ConfirmationDialog 组件。 |
| [`ContextMenu`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/contextmenu.md) | 用于显示上下文菜单的 ContextMenu 组件。 |
| [`ControlGroup`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/controlgroup.md) | 用于对交互式控件分组的 ControlGroup 组件。 |
| [`DatePicker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/datepicker.md) | 用于选择日期和时间的 DatePicker 组件。 |
| [`DisclosureGroup`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/disclosuregroup.md) | 用于显示可展开内容的 DisclosureGroup 组件。 |
| [`Divider`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/divider.md) | 用于创建视觉分隔线的 Divider 组件。 |
| [`Form`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/form.md) | 用于在结构化布局中收集用户输入的 Form 组件。 |
| [`Gauge`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/gauge.md) | 用于以可视化指示器显示进度的 Gauge 组件。 |
| [`Group`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/group.md) | 用于在不影响布局的情况下对视图分组的 Group 组件。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/host.md) | 让 SwiftUI 组件可在 React Native 中使用的 Host 组件。 |
| [`HStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/hstack.md) | 用于横向布局的 HStack 组件。 |
| [`Image`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/image.md) | 用于显示 SF Symbols 的 Image 组件。 |
| [`Label`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/label.md) | 用于显示带图标文本的 Label 组件。 |
| [`LazyHStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/lazyhstack.md) | 用于延迟横向布局的 LazyHStack 组件。 |
| [`LazyVStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/lazyvstack.md) | 用于延迟纵向布局的 LazyVStack 组件。 |
| [`Link`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/link.md) | 用于显示可点击链接的 Link 组件。 |
| [`List`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/list.md) | 用于显示可滚动条目列表的 List 组件。 |
| [`Menu`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/menu.md) | 用于显示下拉菜单的 Menu 组件。 |
| [`Modifiers`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/modifiers.md) | 用于自定义组件外观与行为的视图修饰符。 |
| [`Namespace`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/namespace.md) | 一个允许你在 SwiftUI 中创建 Namespace 的 Namespace 组件 |
| [`NavigationSplitView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/navigationsplitview.md) | 并排显示两列或三列。 |
| [`NavigationStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/navigationstack.md) | 显示一个可以在其上推入其他视图的根视图。 |
| [`Overlay`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/overlay.md) | 用于把内容层叠在另一个视图之上的 Overlay 组件。 |
| [`Picker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/picker.md) | 用于从列表中选取选项的 Picker 组件。 |
| [`Popover`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/popover.md) | 用于在浮动浮层中显示内容的 Popover 组件。 |
| [`ProgressView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/progressview.md) | 用于显示进度指示器的 ProgressView 组件。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/rnhostview.md) | 一个让 React Native 视图可以嵌入 SwiftUI 的组件。 |
| [`ScrollView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/scrollview.md) | 用于可滚动内容的 ScrollView 组件。 |
| [`Section`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/section.md) | 用于在列表和表单中对内容分组的 Section 组件。 |
| [`SecureField`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/securefield.md) | 用于密码输入的 SecureField 组件。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/slider.md) | 用于在范围内选取值的 Slider 组件。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/spacer.md) | 用于弹性间距的 Spacer 组件。 |
| [`SwipeActions`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/swipeactions.md) | 用于为行内容添加前导与尾随滑动操作的 SwipeActions 组件。 |
| [`TabView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/tabview.md) | 用于分页或标签式内容的 TabView 组件。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/text.md) | 用于显示带样式文本的 Text 组件，支持嵌套文本。 |
| [`TextField`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/textfield.md) | 用于文本输入的 TextField 组件。 |
| [`Toggle`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/toggle.md) | 用于显示原生开关的 Toggle 组件。 |
| [`Toolbar`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/toolbar.md) | 把条目放入其所包裹视图的工具栏中。 |
| [`useNativeState`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/usenativestate.md) | 一个创建可观察状态的 React hook，该状态在 JavaScript 与原生 SwiftUI 视图之间共享。 |
| [`VStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/vstack.md) | 用于纵向布局的 VStack 组件。 |
| [`ZStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/zstack.md) | 用于重叠布局的 ZStack 组件。 |

## 示例

### 修饰符

[SwiftUI 修饰符](https://developer.apple.com/documentation/swiftui/view/modifier\(_:\))用于自定义 SwiftUI 组件的外观与行为。Expo UI 也为 SwiftUI 组件提供了修饰符。你可以从 `@expo/ui/swift-ui/modifiers` 导入修饰符，并以数组形式传给 `modifiers` prop。在下面的示例中，[`expo-mesh-gradient`](../mesh-gradient.md) 与 `glassEffect` 修饰符组合起来创建了 Liquid Glass 文本。

> `glassEffect` 修饰符需要 Xcode 26+ 和 iOS 26+。

```tsx GlassEffectExample.tsx
import { Host, Text } from '@expo/ui/swift-ui';
import {
  font,
  glassEffect,
  padding,
} from '@expo/ui/swift-ui/modifiers';
import { MeshGradientView } from 'expo-mesh-gradient';
import { View } from 'react-native';

export default function GlassEffectExample() {
  return (
    <View style={{ flex: 1 }}>
      <MeshGradientView
        style={{ flex: 1 }}
        columns={3}
        rows={3}
        colors={[
          'red',
          'purple',
          'indigo',
          'orange',
          'white',
          'blue',
          'yellow',
          'green',
          'cyan',
        ]}
        points={[
          [0.0, 0.0],
          [0.5, 0.0],
          [1.0, 0.0],
          [0.0, 0.5],
          [0.5, 0.5],
          [1.0, 0.5],
          [0.0, 1.0],
          [0.5, 1.0],
          [1.0, 1.0],
        ]}
      />
      <Host
        style={{
          position: 'absolute',
          top: 0,
          right: 0,
          left: 0,
          bottom: 0,
        }}>
        <Text
          modifiers={[
            font({ size: 32 }),
            padding({
              all: 16,
            }),
            glassEffect({
              glass: {
                variant: 'clear',
              },
            }),
          ]}>
          Glass effect text
        </Text>
      </Host>
    </View>
  );
}
```

### iOS 设置应用

结合 Expo UI 的组件与修饰符，你可以构建出类似 iOS 设置应用的界面。

```tsx SettingsFormExample.tsx
import {
  Button,
  Form,
  Host,
  HStack,
  Image,
  Section,
  Spacer,
  Toggle,
  Text,
} from '@expo/ui/swift-ui';
import {
  background,
  buttonStyle,
  foregroundStyle,
  clipShape,
  frame,
} from '@expo/ui/swift-ui/modifiers';
import { Link } from 'expo-router';
import { useState } from 'react';

export default function SettingsFormExample() {
  const [isAirplaneMode, setIsAirplaneMode] = useState(true);

  return (
    <Host style={{ flex: 1 }}>
      <Form>
        <Section>
          <HStack spacing={8}>
            <Image
              systemName="airplane"
              color="white"
              size={18}
              modifiers={[
                frame({ width: 28, height: 28 }),
                background('#ffa500'),
                clipShape('roundedRectangle'),
              ]}
            />
            <Text>Airplane Mode</Text>
            <Spacer />
            <Toggle
              isOn={isAirplaneMode}
              onIsOnChange={setIsAirplaneMode}
            />
          </HStack>

          <Link href="/wifi" asChild>
            {/* Use buttonStyle('plain') to prevent default blue button styling */}
            <Button modifiers={[buttonStyle('plain')]}>
              <HStack spacing={8}>
                <Image
                  systemName="wifi"
                  color="white"
                  size={18}
                  modifiers={[
                    frame({ width: 28, height: 28 }),
                    background('#007aff'),
                    clipShape('roundedRectangle'),
                  ]}
                />
                {/* Text inside a Link needs an explicit color. A hierarchical style adapts to light and dark mode. */}
                <Text
                  modifiers={[
                    foregroundStyle({
                      type: 'color',
                      color: 'primary',
                    }),
                  ]}>
                  Wi-Fi
                </Text>
                <Spacer />
                <Image
                  systemName="chevron.right"
                  size={14}
                  color="secondary"
                />
              </HStack>
            </Button>
          </Link>
        </Section>
      </Form>
    </Host>
  );
}
```

### 次要文本样式

使用 `foregroundStyle` 应用[分层样式](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/modifiers.md#foregroundstylestyle)，它会让文本显得更浅、更柔和。

```tsx SecondaryTextExample.tsx
import {
  Button,
  Form,
  Host,
  HStack,
  Image,
  List,
  Section,
  Spacer,
  Text,
} from '@expo/ui/swift-ui';
import {
  buttonStyle,
  font,
  foregroundStyle,
  padding,
} from '@expo/ui/swift-ui/modifiers';

export default function SecondaryTextExample() {
  return (
    <Host style={{ flex: 1 }}>
      <Form>
        <Section>
          <List>
            <Button
              onPress={() => console.log('Navigate')}
              modifiers={[buttonStyle('plain')]}>
              <HStack>
                <Text>Night Shift</Text>
                <Spacer />
                <Text
                  modifiers={[
                    foregroundStyle({
                      type: 'hierarchical',
                      style: 'secondary',
                    }),
                    padding({ trailing: 8 }),
                  ]}>
                  22:00 to 07:00
                </Text>
                <Image
                  systemName="chevron.right"
                  size={14}
                  color="#C7C7CC"
                />
              </HStack>
            </Button>
          </List>
          <List>
            <Text
              modifiers={[
                foregroundStyle({
                  type: 'hierarchical',
                  style: 'secondary',
                }),
                font({ size: 14 }),
              ]}>
              Save up to 280.7 MB. This will permanently delete all
              photos and videos kept in the "Recently Deleted"
              album.
            </Text>
          </List>
        </Section>
      </Form>
    </Host>
  );
}
```

### 带图标的滑块

亮度或音量控件的一种常见做法是在 `Slider` 两侧放置图标。

```tsx SliderWithIconsExample.tsx
import { useState } from 'react';
import {
  Form,
  Host,
  HStack,
  Image,
  List,
  Section,
  Slider,
  Spacer,
  Text,
  Toggle,
} from '@expo/ui/swift-ui';
import { padding } from '@expo/ui/swift-ui/modifiers';

export default function SliderWithIconsExample() {
  const [brightness, setBrightness] = useState(0.5);
  const [trueToneEnabled, setTrueToneEnabled] = useState(true);

  return (
    <Host style={{ flex: 1 }}>
      <Form>
        <Section
          header={<Text>Brightness</Text>}
          footer={
            <Text>
              Automatically adapt iPhone display based on ambient
              lighting conditions to make colors appear consistent
              in different environments.
            </Text>
          }>
          <List>
            <HStack modifiers={[padding({ vertical: 6 })]}>
              <Image
                systemName="sun.min.fill"
                size={22}
                color="#8E8E93"
              />
              <Spacer />
              <Slider
                value={brightness}
                onValueChange={setBrightness}
              />
              <Spacer />
              <Image
                systemName="sun.max.fill"
                size={22}
                color="#8E8E93"
              />
            </HStack>
            <Toggle
              label="True Tone"
              isOn={trueToneEnabled}
              onIsOnChange={setTrueToneEnabled}
            />
          </List>
        </Section>
      </Form>
    </Host>
  );
}
```

### 多行列表项

对于带标题和副标题的列表项，使用带 `alignment="leading"` 的 `VStack`。

```tsx MultiLineListItemExample.tsx
import {
  Button,
  Form,
  Host,
  HStack,
  Image,
  List,
  Section,
  Spacer,
  Text,
  VStack,
} from '@expo/ui/swift-ui';
import {
  buttonStyle,
  font,
  foregroundStyle,
  padding,
} from '@expo/ui/swift-ui/modifiers';

export default function MultiLineListItemExample() {
  return (
    <Host style={{ flex: 1 }}>
      <Form>
        <Section>
          <List>
            <HStack>
              <Image
                systemName="safari"
                size={22}
                modifiers={[padding({ trailing: 6 })]}
              />
              <Spacer />
              <Button
                onPress={() => console.log('Navigate')}
                modifiers={[
                  buttonStyle('plain'),
                  padding({ vertical: 6 }),
                ]}>
                <VStack spacing={4} alignment="leading">
                  <Text>Chrome</Text>
                  <Text
                    modifiers={[
                      foregroundStyle({
                        type: 'hierarchical',
                        style: 'secondary',
                      }),
                      font({ size: 14 }),
                    ]}>
                    Last used: Today
                  </Text>
                </VStack>
                <Spacer />
                <Text
                  modifiers={[
                    foregroundStyle({
                      type: 'hierarchical',
                      style: 'secondary',
                    }),
                    font({ size: 16 }),
                  ]}>
                  1.57 GB
                </Text>
                <Image
                  systemName="chevron.right"
                  size={14}
                  color="#C7C7CC"
                />
              </Button>
            </HStack>
          </List>
        </Section>
      </Form>
    </Host>
  );
}
```
