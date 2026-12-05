---
source_url: https://docs.expo.dev/versions/latest/sdk/ui
source_hash: sha256:1f997c06557ac80586c3e3b54a49bdb483bea795382ae5beb3ad4dc86c67539d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo UI

一组让你可以直接用 Jetpack Compose 和 SwiftUI 从 React 构建 UI 的组件。

Android、iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.1.0

`@expo/ui` 是一组原生输入组件，让你可以用 Jetpack Compose 和 SwiftUI 构建完全原生的界面。它旨在提供典型应用所需的常用特性与组件。

## 特性

-   **原生原语（Native primitives）**：Expo UI 不是又一个 UI 库。它把 Jetpack Compose 和 SwiftUI 的原语带到 React Native。
-   **一一映射**：组件与其原生对应物一一对应。浏览 Jetpack Compose 和 SwiftUI 组件目录，见下文的[可用组件](./ui.md#available-components)。
-   **支持整个应用**：Expo UI 在组件层级集成。你可以用它写整个应用，也可以逐个屏幕地采用它。你还可以混合使用 [React Native 组件](https://reactnative.dev/docs/components-and-apis)、[DOM 组件](https://docs.expo.dev/guides/dom-components.md)以及用 [`react-native-skia`](https://shopify.github.io/react-native-skia/) 绘制的 2D 组件。

## 可用平台

组件可用于以下平台：

-   **[Jetpack Compose](ui/jetpack-compose.md)**：用 Jetpack Compose 组件构建原生 Android 界面
-   **[SwiftUI](ui/swift-ui.md)**：用 SwiftUI 组件构建原生 iOS 界面
-   **[Universal](ui/universal.md)**：跨平台组件，同一份源码即可在 Android、iOS 和 Web 上运行

当你希望同一棵组件树在 Android、iOS 和 Web 上无需修改即可运行时，请从 **[Universal](ui/universal.md)** 开始。当你需要 universal API 未覆盖的平台专属控件、修饰符或行为时，可直接使用 **[Jetpack Compose](ui/jetpack-compose.md)** 或 **[SwiftUI](ui/swift-ui.md)**。

## 直接替代品

关于流行 React Native 社区库的 API 兼容替代品，参见 **[直接替代品](ui/drop-in-replacements.md)**。

## 面向 AI 智能体的 Expo Skills

如果你使用 AI 智能体，可安装 [Expo Skills](https://docs.expo.dev/skills.md)，教它如何构建具有原生质感的界面：

[expo-ui](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-ui/SKILL.md) — 用 @expo/ui 包构建原生 UI：iOS 上是真正的 SwiftUI，Android 上是 Jetpack Compose。

[expo-native-ui](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-native-ui/SKILL.md) — 构建美观、有原生质感的 Expo 界面。

## 可用组件

### Jetpack Compose

| 组件 | 说明 |
| --- | --- |
| [`AlertDialog`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/alertdialog.md) | AlertDialog 组件，用于显示原生警告对话框。 |
| [`Badge`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/badge.md) | Badge 组件，用于显示状态指示与计数。 |
| [`BadgedBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/badgedbox.md) | BadgedBox 组件，用于把徽标覆盖在内容之上。 |
| [`BasicAlertDialog`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/basicalertdialog.md) | BasicAlertDialog 组件，用于显示带自定义内容的对话框。 |
| [`Box`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/box.md) | Box 组件，用于层叠子元素。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/button.md) | Button 组件，用于显示原生 Material3 按钮。 |
| [`Card`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/card.md) | Card 组件，用于在带样式的容器中显示内容。 |
| [`Carousel`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/carousel.md) | Carousel 组件，用于显示可滚动的项目集合。 |
| [`Checkbox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/checkbox.md) | Checkbox 组件，用于选择类控件。 |
| [`Chip`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/chip.md) | Chip 组件，用于显示紧凑型元素。 |
| [`Column`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/column.md) | Column 组件，用于纵向排列子元素。 |
| [`DateTimePicker`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/datetimepicker.md) | DateTimePicker 组件，用于选择日期和时间。 |
| [`Divider`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/divider.md) | Divider 组件，用于创建视觉分隔线。 |
| [`DockedSearchBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/dockedsearchbar.md) | DockedSearchBar 组件，用于显示内联搜索输入框。 |
| [`DropdownMenu`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/dropdownmenu.md) | DropdownMenu 组件，用于显示下拉菜单。 |
| [`ExposedDropdownMenuBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/exposeddropdownmenubox.md) | ExposedDropdownMenuBox 组件，用于显示带可自定义锚点的下拉菜单。 |
| [`FloatingActionButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/floatingactionbutton.md) | 遵循 Material Design 3 的 FloatingActionButton 组件。 |
| [`FlowRow`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/flowrow.md) | FlowRow 组件，用于横向换行排列子元素。 |
| [`HorizontalFloatingToolbar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/horizontalfloatingtoolbar.md) | HorizontalFloatingToolbar 组件，用于显示浮动操作栏。 |
| [`HorizontalPager`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/horizontalpager.md) | HorizontalPager 组件，用于可滑动的页面。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/host.md) | Host 组件，用于桥接 React Native 与 Jetpack Compose。 |
| [`Icon`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/icon.md) | Icon 组件，用于显示图标。 |
| [`IconButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/iconbutton.md) | IconButton 组件，用于显示原生 Material3 图标按钮。 |
| [`Image`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/image.md) | Image 组件，用于显示图片。 |
| [`LazyColumn`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/lazycolumn.md) | LazyColumn 组件，用于显示可滚动的列表。 |
| [`LazyRow`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/lazyrow.md) | LazyRow 组件，用于显示横向滚动的列表。 |
| [`ListItem`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/listitem.md) | ListItem 组件，用于显示结构化的列表条目。 |
| [`LoadingIndicator`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/loadingindicator.md) | LoadingIndicator 组件，用于显示加载状态。 |
| [`Material Colors`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/colors.md) | 从 JavaScript 读取 Material 3 调色板（包括 Material 3 动态颜色）。 |
| [`ModalBottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/bottomsheet.md) | ModalBottomSheet 组件，从屏幕底部呈现内容。 |
| [`Modifiers`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/modifiers.md) | 用于 @expo/ui 组件的布局修饰符。 |
| [`NavigationBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/navigationbar.md) | NavigationBar 组件，用于 Material 3 底部导航。 |
| [`Progress indicators`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/progress.md) | 进度指示组件，用于显示操作状态。 |
| [`PullToRefreshBox`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/pulltorefreshbox.md) | PullToRefreshBox 组件，用于下拉刷新交互。 |
| [`RadioButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/radiobutton.md) | RadioButton 组件，用于单选控件。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/rnhostview.md) | 一个让 React Native 视图可以放在 Jetpack Compose 内部的组件。 |
| [`Row`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/row.md) | Row 组件，用于横向排列子元素。 |
| [`SearchBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/searchbar.md) | SearchBar 组件，提供搜索输入功能。 |
| [`SegmentedButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/segmentedbutton.md) | Segmented Button 组件，用于单选或多选。 |
| [`Shape`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/shape.md) | Shape 组件，用于绘制几何图形。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/slider.md) | Slider 组件，用于在范围内选择值。 |
| [`Snackbar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/snackbar.md) | 一条显示在屏幕底部的简短通知，在不打断用户的情况下提供反馈。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/spacer.md) | Spacer 组件，用于在元素之间添加弹性空间。 |
| [`SplitButtonLayout`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/splitbuttonlayout.md) | SplitButtonLayout 组件，用于把一个主要操作放在相关操作按钮旁边。 |
| [`Surface`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/surface.md) | Surface 组件，用于带样式的内容容器。 |
| [`Switch`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/switch.md) | Switch 组件，用于开关控件。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/text.md) | Text 组件，用于显示带样式的文本。 |
| [`TextField`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/textfield.md) | TextField 组件，用于原生 Material3 文本输入。 |
| [`ToggleButton`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/togglebutton.md) | ToggleButton 组件，用于显示原生 Material3 切换按钮。 |
| [`Tooltip`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/tooltip.md) | Tooltip 组件，用于在长按时显示上下文信息。 |
| [`TopAppBar`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/topappbar.md) | TopAppBar 组件，用于显示标题、导航图标和操作项。 |
| [`useNativeState`](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/usenativestate.md) | 一个 React hook，创建在 JavaScript 与原生 Jetpack Compose 视图之间共享的可观察状态。 |

### SwiftUI

| 组件 | 说明 |
| --- | --- |
| [`AccessoryWidgetBackground`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/accessorywidgetbackground.md) | 自适应背景视图，根据小组件（widget）所处环境提供标准外观。 |
| [`Alert`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/alert.md) | Alert 组件，用于呈现原生 iOS 警告对话框。 |
| [`ArrangementView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/arrangementview.md) | 以自适应布局排列一个主视图和一个次要视图。 |
| [`BottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/bottomsheet.md) | BottomSheet 组件，从屏幕底部呈现内容。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/button.md) | Button 组件，用于显示原生按钮。 |
| [`ColorPicker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/colorpicker.md) | ColorPicker 组件，用于选择颜色。 |
| [`ConfirmationDialog`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/confirmationdialog.md) | ConfirmationDialog 组件，用于呈现确认提示。 |
| [`ContextMenu`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/contextmenu.md) | ContextMenu 组件，用于显示上下文菜单。 |
| [`ControlGroup`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/controlgroup.md) | ControlGroup 组件，用于把交互控件分组。 |
| [`DatePicker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/datepicker.md) | DatePicker 组件，用于选择日期和时间。 |
| [`DisclosureGroup`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/disclosuregroup.md) | DisclosureGroup 组件，用于显示可展开的内容。 |
| [`Divider`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/divider.md) | Divider 组件，用于创建视觉分隔线。 |
| [`Form`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/form.md) | Form 组件，用于在结构化布局中收集用户输入。 |
| [`Gauge`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/gauge.md) | Gauge 组件，用于以视觉指示器显示进度。 |
| [`Group`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/group.md) | Group 组件，用于在不影响布局的情况下把视图分组。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/host.md) | Host 组件，让 SwiftUI 组件可以在 React Native 中使用。 |
| [`HStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/hstack.md) | HStack 组件，用于横向布局。 |
| [`Image`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/image.md) | Image 组件，用于显示 SF Symbols。 |
| [`Label`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/label.md) | Label 组件，用于显示带图标的文本。 |
| [`LazyHStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/lazyhstack.md) | LazyHStack 组件，用于惰性横向布局。 |
| [`LazyVStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/lazyvstack.md) | LazyVStack 组件，用于惰性纵向布局。 |
| [`Link`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/link.md) | Link 组件，用于显示可点击的链接。 |
| [`List`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/list.md) | List 组件，用于显示可滚动的项目列表。 |
| [`Menu`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/menu.md) | Menu 组件，用于显示下拉菜单。 |
| [`Modifiers`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/modifiers.md) | 用于自定义组件外观与行为的视图修饰符。 |
| [`Namespace`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/namespace.md) | 一个 Namespace 组件，让你可以在 SwiftUI 中创建 Namespace |
| [`NavigationSplitView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/navigationsplitview.md) | 并排显示两列或三列。 |
| [`NavigationStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/navigationstack.md) | 显示一个根视图，可在其上压入其他视图。 |
| [`Overlay`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/overlay.md) | Overlay 组件，用于把内容层叠在另一个视图之上。 |
| [`Picker`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/picker.md) | Picker 组件，用于从列表中选择选项。 |
| [`Popover`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/popover.md) | Popover 组件，用于在浮动浮层中显示内容。 |
| [`ProgressView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/progressview.md) | ProgressView 组件，用于显示进度指示。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/rnhostview.md) | 一个让 React Native 视图可以放在 SwiftUI 内部的组件。 |
| [`ScrollView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/scrollview.md) | ScrollView 组件，用于可滚动的内容。 |
| [`Section`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/section.md) | Section 组件，用于在列表和表单中把内容分组。 |
| [`SecureField`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/securefield.md) | SecureField 组件，用于密码输入。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/slider.md) | Slider 组件，用于在范围内选择值。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/spacer.md) | Spacer 组件，用于弹性间距。 |
| [`SwipeActions`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/swipeactions.md) | SwipeActions 组件，用于为行内容添加前置和后置滑动操作。 |
| [`TabView`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/tabview.md) | TabView 组件，用于分页或标签式内容。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/text.md) | Text 组件，用于显示带样式的文本，并支持嵌套文本。 |
| [`TextField`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/textfield.md) | TextField 组件，用于文本输入。 |
| [`Toggle`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/toggle.md) | Toggle 组件，用于显示原生开关。 |
| [`Toolbar`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/toolbar.md) | 把项目放入它所包裹视图的工具栏中。 |
| [`useNativeState`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/usenativestate.md) | 一个 React hook，创建在 JavaScript 与原生 SwiftUI 视图之间共享的可观察状态。 |
| [`VStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/vstack.md) | VStack 组件，用于纵向布局。 |
| [`ZStack`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/zstack.md) | ZStack 组件，用于重叠布局。 |

### 直接替代品

| 组件 | 说明 |
| --- | --- |
| [`BottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/bottomsheet.md) | 与 @gorhom/bottom-sheet 兼容的底部面板。 |
| [`DateTimePicker`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/datetimepicker.md) | 与 @react-native-community/datetimepicker 兼容的日期时间选择器。 |
| [`MaskedView`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/maskedview.md) | 与 @react-native-masked-view/masked-view 兼容的遮罩视图。 |
| [`Menu`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/menu.md) | 与 @react-native-menu/menu 兼容的菜单。 |
| [`PagerView`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/pagerview.md) | 与 react-native-pager-view 兼容的横向分页视图。 |
| [`Picker`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/picker.md) | 与 @react-native-picker/picker 兼容的选择器。 |
| [`SegmentedControl`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/segmentedcontrol.md) | 与 @react-native-segmented-control/segmented-control 兼容的分段控件。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/drop-in-replacements/slider.md) | 与 @react-native-community/slider 兼容的滑块。 |

