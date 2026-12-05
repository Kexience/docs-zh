---
source_url: https://reactnative.dev/docs/modal
source_hash: sha256:3e6c163bd3d91d43129e5ccaaadcc0d9630a378ecfde074b04fc70fa67ba2377
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Modal

Modal 组件是在包含它的视图之上呈现内容的一种基础方式。

## 示例

```tsx
import {useState} from 'react';
import {Alert, Modal, StyleSheet, Text, Pressable, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [modalVisible, setModalVisible] = useState(false);
  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.centeredView}>
        <Modal
          animationType="slide"
          transparent={true}
          visible={modalVisible}
          onRequestClose={() => {
            Alert.alert('Modal has been closed.');
            setModalVisible(!modalVisible);
          }}>
          <View style={styles.centeredView}>
            <View style={styles.modalView}>
              <Text style={styles.modalText}>Hello World!</Text>
              <Pressable
                style={[styles.button, styles.buttonClose]}
                onPress={() => setModalVisible(!modalVisible)}>
                <Text style={styles.textStyle}>Hide Modal</Text>
              </Pressable>
            </View>
          </View>
        </Modal>
        <Pressable
          style={[styles.button, styles.buttonOpen]}
          onPress={() => setModalVisible(true)}>
          <Text style={styles.textStyle}>Show Modal</Text>
        </Pressable>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  centeredView: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  modalView: {
    margin: 20,
    backgroundColor: 'white',
    borderRadius: 20,
    padding: 35,
    alignItems: 'center',
    shadowColor: '#000',
    shadowOffset: {
      width: 0,
      height: 2,
    },
    shadowOpacity: 0.25,
    shadowRadius: 4,
    elevation: 5,
  },
  button: {
    borderRadius: 20,
    padding: 10,
    elevation: 2,
  },
  buttonOpen: {
    backgroundColor: '#F194FF',
  },
  buttonClose: {
    backgroundColor: '#2196F3',
  },
  textStyle: {
    color: 'white',
    fontWeight: 'bold',
    textAlign: 'center',
  },
  modalText: {
    marginBottom: 15,
    textAlign: 'center',
  },
});

export default App;
```

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `animationType`

`animationType` 属性控制模态框的动画方式。

可选值：

- `slide` 从底部滑入
- `fade` 淡入
- `none` 无动画地出现

| 类型                                | 默认值 |
| ----------------------------------- | ------ |
| enum(`'none'`, `'slide'`, `'fade'`) | `none` |

### `backdropColor`

模态框的 `backdropColor`（或模态框容器的背景色）。如果未提供且 transparent 为 `false`，默认为 `white`。如果 `transparent` 为 `true`，则被忽略。

| 类型            | 默认值 |
| --------------- | ------ |
| [color](./colors.md) | white  |

### `hardwareAccelerated` （Android）

`hardwareAccelerated` 属性控制是否强制为底层窗口启用硬件加速。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `navigationBarTranslucent` （Android）

`navigationBarTranslucent` 属性决定你的模态框是否应延伸到系统导航栏之下。不过，要让导航栏半透明，还需要把 `statusBarTranslucent` 也设为 `true`。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `onDismiss` （iOS）

`onDismiss` 属性允许传入一个函数，它会在模态框被关闭后被调用。

| 类型     |
| -------- |
| function |

### `onOrientationChange` （iOS）

当模态框显示期间方向发生变化时，会调用 `onOrientationChange` 回调。所提供的方向只有 'portrait' 或 'landscape'。无论当前方向如何，该回调在初次渲染时也会被调用。

| 类型     |
| -------- |
| function |

### `allowSwipeDismissal` （iOS）

控制模态框在 iOS 上是否可以通过向下滑动来关闭。
这要求你实现 `onRequestClose` 属性来处理关闭。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `ref`

一个 ref setter，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

### `onRequestClose`

当用户点按 Android 上的硬件返回按钮或 Apple TV 上的菜单按钮时，会调用 `onRequestClose` 回调。由于这是个必填属性，请注意只要模态框处于打开状态，`BackHandler` 事件就不会被发出。
在 iOS 上，当 `presentationStyle` 为 `pageSheet` 或 `formSheet` 时，用拖动手势关闭 Modal 会调用该回调。启用 `allowSwipeDismissal` 时，该回调会在模态框关闭之后被调用。

| 类型                                                                                                                                                                                           |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| function RequiredAndroidTVfunction iOS |

### `onShow`

`onShow` 属性允许传入一个函数，它会在模态框显示后被调用。

| 类型     |
| -------- |
| function |

### `presentationStyle` （iOS）

`presentationStyle` 属性控制模态框的呈现方式（一般是在 iPad 或 Plus 尺寸 iPhone 等较大设备上）。详情见 https://developer.apple.com/reference/uikit/uimodalpresentationstyle。

可选值：

- `fullScreen` 完全覆盖屏幕
- `pageSheet` 覆盖竖屏宽度的视图并居中（仅在较大设备上）
- `formSheet` 覆盖窄宽度的视图并居中（仅在较大设备上）
- `overFullScreen` 完全覆盖屏幕，但允许透明

| 类型                                                                   | 默认值                                                                             |
| ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| enum(`'fullScreen'`, `'pageSheet'`, `'formSheet'`, `'overFullScreen'`) | `fullScreen` if `transparent={false}``overFullScreen` if `transparent={true}` |

### `statusBarTranslucent` （Android）

`statusBarTranslucent` 属性决定你的模态框是否应延伸到系统状态栏之下。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `supportedOrientations` （iOS）

`supportedOrientations` 属性允许模态框旋转到所指定的任一方向。在 iOS 上，模态框仍然受你应用 Info.plist 中 UISupportedInterfaceOrientations 字段的约束。

:::note
当使用 `pageSheet` 或 `formSheet` 的 `presentationStyle` 时，该属性在 iOS 上会被忽略。
:::

| 类型                                                                                                           | 默认值         |
| -------------------------------------------------------------------------------------------------------------- | -------------- |
| array of enums(`'portrait'`, `'portrait-upside-down'`, `'landscape'`, `'landscape-left'`, `'landscape-right'`) | `['portrait']` |

### `transparent`

`transparent` 属性决定你的模态框是否会填满整个视图。把它设为 `true` 会在透明背景之上渲染模态框。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `visible`

`visible` 属性决定你的模态框是否可见。

| 类型 | 默认值 |
| ---- | ------ |
| bool | `true` |
