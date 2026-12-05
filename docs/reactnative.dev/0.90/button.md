---
source_url: https://reactnative.dev/docs/button
source_hash: sha256:897b45e80cda5ae5fe3079eca363e7e68cc419103728ded311584a1c83931f10
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Button

一个基础按钮组件，应该在各个平台上都渲染得不错。支持最低限度的自定义。

如果这个按钮对你的应用来说不够合适，你可以用 [Pressable](./pressable.md) 构建自己的按钮。找灵感的话，可以看看 [Button 组件的源码](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Components/Button.js)。

```tsx
<Button
  onPress={onPressLearnMore}
  title="Learn More"
  color="#841584"
  accessibilityLabel="Learn more about this purple button"
/>
```

## 示例

```tsx
import {StyleSheet, Button, View, Text, Alert, Platform} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const Separator = () => <View style={styles.separator} />;

function showAlert(message) {
  if (Platform.OS === 'web') {
    window.alert(message);
  } else {
    Alert.alert(message);
  }
}

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <View>
        <Text style={styles.title}>
          The title and onPress handler are required. It is recommended to set
          accessibilityLabel to help make your app usable by everyone.
        </Text>
        <Button
          title="Press me"
          onPress={() => showAlert('Simple Button pressed')}
        />
      </View>
      <Separator />
      <View>
        <Text style={styles.title}>
          Adjust the color in a way that looks standard on each platform. On
          iOS, the color prop controls the color of the text. On Android, the
          color adjusts the background color of the button.
        </Text>
        <Button
          title="Press me"
          color="#f194ff"
          onPress={() => showAlert('Button with adjusted color pressed')}
        />
      </View>
      <Separator />
      <View>
        <Text style={styles.title}>
          All interaction for the component are disabled.
        </Text>
        <Button
          title="Press me"
          disabled
          onPress={() => showAlert('Cannot press this one')}
        />
      </View>
      <Separator />
      <View>
        <Text style={styles.title}>
          This layout strategy lets the title define the width of the button.
        </Text>
        <View style={styles.fixToText}>
          <Button
            title="Left button"
            onPress={() => showAlert('Left button pressed')}
          />
          <Button
            title="Right button"
            onPress={() => showAlert('Right button pressed')}
          />
        </View>
      </View>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    marginHorizontal: 16,
  },
  title: {
    textAlign: 'center',
    marginVertical: 8,
  },
  fixToText: {
    flexDirection: 'row',
    justifyContent: 'space-between',
  },
  separator: {
    marginVertical: 8,
    borderBottomColor: '#737373',
    borderBottomWidth: StyleSheet.hairlineWidth,
  },
});

export default App;
```

# 参考

## Props

### （必填）**`onPress`**

用户点按按钮时调用的处理函数。

| 类型                                           |
| ---------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)})` |

### （必填）**`title`**

在按钮内部显示的文本。在 Android 上，给定的标题会被转换为大写形式。

| 类型   |
| ------ |
| string |

### `accessibilityLabel`

供盲人无障碍功能朗读显示的文本。

| 类型   |
| ------ |
| string |

### `accessibilityLanguage` （iOS）

一个值，表示用户与该元素交互时屏幕阅读器应使用哪种语言。它应遵循 [BCP 47 规范](https://www.rfc-editor.org/info/bcp47/)。

更多信息见 [iOS `accessibilityLanguage` 文档](https://developer.apple.com/documentation/objectivec/nsobject/1615192-accessibilitylanguage)。

| 类型   |
| ------ |
| string |

### `accessibilityActions`

无障碍操作允许辅助技术以编程方式调用组件的操作。`accessibilityActions` 属性应包含一个操作对象列表。每个操作对象应包含字段名和标签。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型  | 是否必填 |
| ----- | -------- |
| array | 否       |

### `onAccessibilityAction`

用户执行无障碍操作时调用。事件中包括操作名称。对于 Android 的 `setProgress` 操作，它还可能包含所请求的数值。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型     | 是否必填 |
| -------- | -------- |
| function | 否       |

### `color`

文字颜色（iOS），或按钮的背景色（Android）。

```mdx-code-block
export function ColorDefaults() {
  return (
    <>
      <ins style={{ background: "#2196F3" }} className="color-box" />{" "}<code>'#2196F3'</code>
      {" "}<div className="label android">Android</div>
      <hr />
      <ins style={{ background: "#007AFF" }} className="color-box" />{" "}<code>'#007AFF'</code>
      {" "}<div className="label ios">iOS</div>
    </>
  );
}
```

| 类型            | 默认值           |
| --------------- | ---------------- |
| [color](./colors.md) |  |

### `disabled`

如果为 `true`，则禁用此组件的所有交互。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `nextFocusDown` （Android）（TV）

指定用户向下导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusDown)。

| 类型   |
| ------ |
| number |

### `nextFocusForward` （Android）（TV）

指定用户向前导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusForward)。

| 类型   |
| ------ |
| number |

### `nextFocusLeft` （Android）（TV）

指定用户向左导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusLeft)。

| 类型   |
| ------ |
| number |

### `nextFocusRight` （Android）（TV）

指定用户向右导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusRight)。

| 类型   |
| ------ |
| number |

### `nextFocusUp` （Android）（TV）

指定用户向上导航时下一个获得焦点的视图。见 [Android 文档](https://developer.android.com/reference/android/view/View.html#attr_android:nextFocusUp)。

| 类型   |
| ------ |
| number |

### `testID`

用于在端到端测试中定位此视图。

| 类型   |
| ------ |
| string |

### `touchSoundDisabled` （Android）

如果为 `true`，触摸时不播放系统音效。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |
