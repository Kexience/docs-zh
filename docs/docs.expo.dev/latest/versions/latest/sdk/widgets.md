---
source_url: https://docs.expo.dev/versions/latest/sdk/widgets
source_hash: sha256:3cc0a4ce259701f2d3a51d1f7c52588f9ea94cd2c7430282daccc9d0c8caaedd
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Widgets

一个使用 Expo UI 组件构建 Android 和 iOS 主屏幕小组件（home screen widget）以及 iOS 实时活动（Live Activity）的库。

Android、iOS

推荐版本：~58.0.31

> 该库在 Expo Go 应用中不可用 —— 请使用[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)来试用。

`expo-widgets` 让你无需编写原生代码，就能使用 Expo UI 组件创建 Android 和 iOS 主屏幕小组件以及 iOS 实时活动。它提供了简单的 API，用于创建和更新小组件的时间线，以及启动和管理实时活动。你可以用 Expo UI 组件和 modifier 构建布局：Android 上使用 [Jetpack Compose](ui/jetpack-compose.md)，iOS 上使用 [SwiftUI](ui/swift-ui.md)。

[观看：如何构建 iOS 小组件](https://www.youtube.com/watch?v=3r_OHePTCcI) —— 用 TypeScript 和 expo-widgets 构建原生 iOS 主屏幕小组件。

## 已知限制

-   **小组件运行时。** 标记了 `'widget'` 的组件内部的代码运行在隔离的运行时中，没有 React hooks、应用状态或异步工作。它只能使用 Expo UI 组件：Android 上的 `@expo/ui/jetpack-compose` 和 iOS 上的 `@expo/ui/swift-ui`。见 [`'widget'` 指令](./widgets.md#the-widget-directive)。
-   **Android 小组件。** Android 小组件需要通过 `enableAndroid` config plugin 选项显式启用。它们支持 Jetpack Compose 组件和 modifier 的一个子集。部分功能仅在 iOS 上可用。见 [Android 小组件](./widgets.md#android-widgets)。

## 安装

#### 安装库

```sh
# npm
npx expo install expo-widgets

# yarn
yarn expo install expo-widgets

# pnpm
pnpm expo install expo-widgets

# bun
bun expo install expo-widgets
```

如果你要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确认项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-widgets`](https://github.com/expo/examples/tree/master/with-widgets) 示例已经安装并配置好了 `expo-widgets`：

```sh
# npm
npx create-expo-app --example with-widgets

# yarn
yarn create expo-app --example with-widgets

# pnpm
pnpm create expo-app --example with-widgets

# bun
bun create expo --example with-widgets
```

## 在应用配置中配置

如果你的项目使用 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-widgets` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 进行配置。该插件可以配置各种无法在运行时设置、需要重新构建应用二进制才生效的属性。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-widgets",
        {
          "widgets": [
            {
              "name": "MyWidget",
              "displayName": "My Widget",
              "description": "A sample home screen widget",
              "ios": {
                "supportedFamilies": ["systemSmall", "systemMedium", "systemLarge"]
              }
            }
          ]
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `bundleIdentifier` | `"<app bundle identifier>.ExpoWidgetsTarget"` | 小组件扩展 target 的 bundle identifier。如果未指定，默认为 `<main app bundle identifier>.ExpoWidgetsTarget`。 |
| `groupIdentifier` | `"group.<app bundle identifier>"` | 用于主应用与小组件之间通信和数据共享的 app group identifier，小组件依赖它才能工作。如果未指定，默认为 `group.<main app bundle identifier>`。如果 `ios.bundleIdentifier` 也未设置，prebuild 会失败，因为需要 bundle identifier 才能推导出这个值。 |
| `enablePushNotifications` | `false` | 是否在 Android 上启用自定义通知、在 iOS 上为实时活动启用推送通知。在 Android 上，当 `enableAndroid` 为 `true` 时，这会把 `POST_NOTIFICATIONS` 权限添加到 **AndroidManifest.xml**。在 iOS 上，这会添加 `aps-environment` entitlement 并在 **Info.plist** 中设置 `ExpoWidgets_EnablePushNotifications`。 |
| `frequentUpdates` | `false` | 应用是否可以频繁更新其实时活动。启用后，你的实时活动可以通过远程推送通知频繁接收更新。这会在 **Info.plist** 中设置 `NSSupportsLiveActivitiesFrequentUpdates`。 |
| `enableAndroid` | `false` | 是否为 `widgets` 中的每一项添加 Android 主屏幕小组件。Android 小组件还需要在[应用配置](../../../workflow/configuration.md)中设置 `android.package`。见 [Android 小组件](./widgets.md#android-widgets)。 |
| `widgets` | - | 小组件配置数组。数组中的每个小组件都会在小组件扩展中生成一个独立的 widget kind。 |
| `widgets[].name` | - | 小组件的内部名称（标识符）。Android 上用于 Kotlin 类名，iOS 上用作 Swift struct 名。它应是合法的 Kotlin 和 Swift 标识符（不含空格或特殊字符）。必须与传给 `createWidget` 的 `name` 一致。 |
| `widgets[].displayName` | - | 面向用户的小组件名称，在用户向主屏幕添加小组件时显示在小组件库中。 |
| `widgets[].description` | - | 小组件用途的简要说明。它显示在小组件库中，帮助用户了解该小组件的用途。 |
| `widgets[].ios.supportedFamilies` | - | 该小组件支持的小组件尺寸数组。可选项：`systemSmall` - 小的方形小组件（2x2 网格）。`systemMedium` - 中等长方形小组件（4x2 网格）。`systemLarge` - 大的方形小组件（4x4 网格）。`systemExtraLarge` - 超大号小组件（仅 iPad，6x4 网格）。`accessoryCircular` - 锁屏用的圆形小组件。`accessoryRectangular` - 锁屏用的长方形小组件。`accessoryInline` - 锁屏用的行内文字小组件 |
| `widgets[].ios.contentMarginsDisabled` | `false` | 当你为小组件禁用内容边距后，系统不会自动在小组件内容周围添加边距，你需要为每种上下文中小组件内容的边距和内边距（padding）负责。 |
| `widgets[].ios.initialLayout` | - | 用 `createWidget` 注册该小组件的文件的路径。路径相对于项目根目录。设置它可以让小组件在应用首次打开之前就出现在小组件库中。 |
| `widgets[].ios.configuration` | - | 让小组件变得[可配置](./widgets.md#configurable-widgets)。用户选择的值会在运行时通过 `environment.configuration` 传给你的小组件。一个对象，包含：`title` - 用户编辑小组件时显示的标题。`description` - 用户编辑小组件时显示的可选描述。`parameters` - 参数键到参数定义的映射。每个参数有一个 `title`、一个 `type`（`string`、`number`、`boolean` 或 `enum`）和一个 `default`。`enum` 参数还会接受一个由 `{ name, value }` 选项组成的 `values` 数组，并可设置 `dynamic: true` 让应用在运行时替换这些选项。 |
| `widgets[].android` | - | 该小组件的 Android 选项。仅当 `enableAndroid` 为 `true` 时生效。把 `android` 设为 `null` 可在 Android 上跳过该小组件。 |
| `widgets[].android.minWidth` | `180` | 在 Android 11 及更低版本上小组件的默认宽度（dp）。 |
| `widgets[].android.minHeight` | `110` | 在 Android 11 及更低版本上小组件的默认高度（dp）。 |
| `widgets[].android.targetCellWidth` | `4` | 在 Android 12 及更高版本上小组件在主屏幕网格单元中的默认宽度。 |
| `widgets[].android.targetCellHeight` | `2` | 在 Android 12 及更高版本上小组件在主屏幕网格单元中的默认高度。 |
| `widgets[].android.resizeMode` | `"both"` | 用户可以调整小组件大小的方向：`none`、`horizontal`、`vertical` 或 `both`。 |
| `widgets[].android.initialLayout` | - | 用 `createWidget` 注册该小组件的文件的路径。路径相对于项目根目录。设置它可以让小组件在应用首次打开之前就能渲染其布局。 |

> 顶层的 `supportedFamilies` 和 `contentMarginsDisabled` 选项是 `ios.supportedFamilies` 和 `ios.contentMarginsDisabled` 的已废弃别名。请优先使用上面展示的嵌套 `ios` 形式。

### 包含所有选项的完整示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-widgets",
        {
          "bundleIdentifier": "com.example.myapp.widgets",
          "groupIdentifier": "group.com.example.myapp",
          "enablePushNotifications": true,
          "enableAndroid": true,
          "widgets": [
            {
              "name": "StatusWidget",
              "displayName": "Status",
              "description": "Shows your current status at a glance",
              "ios": {
                "contentMarginsDisabled": true,
                "supportedFamilies": ["systemSmall", "systemMedium"]
              },
              "android": {
                "targetCellWidth": 2,
                "targetCellHeight": 2
              }
            },
            {
              "name": "WeatherWidget",
              "displayName": "Weather",
              "description": "Shows the weather for a city you choose",
              "ios": {
                "supportedFamilies": ["systemSmall", "systemMedium"],
                "configuration": {
                  "title": "Choose a city",
                  "description": "Pick which city to show the weather for",
                  "parameters": {
                    "city": {
                      "title": "City",
                      "type": "enum",
                      "default": "sf",
                      "values": [
                        { "name": "San Francisco", "value": "sf" },
                        { "name": "New York", "value": "nyc" }
                      ],
                      "dynamic": true
                    }
                  }
                }
              }
            },
            {
              "name": "LockScreenWidget",
              "displayName": "Quick View",
              "description": "View info on your Lock Screen",
              "ios": {
                "supportedFamilies": [
                  "accessoryCircular",
                  "accessoryRectangular",
                  "accessoryInline"
                ]
              },
              "android": null
            }
          ]
        }
      ]
    ]
  }
}
```

## 用法

### `'widget'` 指令

传给 `createWidget` 和 `createLiveActivity` 的组件必须以 `'widget'` 指令开头。该指令告诉 bundler 把这个组件编译成一个独立的 JavaScript bundle，该 bundle 运行在小组件扩展内的隔离运行时中，而不是应用自身的 React Native 运行时中。

由于这种隔离，标记了 `'widget'` 的组件内部的代码受到限制：

-   它只能渲染 Expo UI 组件和 modifier：Android 上的 [`@expo/ui/jetpack-compose`](ui/jetpack-compose.md) 和 iOS 上的 [`@expo/ui/swift-ui`](ui/swift-ui.md)。Android 小组件支持[组件和 modifier 的一个子集](./widgets.md#supported-components-and-modifiers)。标准 React Native 组件（例如来自 `react-native` 的 `View` 和 `Text`）不可用。
-   它不能使用 React hooks（`useState`、`useEffect` 等）、组件状态或 context。该函数必须是纯函数，并同步返回其布局。
-   它不能执行异步工作、导入其他模块，也不能访问应用的运行时或内存状态。
-   它不能引用组件函数之外声明的任何内容，包括**同一文件**中的普通顶层 `const`。bundler 只会序列化函数体，因此模块作用域的值在运行时并不存在。请把每个常量和辅助函数都声明在小组件函数**内部**，或通过 props 传入。

小组件需要的所有数据都必须通过它的 props（由 `updateSnapshot`、`updateTimeline` 或实时活动的 `start` 和 `update` 设置）和 `environment` 参数传入。要使用图片，请从应用把它们写入 [`widgetsDirectory`](./widgets.md#sharing-images-with-widgetsdirectory)，并按路径引用。

```tsx
import { Text } from '@expo/ui/swift-ui';
import { createWidget, type WidgetEnvironment } from 'expo-widgets';

// Declared at module scope — not included in the widget bundle.
const CITY_NAMES: Record<string, string> = { sf: 'San Francisco' };

const CityWidget = (props: object, environment: WidgetEnvironment<{ city: string }>) => {
  'widget';
  // Throws at runtime: Can't find variable: CITY_NAMES
  return <Text>{CITY_NAMES[environment.configuration.city]}</Text>;
};

export default createWidget('CityWidget', CityWidget);
```

把 `CITY_NAMES` 移到 `CityWidget` 内部（或通过 props 传入解析后的值）即可修复。

### 小组件

#### 前置条件：创建小组件

首先使用 `createWidget` 函数创建小组件，并传入标记了 `'widget'` 指令的小组件组件。该组件把小组件 props 作为第一个参数接收，把 `WidgetEnvironment` 对象作为第二个参数。

```tsx
import { Text, VStack } from '@expo/ui/swift-ui';
import { containerBackground, font } from '@expo/ui/swift-ui/modifiers';
import { createWidget, type WidgetEnvironment } from 'expo-widgets';
import { PlatformColor } from 'react-native';

type MyWidgetProps = {
  count: number;
};

const MyWidget = (props: MyWidgetProps, environment: WidgetEnvironment) => {
  'widget';
  return (
    <VStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
      <Text modifiers={[font({ weight: 'bold', size: 16 })]}>Count: {props.count}</Text>
      <Text>Family: {environment.widgetFamily}</Text>
    </VStack>
  );
};

export default createWidget('MyWidget', MyWidget, { count: 0 });
```

小组件名（`'MyWidget'`）必须与[应用配置](../../../workflow/configuration.md)中小组件配置的 `name` 字段一致。可选的第三个参数提供在小组件时间线更新之前使用的初始 props。

> 在 iOS 17 及更高版本上，每个小组件都需要在其根视图上使用带 `'widget'` placement 的 [`containerBackground`](https://docs.expo.dev/versions/latest/sdk/ui/swift-ui/modifiers.md#containerbackgroundstyle-container) modifier。否则小组件会显示系统提示 "Please adopt containerBackground API"，而不是你的布局。

#### 基础小组件

更新小组件的一个有效方式是使用 `updateSnapshot` 方法。它会立即显示新的 props。在 iOS 上，它会创建只有一条 entry 的小组件时间线。

下面的示例承接[创建小组件](./widgets.md#prerequisite-creating-a-widget)。

```tsx
import MyWidget from './MyWidget';

// Update the widget
MyWidget.updateSnapshot({ count: 5 });
```

#### 时间线小组件

使用 `updateTimeline` 方法在指定时间安排小组件更新。系统会根据时间线自动更新小组件。

下面的示例承接[创建小组件](./widgets.md#prerequisite-creating-a-widget)。

```tsx
import MyWidget from './MyWidget';

MyWidget.updateTimeline([
  { date: new Date(), props: { count: 1 } },
  { date: new Date(Date.now() + 3600000), props: { count: 2 } }, // 1 hour from now
  { date: new Date(Date.now() + 7200000), props: { count: 3 } }, // 2 hours from now
  { date: new Date(Date.now() + 10800000), props: { count: 4 } }, // 3 hours from now
]);
```

#### 读取当前时间线

使用 `getTimeline` 读取小组件当前已安排的 entry，包括过去和未来的 entry。

```tsx
import MyWidget from './MyWidget';

const entries = await MyWidget.getTimeline();
// [{ date: Date, props: { count: number } }, ...]
```

#### 重新加载小组件

使用 `reload` 强制系统立即刷新小组件的内容和时间线，例如在底层数据变化后。

```tsx
import MyWidget from './MyWidget';

MyWidget.reload();
```

#### 响应式小组件

使用 `environment` 参数让布局适应当前的小组件尺寸和渲染上下文。

```tsx
import { HStack, Text, VStack } from '@expo/ui/swift-ui';
import { containerBackground } from '@expo/ui/swift-ui/modifiers';
import { createWidget, type WidgetEnvironment } from 'expo-widgets';
import { PlatformColor } from 'react-native';

type WeatherWidgetProps = {
  temperature: number;
  condition: string;
};

const WeatherWidget = (props: WeatherWidgetProps, environment: WidgetEnvironment) => {
  'widget';
  // Render different layouts based on size
  if (environment.widgetFamily === 'systemSmall') {
    return (
      <VStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
        <Text>{props.temperature}°</Text>
      </VStack>
    );
  }

  if (environment.widgetFamily === 'systemMedium') {
    return (
      <HStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
        <Text>{props.temperature}°</Text>
        <Text>{props.condition}</Text>
      </HStack>
    );
  }

  // systemLarge and others
  return (
    <VStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
      <Text>Temperature: {props.temperature}°</Text>
      <Text>Condition: {props.condition}</Text>
      <Text>Updated: {environment.date.toLocaleTimeString()}</Text>
    </VStack>
  );
};

const Widget = createWidget('WeatherWidget', WeatherWidget);
export default Widget;

Widget.updateSnapshot({
  temperature: 72,
  condition: 'Sunny',
});
```

#### 适应渲染环境

除了 `widgetFamily` 和 `date`，`environment` 对象还描述系统如何以及在何处绘制小组件，以便你调整布局：

-   `colorScheme`：`'light'` 或 `'dark'`。
-   `widgetRenderingMode`：主屏幕小组件为 `'fullColor'`，锁屏小组件为 `'vibrant'`（系统会把它们去饱和成自适应单色外观），iOS 18 及更高版本上的着色小组件为 `'accented'`。用它来选择在各模式下都易读的颜色。
-   `isLuminanceReduced`：当显示需要降低亮度（例如 Always-On）时为 `true`。请降低内容的整体亮度，例如使用描边形状而不是填充形状。
-   `widgetContentMargins`：未禁用内容边距时系统建议的边距（`top`、`bottom`、`leading`、`trailing`）。
-   `showsWidgetLabel`：对于 accessory 小组件，是否可以显示 accessory 标签。

#### 可交互小组件

小组件可以包含 `Button` 等可交互控件。按钮的 `onPress` 回调返回的值会成为小组件的新 props。运行时会把该值持久化，并在设备上重新加载小组件，无需应用进程在运行。这是让小组件响应点击而自我更新的主要方式。可交互小组件需要 iOS 17 或更高版本。

```tsx CounterWidget.tsx
import { Button, Text, VStack } from '@expo/ui/swift-ui';
import { containerBackground } from '@expo/ui/swift-ui/modifiers';
import { createWidget } from 'expo-widgets';
import { PlatformColor } from 'react-native';

type CounterProps = {
  count: number;
};

const CounterWidget = (props: CounterProps) => {
  'widget';
  return (
    <VStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
      <Text>Count: {props.count}</Text>
      <Button label="Increment" target="increment" onPress={() => ({ count: props.count + 1 })} />
    </VStack>
  );
};

export default createWidget('CounterWidget', CounterWidget, { count: 0 });
```

如果还想让正在运行的应用与小组件交互保持同步，请给控件一个 `target` 标识符（如上所示），并用 `addUserInteractionListener` 监听点击。监听器会收到小组件的 `name`（作为 `source`）和控件的 `target`。与 `onPress` 不同，它只在应用进程存活时触发，所以请用它把交互镜像到应用状态，而不要把它当作小组件的更新机制。

```tsx App.tsx
import { addUserInteractionListener } from 'expo-widgets';

const subscription = addUserInteractionListener(event => {
  if (event.source === 'CounterWidget' && event.target === 'increment') {
    // The widget already updated itself via onPress; mirror the change in app state here.
    console.log('Counter incremented from the widget');
  }
});

// Later, when you no longer need updates:
subscription.remove();
```

#### 使用 `widgetsDirectory` 共享图片

小组件无法访问应用沙箱内的文件，因此要在小组件中显示图片，必须把图片放在共享的 app group 容器中。`widgetsDirectory` 是一个 `file://` URL 字符串，指向应用及其小组件都能读取的目录。请从应用把图片写入该目录，然后在小组件中按路径引用。

```tsx
import { widgetsDirectory } from 'expo-widgets';

// `widgetsDirectory` is a file:// URL to a directory shared with your widgets.
console.log(widgetsDirectory);
```

> 只有在未配置任何 app group 时 `widgetsDirectory` 才为 `null`。`groupIdentifier` config plugin 选项会自动创建一个（回退为 `group.<bundle identifier>`），因此在正常使用中它总是可用的。

#### 可配置小组件

当你为小组件添加 [`ios.configuration`](./widgets.md#configuration-in-app-config) 后，用户可以长按小组件并编辑其参数。他们选择的值会通过 `environment.configuration` 传递给你的小组件。通过向 `createWidget`（以及 `WidgetEnvironment`）传入第二个类型参数来为该配置标注类型。可配置小组件需要 iOS 17 或更高版本。

```tsx
import { Text, VStack } from '@expo/ui/swift-ui';
import { containerBackground } from '@expo/ui/swift-ui/modifiers';
import { createWidget, type WidgetEnvironment } from 'expo-widgets';
import { PlatformColor } from 'react-native';

type WeatherProps = {
  temperature: number;
};

type WeatherConfiguration = {
  city: string;
};

const WeatherWidget = (
  props: WeatherProps,
  environment: WidgetEnvironment<WeatherConfiguration>
) => {
  'widget';
  return (
    <VStack modifiers={[containerBackground(PlatformColor('systemBackground'), 'widget')]}>
      <Text>{environment.configuration.city}</Text>
      <Text>{props.temperature}°</Text>
    </VStack>
  );
};

export default createWidget<WeatherProps, WeatherConfiguration>('WeatherWidget', WeatherWidget);
```

#### 动态 enum 选项

当选项列表只有在运行时才能确定时（例如登录后加载的工作区），请在[应用配置](./widgets.md#configuration-in-app-config)中为 enum 参数设置 `dynamic: true`。应用配置中的 `values` 数组会作为后备列表，直到应用按下面所示提供运行时选项：

```tsx
WeatherWidget.setConfigurationParameterEnum('city', [
  { name: 'Current City', value: 'current' },
  { name: 'San Francisco', value: 'sf' },
  { name: 'New York', value: 'nyc' },
]);
```

### Android 小组件

Android 主屏幕小组件使用与 iOS 小组件相同的 `createWidget` API。请改用 [`@expo/ui/jetpack-compose`](ui/jetpack-compose.md) 组件而不是 SwiftUI 组件来构建它们的布局。

#### 启用 Android 小组件

Android 小组件需要显式启用。请在 config plugin 中把 `enableAndroid` 设为 `true`。同时要在应用配置中设置 `android.package`。随后 config plugin 会为 `widgets` 中的每一项添加一个 Android 小组件：

```json app.json
{
  "expo": {
    "android": {
      "package": "com.example.myapp"
    },
    "plugins": [
      [
        "expo-widgets",
        {
          "enableAndroid": true,
          "widgets": [
            {
              "name": "MyWidget",
              "displayName": "My Widget",
              "description": "A sample home screen widget"
            }
          ]
        }
      ]
    ]
  }
}
```

修改这些选项后，运行 `npx expo prebuild` 并重新构建应用。要更改小组件尺寸或在 Android 上跳过某个小组件，请使用 [`widgets[].android` 选项](https://docs.expo.dev/versions/latest/sdk/widgets.md#configuration-in-app-config)。

#### 创建 Android 小组件

用 Jetpack Compose 组件构建布局。小组件名必须与应用配置中的 `name` 一致：

```tsx MyWidget.tsx
import { Column, Text } from '@expo/ui/jetpack-compose';
import { createWidget } from 'expo-widgets';

type MyWidgetProps = {
  count: number;
};

const MyWidget = (props: MyWidgetProps) => {
  'widget';
  return (
    <Column>
      <Text>Count: {props.count}</Text>
    </Column>
  );
};

export default createWidget('MyWidget', MyWidget, { count: 0 });
```

要从应用更新小组件，调用 `updateSnapshot`：

```tsx
import MyWidget from './MyWidget';

MyWidget.updateSnapshot({ count: 5 });
```

要在设备或模拟器上测试该小组件，长按主屏幕，选择 **Widgets**，然后为你的应用添加该小组件。

#### 支持的组件和 modifier

Android 小组件支持来自 `@expo/ui/jetpack-compose` 的这些组件：`Box`、`Button`、`Checkbox`、`CircularProgressIndicator`、`Column`、`ElevatedButton`、`FilledTonalButton`、`Image`、`LazyColumn`、`LinearProgressIndicator`、`LoadingIndicator`、`OutlinedButton`、`RadioButton`、`Row`、`Spacer`、`Switch`、`Text` 和 `TextButton`。其他任何组件都会在小组件中渲染出文字 "View not found"。

它们支持来自 `@expo/ui/jetpack-compose/modifiers` 的这些 modifier：`background`、`cornerRadius`、`fillMaxHeight`、`fillMaxSize`、`fillMaxWidth`、`height`、`padding`、`paddingAll`、`size`、`width`、`wrapContentHeight` 和 `wrapContentWidth`。其他 modifier 没有效果。

#### 仅在 iOS 上可用的功能

时间线（`updateTimeline` 和 `getTimeline`）、可配置小组件和实时活动仅在 iOS 上可用。在 Android 上，请使用 `updateSnapshot` 更改小组件的显示内容。在 Android 上，`environment` 参数只提供 `colorScheme`。

### 实时活动

实时活动在支持的设备上于锁屏和灵动岛中显示实时信息。

#### 前置条件：创建实时活动

实时活动布局必须通过 `createLiveActivity` 创建一次，并标记 `'widget'` 指令。该组件把 props 作为第一个参数，把 `LiveActivityEnvironment` 对象作为第二个参数。它返回一个对象，描述各个呈现形式的布局：锁屏的 `banner`、灵动岛的 compact 和 minimal 状态，以及灵动岛展开的各个区域。

> `createLiveActivity` 完全在运行时注册实时活动，并由该库内置的实时活动 target 渲染。**不要**在[应用配置](./widgets.md#configuration-in-app-config)中为它添加 `widgets[]` 条目。`widgets[]` 数组只用于主屏幕和锁屏小组件，而不带 `supportedFamilies` 的条目会生成一个无效的小组件 target，导致构建失败。传给 `createLiveActivity` 的 `name` 只需与这次 `createLiveActivity` 调用一致，无需对应应用配置中的小组件。

```tsx
import { Image, Text, VStack } from '@expo/ui/swift-ui';
import { font, foregroundStyle, padding } from '@expo/ui/swift-ui/modifiers';
import { createLiveActivity, type LiveActivityEnvironment } from 'expo-widgets';

type DeliveryActivityProps = {
  etaMinutes: number;
  status: string;
};

const DeliveryActivity = (props: DeliveryActivityProps, environment: LiveActivityEnvironment) => {
  'widget';
  const accentColor = environment.isLuminanceReduced ? '#FFFFFF' : '#007AFF';

  return {
    banner: (
      <VStack modifiers={[padding({ all: 12 })]}>
        <Text modifiers={[font({ weight: 'bold' }), foregroundStyle(accentColor)]}>
          {props.status}
        </Text>
        <Text>Estimated arrival: {props.etaMinutes} minutes</Text>
      </VStack>
    ),
    compactLeading: <Image systemName="box.truck.fill" color={accentColor} />,
    compactTrailing: <Text>{props.etaMinutes} min</Text>,
    minimal: <Image systemName="box.truck.fill" color={accentColor} />,
    expandedLeading: (
      <VStack modifiers={[padding({ all: 12 })]}>
        <Image systemName="box.truck.fill" color={accentColor} />
        <Text modifiers={[font({ size: 12 })]}>Delivering</Text>
      </VStack>
    ),
    expandedTrailing: (
      <VStack modifiers={[padding({ all: 12 })]}>
        <Text modifiers={[font({ weight: 'bold', size: 20 })]}>{props.etaMinutes}</Text>
        <Text modifiers={[font({ size: 12 })]}>minutes</Text>
      </VStack>
    ),
    expandedBottom: (
      <VStack modifiers={[padding({ all: 12 })]}>
        <Text>Driver: John Smith</Text>
        <Text>Order #12345</Text>
      </VStack>
    ),
  };
};

export default createLiveActivity('DeliveryActivity', DeliveryActivity);
```

布局对象支持这些区域：

-   `banner`：主要的锁屏呈现。
-   `bannerSmall`：用于 CarPlay 和 watchOS 的紧凑锁屏呈现。省略时回退到 `banner`。
-   `compactLeading`、`compactTrailing`、`minimal`：灵动岛的 compact 和 minimal 状态。
-   `expandedLeading`、`expandedTrailing`、`expandedCenter`、`expandedBottom`：灵动岛展开后的各个区域。

`environment` 对象还暴露 `isLuminanceReduced`、`isActivityFullscreen`、`isActivityUpdateReduced` 和 `activityFamily`，便于你让布局适应当前呈现形式。

#### 启动实时活动

下面的示例承接[创建实时活动](./widgets.md#prerequisite-creating-a-live-activity)。

```tsx
import { Button, View } from 'react-native';
import DeliveryActivity from './DeliveryActivity';

function App() {
  const startDeliveryTracking = () => {
    // Start the Live Activity
    const instance = DeliveryActivity.start(
      {
        etaMinutes: 15,
        status: 'Your delivery is on the way',
      },
      'myapp://deliveries/12345'
    );
    // Store instance
  };

  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <Button title="Start delivery tracking" onPress={startDeliveryTracking} />
    </View>
  );
}
export default App;
```

可选的第二个参数是与该实时活动关联的 URL。当用户点击该活动时，系统会带着这个 URL 打开你的应用，因此你可以用[链接](https://docs.expo.dev/linking/into-your-app.md)（例如 Expo Router 的 deep linking）跳转到相关页面。

#### 更新实时活动

下面的示例承接[启动实时活动](./widgets.md#starting-a-live-activity)。

```tsx
import { LiveActivity } from 'expo-widgets';

function updateDelivery(instance: LiveActivity<DeliveryActivityProps>) {
  instance.update({
    etaMinutes: 2,
    status: 'Delivery arriving soon!',
  });
}
```

#### 恢复到活跃的实时活动

实时活动的存活时间可能超过启动它的应用进程。请使用 factory 上的 `getInstances` 获取该类型当前活跃的活动，例如在应用重新启动后更新或结束它们。

```tsx
import DeliveryActivity from './DeliveryActivity';

const activeInstances = DeliveryActivity.getInstances();

for (const instance of activeInstances) {
  await instance.update({ etaMinutes: 5, status: 'Almost there' });
}
```

#### 结束实时活动

使用 `end` 结束实时活动。你可以选择 dismiss 策略，可选地提供最终内容状态，并传入 `contentDate` 以便系统忽略过期的更新。

```tsx
import { after, type LiveActivity } from 'expo-widgets';

async function completeDelivery(instance: LiveActivity<DeliveryActivityProps>) {
  await instance.end(
    after(new Date(Date.now() + 15 * 60 * 1000)),
    {
      etaMinutes: 0,
      status: 'Delivered',
    },
    new Date()
  );
}
```

dismiss 策略也可以传入 `'default'` 或 `'immediate'`，而不是 `after(date)`。

#### 通过推送通知远程更新

当 `enablePushNotifications` 为 `true` 时，你可以从服务器通过 Apple Push Notification service（APNs）远程更新实时活动。

-   使用 `addPushToStartTokenListener` 接收应用级的 push-to-start token，它让服务器可以远程启动实时活动（需要 iOS 17.2 或更高版本）。
-   使用 `instance.getPushToken()` 或 `instance.addPushTokenListener()` 获取某个正在运行的实时活动的 token，它让服务器可以向该活动发送更新。

```tsx
import { addPushToStartTokenListener } from 'expo-widgets';
import DeliveryActivity from './DeliveryActivity';

const pushToStartSubscription = addPushToStartTokenListener(event => {
  console.log('Push-to-start token:', event.activityPushToStartToken);
});

async function startDeliveryTracking() {
  const instance = DeliveryActivity.start({
    etaMinutes: 15,
    status: 'Your delivery is on the way',
  });

  const pushToken = await instance.getPushToken();
  console.log('Per-activity token:', pushToken);

  const subscription = instance.addPushTokenListener(event => {
    console.log('Updated push token:', event.activityId, event.pushToken);
  });

  // Later, when you no longer need updates:
  subscription.remove();
}

// Later, when you no longer need updates:
pushToStartSubscription.remove();
```

把 token 发送到服务器并用它推送更新。该通知必须使用 `liveactivity` push type（`apns-push-type` 头）以及 `<your bundle identifier>.push-type.liveactivity` 的 `apns-topic`。它的 `aps` 载荷携带 `event`（`start`、`update` 或 `end`）、`timestamp`，以及与你活动 props 匹配的 `content-state`。`content-state` 必须与 `expo-widgets` 内部使用的内容状态一致：把 `name` 设为传给 `createLiveActivity` 的名称，把 `props` 设为该活动 props 的 JSON 字符串。立即更新使用 `apns-priority: 10`，较低优先级的更新使用 `apns-priority: 5`。`timestamp`、`dismissal-date` 及其他 APNs 日期字段是以秒为单位的 Unix 时间戳。

要远程启动实时活动，向 push-to-start token 发送 `start` 事件：

```json
{
  "aps": {
    "timestamp": 1778832000,
    "event": "start",
    "attributes-type": "LiveActivityAttributes",
    "attributes": {},
    "content-state": {
      "name": "DeliveryActivity",
      "props": "{\"etaMinutes\":15,\"status\":\"Your delivery is on the way\"}"
    },
    "alert": {
      "title": "Delivery started",
      "body": "Your delivery is on the way"
    }
  }
}
```

远程启动需要 iOS 17.2 或更高版本。如果希望在 iOS 18 或更高版本上让 APNs 提供用于后续更新的新 per-activity token，请在 `aps` 载荷中包含 `input-push-token: 1`。

要远程更新实时活动，向该活动的 per-activity token 发送 `update` 事件：

```json
{
  "aps": {
    "timestamp": 1778832300,
    "event": "update",
    "content-state": {
      "name": "DeliveryActivity",
      "props": "{\"etaMinutes\":2,\"status\":\"Delivery arriving soon!\"}"
    }
  }
}
```

要远程结束实时活动，发送带最终内容状态的 `end` 事件：

```json
{
  "aps": {
    "timestamp": 1778832600,
    "event": "end",
    "content-state": {
      "name": "DeliveryActivity",
      "props": "{\"etaMinutes\":0,\"status\":\"Delivered\"}"
    },
    "dismissal-date": 1778833200
  }
}
```

关于确切的载荷结构和头信息，请遵循 Apple 的 [Starting and updating Live Activities with ActivityKit push notifications](https://developer.apple.com/documentation/activitykit/starting-and-updating-live-activities-with-activitykit-push-notifications)。

## API

```tsx
import { createWidget, createLiveActivity } from 'expo-widgets';
```

## 常量

### `widgetsDirectory`

支持的平台：Android、iOS。

类型：`string`

可用于存放小组件共享图片的目录。该目录的内容对主应用和小组件都可访问。

## 类

### `CustomNotification`

支持的平台：Android。

一个已发布的自定义通知。它包装了一个知道通知 key 的原生对象，因此在进程重启后通过 `CustomNotificationFactory.get()` 或 `getActive()` 恢复的实例，行为与 `post()` 返回的实例一致。

CustomNotification 属性

### `id`

支持的平台：Android。

类型：`string`

通知的 key，即传给或由 `post()` 生成的那个。

CustomNotification 方法

### `cancel()`

支持的平台：Android。

立即从通知栏移除该通知。取消该通知任何待处理的发布或更新。

返回：`Promise<void>`

### `getProps()`

支持的平台：Android。

从活跃的通知中读取该通知当前显示的 props，因此其中包含在通知内按下按钮所做的更改。

当通知不再活跃时会 reject，例如被移除或取消之后。

返回：`Promise<T>`

一个 resolve 为当前 props 的 promise。

### `update(props, options)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `props` | `T` | 布局函数的新 props。 |
| `options`(optional) | [CustomNotificationUpdateOptions](./widgets.md#customnotificationupdateoptions) | 要更改的呈现选项。省略的选项保留之前的值。Default: `{}` |

  

用新的 props 渲染布局，并就地替换该通知。当 `alertOnlyOnce` 为 `true` 时，该通知不会再次提醒。

当通知不再活跃时会 reject，例如用户移除它之后或调用 `cancel()` 之后。这种情况下请重新发布。如果通知在更新渲染过程中被取消，或因与 `post()` 相同的原因（例如无效的 `color`）失败，也会 reject。

返回：`Promise<void>`

### `CustomNotificationFactory`

支持的平台：Android。

发布并管理共享同一布局的自定义通知。

CustomNotificationFactory 属性

### `name`

支持的平台：Android。

只读　•　类型：`string`

传给 `createCustomNotification()` 的名称。

CustomNotificationFactory 方法

### `cancelAll()`

支持的平台：Android。

移除用该布局发布的所有活跃通知，并取消待处理的发布和更新。

返回：`Promise<void>`

### `get(id)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 传给或由 `post()` 生成的 key。 |

  

返回具有给定 key 的活跃通知。

返回：`Promise<CustomNotification<T> | null>`

一个 resolve 为该通知的 promise；当没有这样的活跃通知时 resolve 为 `null`。

### `getActive()`

支持的平台：Android。

返回用该布局发布的所有活跃通知，包括进程重启之前发布的通知。

返回：`Promise<CustomNotification[]>`

### `post(props, options)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `props` | `T` | 布局函数的 props。 |
| `options`(optional) | [CustomNotificationOptions](./widgets.md#customnotificationoptions) | 呈现选项。Default: `{}` |

  

渲染布局并发布通知。使用某个活跃通知的 `id` 发布会就地替换该通知。

在以下情况下 reject：

-   应用的通知被禁用。
-   `channelId` 指定的 channel 不存在。
-   `smallIcon` 指定的 drawable 不存在。
-   `color` 不是 `#RRGGBB` 或 `#AARRGGBB` 格式。
-   布局没有返回 `collapsed` 区域。
-   发布在渲染完成前被取消。

返回：`Promise<CustomNotification<T>>`

一个 resolve 为所发布通知句柄的 promise。

### `LiveActivity`

支持的平台：iOS。

表示一个实时活动实例。提供更新其内容和结束它的方法。

LiveActivity 方法

### `addPushTokenListener(listener)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [PushTokenEvent](./widgets.md#pushtokenevent)) => void | 有新的 push token 可用时调用的回调。 |

  

为该实时活动实例添加 push token 更新事件的监听器。该 token 可用于通过 APNs 向这个特定活动发送内容更新。

返回：`EventSubscription`

一个事件订阅，可用于移除该监听器。

### `end(dismissalPolicy, props, contentDate)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `dismissalPolicy`(optional) | [LiveActivityDismissalPolicy](./widgets.md#liveactivitydismissalpolicy) | 控制结束后实时活动何时从锁屏移除。可以是 `'default'`、`'immediate'` 或 `after(date)`。 |
| `props`(optional) | `T` | 活动结束后要更新的最终内容属性。 |
| `contentDate`(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 载荷中数据的生成时间。如果它早于之前的更新或推送载荷，系统会忽略此次更新。 |

  

结束该实时活动。

返回：`Promise<void>`

### `getId()`

支持的平台：iOS。

返回该实时活动稳定的 ActivityKit 标识符。

返回：`string`

### `getPushToken()`

支持的平台：iOS。

返回该实时活动的 push token，用于通过 APNs 发送推送通知更新。如果未启用推送通知或 token 尚不可用，则返回 `null`。

返回：`Promise<string | null>`

### `update(props, staleDate)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `props` | `T` | 更新后的内容属性。 |
| `staleDate`(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 设置后，如果内容在此日期之后仍未刷新，系统可能会弱化该活动的显示。 |

  

更新实时活动的内容。UI 会立即反映新的属性。

返回：`Promise<void>`

### `LiveActivityFactory`

支持的平台：iOS。

管理特定类型的实时活动实例。用它来启动新活动并获取当前活跃的活动。

LiveActivityFactory 方法

### `getInstances()`

支持的平台：iOS。

返回该实时活动类型当前所有活跃的实例。

返回：`LiveActivity[]`

### `start(props, url, staleDate)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `props` | `T` | 实时活动的初始内容属性。 |
| `url`(optional) | `string` | 可选，与实时活动关联的 URL，用于 deep linking。 |
| `staleDate`(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 设置后，如果内容在此日期之后仍未刷新，系统可能会弱化该活动的显示。 |

  

用给定的属性启动一个新的实时活动。

返回：`LiveActivity<T>`

新的实时活动实例。

### `Widget`

支持的平台：Android、iOS。

表示一个小组件实例。提供管理小组件时间线的方法。

Widget 方法

### `getTimeline()`

支持的平台：iOS。

返回小组件当前的时间线 entry，包括过去和未来的 entry。

返回：`Promise<WidgetTimelineEntry[]>`

### `reload()`

支持的平台：Android、iOS。

强制重新加载小组件，使其刷新内容与时间线。

返回：`void`

### `setConfigurationParameterEnum(parameterName, options)`

支持的平台：iOS。

| Parameter | Type |
| --- | --- |
| `parameterName` | `keyof ConfigurationType & string` |
| `options`(optional) | [WidgetConfigurationEnum[]](https://docs.expo.dev/versions/latest/sdk/widgets.md#widgetconfigurationenum) |

  

替换动态 enum 配置参数的运行时选项。未设置运行时选项时，应用配置中的值仍作为后备。

返回：`void`

### `updateSnapshot(props)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `props` | `PropsType` | 要在小组件中显示的属性。 |

  

立即把小组件的内容设为给定 props，而不安排时间线。

返回：`void`

### `updateTimeline(entries)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `entries` | [WidgetTimelineEntry[]](https://docs.expo.dev/versions/latest/sdk/widgets.md#widgettimelineentry) | 时间线 entry，每条指定一个日期以及在该时间要显示的 props。 |

  

为小组件内容安排一系列更新，并重新加载小组件。

返回：`void`

## 方法

### `createCustomNotification(name, layout)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 布局的唯一名称。按下通知按钮以及恢复活跃通知时用它识别布局。 |
| `layout` | [CustomNotificationComponent](./widgets.md#customnotificationcomponentprops-environment)<T\> | 布局组件，需标记 `'widget'` 指令。 |

  

创建一个 factory，用于发布由给定布局渲染的通知。

该 factory 可以在所有平台上创建。在 Android 以外的平台上，它的方法会以 `UnavailabilityError` reject。

返回：`CustomNotificationFactory<T>`

示例

```tsx
import { Row, Text } from '@expo/ui/jetpack-compose';
import { createCustomNotification } from 'expo-widgets';

type Props = { status: string };

const OrderNotification = createCustomNotification('OrderNotification', (props: Props) => {
  'widget';
  return {
    collapsed: (
      <Row>
        <Text>{props.status}</Text>
      </Row>
    ),
  };
});

const order = await OrderNotification.post({ status: 'Preparing' }, { id: 'order-1', ongoing: true });
await order.update({ status: 'Delivered' }, { ongoing: false, timeoutAfter: 15 * 60 * 1000 });
```

### `createLiveActivity(name, liveActivity)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 实时活动名称。必须与应用配置中小组件配置的 `'name'` 字段一致。 |
| `liveActivity` | [LiveActivityComponent](./widgets.md#liveactivitycomponentprops-environment)<T\> | 实时活动组件，需标记 `'widget'` 指令。 |

  

创建一个 Live Activity Factory，用于管理特定类型的实时活动。

返回：`LiveActivityFactory<T>`

### `createWidget(name, widget, initialProps)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `string` | 小组件名。必须与应用配置中小组件配置的 `'name'` 字段一致。 |
| `widget` | (props: PropsType, context: [WidgetEnvironment](./widgets.md#widgetenvironment)<ConfigurationType\>) => [Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component) | 小组件组件，需标记 `'widget'` 指令。 |
| `initialProps`(optional) | `PropsType` | 在小组件时间线更新之前要显示的初始属性。 |

  

创建一个 Widget 实例。

返回：`Widget<PropsType, ConfigurationType>`

## 事件订阅

### `addPushToStartTokenListener(listener)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [PushToStartTokenEvent](./widgets.md#pushtostarttokenevent)) => void | 处理 push-to-start token 事件的回调函数。 |

  

添加 push-to-start token 事件的监听器。该 token 可用于通过 APNs 远程启动实时活动。

返回：`EventSubscription`

一个事件订阅，可用于移除该监听器。

### `addUserInteractionListener(listener)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [UserInteractionEvent](./widgets.md#userinteractionevent)) => void | 处理用户交互事件的回调函数。 |

  

添加小组件交互事件（例如按钮点击）的监听器。

返回：`EventSubscription`

一个事件订阅，可用于移除该监听器。

## 类型

### `CustomNotificationComponent(props, environment)`

支持的平台：Android。

返回自定义通知视图的函数。它必须以 `'widget'` 指令开头，并使用 `@expo/ui/jetpack-compose` 组件。

| Parameter | Type |
| --- | --- |
| `props` | `T` |
| `environment` | [CustomNotificationEnvironment](./widgets.md#customnotificationenvironment) |

返回：

[CustomNotificationLayout](./widgets.md#customnotificationlayout)

### `CustomNotificationEnvironment`

支持的平台：Android。

系统提供给自定义通知布局的值。

| Property | Type | Description |
| --- | --- | --- |
| colorScheme | `'light' \| 'dark'` | 渲染时设备的颜色方案。 |

### `CustomNotificationLayout`

支持的平台：Android。

自定义通知的视图。每个区域会以固定尺寸渲染到各自的 `RemoteViews` 中，因此一个区域不能依赖另一个区域的尺寸。

| Property | Type | Description |
| --- | --- | --- |
| collapsed | [ReactNode](https://reactnative.dev/docs/react-node) | 通知栏中显示的折叠行。系统给它约 64 个密度无关像素（dp）的高度。 |
| expanded(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 用户展开通知时显示的展开视图。系统给它最多 256 dp 的高度。省略时，系统从 `collapsed` 推导出展开视图。 |
| headsUp(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 通知在当前屏幕上方弹出时显示的 heads-up 视图。系统给它约 88 dp 的高度。省略时，系统复用 `collapsed`。是否显示 heads-up 视图由 channel 的重要性决定。 |

### `CustomNotificationOptions`

支持的平台：Android。

自定义通知的呈现选项。

| Property | Type | Description |
| --- | --- | --- |
| alertOnlyOnce(optional) | `boolean` | 声音、振动和 heads-up 视图是否只用于首次发布，而不用于更新。Default: `true` |
| autoCancel(optional) | `boolean` | 点击是否移除该通知。默认为 `ongoing` 的反值。 |
| channelId(optional) | `string` | 通知发布到的通知 channel。该 channel 必须存在，例如用 `expo-notifications` 创建的一个。默认使用 ID 为 `expo_widgets_notifications` 的低重要性 channel，`expo-widgets` 会在首次使用时创建它。系统设置中把它列为 "Notifications"。 |
| color(optional) | `string` | 强调色，格式为 `#RRGGBB` 或 `#AARRGGBB`。默认使用 `expo-notifications` config plugin 配置的颜色。 |
| id(optional) | `string` | 通知的 key。使用某个活跃通知的 key 发布会就地替换该通知。默认为随机 UUID。 |
| ongoing(optional) | `boolean` | 用户是否无法滑动移除该通知。Default: `false` |
| smallIcon(optional) | `string` | 用作小图标的 drawable 资源名。默认使用 `expo-notifications` config plugin 配置的图标，其次使用应用图标。 |
| text(optional) | `string` | 内容文本。当系统无法显示自定义视图时会使用它。 |
| timeoutAfter(optional) | `number` | 系统移除该通知的时间（毫秒）。在设置了 `ongoing` 为 `false` 的最终更新之后很有用。 |
| title(optional) | `string` | 内容标题。屏幕阅读器会朗读它，系统在无法显示自定义视图时也会使用它。 |
| url(optional) | `string` | 用户点击通知时在本应用中打开的 deep link。默认为应用的启动 intent。 |

### `CustomNotificationUpdateOptions`

支持的平台：Android。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[CustomNotificationOptions](./widgets.md#customnotificationoptions), 'id'\>

更新可以覆盖的呈现选项。更新时省略的选项沿用上一次发布或更新的值。

### `LevelOfDetail`

支持的平台：iOS 26+。

字面量类型：`string`

建议视图采用的细节级别（level of detail）。系统可以根据用户距离或其他系统特定因素更新 levelOfDetail 值，并允许内容自定义以适应显示不同的细节级别。

-   `simplified` —— 系统建议显示细节较少的简化视图。
-   `default` —— 系统对细节级别没有特定建议。

可接受的值为：`'simplified'` | `'default'`

### `LiveActivityComponent(props, environment)`

支持的平台：iOS。

返回实时活动布局的函数。

| Parameter | Type |
| --- | --- |
| `props` | `T` |
| `environment` | [LiveActivityEnvironment](./widgets.md#liveactivityenvironment) |

返回：

[LiveActivityLayout](./widgets.md#liveactivitylayout)

### `LiveActivityDismissalPolicy`

支持的平台：iOS。

字面量类型：`union`

结束实时活动时的 dismiss 策略。

-   `'default'` - 系统对实时活动的默认 dismiss 策略。
-   `'immediate'` - 系统立即移除已结束的实时活动。
-   `after(date)` - 系统在指定的时间（四小时窗口内）移除已结束的实时活动。

可接受的值为：`'default'` | `'immediate'` | `ReturnType<after>`

### `LiveActivityEnvironment`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| activityFamily(optional) | `ActivityFamily` | 支持的平台：iOS 18+。当前实时活动的尺寸家族。 |
| colorScheme | `'light' \| 'dark'` | 支持的平台：iOS。活动环境的颜色方案。 |
| isActivityFullscreen(optional) | `boolean` | 支持的平台：iOS 16.1+。活动当前是否以全屏显示。 |
| isActivityUpdateReduced(optional) | `boolean` | 支持的平台：iOS 18+。一个布尔值，表示实时活动的更新同步频率是否被降低。 |
| isLuminanceReduced(optional) | `boolean` | 支持的平台：iOS 16+。活动是否显示在亮度降低的上下文中。 |
| isStale(optional) | `boolean` | 支持的平台：iOS 16.2+。基于传给 `LiveActivityFactory.start()` 或 `LiveActivity.update()` 的 `staleDate`，表示活动内容是否已过期。可以用它来弱化系统不再保证的内容。它会在应用未运行时变为 `true`，因此实时活动可以在应用挂起时降级显示。 |
| levelOfDetail(optional) | [LevelOfDetail](./widgets.md#levelofdetail) | 支持的平台：iOS 26+。建议视图采用的细节级别。 |

### `LiveActivityEvents`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| onExpoWidgetsTokenReceived | (event: [PushTokenEvent](./widgets.md#pushtokenevent)) => void | 收到实时活动的 push token 时调用的函数。event：[PushTokenEvent](./widgets.md#pushtokenevent)。token 事件详情。 |

### `LiveActivityLayout`

支持的平台：iOS。

定义 iOS 实时活动的布局区域。

| Property | Type | Description |
| --- | --- | --- |
| banner | [ReactNode](https://reactnative.dev/docs/react-node) | 在通知中心显示的主 banner 内容。 |
| bannerSmall(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 在 CarPlay 和 WatchOS 中显示的较小 banner 内容。未提供时回退到 `banner`。 |
| compactLeading(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛 compact 呈现中的前部内容。 |
| compactTrailing(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛 compact 呈现中的尾部内容。 |
| expandedBottom(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛展开呈现中的底部内容。 |
| expandedCenter(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛展开呈现中的中部内容。 |
| expandedLeading(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛展开呈现中的前部内容。 |
| expandedTrailing(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛展开呈现中的尾部内容。 |
| minimal(optional) | [ReactNode](https://reactnative.dev/docs/react-node) | 灵动岛处于最小形态时显示的 minimal 内容。 |

### `PushTokenEvent`

支持的平台：iOS。

收到实时活动的 push token 时发出的事件。

| Property | Type | Description |
| --- | --- | --- |
| activityId | `string` | 实时活动的 ID。 |
| pushToken | `string` | 该实时活动的 push token。 |

### `PushToStartTokenEvent`

支持的平台：iOS。

收到 push-to-start token 时发出的事件。

| Property | Type | Description |
| --- | --- | --- |
| activityPushToStartToken | `string` | 用于远程启动实时活动的 push-to-start token。 |

### `UserInteractionEvent`

支持的平台：Android、iOS。

用户与小组件交互时发出的事件。

| Property | Type | Description |
| --- | --- | --- |
| notificationId(optional) | `string` | 支持的平台：Android。包含该按钮的自定义通知的 key。小组件交互时不存在。 |
| source | `string` | 触发该交互的小组件。 |
| target | `string` | 被按下的按钮/开关。 |
| timestamp | `number` | 事件的时间戳。 |
| type | `'ExpoWidgetsUserInteraction'` | 事件类型标识符。 |

### `WidgetConfigurationEnum`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| name | `string` | 用户可见的选项标签。 |
| subtitle(optional) | `string` | 支持的平台：iOS。向用户显示的可选副文本。 |
| value | `string` | 在 `environment.configuration` 中可用的值。 |

### `WidgetEnvironment`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| colorScheme(optional) | `'light' \| 'dark'` | 小组件环境的颜色方案。 |
| configuration | `T` | 支持的平台：iOS 17+。小组件配置参数。 |
| date(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 小组件渲染的日期。 |
| isLuminanceReduced(optional) | `boolean` | 支持的平台：iOS 16+。一个布尔值，表示显示器或环境当前是否需要降低亮度。检测到这种情况时，请降低视图的整体亮度。例如可以把大的填充形状改为描边，并选择不那么亮的颜色。 |
| levelOfDetail(optional) | [LevelOfDetail](./widgets.md#levelofdetail) | 支持的平台：iOS 26+。建议视图采用的细节级别。 |
| showsWidgetLabel(optional) | `boolean` | 支持的平台：iOS 16+。一个布尔值，表示 accessory 家族的小组件是否可以显示 accessory 标签。 |
| widgetContentMargins(optional) | `{ bottom: number, leading: number, top: number, trailing: number }` | 支持的平台：iOS 17+。小组件的内容边距。 |
| widgetFamily(optional) | [WidgetFamily](./widgets.md#widgetfamily) | 支持的平台：iOS。小组件的家族。 |
| widgetRenderingMode(optional) | [WidgetRenderingMode](./widgets.md#widgetrenderingmode) | 支持的平台：iOS 16+。小组件的渲染模式，取决于系统在何处显示它。 |
| widgetSize(optional) | `{ height: number, width: number }` | 支持的平台：Android。小组件的尺寸，单位为密度无关像素（dp）。 |

### `WidgetFamily`

支持的平台：iOS。

字面量类型：`string`

小组件家族（尺寸）。

-   `systemSmall` - 小的方形小组件（2x2 网格）。
-   `systemMedium` - 中等小组件（4x2 网格）。
-   `systemLarge` - 大的小组件（4x4 网格）。
-   `systemExtraLarge` - 超大号小组件（仅 iPad，6x4 网格）。
-   `accessoryCircular` - 锁屏用的圆形 accessory 小组件。
-   `accessoryRectangular` - 锁屏用的长方形 accessory 小组件。
-   `accessoryInline` - 锁屏用的行内 accessory 小组件。

可接受的值为：`'systemSmall'` | `'systemMedium'` | `'systemLarge'` | `'systemExtraLarge'` | `'accessoryCircular'` | `'accessoryRectangular'` | `'accessoryInline'`

### `WidgetRenderingMode`

支持的平台：iOS。

字面量类型：`string`

由 WidgetKit 提供的小组件渲染模式。

-   `fullColor` —— 主屏幕小组件（默认）。
-   `accented` —— 着色小组件（iOS 18+）和 watchOS。
-   `vibrant` —— 锁屏小组件。

可接受的值为：`'fullColor'` | `'accented'` | `'vibrant'`

### `WidgetTimelineEntry`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| date | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 小组件应更新的日期。 |
| props | `T` | 要传给小组件的 props。 |
