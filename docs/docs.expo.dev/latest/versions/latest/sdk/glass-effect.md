---
source_url: https://docs.expo.dev/versions/latest/sdk/glass-effect
source_hash: sha256:4cabb031eb5282b1b96fa7cad6726fe1968c02226661a804e7e2713c29f52bfc
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo GlassEffect

使用 iOS 原生 UIVisualEffectView 渲染液态玻璃效果的 React 组件。

iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.6

> `GlassView` 仅在 iOS 26 及更高版本上可用。在不支持的平台上，它会回退为普通的 `View`。

使用 [`UIVisualEffectView`](https://developer.apple.com/documentation/uikit/uivisualeffectview) 渲染原生 iOS 液态玻璃效果的 React 组件。支持可自定义的玻璃样式和色调颜色。

## 安装

```sh
# npm
npx expo install expo-glass-effect

# yarn
yarn expo install expo-glass-effect

# pnpm
pnpm expo install expo-glass-effect

# bun
bun expo install expo-glass-effect
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

### `GlassView`

`GlassView` 组件渲染原生 iOS 玻璃效果。它支持不同的玻璃效果样式，并可用色调颜色进行自定义，以满足各种审美需求。

```jsx Basic GlassView usage
import { StyleSheet, View, Image } from 'react-native';
import { GlassView } from 'expo-glass-effect';

export default function App() {
  return (
    <View style={styles.container}>
      <Image
        style={styles.backgroundImage}
        source={{
          uri: 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=400&fit=crop',
        }}
      />

      {/* Basic Glass View */}
      <GlassView style={styles.glassView} />

      {/* Glass View with clear style */}
      <GlassView style={styles.tintedGlassView} glassEffectStyle="clear" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  backgroundImage: {
    ...StyleSheet.absoluteFill,
    width: '100%',
    height: '100%',
  },
  glassView: {
    position: 'absolute',
    top: 100,
    left: 50,
    width: 200,
    height: 100,
    borderRadius: 12,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  tintedGlassView: {
    position: 'absolute',
    top: 250,
    left: 50,
    width: 200,
    height: 100,
    borderRadius: 12,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  text: {
    fontSize: 16,
    fontWeight: '600',
    color: '#000',
    textAlign: 'center',
  },
});
```

### `GlassContainer`

`GlassContainer` 组件让你把多个玻璃视图组合成一种合并效果。

```jsx GlassContainer example
import { StyleSheet, View, Image } from 'react-native';
import { GlassView, GlassContainer } from 'expo-glass-effect';

export default function GlassContainerDemo() {
  return (
    <View style={styles.container}>
      <Image
        style={styles.backgroundImage}
        source={{
          uri: 'https://images.unsplash.com/photo-1547036967-23d11aacaee0?w=400&h=600&fit=crop',
        }}
      />
      <GlassContainer spacing={10} style={styles.containerStyle}>
        <GlassView style={styles.glass1} isInteractive />
        <GlassView style={styles.glass2} />
        <GlassView style={styles.glass3} />
      </GlassContainer>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  backgroundImage: {
    ...StyleSheet.absoluteFill,
    width: '100%',
    height: '100%',
  },
  containerStyle: {
    position: 'absolute',
    top: 200,
    left: 50,
    width: 250,
    height: 100,
    flexDirection: 'row',
    alignItems: 'center',
    gap: 5,
  },
  glass1: {
    width: 60,
    height: 60,
    borderRadius: 30,
  },
  glass2: {
    width: 50,
    height: 50,
    borderRadius: 25,
  },
  glass3: {
    width: 40,
    height: 40,
    borderRadius: 20,
  },
});
```

### 带动画的玻璃效果样式

`glassEffectStyle` 属性接受一个配置对象，其中包含 `animate` 和 `animationDuration` 属性，可用原生方式为玻璃样式之间的切换添加动画。这是在不修改 `opacity` 的情况下淡入淡出玻璃效果的推荐做法。

```jsx Animated glass effect style
import { useState } from 'react';
import { StyleSheet, Text, View, Image, Pressable } from 'react-native';
import { GlassView } from 'expo-glass-effect';

export default function AnimatedGlassStyleExample() {
  const [visible, setVisible] = useState(true);

  return (
    <View style={styles.container}>
      <View style={styles.backgroundImage}>
        <Image
          style={{
            width: 300,
            height: 200,
          }}
          source={{
            uri: 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=400&fit=crop',
          }}
        />
        <GlassView
          style={styles.glassView}
          glassEffectStyle={{
            style: visible ? 'clear' : 'none',
            animate: true,
            animationDuration: 0.5,
          }}
        />
      </View>
      <Pressable style={styles.toggleButton} onPress={() => setVisible(prev => !prev)}>
        <Text style={styles.toggleButtonText}>{visible ? 'Hide' : 'Show'} Glass Effect</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    height: 300,
    width: 300,
  },
  backgroundImage: {
    position: 'absolute',
  },
  glassView: {
    position: 'absolute',
    width: 200,
    height: 120,
    borderRadius: 12,
  },
  toggleButton: {
    position: 'absolute',
    bottom: 100,
    alignSelf: 'center',
    backgroundColor: '#007AFF',
    paddingVertical: 14,
    paddingHorizontal: 24,
    borderRadius: 12,
  },
  toggleButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
});
```

### 透明度动画的替代做法

Apple 不建议在 `GlassView` 或其父视图上使用低于 `1` 的 `opacity` 值，如[设置正确的 alpha 值](https://developer.apple.com/documentation/uikit/uivisualeffectview#Set-the-correct-alpha-value)所述。透明度很低时，玻璃效果不会渲染。如果仍要对透明度做动画，可以用 Reanimated 为包裹视图的透明度添加动画，同时在期望的样式与 `'none'` 之间切换 `glassEffectStyle`。

```jsx Glass effect opacity animation workaround
import { GlassView } from 'expo-glass-effect';
import { StyleSheet, Text, View, Image, Pressable } from 'react-native';
import Animated, {
  useAnimatedProps,
  useAnimatedStyle,
  useSharedValue,
  withTiming,
} from 'react-native-reanimated';

const AnimatedGlassView = Animated.createAnimatedComponent(GlassView);

export default function GlassOpacityAnimationExample() {
  const fadeOpacity = useSharedValue(0);

  const glassViewProps = useAnimatedProps(() => {
    const glassEffectStyle = fadeOpacity.value > 0.02 ? 'regular' : 'none';
    return {
      glassEffectStyle,
      style: {
        width: 150,
        height: 100,
        borderRadius: 12,
        position: 'absolute',
      },
    };
  });

  const fadeOpacityStyle = useAnimatedStyle(() => ({
    position: 'absolute',
    opacity: fadeOpacity.value,
    width: 150,
    height: 100,
    borderRadius: 12,
  }));

  return (
    <>
      <Text style={styles.title}>Opacity Animation Workaround (iOS 26.1+)</Text>
      <View style={styles.backgroundContainer}>
        <Image
          style={styles.backgroundImage}
          source={{
            uri: 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=400&fit=crop',
          }}
        />
        <Animated.View style={fadeOpacityStyle}>
          <AnimatedGlassView animatedProps={glassViewProps} />
        </Animated.View>
      </View>

      <Pressable
        style={styles.toggleButton}
        onPress={() => {
          fadeOpacity.value = withTiming(fadeOpacity.value > 0.5 ? 0 : 1, { duration: 500 });
        }}>
        <Text style={styles.toggleButtonText}>Toggle glass visibility</Text>
      </Pressable>
    </>
  );
}

const styles = StyleSheet.create({
  title: {
    fontSize: 20,
    fontWeight: 'bold',
  },
  backgroundContainer: {
    height: 300,
    borderRadius: 12,
    overflow: 'hidden',
    position: 'relative',
  },
  backgroundImage: {
    width: '100%',
    height: '100%',
  },
  toggleButton: {
    backgroundColor: '#007AFF',
    paddingVertical: 14,
    paddingHorizontal: 24,
    borderRadius: 12,
    alignItems: 'center',
  },
  toggleButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
});
```

### `isLiquidGlassAvailable`

`isLiquidGlassAvailable` 函数让你检查编译后的应用中是否有液态玻璃效果可用。它会校验系统版本、编译器版本，以及 [**Info.plist**](https://developer.apple.com/documentation/BundleResources/Information-Property-List/UIDesignRequiresCompatibility) 设置。

```tsx
import { Text } from 'react-native';
import { isLiquidGlassAvailable } from 'expo-glass-effect';

export default function CheckLiquidGlass() {
  return (
    <Text>
      {isLiquidGlassAvailable()
        ? 'Liquid Glass effect is available'
        : 'Liquid Glass effect is not available'}
    </Text>
  );
}
```

### `isGlassEffectAPIAvailable`

`isGlassEffectAPIAvailable` 函数检查液态玻璃 API 在设备运行时是否可用。

> 增加此 API 是因为某些 iOS 26 beta 版本没有可用的液态玻璃 API，可能导致崩溃。在应用中使用 `GlassView` 之前应先检查，以确保兼容性。更多信息见 [GitHub issue #40911](https://github.com/expo/expo/issues/40911)。

```tsx
import { Text } from 'react-native';
import { isGlassEffectAPIAvailable } from 'expo-glass-effect';

export default function CheckGlassEffectAPI() {
  return (
    <Text>
      {isGlassEffectAPIAvailable()
        ? 'Glass Effect API is available'
        : 'Glass Effect API is not available'}
    </Text>
  );
}
```

## API

```js
import {
  GlassView,
  GlassContainer,
  isLiquidGlassAvailable,
  isGlassEffectAPIAvailable,
} from 'expo-glass-effect';
```

## 组件

### `GlassContainer`

支持的平台：iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[GlassContainerProps](./glass-effect.md#glasscontainerprops)\>

GlassContainerProps

### `ref`

支持的平台：iOS、tvOS。

可选 • 类型：Ref<[View](https://reactnative.dev/docs/view)\>

### `spacing`

支持的平台：iOS、tvOS。

可选 • 类型：`number` • 默认值：`undefined`

玻璃元素开始相互影响的距离。它控制玻璃元素何时开始彼此融合。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

### `GlassView`

支持的平台：iOS、tvOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[GlassViewProps](./glass-effect.md#glassviewprops)\>

GlassViewProps

### `colorScheme`

支持的平台：iOS、tvOS。

可选 • 类型：[GlassColorScheme](./glass-effect.md#glasscolorscheme) • 默认值：`'auto'`

玻璃效果外观使用的配色方案。当应用有自己的主题切换时，可用它覆盖系统外观。

### `glassEffectStyle`

支持的平台：iOS、tvOS。

可选 • 字面量类型：`union` • 默认值：`'regular'`

应用到视图上的玻璃效果样式。可以是简单字符串（'clear'、'regular'、'none'），也可以是用于控制动画行为的配置对象。

可接受的值为：[GlassStyle](./glass-effect.md#glassstyle) | [GlassEffectStyleConfig](./glass-effect.md#glasseffectstyleconfig)

### `isInteractive`

支持的平台：iOS、tvOS。

可选 • 类型：`boolean` • 默认值：`false`

玻璃效果是否应具有交互性。

### `ref`

支持的平台：iOS、tvOS。

可选 • 类型：Ref<[View](https://reactnative.dev/docs/view)\>

### `tintColor`

支持的平台：iOS、tvOS。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

应用到玻璃效果上的色调颜色。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 方法

### `isGlassEffectAPIAvailable()`

支持的平台：iOS。

检查液态玻璃 API 在设备运行时是否可用。

增加此方法是因为某些 iOS 26 beta 版本没有可用的该 API，可能导致崩溃。在应用中使用 `GlassView` 和 `GlassContainer` 之前应先检查，以确保兼容性。

返回：`boolean`

> **参见：** [https://github.com/expo/expo/issues/40911](https://github.com/expo/expo/issues/40911)

### `isLiquidGlassAvailable()`

支持的平台：iOS、tvOS。

表示应用是否使用液态玻璃设计。当应用中可用液态玻璃组件时，该值为 `true`。

它只检查组件是否可用。如果用户启用了限制液态玻璃效果的无障碍设置，该值也可能为 `true`。要检查用户是否通过无障碍设置禁用了液态玻璃效果，请使用 [`AccessibilityInfo.isReduceTransparencyEnabled()`](https://reactnative.dev/docs/accessibilityinfo#isreducetransparencyenabled-ios)。

返回：`boolean`

## 类型

### `GlassColorScheme`

支持的平台：iOS、tvOS。

字面量类型：`string`

可接受的值为：`'auto'` | `'light'` | `'dark'`

### `GlassEffectStyleConfig`

支持的平台：iOS、tvOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| animate(optional) | `boolean` | 是否对样式变化添加动画。默认值：`false` |
| animationDuration(optional) | `number` | 动画时长，以秒为单位。未指定时使用系统默认值。 |
| style | [GlassStyle](./glass-effect.md#glassstyle) | 要应用的玻璃效果样式。 |

### `GlassStyle`

支持的平台：iOS、tvOS。

字面量类型：`string`

可接受的值为：`'clear'` | `'regular'` | `'none'`
