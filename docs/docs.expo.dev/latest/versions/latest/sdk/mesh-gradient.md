---
source_url: https://docs.expo.dev/versions/latest/sdk/mesh-gradient
source_hash: sha256:e339cba9cbda05efc8485c4dd81210045902c79b1ebeb0fc87d0e15a5cdc4cbe
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo MeshGradient

一个将 SwiftUI 的 MeshGradient 视图暴露给 React Native 的模块。

Android、iOS、tvOS，包含在 Expo Go 中

推荐版本：~58.0.4

## 安装

```sh
# npm
npx expo install expo-mesh-gradient

# yarn
yarn expo install expo-mesh-gradient

# pnpm
pnpm expo install expo-mesh-gradient

# bun
bun expo install expo-mesh-gradient
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```tsx
import { MeshGradientView } from 'expo-mesh-gradient';

function App() {
  return (
    <MeshGradientView
      style={{ flex: 1 }}
      columns={3}
      rows={3}
      colors={['red', 'purple', 'indigo', 'orange', 'white', 'blue', 'yellow', 'green', 'cyan']}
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
  );
}
```

## 组件

### `MeshGradientView`

支持的平台：Android、iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[MeshGradientViewProps](./mesh-gradient.md#meshgradientviewprops)\>

MeshGradientViewProps

### `colors`

支持的平台：Android、iOS、tvOS。

可选 • 类型：[ColorValue[]](https://reactnative.dev/docs/colors) • 默认值：`[]`

一个颜色数组。必须包含 `columns * rows` 个元素。

### `columns`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`number` • 默认值：`0`

网格的宽度，即每行的顶点数。

### `ignoresSafeArea`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`true`

定位视图时是否忽略安全区域。

### `mask`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

使用给定子视图的 alpha 通道对渐变进行遮罩。

> **注意**：启用该选项后，子视图上的所有用户交互（手势）都会被忽略。

### `points`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`number[][]` • 默认值：`[]`

一个网格上二维点的数组。必须包含 `columns * rows` 个元素。

### `resolution`

支持的平台：Android。

可选 • 类型：`{ x: number, y: number }`

指定在点与点之间的路径上采样多少个点。

### `rows`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`number` • 默认值：`0`

网格的高度，即每列的顶点数。

### `smoothsColors`

支持的平台：Android、iOS、tvOS。

可选 • 类型：`boolean` • 默认值：`true`

是否对网格中的颜色（而不仅是网格形状）使用三次（平滑）插值。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)
