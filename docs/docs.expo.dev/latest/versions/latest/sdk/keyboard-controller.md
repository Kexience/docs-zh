---
source_url: https://docs.expo.dev/versions/latest/sdk/keyboard-controller
source_hash: sha256:fe2118eca127353c4cd932edb8a72f8d9252ac25783768cd4061fd852790557c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-keyboard-controller

一个提供键盘管理器的库，在 Android 和 iOS 上的工作方式完全一致

Android、iOS，包含在 Expo Go 中

推荐版本：1.22.7

`react-native-keyboard-controller` 在 React Native 内置键盘 API 之外提供了额外功能，只需极少配置即可在 Android 和 iOS 上保持一致，并提供用户所期待的原生手感。

## 安装

```sh
# npm
npx expo install react-native-keyboard-controller

# yarn
yarn expo install react-native-keyboard-controller

# pnpm
pnpm expo install react-native-keyboard-controller

# bun
bun expo install react-native-keyboard-controller
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://kirillzyusko.github.io/react-native-keyboard-controller/docs/installation)操作。

## 用法

```tsx KeyboardController
import { TextInput, View, StyleSheet } from 'react-native';
import { KeyboardAwareScrollView, KeyboardToolbar } from 'react-native-keyboard-controller';

export default function FormScreen() {
  return (
    <>
      <KeyboardAwareScrollView bottomOffset={62} contentContainerStyle={styles.container}>
        <View>
          <TextInput placeholder="Type a message..." style={styles.textInput} />
          <TextInput placeholder="Type a message..." style={styles.textInput} />
        </View>
        <TextInput placeholder="Type a message..." style={styles.textInput} />
        <View>
          <TextInput placeholder="Type a message..." style={styles.textInput} />
          <TextInput placeholder="Type a message..." style={styles.textInput} />
          <TextInput placeholder="Type a message..." style={styles.textInput} />
        </View>
        <TextInput placeholder="Type a message..." style={styles.textInput} />
      </KeyboardAwareScrollView>
      <KeyboardToolbar />
    </>
  );
}

const styles = StyleSheet.create({
  container: {
    gap: 16,
    padding: 16,
  },
  listStyle: {
    padding: 16,
    gap: 16,
  },
  textInput: {
    width: 'auto',
    flexGrow: 1,
    flexShrink: 1,
    height: 45,
    borderWidth: 1,
    borderRadius: 8,
    borderColor: '#d8d8d8',
    backgroundColor: '#fff',
    padding: 8,
    marginBottom: 8,
  },
});
```

## 其他资源

[高级键盘处理](https://docs.expo.dev/guides/keyboard-handling.md#advanced-keyboard-handling-with-keyboard-controller) — 了解使用 Keyboard Controller 进行高级键盘处理的更多示例。

[访问官方文档](https://kirillzyusko.github.io/react-native-keyboard-controller/) — 获取 API 及其用法的完整信息。
