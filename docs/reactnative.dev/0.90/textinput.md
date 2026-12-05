---
source_url: https://reactnative.dev/docs/textinput
source_hash: sha256:be5f9aa782568f00dc527e8ecde64adc1e594a7fbd384e7c7e2c26c7a76f151a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# TextInput

用于通过键盘向应用输入文本的基础组件。各项 props 提供了多种功能的可配置性，例如自动更正、自动大写、占位文本，以及不同的键盘类型（如数字小键盘）。

最基础的用法是放一个 `TextInput`，然后订阅 `onChangeText` 事件来读取用户输入。此外还有其他可以订阅的事件，例如 `onSubmitEditing` 和 `onFocus`。一个最小示例：

```tsx
import {useState} from 'react';
import {StyleSheet, TextInput} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const TextInputExample = () => {
  const [text, onChangeText] = useState('Useless Text');
  const [number, onChangeNumber] = useState('');

  return (
    <SafeAreaProvider>
      <SafeAreaView>
        <TextInput
          style={styles.input}
          onChangeText={onChangeText}
          value={text}
        />
        <TextInput
          style={styles.input}
          onChangeText={onChangeNumber}
          value={number}
          placeholder="useless placeholder"
          keyboardType="numeric"
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  input: {
    height: 40,
    margin: 12,
    borderWidth: 1,
    padding: 10,
  },
});

export default TextInputExample;
```

原生元素还暴露了两个方法 `.focus()` 和 `.blur()`，可以以编程方式让 TextInput 获得或失去焦点。

注意某些 props 只在 `multiline={true/false}` 时可用：

```tsx
import {useState} from 'react';
import {TextInput, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const MultilineTextInputExample = () => {
  const [value, onChangeText] = useState('Useless Multiline Placeholder');

  // If you type something in the text box that is a color,
  // the background will change to that color.
  return (
    <SafeAreaProvider>
      <SafeAreaView
        style={{
          flex: 1,
          backgroundColor: value.toLowerCase(),
        }}>
        <TextInput
          editable
          multiline
          numberOfLines={4}
          maxLength={40}
          onChangeText={text => onChangeText(text)}
          value={value}
          style={styles.textInput}
        />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  textInput: {
    padding: 10,
    borderColor: '#000',
    borderWidth: 1,
    margin: 12,
  },
});

export default MultilineTextInputExample;
```

`TextInput` 默认在其视图底部有一条边框。这条边框的内边距由系统提供的背景图设定，且无法更改。避免此问题的方案有两种：要么不显式设置高度，这样系统会在正确的位置显示边框；要么把 `underlineColorAndroid` 设为透明来不显示该边框。

注意在 Android 上，在输入框中进行文本选择可能会把应用的 activity `windowSoftInputMode` 参数改为 `adjustResize`。当键盘处于激活状态时，这可能导致使用 position: 'absolute' 的组件出现问题。要避免这种行为，可以在 AndroidManifest.xml 中指定 `windowSoftInputMode`（ https://developer.android.com/guide/topics/manifest/activity-element.html ），或者用原生代码以编程方式控制该参数。

# 参考

## Props

### [View Props](./view.md#props)

