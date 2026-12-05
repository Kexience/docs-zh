---
source_url: https://reactnative.dev/docs/alert
source_hash: sha256:7f8f694214fed86a52bec591aebdd314d3ffe4f076f77a0ad5f4bb07735da7dd
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Alert

以指定的标题和消息启动一个警告框对话框。

也可以选择性地提供一组按钮。点按任意按钮都会触发相应的 onPress 回调并关闭该警告框。默认情况下，唯一的按钮是一个 "OK" 按钮。

这是一个在 Android 和 iOS 上都能工作的 API，可以显示静态警告框。提示用户输入某些信息的警告框仅在 iOS 上可用。

## 示例

```tsx
import {StyleSheet, Button, Alert} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const createTwoButtonAlert = () =>
    Alert.alert('Alert Title', 'My Alert Msg', [
      {
        text: 'Cancel',
        onPress: () => console.log('Cancel Pressed'),
        style: 'cancel',
      },
      {text: 'OK', onPress: () => console.log('OK Pressed')},
    ]);

  const createThreeButtonAlert = () =>
    Alert.alert('Alert Title', 'My Alert Msg', [
      {
        text: 'Ask me later',
        onPress: () => console.log('Ask me later pressed'),
      },
      {
        text: 'Cancel',
        onPress: () => console.log('Cancel Pressed'),
        style: 'cancel',
      },
      {text: 'OK', onPress: () => console.log('OK Pressed')},
    ]);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Button title={'2-Button Alert'} onPress={createTwoButtonAlert} />
        <Button title={'3-Button Alert'} onPress={createThreeButtonAlert} />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'space-around',
    alignItems: 'center',
  },
});

export default App;
```

## iOS

在 iOS 上，你可以指定任意数量的按钮。每个按钮都可以选择性地指定一个样式或被强调，可用选项由 [AlertButtonStyle](#alertbuttonstyle-ios) 枚举以及 [AlertButton](./alert.md#alertbutton) 上的 `isPreferred` 字段表示。

## Android

在 Android 上最多可以指定三个按钮。Android 有中性、否定和肯定按钮的概念：

- 如果你指定一个按钮，它就是“肯定”按钮（例如 "OK"）
- 两个按钮意味着“否定”、“肯定”（例如 "Cancel"、"OK"）
- 三个按钮意味着“中性”、“否定”、“肯定”（例如 "Later"、"Cancel"、"OK"）

在 Android 上，可以通过点按警告框之外的区域来关闭警告框。该行为默认被禁用，可以通过提供一个可选的 [AlertOptions](./alert.md#alertoptions) 参数并把 cancelable 属性设为 `true` 来启用，即
`{cancelable: true}`。

取消事件可以通过在 `options` 参数中提供 `onDismiss` 回调属性来处理。

### 示例 （Android）

```tsx
import {StyleSheet, Button, Alert} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const showAlert = () =>
  Alert.alert(
    'Alert Title',
    'My Alert Msg',
    [
      {
        text: 'Cancel',
        onPress: () => Alert.alert('Cancel Pressed'),
        style: 'cancel',
      },
    ],
    {
      cancelable: true,
      onDismiss: () =>
        Alert.alert(
          'This alert was dismissed by tapping outside of the alert dialog.',
        ),
    },
  );

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Button title="Show alert" onPress={showAlert} />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});

export default App;
```

# 参考

## 方法

### `alert()`

```tsx
static alert (
  title: string,
  message?: string,
  buttons?: AlertButton[],
  options?: AlertOptions,
);
```

**参数：**

| 名称                                                       | 类型                               | 描述                                                             |
| ---------------------------------------------------------- | ---------------------------------- | ---------------------------------------------------------------- |
| title Required | string                             | 对话框的标题。传入 `null` 或空字符串将隐藏标题。                 |
| message                                                    | string                             | 显示在对话框标题下方的可选消息。                                 |
| buttons                                                    | [AlertButton](./alert.md#alertbutton)[] | 包含按钮配置的可选数组。                                         |
| options                                                    | [AlertOptions](./alert.md#alertoptions) | 可选的 Alert 配置。                                              |

### `prompt()` （iOS）

```tsx
static prompt: (
  title: string,
  message?: string,
  callbackOrButtons?: ((text: string) => void) | AlertButton[],
  type?: AlertType,
  defaultValue?: string,
  keyboardType?: string,
);
```

以 Alert 的形式创建并显示一个用于输入文本的提示框。

**参数：**

| 名称                                                       | 类型                                            | 描述                                                                                                                                                                                                  |
| ---------------------------------------------------------- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| title Required | string                                          | 对话框的标题。                                                                                                                                                                                        |
| message                                                    | string                                          | 显示在文本输入上方的可选消息。                                                                                                                                                                        |
| callbackOrButtons                                          | function[AlertButton](./alert.md#alertbutton)[] | 如果传入一个函数，那么在用户点按 "OK" 时，它会被以该提示框的值调用<br />`(text: string) => void`。如果传入一个数组，则会根据数组内容配置按钮。                                                     |
| type                                                       | [AlertType](./alert.md#alerttype-ios)                | 用于配置文本输入。                                                                                                                                                                                    |
| defaultValue                                               | string                                          | 文本输入中的默认文本。                                                                                                                                                                                |
| keyboardType                                               | string                                          | 第一个文本字段（如果存在）的键盘类型。为 TextInput [keyboardTypes](./textinput.md#keyboardtype) 之一。                                                                                                     |
| options                                                    | [AlertOptions](./alert.md#alertoptions)              | 可选的 Alert 配置。                                                                                                                                                                                   |

## 类型定义

### AlertButtonStyle （iOS）

一个 iOS Alert 按钮样式。

| 类型 |
| ---- |
| enum |

**常量：**

| 值              | 描述             |
| --------------- | ---------------- |
| `'default'`     | 默认按钮样式。   |
| `'cancel'`      | 取消按钮样式。   |
| `'destructive'` | 破坏性按钮样式。 |

### AlertType （iOS）

一个 iOS Alert 类型。

| 类型 |
| ---- |
| enum |

**常量：**

| 值                 | 描述                     |
| ------------------ | ------------------------ |
| `'default'`        | 没有输入的默认警告框     |
| `'plain-text'`     | 纯文本输入警告框         |
| `'secure-text'`    | 安全文本输入警告框       |
| `'login-password'` | 登录名和密码警告框       |

### AlertButton

一个描述警告框中按钮配置的对象。

| 类型             |
| ---------------- |
| array of objects |

**对象属性：**

| 名称                                             | 类型                                           | 描述                                                                          |
| ------------------------------------------------ | ---------------------------------------------- | ----------------------------------------------------------------------------- |
| text                                             | string                                         | 按钮标签。                                                                    |
| onPress                                          | function                                       | 按钮被按下时的回调函数。                                                      |
| style iOS       | [AlertButtonStyle](./alert.md#alertbuttonstyle-ios) | 按钮样式，在 Android 上该属性会被忽略。                                        |
| isPreferred iOS | boolean                                        | 按钮是否应被强调，在 Android 上该属性会被忽略。                                |

### AlertOptions

| 类型   |
| ------ |
| object |

**属性：**

| 名称                                                    | 类型     | 描述                                                                                                                 |
| ------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------- |
| cancelable Android | boolean  | 定义警告框是否可以通过点按警告框之外的区域来关闭。                                                                   |
| userInterfaceStyle iOS | string   | 用于该警告框的界面样式，可以设为 `light` 或 `dark`，否则将使用默认的系统样式。                                        |
| onDismiss Android  | function | 警告框被关闭时触发的回调函数。                                                                                       |
