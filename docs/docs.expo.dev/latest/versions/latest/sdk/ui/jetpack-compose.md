---
source_url: https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose
source_hash: sha256:cea1b8e6093d2ad9b3e9ee1623bca9584c994d06e9c5b59e85a299183aa7ee82
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Jetpack Compose

用 @expo/ui 构建原生 Android 界面的 Jetpack Compose 组件。

Android，已包含在 Expo Go 中

推荐版本：~58.1.0

`@expo/ui/jetpack-compose` 中的 Jetpack Compose 组件让你可以从 React Native 使用 Jetpack Compose 构建完全原生的 Android 界面。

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

使用 `@expo/ui/jetpack-compose` 中的组件需要把它包在一个 [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/host.md) 组件中。`Host` 是 Jetpack Compose 视图的容器。

```tsx
import { Host, Button } from '@expo/ui/jetpack-compose';

export function SaveButton() {
  return (
    <Host matchContents>
      <Button onClick={() => alert('Saved!')}>Save changes</Button>
    </Host>
  );
}
```

[使用 Jetpack Compose 扩展](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/extending.md) — 创建可与 Expo UI 集成的自定义 Jetpack Compose 组件与修饰符。

## 可用组件

| 组件 | 说明 |
| --- | --- |
| [`AlertDialog`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/alertdialog.md) | 用于显示原生警告对话框的 AlertDialog 组件。 |
| [`Badge`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/badge.md) | 用于显示状态标识与计数的 Badge 组件。 |
| [`BadgedBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/badgedbox.md) | 用于在内容上叠加徽标的 BadgedBox 组件。 |
| [`BasicAlertDialog`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/basicalertdialog.md) | 用于显示带自定义内容对话框的 BasicAlertDialog 组件。 |
| [`Box`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/box.md) | 用于层叠子元素的 Box 组件。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/button.md) | 用于显示原生 Material3 按钮的 Button 组件。 |
| [`Card`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/card.md) | 用于在带样式的容器中显示内容的 Card 组件。 |
| [`Carousel`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/carousel.md) | 用于显示可滚动条目集合的 Carousel 组件。 |
| [`Checkbox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/checkbox.md) | 用于选择控件的 Checkbox 组件。 |
| [`Chip`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/chip.md) | 用于显示紧凑元素的 Chip 组件。 |
| [`Column`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/column.md) | 用于纵向排列子元素的 Column 组件。 |
| [`DateTimePicker`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/datetimepicker.md) | 用于选择日期和时间的 DateTimePicker 组件。 |
| [`Divider`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/divider.md) | 用于创建视觉分隔线的 Divider 组件。 |
| [`DockedSearchBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/dockedsearchbar.md) | 用于显示内联搜索输入框的 DockedSearchBar 组件。 |
| [`DropdownMenu`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/dropdownmenu.md) | 用于显示下拉菜单的 DropdownMenu 组件。 |
| [`ExposedDropdownMenuBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/exposeddropdownmenubox.md) | 用于显示带可自定义锚点的下拉菜单的 ExposedDropdownMenuBox 组件。 |
| [`FloatingActionButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/floatingactionbutton.md) | 遵循 Material Design 3 的 FloatingActionButton 组件。 |
| [`FlowRow`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/flowrow.md) | 用于让子元素横向换行排列的 FlowRow 组件。 |
| [`HorizontalFloatingToolbar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/horizontalfloatingtoolbar.md) | 用于显示浮动操作栏的 HorizontalFloatingToolbar 组件。 |
| [`HorizontalPager`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/horizontalpager.md) | 用于可滑动页面的 HorizontalPager 组件。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/host.md) | 用于衔接 React Native 与 Jetpack Compose 的 Host 组件。 |
| [`Icon`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/icon.md) | 用于显示图标的 Icon 组件。 |
| [`IconButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/iconbutton.md) | 用于显示原生 Material3 图标按钮的 IconButton 组件。 |
| [`Image`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/image.md) | 用于显示图片的 Image 组件。 |
| [`LazyColumn`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/lazycolumn.md) | 用于显示可滚动列表的 LazyColumn 组件。 |
| [`LazyRow`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/lazyrow.md) | 用于显示横向滚动列表的 LazyRow 组件。 |
| [`ListItem`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/listitem.md) | 用于显示结构化列表条目的 ListItem 组件。 |
| [`LoadingIndicator`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/loadingindicator.md) | 用于显示加载状态的加载指示器组件。 |
| [`Material Colors`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/colors.md) | 从 JavaScript 读取 Material 3 调色板（包括 Material 3 Dynamic Colors）。 |
| [`ModalBottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/bottomsheet.md) | 从屏幕底部呈现内容的 ModalBottomSheet 组件。 |
| [`Modifiers`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/modifiers.md) | 用于 @expo/ui 组件的布局修饰符。 |
| [`NavigationBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/navigationbar.md) | 用于 Material 3 底部导航的 NavigationBar 组件。 |
| [`Progress indicators`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/progress.md) | 用于显示操作状态的进度指示器组件。 |
| [`PullToRefreshBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/pulltorefreshbox.md) | 用于下拉刷新交互的 PullToRefreshBox 组件。 |
| [`RadioButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/radiobutton.md) | 用于单选控件的 RadioButton 组件。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/rnhostview.md) | 一个让 React Native 视图可以嵌入 Jetpack Compose 的组件。 |
| [`Row`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/row.md) | 用于横向排列子元素的 Row 组件。 |
| [`SearchBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/searchbar.md) | 用于搜索输入功能的 SearchBar 组件。 |
| [`SegmentedButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/segmentedbutton.md) | 用于单选或多选的分段按钮组件。 |
| [`Shape`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/shape.md) | 用于绘制几何形状的 Shape 组件。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/slider.md) | 用于在范围内选取值的 Slider 组件。 |
| [`Snackbar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/snackbar.md) | 在屏幕底部短暂出现的通知，在不打断用户的情况下提供反馈。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/spacer.md) | 用于在元素之间添加弹性空间的 Spacer 组件。 |
| [`SplitButtonLayout`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/splitbuttonlayout.md) | 用于在主操作按钮旁放置相关操作按钮的 SplitButtonLayout 组件。 |
| [`Surface`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/surface.md) | 用于带样式内容容器的 Surface 组件。 |
| [`Switch`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/switch.md) | 用于开关控件的 Switch 组件。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/text.md) | 用于显示带样式文本的 Text 组件。 |
| [`TextField`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/textfield.md) | 用于原生 Material3 文本输入的 TextField 组件。 |
| [`ToggleButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/togglebutton.md) | 用于显示原生 Material3 切换按钮的 ToggleButton 组件。 |
| [`Tooltip`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/tooltip.md) | 用于在长按时显示上下文信息的 Tooltip 组件。 |
| [`TopAppBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/topappbar.md) | 用于显示标题、导航图标和操作项的 TopAppBar 组件。 |
| [`useNativeState`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/usenativestate.md) | 一个创建可观察状态的 React hook，该状态在 JavaScript 与原生 Jetpack Compose 视图之间共享。 |