继承 [View Props](./view.md#props)。

### `allowFontScaling`

指定字体是否应缩放以遵循「文字大小」无障碍设置。默认值为 `true`。

| 类型 |
| ---- |
| bool |

### `autoCapitalize`

告知 `TextInput` 自动将某些字符转为大写。某些键盘类型（如 `name-phone-pad`）不支持该属性。

- `characters`：所有字符。
- `words`：每个单词的首字母。
- `sentences`：每句的首字母（_默认值_）。
- `none`：不自动大写任何内容。

| 类型 |
| ------------------------------------------------ |
| enum('none', 'sentences', 'words', 'characters') |

### `autoComplete`

为系统指定自动补全提示，以便它提供自动填充。在 Android 上，系统总会尝试通过启发式方法识别内容类型来提供自动填充。要禁用自动补全，请把 `autoComplete` 设为 `off`。

以下取值跨平台通用：

- `additional-name`
- `address-line1`
- `address-line2`
- `birthdate-day` (iOS 17+)
- `birthdate-full` (iOS 17+)
- `birthdate-month` (iOS 17+)
- `birthdate-year` (iOS 17+)
- `cc-csc` (iOS 17+)
- `cc-exp` (iOS 17+)
- `cc-exp-day` (iOS 17+)
- `cc-exp-month` (iOS 17+)
- `cc-exp-year` (iOS 17+)
- `cc-number`
- `country`
- `current-password`
- `email`
- `family-name`
- `given-name`
- `honorific-prefix`
- `honorific-suffix`
- `name`
- `new-password`
- `off`
- `one-time-code`
- `postal-code`
- `street-address`
- `tel`
- `username`

iOS

以下取值仅在 iOS 上可用：

- `cc-family-name` (iOS 17+)
- `cc-given-name` (iOS 17+)
- `cc-middle-name` (iOS 17+)
- `cc-name` (iOS 17+)
- `cc-type` (iOS 17+)
- `nickname`
- `organization`
- `organization-title`
- `url`

Android

以下取值仅在 Android 上可用：

- `2fa-app-otp`
- `email-otp`
- `flight-confirmation-code`
- `flight-number`
- `gift-card-number`
- `gift-card-pin`
- `gender`
- `loyalty-account-number`
- `name-family`
- `name-given`
- `name-middle`
- `name-middle-initial`
- `name-prefix`
- `name-suffix`
- `password`
- `password-new`
- `postal-address`
- `postal-address-country`
- `postal-address-dependent-locality`
- `postal-address-extended`
- `postal-address-extended-postal-code`
- `postal-address-locality`
- `postal-address-region`
- `postal-address-unit`
- `promo-code`
- `sms-otp`
- `tel-country-code`
- `tel-device`
- `tel-national`
- `upi-vpa`
- `username-new`
- `wifi-password`

| 类型 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| enum('additional-name', 'address-line1', 'address-line2', 'birthdate-day', 'birthdate-full', 'birthdate-month', 'birthdate-year', 'cc-csc', 'cc-exp', 'cc-exp-day', 'cc-exp-month', 'cc-exp-year', 'cc-number', 'country', 'current-password', 'email', 'family-name', 'given-name', 'honorific-prefix', 'honorific-suffix', 'name', 'new-password', 'off', 'one-time-code', 'postal-code', 'street-address', 'tel', 'username', 'cc-family-name', 'cc-given-name', 'cc-middle-name', 'cc-name', 'cc-type', 'nickname', 'organization', 'organization-title', 'url', 'gender', 'name-family', 'name-given', 'name-middle', 'name-middle-initial', 'name-prefix', 'name-suffix', 'password', 'password-new', 'postal-address', 'postal-address-country', 'postal-address-extended', 'postal-address-extended-postal-code', 'postal-address-locality', 'postal-address-region', 'sms-otp', 'tel-country-code', 'tel-device', 'tel-national', 'username-new', '2fa-app-otp', 'email-otp', 'flight-confirmation-code', 'flight-number', 'gift-card-number', 'gift-card-pin', 'loyalty-account-number', 'postal-address-dependent-locality', 'postal-address-unit', 'promo-code', 'upi-vpa', 'wifi-password') |

### `autoCorrect`

若为 `false`，则禁用自动更正。默认值为 `true`。

| 类型 |
| ---- |
| bool |

### `autoFocus`

若为 `true`，输入框会获得焦点。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `caretHidden`

若为 `true`，光标会被隐藏。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `clearButtonMode` （iOS）

清除按钮何时出现在文本视图右侧。该属性仅支持单行的 TextInput 组件。默认值为 `never`。

| 类型 |
| ---------------------------------------------------------- |
| enum('never', 'while-editing', 'unless-editing', 'always') |

### `clearTextOnFocus` （iOS）

若为 `true`，开始编辑时会自动清空文本。

| 类型 |
| ---- |
| bool |

### `contextMenuHidden`

若为 `true`，上下文菜单会被隐藏。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `dataDetectorTypes` （iOS）

决定文本输入中会被转换为可点击 URL 的数据类型。仅在 `multiline={true}` 且 `editable={false}` 时有效。默认情况下不检测任何数据类型。

你可以提供一个类型，也可以提供多个类型的数组。

`dataDetectorTypes` 可能取值：

- `'phoneNumber'`
- `'link'`
- `'address'`
- `'calendarEvent'`
- `'none'`
- `'all'`

| 类型 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| enum('phoneNumber', 'link', 'address', 'calendarEvent', 'none', 'all'), ,array of enum('phoneNumber', 'link', 'address', 'calendarEvent', 'none', 'all') |

### `defaultValue`

提供一个初始值，用户开始输入后该值会改变。适用于你不想为了保持受控状态同步而去监听事件并更新 value prop 的场景。

| 类型 |
| ------ |
| string |

### `disableKeyboardShortcuts` （iOS）

若为 `true`，则禁用键盘快捷键（撤销/重做和复制按钮）。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `false` |

### `cursorColor` （Android）

提供后会设置组件中光标（"caret"）的颜色。与 `selectionColor` 的行为不同，光标颜色会独立于文本选择框的颜色设置。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `disableFullscreenUI` （Android）

为 `false` 时，如果文本输入框周围可用空间较小（例如手机横屏），操作系统可能会让用户在全屏文本输入模式中编辑文本。为 `true` 时，该特性被禁用，用户始终直接在文本输入框内编辑文本。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `editable`

若为 `false`，文本不可编辑。默认值为 `true`。

| 类型 |
| ---- |
| bool |

### `enablesReturnKeyAutomatically` （iOS）

若为 `true`，没有文本时键盘会禁用回车键，有文本时自动启用。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `enterKeyHint`

决定回车键上应显示什么文字。优先于 `returnKeyType` prop。

以下取值跨平台通用：

- `done`
- `next`
- `search`
- `send`
- `go`

_仅 Android_

以下取值仅在 Android 上可用：

- `previous`

_仅 iOS_

以下取值仅在 iOS 上可用：

- `enter`

| 类型 |
| ----------------------------------------------------------------- |
| enum('enter', 'done', 'next', 'previous', 'search', 'send', 'go') |

### `importantForAutofill` （Android）

告知操作系统在 Android API Level 26+ 上，应用中的各个字段是否应纳入用于自动填充的视图结构。可能取值有 `auto`、`no`、`noExcludeDescendants`、`yes` 和 `yesExcludeDescendants`。默认值为 `auto`。

- `auto`：让 Android 系统用启发式方法判断该视图对自动填充是否重要。
- `no`：该视图对自动填充不重要。
- `noExcludeDescendants`：该视图及其子视图对自动填充都不重要。
- `yes`：该视图对自动填充重要。
- `yesExcludeDescendants`：该视图对自动填充重要，但其子视图对自动填充不重要。

| 类型 |
| -------------------------------------------------------------------------- |
| enum('auto', 'no', 'noExcludeDescendants', 'yes', 'yesExcludeDescendants') |

### `inlineImageLeft` （Android）

若定义，所提供的图片资源会渲染在左侧。图片资源必须位于 `/android/app/src/main/res/drawable` 中，并这样引用

```
<TextInput
 inlineImageLeft='search_icon'
/>
```

| 类型 |
| ------ |
| string |

### `inlineImagePadding` （Android）

内嵌图片（若有）与文本输入框本身之间的内边距。

| 类型 |
| ------ |
| number |

### `inputAccessoryViewID` （iOS）

一个可选标识符，用于把自定义的 [InputAccessoryView](./inputaccessoryview.md) 关联到该文本输入框。当该文本输入框获得焦点时，InputAccessoryView 会渲染在键盘上方。

| 类型 |
| ------ |
| string |

### `inputAccessoryViewButtonLabel` （iOS）

一个可选标签，用于覆盖默认的 [InputAccessoryView](./inputaccessoryview.md) 按钮标签。

默认情况下，默认按钮标签不做本地化。可用该属性提供本地化版本。

| 类型 |
| ------ |
| string |

### `inputMode`

作用类似 HTML 中的 `inputmode` 属性，决定打开哪种键盘，例如 `numeric`，并优先于 `keyboardType`。

支持以下取值：

- `none`
- `text`
- `decimal`
- `numeric`
- `tel`
- `search`
- `email`
- `url`

| 类型 |
| --------------------------------------------------------------------------- |
| enum('decimal', 'email', 'none', 'numeric', 'search', 'tel', 'text', 'url') |

### `keyboardAppearance` （iOS）

决定键盘的颜色。

| 类型 |
| -------------------------------- |
| enum('default', 'light', 'dark') |

### `keyboardType`

决定打开哪种键盘，例如 `numeric`。

所有类型的截图见[这里](https://davidl.fr/blog/keyboard-react-native-ios-android#all-react-native-keyboard-type-examples-i-os-on-the-left-android-on-the-right)。

以下取值跨平台通用：

- `default`
- `number-pad`
- `decimal-pad`
- `numeric`
- `email-address`
- `phone-pad`
- `url`

_仅 iOS_

以下取值仅在 iOS 上可用：

- `ascii-capable`
- `numbers-and-punctuation`
- `name-phone-pad`
- `twitter`
- `web-search`

_仅 Android_

以下取值仅在 Android 上可用：

- `visible-password`

| 类型 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| enum('default', 'email-address', 'numeric', 'phone-pad', 'ascii-capable', 'numbers-and-punctuation', 'url', 'number-pad', 'name-phone-pad', 'decimal-pad', 'twitter', 'web-search', 'visible-password') |

### `lineBreakStrategyIOS` （iOS）

在 iOS 14+ 上设置换行策略。可能取值为 `none`、`standard`、`hangul-word` 和 `push-out`。

| 类型 | 默认值 |
| ----------------------------------------------------------- | -------- |
| enum(`'none'`, `'standard'`, `'hangul-word'`, `'push-out'`) | `'none'` |

### `lineBreakModeIOS` （iOS）

在 iOS 上设置换行模式。可能取值为 `wordWrapping`、`char`、`clip`、`head`、`middle` 和 `tail`。

| 类型 | 默认值 |
| -------------------------------------------------------------------------- | ---------------- |
| enum(`'wordWrapping'`, `'char'`, `'clip'`, `'head'`, `'middle'`, `'tail'`) | `'wordWrapping'` |

### `maxFontSizeMultiplier`

指定在启用 `allowFontScaling` 时字体可达到的最大缩放比例。可能取值：

- `null/undefined`（默认值）：继承父节点或全局默认值（0）
- `0`：没有上限，忽略父级/全局默认值
- `>= 1`：把该节点的 `maxFontSizeMultiplier` 设为该值

| 类型 |
| ------ |
| number |

### `maxLength`

限制可输入的最大字符数。请使用该属性而不是在 JS 中实现逻辑，以避免闪烁。

| 类型 |
| ------ |
| number |

### `multiline`

若为 `true`，文本输入框可以有多行。默认值为 `false`。

:::note
值得注意的是，这会使文本在 iOS 上顶部对齐，而在 Android 上居中。若希望两个平台行为一致，可同时把 `textAlignVertical` 设为 `top`。
:::

| 类型 |
| ---- |
| bool |

### `numberOfLines`

:::note
iOS 上的 `numberOfLines` 仅在[新架构](architecture/landing-page.md)下可用
:::

设置 `TextInput` 的最大行数。与 multiline 设为 `true` 配合使用，以便填满各行。

| 类型 |
| ------ |
| number |

### `onBlur`

文本输入框失去焦点时调用的回调。

:::note
如果你试图从 `nativeEvent` 中获取 `text` 值，请记住所得到的值可能是 `undefined`，这会导致意外错误。如果你想获取 TextInput 的最后一个值，可以使用 [`onEndEditing`](./textinput.md#onendediting) 事件，它在编辑完成时触发。
:::

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [TargetEvent](./targetevent.md)}) => void` |

### `onChange`

文本输入框的文本发生变化时调用的回调。

| 类型 |
| ----------------------------------------------------- |
| (`{nativeEvent: {eventCount, target, text}}`) => void |

### `onChangeText`

文本输入框的文本发生变化时调用的回调。更改后的文本会作为单个字符串参数传给回调处理函数。

| 类型 |
| -------- |
| function |

### `onContentSizeChange`

文本输入框的内容尺寸变化时调用的回调。

仅对多行文本输入框调用。

| 类型 |
| ---------------------------------------------------------- |
| (`{nativeEvent: {contentSize: {width, height} }}`) => void |

### `onEndEditing`

文本输入结束时调用的回调。

| 类型 |
| -------- |
| function |

### `onPressIn`

触摸开始时调用的回调。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressOut`

触摸结束时调用的回调。

| 类型 |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onFocus`

文本输入框获得焦点时调用的回调。

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [TargetEvent](./targetevent.md)}) => void` |

### `onKeyPress`

按键按下时调用的回调。调用时会传入一个对象，其中 `keyValue` 对于相应的键为 `'Enter'` 或 `'Backspace'`，其余情况为输入的字符（包括表示空格的 `' '`）。它在 `onChange` 回调之前触发。注意：在 Android 上只处理软键盘的输入，不处理硬件键盘输入。

| 类型 |
| ------------------------------------------- |
| (`{nativeEvent: {key: keyValue} }`) => void |

### `onLayout`

在挂载时和布局变化时调用。

| 类型 |
| -------------------------------------------------------- |
| `md ({nativeEvent: [LayoutEvent](./layoutevent.md)}) => void` |

### `onScroll`

内容滚动时调用。可能还包含 `ScrollEvent` 的其他属性，但在 Android 上出于性能考虑不提供 `contentSize`。

| 类型 |
| --------------------------------------------------- |
| (`{nativeEvent: {contentOffset: {x, y} }}`) => void |

### `onSelectionChange`

文本输入框的选区变化时调用的回调。

| 类型 |
| ----------------------------------------------------- |
| (`{nativeEvent: {selection: {start, end} }}`) => void |

### `onSubmitEditing`

文本输入框的提交按钮被按下时调用的回调。

| 类型 |
| ----------------------------------------------------- |
| (`{nativeEvent: {text, eventCount, target}}`) => void |

注意在 iOS 上使用 `keyboardType="phone-pad"` 时不会调用该方法。

### `placeholder`

在文本输入之前渲染的字符串。

| 类型 |
| ------ |
| string |

### `placeholderTextColor`

占位字符串的文本颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `readOnly`

若为 `true`，文本不可编辑。默认值为 `false`。

| 类型 |
| ---- |
| bool |

### `returnKeyLabel` （Android）

把回车键设为该标签。请用它替代 `returnKeyType`。

| 类型 |
| ------ |
| string |

### `returnKeyType`

决定回车键的外观。在 Android 上你也可以使用 `returnKeyLabel`。

_跨平台_

以下取值跨平台通用：

- `done`
- `go`
- `next`
- `search`
- `send`

_仅 Android_

以下取值仅在 Android 上可用：

- `none`
- `previous`

_仅 iOS_

以下取值仅在 iOS 上可用：

- `default`
- `emergency-call`
- `google`
- `join`
- `route`
- `yahoo`

| 类型 |
| --------------------------------------------------------------------------------------------------------------------------------- |
| enum('done', 'go', 'next', 'search', 'send', 'none', 'previous', 'default', 'emergency-call', 'google', 'join', 'route', 'yahoo') |

### `rejectResponderTermination` （iOS）

若为 `true`，允许 TextInput 把触摸事件传递给父组件。这使得在 iOS 上可以从 TextInput 上滑动 SwipeableListView 之类的组件（Android 上默认就是如此）。若为 `false`，TextInput 总是请求自行处理输入（禁用时除外）。默认值为 `true`。

| 类型 |
| ---- |
| bool |

### `rows` （Android）

设置 `TextInput` 的行数。与 multiline 设为 `true` 配合使用，以便填满各行。

| 类型 |
| ------ |
| number |

### `scrollEnabled` （iOS）

若为 `false`，文本视图的滚动会被禁用。默认值为 `true`。仅在 `multiline={true}` 时有效。

| 类型 |
| ---- |
| bool |

### `secureTextEntry`

若为 `true`，文本输入框会遮蔽输入的文本，使密码之类的敏感文本保持安全。默认值为 `false`。与 `multiline={true}` 不兼容。

| 类型 |
| ---- |
| bool |

### `selection`

文本输入框选区的起点和终点。把起点和终点设为相同值即可定位光标。

| 类型 |
| ------------------------------------- |
| object: `{start: number,end: number}` |

### `selectionColor`

文本输入框的高亮色、选择手柄和光标颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `selectionHandleColor` （Android）

设置选择手柄的颜色。与 `selectionColor` 不同，它允许独立于选区颜色来自定义选择手柄颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `selectTextOnFocus`

若为 `true`，获得焦点时会自动选中所有文本。

| 类型 |
| ---- |
| bool |

### `showSoftInputOnFocus`

为 `false` 时，字段获得焦点时不会显示软键盘。默认值为 `true`。

| 类型 |
| ---- |
| bool |

### `smartInsertDelete` （iOS）

若为 `false`，iOS 系统在粘贴操作后不会插入多余空格，在剪切或删除操作后也不会删除一个或两个空格。

| 类型 | 默认值 |
| ---- | ------- |
| bool | `true` |

### `spellCheck` （iOS）

若为 `false`，禁用拼写检查样式（即红色下划线）。默认值继承自 `autoCorrect`。

| 类型 |
| ---- |
| bool |

### `submitBehavior`

按下回车键时：

对于单行输入：

- `'newline'` 默认为 `'blurAndSubmit'`
- `undefined` 默认为 `'blurAndSubmit'`

对于多行输入：

- `'newline'` 会添加换行
- `undefined` 默认为 `'newline'`

对于单行和多行输入：

- `'submit'` 只发送提交事件，不会让输入框失去焦点
- `'blurAndSubmit`' 既会让输入框失去焦点，也会发送提交事件

| 类型 |
| ------------------------------------------ |
| enum('submit', 'blurAndSubmit', 'newline') |

### `textAlign`

对齐输入文本。`start` 和 `end` 会根据布局方向把文本对齐到起始边或结束边。与 `left` 和 `right` 不同，这两个取值会适配从右到左的布局。

`textAlign` 可能取值：

- `left`
- `center`
- `right`
- `start`
- `end`

| 类型 |
| ----------------------------------------------- |
| enum('left', 'center', 'right', 'start', 'end') |

### `textContentType` （iOS）

向键盘和系统提供关于用户所输入内容预期语义的信息。

:::note
[`autoComplete`](#autocomplete) 提供相同的功能，且适用于所有平台。对于平台行为差异，你可以使用 [`Platform.select`](https://reactnative.dev/docs/next/platform#select)。

避免同时使用 `textContentType` 和 `autoComplete`。为了向后兼容，当两个属性都设置时，`textContentType` 优先。
:::

你可以把 `textContentType` 设为 `username` 或 `password`，以便从设备钥匙串中自动填充登录信息。

`newPassword` 可用于表示用户可能想保存到钥匙串的新密码输入框，`oneTimeCode` 可用于表示该字段可由短信中收到的验证码自动填充。

要禁用自动填充，请把 `textContentType` 设为 `none`。

`textContentType` 可能取值：

- `none`
- `addressCity`
- `addressCityAndState`
- `addressState`
- `birthdate` (iOS 17+)
- `birthdateDay` (iOS 17+)
- `birthdateMonth` (iOS 17+)
- `birthdateYear` (iOS 17+)
- `countryName`
- `creditCardExpiration` (iOS 17+)
- `creditCardExpirationMonth` (iOS 17+)
- `creditCardExpirationYear` (iOS 17+)
- `creditCardFamilyName` (iOS 17+)
- `creditCardGivenName` (iOS 17+)
- `creditCardMiddleName` (iOS 17+)
- `creditCardName` (iOS 17+)
- `creditCardNumber`
- `creditCardSecurityCode` (iOS 17+)
- `creditCardType` (iOS 17+)
- `emailAddress`
- `familyName`
- `fullStreetAddress`
- `givenName`
- `jobTitle`
- `location`
- `middleName`
- `name`
- `namePrefix`
- `nameSuffix`
- `newPassword`
- `nickname`
- `oneTimeCode`
- `organizationName`
- `password`
- `postalCode`
- `streetAddressLine1`
- `streetAddressLine2`
- `sublocality`
- `telephoneNumber`
- `URL`
- `username`

| 类型 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| enum('none', 'addressCity', 'addressCityAndState', 'addressState', 'birthdate', 'birthdateDay', 'birthdateMonth', 'birthdateYear', 'countryName', 'creditCardExpiration', 'creditCardExpirationMonth', 'creditCardExpirationYear', 'creditCardFamilyName', 'creditCardGivenName', 'creditCardMiddleName', 'creditCardName', 'creditCardNumber', 'creditCardSecurityCode', 'creditCardType', 'emailAddress', 'familyName', 'fullStreetAddress', 'givenName', 'jobTitle', 'location', 'middleName', 'name', 'namePrefix', 'nameSuffix', 'newPassword', 'nickname', 'oneTimeCode', 'organizationName', 'password', 'postalCode', 'streetAddressLine1', 'streetAddressLine2', 'sublocality', 'telephoneNumber', 'URL', 'username') |

### `passwordRules` （iOS）

在 iOS 上把 `textContentType` 用作 `newPassword` 时，我们可以让操作系统知道密码的最低要求，以便它生成满足要求的密码。要构造 `PasswordRules` 的合法字符串，请参阅 [Apple 文档](https://developer.apple.com/password-rules/)。

:::tip
如果没有出现密码生成对话框，请确认：

- 自动填充已启用：**设置** → **密码与账户** → 把 **自动填充密码** 切换为开启，
- 使用了 iCloud 钥匙串：**设置** → **Apple ID** → **iCloud** → **钥匙串** → 把 **iCloud 钥匙串** 切换为开启。
  :::

| 类型 |
| ------ |
| string |

### `style`

注意并非所有 Text 样式都受支持，不受支持的不完整清单包括：

- `borderLeftWidth`
- `borderTopWidth`
- `borderRightWidth`
- `borderBottomWidth`
- `borderTopLeftRadius`
- `borderTopRightRadius`
- `borderBottomRightRadius`
- `borderBottomLeftRadius`

[样式](./style.md)

| 类型 |
| --------------------- |
| [Text](./text.md#style) |

### `textBreakStrategy` （Android）

在 Android API Level 23+ 上设置文本换行策略，可能取值为 `simple`、`highQuality`、`balanced`。默认值为 `highQuality`。

| 类型 |
| ----------------------------------------- |
| enum('simple', 'highQuality', 'balanced') |

### `underlineColorAndroid` （Android）

`TextInput` 下划线的颜色。

| 类型 |
| ------------------ |
| [color](./colors.md) |

### `value`

文本输入框要显示的值。`TextInput` 是受控组件，这意味着如果提供了该 value prop，原生值会被强制与之一致。对大多数用法来说这很好，但在某些情况下可能导致闪烁——一个常见原因是保持 value 不变以阻止编辑。除了设置相同的值，还可以把 `editable={false}`，或者设置/更新 `maxLength` 来阻止不想要的编辑而不产生闪烁。

| 类型 |
| ------ |
| string |

## 方法

### `.focus()`

```tsx
focus();
```

让原生输入框请求获得焦点。

### `.blur()`

```tsx
blur();
```

让原生输入框失去焦点。

### `clear()`

```tsx
clear();
```

移除 `TextInput` 中的所有文本。

### `isFocused()`

```tsx
isFocused(): boolean;
```

如果输入框当前获得焦点则返回 `true`，否则返回 `false`。

# 已知问题

- [react-native#19096](https://github.com/react/react-native/issues/19096)：不支持 Android 的 `onKeyPreIme`。
- [react-native#19366](https://github.com/react/react-native/issues/19366)：通过返回键关闭 Android 键盘后再调用 .focus() 不会再次弹出键盘。
- [react-native#26799](https://github.com/react/react-native/issues/26799)：当 `keyboardType="email-address"` 或 `keyboardType="phone-pad"` 时，不支持 Android 的 `secureTextEntry`。
