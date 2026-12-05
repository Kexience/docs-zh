---
source_url: https://reactnative.dev/docs/handling-touches
source_hash: sha256:102da04727b87c4023c059b3bf029b378f13ef60219ee868b3b82f9765dad68c
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 处理触摸

用户主要通过触摸与移动应用交互。他们可以组合使用各种手势，例如点按按钮、滚动列表、缩放地图。React Native 提供了处理各种常见手势的组件，还有一个完整的[手势响应系统](./gesture-responder-system.md)以支持更高级的手势识别；不过你最可能用到的组件还是基础的 Button。

## 显示一个基础按钮

[Button](./button.md) 提供了一个基础按钮组件，在各平台上都能渲染得很好看。显示一个按钮的最小示例是这样的：

```tsx
<Button
  onPress={() => {
    console.log('You tapped the button!');
  }}
  title="Press Me"
/>
```

它在 iOS 上会渲染成蓝色文字，在 Android 上会渲染成浅色文字的蓝色圆角矩形。按下按钮会调用 "onPress" 函数，在这个例子里会弹出一个警告弹窗。如果你愿意，还可以指定 "color" 属性来改变按钮的颜色。

![](https://reactnative.dev/docs/assets/Button.png)

接下来用下面的示例玩一玩 `Button` 组件。你可以点击右下角的开关选择预览应用的平台，然后点击 "Tap to Play" 预览应用。

```tsx
import {Alert, Button, StyleSheet, View} from 'react-native';

const ButtonBasics = () => {
  const onPress = () => {
    Alert.alert('You tapped the button!');
  };

  return (
    <View style={styles.container}>
      <View style={styles.buttonContainer}>
        <Button onPress={onPress} title="Press Me" />
      </View>
      <View style={styles.buttonContainer}>
        <Button onPress={onPress} title="Press Me" color="#841584" />
      </View>
      <View style={styles.alternativeLayoutButtonContainer}>
        <Button onPress={onPress} title="This looks great!" />
        <Button onPress={onPress} title="OK!" color="#841584" />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  buttonContainer: {
    margin: 20,
  },
  alternativeLayoutButtonContainer: {
    margin: 20,
    flexDirection: 'row',
    justifyContent: 'space-between',
  },
});

export default ButtonBasics;
```

## 可触摸组件（Touchable）

如果基础按钮的样子不适合你的应用，你可以用 React Native 提供的任意 "Touchable" 组件自己做一个按钮。这些组件能够捕获点按手势，并在识别到手势时给出反馈。不过它们不提供任何默认样式，所以你得做点工作才能让它们在你的应用里好看。

选择哪个 "Touchable" 组件，取决于你想给出什么样的反馈：

- 一般来说，凡是 Web 上会用按钮或链接的地方，都可以用 [**TouchableHighlight**](./touchablehighlight.md)。用户按下时，视图的背景会变暗。

- 在 Android 上你可以考虑使用 [**TouchableNativeFeedback**](./touchablenativefeedback.md)，显示随用户触摸而变化的墨水波纹表面反应。

- [**TouchableOpacity**](./touchableopacity.md) 可以通过降低按钮的不透明度来提供反馈，用户按下时能透过按钮看到背景。

- 如果你需要处理点按手势但不想显示任何反馈，就用 [**TouchableWithoutFeedback**](./touchablewithoutfeedback.md)。

有时你可能想检测用户按住某个视图一定时长的情况。这类长按可以通过给任意 "Touchable" 组件的 `onLongPress` 属性传入一个函数来处理。

来看看它们实际的效果：

```tsx
import {
  Alert,
  Platform,
  StyleSheet,
  Text,
  TouchableHighlight,
  TouchableOpacity,
  TouchableNativeFeedback,
  TouchableWithoutFeedback,
  View,
} from 'react-native';

const Touchables = () => {
  const onPressButton = () => {
    Alert.alert('You tapped the button!');
  };

  const onLongPressButton = () => {
    Alert.alert('You long-pressed the button!');
  };

  return (
    <View style={styles.container}>
      <TouchableHighlight onPress={onPressButton} underlayColor="white">
        <View style={styles.button}>
          <Text style={styles.buttonText}>TouchableHighlight</Text>
        </View>
      </TouchableHighlight>
      <TouchableOpacity onPress={onPressButton}>
        <View style={styles.button}>
          <Text style={styles.buttonText}>TouchableOpacity</Text>
        </View>
      </TouchableOpacity>
      <TouchableNativeFeedback
        onPress={onPressButton}
        background={
          Platform.OS === 'android'
            ? TouchableNativeFeedback.SelectableBackground()
            : undefined
        }>
        <View style={styles.button}>
          <Text style={styles.buttonText}>
            TouchableNativeFeedback{' '}
            {Platform.OS !== 'android' ? '(Android only)' : ''}
          </Text>
        </View>
      </TouchableNativeFeedback>
      <TouchableWithoutFeedback onPress={onPressButton}>
        <View style={styles.button}>
          <Text style={styles.buttonText}>TouchableWithoutFeedback</Text>
        </View>
      </TouchableWithoutFeedback>
      <TouchableHighlight
        onPress={onPressButton}
        onLongPress={onLongPressButton}
        underlayColor="white">
        <View style={styles.button}>
          <Text style={styles.buttonText}>Touchable with Long Press</Text>
        </View>
      </TouchableHighlight>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    paddingTop: 60,
    alignItems: 'center',
  },
  button: {
    marginBottom: 30,
    width: 260,
    alignItems: 'center',
    backgroundColor: '#2196F3',
  },
  buttonText: {
    textAlign: 'center',
    padding: 20,
    color: 'white',
  },
});

export default Touchables;
```

## 滚动与滑动

触摸屏设备上常用的手势还包括滑动（swipe）和平移（pan）。它们让用户可以滚动列表中的条目，或在多页内容间滑动切换。这类需求请查看 [ScrollView](./scrollview.md) 核心组件。

## 已知问题

- [react-native#29308](https://github.com/react/react-native/issues/29308#issuecomment-792864162)：触摸区域永远不会超出父视图的边界，并且在 Android 上不支持负的 margin。
