---
source_url: https://docs.expo.dev/versions/latest/sdk/reanimated
source_hash: sha256:1c93b1c58a97598f000aae30bc9cdb231fb714c7ebb227f428cce386a29a691d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-reanimated

一个提供 API 的库，可极大简化创建流畅、强大且易于维护的动画的过程。

Android、iOS、tvOS、Web，包含在 Expo Go 中

推荐版本：4.7.1

[`react-native-reanimated`](https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/getting-started/) 提供的 API 可极大简化创建流畅、强大且易于维护的动画的过程。

> **Reanimated 使用的 React Native API 与针对 JavaScriptCore 的"Remote JS Debugging"不兼容**。若要在使用 `react-native-reanimated` 的应用中调试，你需要使用 [Hermes JavaScript 引擎](https://docs.expo.dev/guides/using-hermes.md)以及[适用于 Hermes 的 JavaScript Inspector](https://docs.expo.dev/guides/using-hermes.md#javascript-debugger)。

## 安装

```sh
# npm
npx expo install react-native-reanimated react-native-worklets

# yarn
yarn expo install react-native-reanimated react-native-worklets

# pnpm
pnpm expo install react-native-reanimated react-native-worklets

# bun
bun expo install react-native-reanimated react-native-worklets
```

  

无需额外配置。安装该库后，[Reanimated Babel 插件](https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/glossary#reanimated-babel-plugin)会在 [`babel-preset-expo`](https://www.npmjs.com/package/babel-preset-expo) 中自动配置。

## 用法

下面的示例展示了如何使用 `react-native-reanimated` 库创建一个简单的动画。

```jsx Using react-native-reanimated
import Animated, {
  useSharedValue,
  withTiming,
  useAnimatedStyle,
  Easing,
} from 'react-native-reanimated';
import { View, Button, StyleSheet } from 'react-native';

export default function AnimatedStyleUpdateExample() {
  const randomWidth = useSharedValue(10);

  const config = {
    duration: 500,
    easing: Easing.bezier(0.5, 0.01, 0, 1),
  };

  const style = useAnimatedStyle(() => {
    return {
      width: withTiming(randomWidth.value, config),
    };
  });

  return (
    <View style={styles.container}>
      <Animated.View style={[styles.box, style]} />
      <Button
        title="toggle"
        onPress={() => {
          randomWidth.value = Math.random() * 350;
        }}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  box: {
    width: 100,
    height: 80,
    backgroundColor: 'black',
    margin: 30,
  },
});
```

## 了解更多

[访问官方文档](https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/your-first-animation) — 获取 API 及其用法的完整信息。