## 示例

### 修饰符

修饰符通过 `modifiers` prop 按数组顺序应用。把 `background` 放在 `paddingAll` 之前，这样内边距会位于背景之内而不是之外。

```tsx ComposeModifiersExample.tsx
import { Column, Host, Text } from '@expo/ui/jetpack-compose';
import {
  background,
  border,
  fillMaxWidth,
  paddingAll,
  shadow,
} from '@expo/ui/jetpack-compose/modifiers';

export default function ComposeModifiersExample() {
  return (
    <Host style={{ flex: 1 }}>
      <Column
        verticalArrangement={{ spacedBy: 16 }}
        modifiers={[paddingAll(16)]}>
        <Text
          color="#FFFFFF"
          modifiers={[
            fillMaxWidth(),
            shadow(4),
            background('#6750A4'),
            paddingAll(16),
          ]}>
          Background, shadow and padding
        </Text>
        <Text
          color="#1D192B"
          modifiers={[
            fillMaxWidth(),
            background('#E8DEF8'),
            border(2, '#6750A4'),
            paddingAll(16),
          ]}>
          Background, border and padding
        </Text>
      </Column>
    </Host>
  );
}
```

### 设置界面

把 `ListItem` 的各个插槽与 `Switch` 和 `Icon` 组合起来，即可构建 Material 3 设置界面。