### Universal

| 组件 | 说明 |
| --- | --- |
| [`BottomSheet`](https://docs.expo.dev/versions/latest/sdk/ui/universal/bottomsheet.md) | 从屏幕底部向上滑出的模态面板。 |
| [`Button`](https://docs.expo.dev/versions/latest/sdk/ui/universal/button.md) | 一个可按下按钮，提供多种视觉变体。 |
| [`Checkbox`](https://docs.expo.dev/versions/latest/sdk/ui/universal/checkbox.md) | 表示选中或未选中状态的开关控件。 |
| [`Collapsible`](https://docs.expo.dev/versions/latest/sdk/ui/universal/collapsible.md) | 一个带标签、可点击的标题，用于切换其内容的可见性。 |
| [`Column`](https://docs.expo.dev/versions/latest/sdk/ui/universal/column.md) | 用于 universal @expo/ui 组件的纵向布局容器。 |
| [`FieldGroup`](https://docs.expo.dev/versions/latest/sdk/ui/universal/fieldgroup.md) | 一个可滚动的容器，包含成组的设置风格行。 |
| [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/universal/host.md) | 一个跨平台的 Host 组件，包裹 universal @expo/ui 内容。 |
| [`Icon`](https://docs.expo.dev/versions/latest/sdk/ui/universal/icon.md) | 平台原生图标——iOS 上是 SF Symbol，Android 上是 Material Symbol。 |
| [`List`](https://docs.expo.dev/versions/latest/sdk/ui/universal/list.md) | 一个虚拟化的纵向行容器，配合可点击的 ListItem 原语使用。 |
| [`Picker`](https://docs.expo.dev/versions/latest/sdk/ui/universal/picker.md) | 一个单选输入，提供菜单与滚轮两种外观。 |
| [`RNHostView`](https://docs.expo.dev/versions/latest/sdk/ui/universal/rnhostview.md) | 一个跨平台组件，用于在 @expo/ui 视图中承载 React Native 视图。 |
| [`Row`](https://docs.expo.dev/versions/latest/sdk/ui/universal/row.md) | 用于 universal @expo/ui 组件的横向布局容器。 |
| [`ScrollView`](https://docs.expo.dev/versions/latest/sdk/ui/universal/scrollview.md) | 一个可滚动的容器，支持纵向或横向滚动。 |
| [`Slider`](https://docs.expo.dev/versions/latest/sdk/ui/universal/slider.md) | 一个用于在连续或分档范围中选择值的控件。 |
| [`Spacer`](https://docs.expo.dev/versions/latest/sdk/ui/universal/spacer.md) | 一个布局占位符，在相邻元素之间产生空白。 |
| [`Switch`](https://docs.expo.dev/versions/latest/sdk/ui/universal/switch.md) | 一个在开启与关闭状态之间切换的开关控件。 |
| [`Text`](https://docs.expo.dev/versions/latest/sdk/ui/universal/text.md) | 一个用于显示带样式文本内容的组件。 |
| [`TextInput`](https://docs.expo.dev/versions/latest/sdk/ui/universal/textinput.md) | 一个由原生 SwiftUI 和 Jetpack Compose 组件支撑的文本输入，提供与 React Native 兼容的 API。 |

## 常见问题

#### 我可以在 Expo UI 组件中使用 flexbox 或其他样式吗？

Flexbox 样式作用于 `Host` 组件本身。一旦进入原生上下文，[`Yoga`](https://www.yogalayout.dev/) 就不可用了。在 Android 上用 `Row` 和 `Column` 定义布局，在 iOS 上用 `HStack` 和 `VStack`。

#### Host 组件是什么？

`Host` 是 React Native 与原生 UI 工具包之间的桥梁。每个 Expo UI 组件都必须包裹在其中。你可以把它类比为 DOM 中的 [`<svg>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/svg)，或 [`react-native-skia`](https://shopify.github.io/react-native-skia/) 中的 [`<Canvas>`](https://shopify.github.io/react-native-skia/docs/canvas/overview/)。在 iOS 上，它使用 [`UIHostingController`](https://developer.apple.com/documentation/swiftui/uihostingcontroller) 在 UIKit 中渲染 SwiftUI 视图。跨平台用法参见 universal 的 [`Host`](https://docs.expo.dev/versions/latest/sdk/ui/universal/host.md)。

#### Expo UI 与 react-native-paper 或 react-native-elements 这类库有什么不同？

Expo UI 不是"又一个"UI 库，也不是一套有主观倾向的设计套件。它是一套原语库。它把原生 Jetpack Compose 和 SwiftUI 组件直接暴露给 JavaScript，而不是用 JavaScript 重新实现或模拟 UI。

#### 我可以在 Android 或 Web 上使用 @expo/ui/swift-ui 吗？

不可以。`@expo/ui/swift-ui` 渲染 SwiftUI 视图，而 SwiftUI 只存在于 Apple 平台。Android 请使用 [`@expo/ui/jetpack-compose`](ui/jetpack-compose.md)。当你希望 Android、iOS 和 Web 共用一棵组件树时，请使用 [universal 组件](ui/universal.md)。

#### 我可以在 SwiftUI 组件内部使用 React Native 组件吗？

可以，你可以把 React Native 组件作为 Expo UI 组件的 JSX 子元素。Expo UI 会自动为你创建 [`UIViewRepresentable`](https://developer.apple.com/documentation/swiftui/uiviewrepresentable) 包装。不过要记住，SwiftUI 的布局系统与 UIKit 不同，并且存在一些限制。根据 Apple 的文档：

> SwiftUI 完全控制 UIKit 视图的 [`center`](https://developer.apple.com/documentation/UIKit/UIView/center)、[`bounds`](https://developer.apple.com/documentation/UIKit/UIView/bounds)、[`frame`](https://developer.apple.com/documentation/UIKit/UIView/frame) 和 [`transform`](https://developer.apple.com/documentation/UIKit/UIView/transform) 属性。不要在你自己的代码中直接为 [`UIViewRepresentable`](https://developer.apple.com/documentation/swiftui/uiviewrepresentable) 实例所管理的视图设置这些与布局相关的属性，因为这会与 SwiftUI 冲突并导致未定义行为。

另请注意，一旦你渲染 React Native 组件，你就离开了 SwiftUI 上下文。若要再次添加 Expo UI 组件，请重新引入 `Host` 包装。

请让 SwiftUI 布局保持自包含。互操作是可行的，但当边界清晰定义时效果最好。

#### 我是 Jetpack Compose 或 SwiftUI 开发者。为什么要学 Expo UI？

React 所承诺的*"learn once, write anywhere"* 现在延伸到了 Jetpack Compose 和 SwiftUI。你可以运用已有知识构建在 React Native 生态中运行的应用。同一个应用还可以通过 [DOM 组件](https://docs.expo.dev/guides/dom-components.md)延伸到 Web，并用 [`react-native-skia`](https://shopify.github.io/react-native-skia/) 添加 2D 渲染，或用 [`react-native-webgpu`](https://github.com/wcandillon/react-native-webgpu) 添加 3D 渲染。应用的不同部分可以采用不同方式，因为集成是在组件层级完成的。

## 其他资源

[Expo UI 示例](https://github.com/expo/expo/tree/main/apps/native-component-list/src/screens/UI) — 最新的 Expo UI 示例。

[Hot Chocolate 应用示例](https://github.com/expo/hot-chocolate) — 一个用 Expo UI 复刻 YVR Hot Chocolate Fest 应用的示例应用。

[Expo UI 多平台演示](https://github.com/react-native-tvos/ExpoUITV) — 一个展示 SDK 56 及之后版本中可用的、可用于生产环境的 Expo UI 包的项目。该项目同时可在电视（Android TV、Apple TV）和移动端（Android、iOS）上运行。演示屏幕覆盖了 Jetpack Compose 和 SwiftUI 中大多数可用组件。
