---
source_url: https://docs.expo.dev/develop/user-interface/animation
source_hash: sha256:7950887a8134dae5c6aae6bc65b0405fca13aae5a05ee0172a2ef6b38e317917
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 动画

了解如何集成 React Native 动画，并在你的 Expo 项目中使用。

动画是增强体验、提供更好用户体验的好办法。在 Expo 项目中，你可以使用 React Native 的 [Animated API](https://reactnative.dev/docs/next/animations)。不过如果你想使用更高级、性能更好的动画，可以使用 [`react-native-reanimated`](https://docs.swmansion.com/react-native-reanimated/) 库，它提供的 API 让创建流畅、强大且易维护的动画变得简单。

## 安装

如果你用[默认模板](../../get-started/create-a-project.md)创建了项目，可以跳过安装 `react-native-reanimated`，该库已经装好了。否则，运行以下命令安装：

```sh
# npm
npx expo install react-native-reanimated

# yarn
yarn expo install react-native-reanimated

# pnpm
pnpm expo install react-native-reanimated

# bun
bun expo install react-native-reanimated
```

## 用法

### 最小示例

下面的示例演示如何用 `react-native-reanimated` 库创建一个简单动画。关于该 API 的更多信息和高级用法，见 [`react-native-reanimated` 文档](https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/your-first-animation)。

```tsx Using react-native-reanimated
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

## 其他动画库

你可以在 Expo 项目中使用其他动画包，例如 [Moti](https://moti.fyi/)，它支持 Android、iOS 和 Web。
