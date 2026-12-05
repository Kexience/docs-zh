---
source_url: https://docs.expo.dev/versions/latest/sdk/svg
source_hash: sha256:a82e04d7d8e3d080df742847137ad2b258f13ef49d83635d8dff249eb2907895
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-svg

一个让你可以在应用中使用 SVG 的库。

Android、iOS、macOS、tvOS、Web，包含在 Expo Go 中

推荐版本：15.16.0

`react-native-svg` 让你可以在应用中使用 SVG，并支持交互和动画。

## 安装

```sh
# npm
npx expo install react-native-svg

# yarn
yarn expo install react-native-svg

# pnpm
pnpm expo install react-native-svg

# bun
bun expo install react-native-svg
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/react-native-community/react-native-svg#with-react-native-cli)操作。

## API

```js
import * as Svg from 'react-native-svg';
```

### `Svg`

一组绘图原语，例如 `Circle`、`Rect`、`Path`、`ClipPath` 和 `Polygon`。它支持大多数 SVG 元素和属性。该实现由 [react-native-svg](https://github.com/react-native-community/react-native-svg) 提供，文档也在该仓库中。

```tsx SVG
import Svg, { Circle, Rect, SvgProps } from 'react-native-svg';

export default function SvgComponent(props: SvgProps) {
  return (
    <Svg height="50%" width="50%" viewBox="0 0 100 100" {...props}>
      <Circle cx="50" cy="50" r="45" stroke="blue" strokeWidth="2.5" fill="green" />
      <Rect x="15" y="15" width="70" height="70" stroke="red" strokeWidth="2" fill="yellow" />
    </Svg>
  );
}
```

### 提示

以下是一些能帮你快速上手的实用链接！

-   在寻找 SVG？可以试试 [Lucide](https://lucide.dev/)。
-   使用 [Figma](https://www.figma.com/) 免费创建或修改你自己的 SVG。
-   用 [SVGOMG](https://jakearchibald.github.io/svgomg/) 优化你的 SVG。这会让代码更小、更易于处理。为在 Android 上获得最佳效果，务必不要删除 `viewbox`。
-   在浏览器中使用 [SVGR](https://react-svgr.com/playground/?native=true&typescript=true) 将你的 SVG 转换为 Expo 组件。

## 了解更多

[访问官方文档](https://github.com/software-mansion/react-native-svg) — 获取 API 及其用法的完整信息。