```tsx ComposeSettingsScreenExample.tsx
import {
  Column,
  Host,
  Icon,
  ListItem,
  Switch,
  Text,
  useMaterialColors,
} from '@expo/ui/jetpack-compose';
import ChevronRight from '@expo/material-symbols/chevron_right.xml';
import Flight from '@expo/material-symbols/flight.xml';
import Wifi from '@expo/material-symbols/wifi.xml';
import { useState } from 'react';

export default function ComposeSettingsScreenExample() {
  const [airplaneMode, setAirplaneMode] = useState(true);
  const colors = useMaterialColors();

  return (
    <Host style={{ flex: 1 }}>
      <Column>
        <ListItem>
          <ListItem.LeadingContent>
            <Icon
              source={Flight}
              tint={colors.onSurfaceVariant}
              contentDescription="Airplane mode"
            />
          </ListItem.LeadingContent>
          <ListItem.HeadlineContent>
            <Text>Airplane mode</Text>
          </ListItem.HeadlineContent>
          <ListItem.TrailingContent>
            <Switch
              value={airplaneMode}
              onCheckedChange={setAirplaneMode}
            />
          </ListItem.TrailingContent>
        </ListItem>
        <ListItem>
          <ListItem.LeadingContent>
            <Icon
              source={Wifi}
              tint={colors.onSurfaceVariant}
              contentDescription="Wi-Fi"
            />
          </ListItem.LeadingContent>
          <ListItem.HeadlineContent>
            <Text>Wi-Fi</Text>
          </ListItem.HeadlineContent>
          <ListItem.SupportingContent>
            <Text>Expo Guest</Text>
          </ListItem.SupportingContent>
          <ListItem.TrailingContent>
            <Icon
              source={ChevronRight}
              tint={colors.onSurfaceVariant}
              contentDescription="Open"
            />
          </ListItem.TrailingContent>
        </ListItem>
      </Column>
    </Host>
  );
}
```

### 亮度行

亮度或音量控件的一种常见做法是在 `Slider` 两侧放置图标。给 `Slider` 加上 `weight` 修饰符，让它占用图标之外的剩余空间。

```tsx ComposeBrightnessRowExample.tsx
import {
  Host,
  Icon,
  Row,
  Slider,
  useMaterialColors,
} from '@expo/ui/jetpack-compose';
import {
  paddingAll,
  weight,
} from '@expo/ui/jetpack-compose/modifiers';
import BacklightHigh from '@expo/material-symbols/backlight_high.xml';
import BacklightLow from '@expo/material-symbols/backlight_low.xml';
import { useState } from 'react';

export default function ComposeBrightnessRowExample() {
  const [brightness, setBrightness] = useState(0.5);
  const colors = useMaterialColors();

  return (
    <Host style={{ flex: 1 }}>
      <Row
        verticalAlignment="center"
        horizontalArrangement={{ spacedBy: 12 }}
        modifiers={[paddingAll(16)]}>
        <Icon
          source={BacklightLow}
          tint={colors.onSurfaceVariant}
          contentDescription="Dimmer"
        />
        <Slider
          value={brightness}
          onValueChange={setBrightness}
          modifiers={[weight(1)]}
        />
        <Icon
          source={BacklightHigh}
          tint={colors.onSurfaceVariant}
          contentDescription="Brighter"
        />
      </Row>
    </Host>
  );
}
```

### 次要文本

第二行使用 `ListItem.SupportingContent`，并使用 `useMaterialColors` 获取跟随浅色与深色主题的文本颜色。

```tsx ComposeSecondaryTextExample.tsx
import {
  Column,
  Host,
  ListItem,
  Text,
  useMaterialColors,
} from '@expo/ui/jetpack-compose';

export default function ComposeSecondaryTextExample() {
  const colors = useMaterialColors();

  return (
    <Host style={{ flex: 1 }}>
      <Column>
        <ListItem>
          <ListItem.HeadlineContent>
            <Text>Chrome</Text>
          </ListItem.HeadlineContent>
          <ListItem.SupportingContent>
            <Text color={colors.onSurfaceVariant}>
              Last used: Today
            </Text>
          </ListItem.SupportingContent>
          <ListItem.TrailingContent>
            <Text color={colors.onSurfaceVariant}>1.57 GB</Text>
          </ListItem.TrailingContent>
        </ListItem>
      </Column>
    </Host>
  );
}
```
