---
source_url: https://docs.expo.dev/versions/latest/sdk/font
source_hash: sha256:67d311289bfdf381e00a2dbd776cbffd42aa4d763fa6bf4bb306244fd41b1281
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Font

一个库，允许在运行时加载字体并在 React Native 组件中使用。

Android, iOS, tvOS, Web, Included in Expo Go

推荐版本：~58.0.12

`expo-font` 允许从 web 加载字体并在 React Native 组件中使用。更详细的使用说明请参见[字体](https://docs.expo.dev/develop/user-interface/fonts.md)指南。

## 安装

```sh
# npm
npx expo install expo-font

# yarn
yarn expo install expo-font

# pnpm
pnpm expo install expo-font

# bun
bun expo install expo-font
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

向应用添加字体有两种方式：使用 `expo-font` config plugin（推荐用于 Android 和 iOS），或在运行时加载字体（这种方式在所有平台包括 web 上都能用）。

在 Android 和 iOS 上，该插件允许你在构建时内嵌字体文件，这比 [`useFonts`](./font.md#usefonts) 或 [`loadAsync`](./font.md#loadasyncfontfamilyorfontmap-source) 更高效。配置好 config plugin 并运行 [prebuild](../../../workflow/continuous-native-generation.md#usage) 之后，你就可以直接渲染自定义字体了。该插件可以通过多种方式配置，用法见[字体](https://docs.expo.dev/develop/user-interface/fonts.md#with-expo-font-config-plugin)指南。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-font",
        {
          "fonts": ["./path/to/file.ttf"],
          "android": {
            "fonts": [
              {
                "fontFamily": "Source Serif 4",
                "fontDefinitions": [
                  {
                    "path": "./path/to/SourceSerif4-ExtraBold.ttf",
                    "weight": 800
                  }
                ]
              },
              {
                "fontFamily": "Roboto Flex",
                "path": "./path/to/RobotoFlex.ttf",
                "fontDefinitions": [
                  { "weight": 400 },
                  { "weight": 700 },
                  { "weight": 400, "style": "italic", "axes": { "slnt": -10 } }
                ]
              }
            ]
          },
          "ios": {
            "fonts": ["./path/to/SourceSerif4-ExtraBold.ttf"]
          }
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `fonts` | `[]` | 要链接到原生工程的字体定义数组。路径应相对于项目根目录。在 Android 上，文件名会成为字体族名称。在 iOS 上，字体族名称始终直接取自字体文件，可能与文件名不一致 —— 请遵循[命名建议](https://docs.expo.dev/develop/user-interface/fonts.md#how-to-determine-which-font-family-name-to-use)，或用 [`getLoadedFonts`](./font.md#getloadedfonts) 查看可用的字体。 |
| `android` | `{}` | 一个对象，其 `fonts` 数组包含要在 Android 上链接到原生工程的字体定义。可以在 `fonts` 内使用对象语法来内嵌带自定义字体族名称的 [xml 字体](https://developer.android.com/develop/ui/views/text-and-emoji/fonts-in-xml)。 |
| `ios` | `{}` | 一个对象，其 `fonts` 数组包含要在 iOS 上链接到原生工程的字体文件路径。字体族名称直接取自字体文件。 |

#### 你是否在现有 React Native 应用中使用该库？

-   **Android：**把字体文件复制到 **android/app/src/main/assets/fonts**。
-   **iOS**：参见 Apple Developer 文档中的[向应用添加自定义字体](https://developer.apple.com/documentation/uikit/adding-a-custom-font-to-your-app)。

## 用法

如果你不想使用 [config plugin](./font.md#configuration-in-app-config)，可以用 `useFonts` hook 在运行时加载字体，如下方代码片段所示：

```tsx Example of loading and using a custom font
import { useFonts } from 'expo-font';
import * as SplashScreen from 'expo-splash-screen';
import { useEffect } from 'react';
import { Text, View, StyleSheet } from 'react-native';

SplashScreen.preventAutoHideAsync();

export default function App() {
  // Use `useFonts` only if you can't use the config plugin.
  const [loaded, error] = useFonts({
    'Inter-Black': require('./assets/fonts/Inter-Black.otf'),
  });

  useEffect(() => {
    if (loaded || error) {
      SplashScreen.hideAsync();
    }
  }, [loaded, error]);

  if (!loaded && !error) {
    return null;
  }

  return (
    <View style={styles.container}>
      <Text style={{ fontFamily: 'Inter-Black', fontSize: 30 }}>Inter Black</Text>
      <Text style={{ fontSize: 30 }}>Platform Default</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});
```

### 可变字体

上面示例中的 `Roboto Flex` 条目是一个可变字体：单个文件包含多种字形。你可以用 `fontWeight` 和 `fontStyle` 样式属性选择其中一种字形。可变字体同样可以与 [`useFonts`](./font.md#usefonts) 一起使用。要了解更多，请参见字体指南中的[可变字体](https://docs.expo.dev/develop/user-interface/fonts.md#variable-fonts)。

### 多种字重与字形

一个字体族也可以包含多个静态字体文件，例如常规体、粗体和斜体。要把它们加载到同一个 `fontFamily` 名称下，请传给 [`useFonts`](./font.md#usefonts) 或 [`loadAsync`](./font.md#loadasyncfontfamilyorfontmap-source) 一个 [`FontFamilyDefinition`](./font.md#fontfamilydefinition) 数组，而不是 map。然后用 `fontWeight` 和 `fontStyle` 样式属性选择字形。要了解更多，请参见字体指南中的[为一个字体族加载多种字重与字形](https://docs.expo.dev/develop/user-interface/fonts.md#loading-multiple-weights-and-styles-for-one-font-family)。

## API

```js
import * as Font from 'expo-font';
```

## 常量

### `useFonts`

支持的平台：Android、iOS、tvOS、Web。

类型：`UseFontHook`

使用 [`loadAsync`](./font.md#loadasyncfontfamilyorfontmap-source) 在运行时加载字体 map。如果字体已加载并可使用，则返回 `true`。如果出错，它还会返回一个错误，供开发时使用。

> 注意，当你动态改变字体 map 时，字体不会被“重新加载”。

> 一个 `fontFamily` 只会加载一次。请在同一次 `useFonts` 调用中声明它的所有字形。对于已加载的 `fontFamily`，后续调用不会添加任何字形，即使该次调用列出了更多字形。

示例

```tsx
const [loaded, error] = useFonts({
  'Inter-Black': require('./assets/fonts/Inter-Black.otf'),
});
```

在 web 上，为同一个字体族加载多种字重或字形，浏览器就能用 CSS 的 `font-weight` 和 `font-style` 属性选择正确的字形：

```tsx
const [loaded, error] = useFonts([
  {
    fontFamily: 'Inter',
    fontDefinitions: [
      { path: require('./assets/fonts/Inter-Regular.otf'), weight: 400 },
      { path: require('./assets/fonts/Inter-Italic.otf'), weight: 400, style: 'italic' },
      { path: require('./assets/fonts/Inter-Bold.otf'), weight: 700 },
    ],
  },
]);
```

## 方法

### `getLoadedFonts()`

支持的平台：Android、iOS、tvOS、Web。

同步获取所有已加载的字体。这包括使用 config plugin 在构建时打包的字体，以及使用 `loadAsync` 在运行时加载的字体。

返回：`string[]`

返回一个字符串数组，你可以把它用作 `fontFamily` [样式属性](https://reactnative.dev/docs/text#style)。

### `isLoaded(fontFamily)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `fontFamily` | `string` | 用于加载 `FontResource` 的名称。 |

  

同步检测 `fontFamily` 对应的字体是否已加载完成。

返回：`boolean`

如果字体已完全加载，返回 `true`。

### `isLoading(fontFamily)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `fontFamily` | `string` | 用于加载 `FontResource` 的名称。 |

  

同步检测 `fontFamily` 对应的字体是否仍在加载中。

返回：`boolean`

如果字体仍在加载，返回 `true`。

### `loadAsync(fontFamilyOrFontMap, source)`

支持的平台：Android、iOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `fontFamilyOrFontMap` | [FontMap](./font.md#fontmap) | 字符串、可作为 React Native `Text` 元素 `fontFamily` [样式属性](https://reactnative.dev/docs/text#style)的值 map，或用于为每个字体族加载多种字形的 [`FontFamilyDefinition`](./font.md#fontfamilydefinition) 数组。 |
| `source`(optional) | [FontSource](./font.md#fontsource) | 应加载到 `fontFamily` 命名空间中的字体资源。 |

  

一种从静态或远程资源加载字体、随后可配合平台原生文本元素使用的更高效方法。在浏览器中，它会为字体在共享样式表中生成一个 `@font-face` 块。使用此方法不需要任何 CSS。

> **Note**：只要有可能，我们建议改用 [config plugin](./font.md#configuration-in-app-config)。

> **Note**：当 `fontFamily` 已经加载时，该方法会直接解析而不会替换它。这一点在字符串与数组两种 API 中都成立，且跨多次调用也成立：一个 `fontFamily` 只会加载一次。请在那一次调用中声明它的所有字形。对于已加载的 `fontFamily`，后续调用不会添加任何字形，即使该次调用列出了第一次调用没有的字形。

返回：`Promise<void>`

返回一个 promise，在字体加载完成时兑现。通常你可能想把该方法包在 `try/catch/finally` 中，以确保字体加载失败时应用仍能继续运行。

### `renderToImageAsync(glyphs, options)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `glyphs` | `string` | 要导出的文本。 |
| `options`(optional) | [RenderToImageOptions](./font.md#rendertoimageoptions) | RenderToImageOptions。 |

  

用给定的文本创建一张图片。

返回：`Promise<RenderToImageResult>`

在返回图片元数据时兑现的 Promise。

## 接口

### `RenderToImageOptions`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| color(optional) | `string` | 字体颜色。Default: `'black'` |
| fontFamily(optional) | `string` | 字体族名称。Default: `system default` |
| lineHeight(optional) | `number` | 文本的行高。接受以 dp 为单位的数字。 |
| size(optional) | `number` | 字体大小。Default: `24` |

### `RenderToImageResult`

支持的平台：Android、iOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | 图片高度，单位为 dp。 |
| scale | `number` | 图片的缩放因子。将 dp 尺寸乘以该值即可得到以像素为单位的尺寸。 |
| uri | `string` | 图片的文件 uri。 |
| width | `number` | 图片宽度，单位为 dp。 |

## 类型

### `FontFaceDefinition`

支持的平台：Android、iOS、tvOS、Web。

属于某个 [`FontFamilyDefinition`](./font.md#fontfamilydefinition) 的单个字体字形。用 `weight` 和 `style` 区分同一 `fontFamily` 的不同字形，例如某款字体的粗体或斜体。

| Property | Type | Description |
| --- | --- | --- |
| display(optional) | [FontDisplay](./font.md#fontdisplay) | 支持的平台：Web。在浏览器中为该字形设置 [`font-display`](./font.md#fontdisplay) 属性。 |
| path | [FontSource](./font.md#fontsource) | 为该字形加载的字体资源，可以是 [`FontSource`](./font.md#fontsource) 接受的任何格式。 |
| style(optional) | `'normal' \| 'italic' \| 'oblique'` | 在 Android 上，是用于选择该字形的声明式字形。未设置时，以从字体文件中读到的字形为准。在低于 29 的 API 级别上，只会加载字体族的默认字形（最接近常规、直立字重与字形的那一个）。在 iOS 上，该值不用于选择字形；iOS 改为读取字体文件自身元数据中内嵌的字形。在 web 上，映射到 CSS 的 `font-style` 属性。对于同时涵盖直立与斜体/倾斜字形的可变字体文件，请保持未设置 —— 赋予单个值会把该字形限制为仅该字形。 |
| weight(optional) | `number \| string` | 在 Android 上，是用于选择该字形的声明式字重。未设置时，以从字体文件中读到的字重为准，可变字体字形会保留其完整的 `wght` 轴 —— `fontWeight` 会渲染出对应的实例。给可变字体字形设置字重会把它固定在该单一实例上。在低于 29 的 API 级别上，只会加载字体族的默认字形（最接近常规、直立字重与字形的那一个）。在 iOS 上，该值不用于选择字形；iOS 改为读取字体文件自身元数据中内嵌的字重。在 web 上，映射到 CSS 的 `font-weight` 属性。可变字体文件还可以把字重范围声明为 `'<min> <max>'`，例如 `'100 900'`。对于涵盖其完整字重范围的可变字体文件，请保持未设置 —— 赋予单个值会把该字形限制为仅该字重。字重范围在 Android 上会被忽略，Android 会保留可变字体的完整 `wght` 轴；在 iOS 上也同样被忽略，iOS 改为从字体文件读取字重。 |

### `FontFamilyDefinition`

支持的平台：Android、iOS、tvOS、Web。

把一到多个 [`FontFaceDefinition`](./font.md#fontfacedefinition) 归组到同一个 `fontFamily` 名称下。用它加载同一款字体的多种字重或字形（例如常规体、粗体和斜体），以便浏览器能用 CSS 的 `font-weight` 和 `font-style` 属性选择正确的字形。

| Property | Type | Description |
| --- | --- | --- |
| fontDefinitions | [FontFaceDefinition[]](https://docs.expo.dev/versions/latest/sdk/font.md#fontfacedefinition) | 组成 `fontFamily` 的各字形（例如不同的字重或字形）。 |
| fontFamily | `string` | 作为 React Native `Text` 元素 `fontFamily` [样式属性](https://reactnative.dev/docs/text#style)使用的名称。 |

### `FontMap`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

[`useFonts`](./font.md#usefonts) 和 [`loadAsync`](./font.md#loadasyncfontfamilyorfontmap-source) 接受的值：单个 `fontFamily` 名称、从 `fontFamily` 名称到 [`FontSource`](./font.md#fontsource) 的 map，或用于为每个字体族加载多种字形的 [`FontFamilyDefinition`](./font.md#fontfamilydefinition) 数组。

可接受的值为：`string` | Record<string, [FontSource](./font.md#fontsource)\>

### `FontResource`

支持的平台：Android、iOS、tvOS、Web。

一个对象，配合 [`loadAsync`](./font.md#loadasyncfontfamilyorfontmap-source) 使用时用于指定加载到所给字体命名空间中的资源。

| Property | Type | Description |
| --- | --- | --- |
| default(optional) | `string` | - |
| display(optional) | [FontDisplay](./font.md#fontdisplay) | 支持的平台：Web。在浏览器中为给定字体设置 [`font-display`](./font.md#fontdisplay) 属性。 |
| style(optional) | `'normal' \| 'italic' \| 'oblique'` | 当该资源是某个 [`FontFaceDefinition`](./font.md#fontfacedefinition) 的 `path`、且该字形未自行声明时，设置字形的 `style`。在字体族定义之外，只有浏览器会把这个值当作 CSS 的 `font-style` 属性使用。 |
| uri(optional) | `string \| number` | - |
| weight(optional) | `number \| string` | 当该资源是某个 [`FontFaceDefinition`](./font.md#fontfacedefinition) 的 `path`、且该字形未自行声明时，设置字形的 `weight`。在字体族定义之外，只有浏览器会把这个值当作 CSS 的 `font-weight` 属性使用。 |

### `FontSource`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`union`

你可以提供给 [`loadAsync()`](./font.md#loadasyncfontfamilyorfontmap-source) 函数的各种资源类型。字体源可以是 URI、模块 ID 或 Expo Asset。

可接受的值为：`string` | `number` | [Asset](./asset.md#asset) | [FontResource](./font.md#fontresource)

### `ServerFontResourceDescriptor`

支持的平台：Android、iOS、tvOS、Web。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| css | `string` | - |
| id | `string` | - |
| type | `'style'` | - |

或者 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| as | `'font'` | - |
| crossOrigin(optional) | `'anonymous' \| 'use-credentials' \| undefined` | - |
| href | `string` | - |
| rel | `'preload'` | - |
| type | `'link'` | - |

## 枚举

### `FontDisplay`

支持的平台：Web。

为给定字体设置 [font-display](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-display)。web 上默认的字体取值是 `FontDisplay.AUTO`。尽管在原生平台上设置 `fontDisplay` 不起作用，但默认行为在 iOS、Samsung、Pixel 等旗舰设备上会模拟 `FontDisplay.SWAP`。在 One Plus 设备上默认行为有所不同。在浏览器中，该值设置在生成的 `@font-face` CSS 块里，而不是作为样式属性，这意味着你无法根据使用它的元素动态改变该值。

#### `AUTO`

`FontDisplay.AUTO = "auto"`

**（默认）**字体显示策略由用户代理或平台决定。通常默认是：在字体加载完成前文本不可见。适用于需要特定呈现方式的按钮或横幅。

#### `BLOCK`

`FontDisplay.BLOCK = "block"`

在字体加载完成前文本不可见。如果字体加载失败，则什么都不会显示 —— 在调试文本缺失问题时最好关闭该选项。

#### `FALLBACK`

`FontDisplay.FALLBACK = "fallback"`

在 `SWAP` 与 `BLOCK` 之间的行为折中。会有一次[100ms 超时](https://developers.google.com/web/updates/2016/02/font-display?hl=en)，在此期间使用自定义字体的文本不可见，之后文本要么切换为带样式的文本，要么显示无样式的文本并继续加载自定义字体。适用于需要使用自定义字体、但也应能快速供屏幕阅读器使用的按钮。

#### `OPTIONAL`

`FontDisplay.OPTIONAL = "optional"`

行为与 `FALLBACK` 几乎完全相同，唯一区别是浏览器会根据连接速度较慢或关键资源需求来决定是否加载字体。

#### `SWAP`

`FontDisplay.SWAP = "swap"`

在加载所需字体的同时，先用默认字体立即渲染回退文本。这能让内容看起来是即时加载的，通常也是首选方案。

## 错误码

| Code | Description |
| --- | --- |
| ERR_FONT_API | 传给 `loadAsync` 的参数无效。 |
| ERR_FONT_SOURCE | 所提供的资源类型不正确。 |
| ERR_WEB_ENVIRONMENT | 浏览器的 `document` 元素不支持注入字体。 |
| ERR_DOWNLOAD | 下载所提供的资源失败。 |
| ERR_FONT_FAMILY | 提供了无效的字体族名称。 |
| ERR_UNLOAD | 试图卸载尚未加载完成的字体。 |
