---
source_url: https://reactnative.dev/docs/text
source_hash: sha256:7ed03b7b6b693ce15e0351c2541d38ec4033e36f75845aafe75778c0fae09ed8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Text

用于显示文本的 React 组件。

`Text` 支持嵌套、样式和触摸处理。

在下面的示例中，嵌套的标题和正文文本会继承 `styles.baseText` 中的 `fontFamily`，但标题提供了自己额外的样式。由于存在字面量换行符，标题和正文会上下堆叠：

```tsx
import {useState} from 'react';
import {Text, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const TextInANest = () => {
  const [titleText, setTitleText] = useState("Bird's Nest");
  const bodyText = 'This is not really a bird nest.';

  const onPressTitle = () => {
    setTitleText("Bird's Nest [pressed]");
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <Text style={styles.baseText}>
          <Text style={styles.titleText} onPress={onPressTitle}>
            {titleText}
            {'\n'}
            {'\n'}
          </Text>
          <Text numberOfLines={5}>{bodyText}</Text>
        </Text>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  baseText: {
    fontFamily: 'Cochin',
  },
  titleText: {
    fontSize: 20,
    fontWeight: 'bold',
  },
});

export default TextInANest;
```

## 嵌套文本

Android 和 iOS 都允许你通过为字符串的某些区间附加特定格式（例如加粗或彩色文本，iOS 上是 `NSAttributedString`，Android 上是 `SpannableString`）来显示格式化文本。而在实践中这非常繁琐。对于 React Native，我们决定采用 Web 的范式，即通过嵌套文本来达到同样的效果。

```tsx
import {Text, StyleSheet} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const BoldAndBeautiful = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Text style={styles.baseText}>
        I am bold
        <Text style={styles.innerText}> and red</Text>
      </Text>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  baseText: {
    fontWeight: 'bold',
  },
  innerText: {
    color: 'red',
  },
});

export default BoldAndBeautiful;
```

在底层，React Native 会把它转换为一个扁平的 `NSAttributedString` 或 `SpannableString`，其中包含以下信息：

```
"I am bold and red"
0-9: bold
9-17: bold, red
```

## 容器

`<Text>` 元素在布局方面很独特：它内部的所有内容不再使用 Flexbox 布局，而是使用文本布局。这意味着 `<Text>` 内部的元素不再是矩形，而是在遇到行尾时换行。

```tsx
<Text>
  <Text>First part and </Text>
  <Text>second part</Text>
</Text>
// Text container: the text will be inline, if the space allows it
// |First part and second part|

// otherwise, the text will flow as if it was one
// |First part |
// |and second |
// |part       |

<View>
  <Text>First part and </Text>
  <Text>second part</Text>
</View>
// View container: each text is its own block
// |First part and|
// |second part   |

// otherwise, the text will flow in its own block
// |First part |
// |and        |
// |second part|
```

## 有限的样式继承

在 Web 上，为整个文档设置字体系列和大小的常见做法是利用可继承的 CSS 属性，像这样：

```css
html {
  font-family:
    'lucida grande', tahoma, verdana, arial, sans-serif;
  font-size: 11px;
  color: #141823;
}
```

文档中的所有元素都会继承这个字体，除非它们或它们的某个父元素指定了新规则。

在 React Native 中，我们对此更严格：**你必须把所有文本节点包在 `<Text>` 组件内**。你不能让文本节点直接位于 `<View>` 之下。

```tsx
// BAD: will raise exception, can't have a text node as child of a <View>
<View>
  Some text
</View>

// GOOD
<View>
  <Text>
    Some text
  </Text>
</View>
```

你同时也失去了为整个子树设置默认字体的能力。另外，`fontFamily` 只接受单个字体名称，这与 CSS 中的 `font-family` 不同。在应用中统一使用字体和大小的推荐做法是创建一个包含它们的组件 `MyAppText`，并在整个应用中使用该组件。你还可以用它派生出更具体的组件，比如为其他类型文本创建 `MyAppHeaderText`。

```tsx
<View>
  <MyAppText>
    Text styled with the default font for the entire application
  </MyAppText>
  <MyAppHeaderText>Text styled as a header</MyAppHeaderText>
</View>
```

假设 `MyAppText` 是一个只把其子元素渲染进带样式的 `Text` 组件的组件，那么 `MyAppHeaderText` 可以这样定义：

```tsx
const MyAppHeaderText = ({children}) => {
  return (
    <MyAppText>
      <Text style={{fontSize: 20}}>{children}</Text>
    </MyAppText>
  );
};
```

以这种方式组合 `MyAppText` 可以确保我们从顶层组件获得样式，同时又保留了在特定场景中添加/覆盖样式的能力。

React Native 仍然有样式继承的概念，但仅限于文本子树。在这种情况下，第二部分将同时是加粗和红色的。

```tsx
<Text style={{fontWeight: 'bold'}}>
  I am bold
  <Text style={{color: 'red'}}>and red</Text>
</Text>
```

我们相信这种约束更强的文本样式方式能带来更好的应用：

- （开发者）React 组件在设计上强调强隔离性：你应该能够把组件放到应用中的任何位置，并相信只要 props 相同，它的外观和行为就相同。可能从 props 之外继承的文本属性会破坏这种隔离。

- （实现者）React Native 的实现也因此得以简化。我们不需要在每一个元素上都有 `fontFamily` 字段，也不需要每次显示文本节点时都沿树向上遍历到根。样式继承只编码在原生 Text 组件内部，不会泄漏到其他组件或系统本身。

# 参考

## Props

### `accessibilityHint`

无障碍提示帮助用户理解，当无障碍标签无法清楚表达某个无障碍元素上的操作会产生什么结果时，执行该操作会发生什么。

| 类型   |
| ------ |
| string |

### `accessibilityLanguage` （iOS）

一个值，表示当用户与该元素交互时屏幕阅读器应使用哪种语言。它应遵循 [BCP 47 规范](https://www.rfc-editor.org/info/bcp47/)。

更多信息见 [iOS `accessibilityLanguage` 文档](https://developer.apple.com/documentation/objectivec/nsobject/1615192-accessibilitylanguage)。

| 类型   |
| ------ |
| string |

### `accessibilityLabel`

覆盖当用户与该元素交互时屏幕阅读器所朗读的文本。默认情况下，标签是通过遍历所有子节点并累积所有 `Text` 节点（以空格分隔）来构建的。

| 类型   |
| ------ |
| string |

### `accessibilityRole`

告诉屏幕阅读器把当前聚焦的元素视为具有特定角色。

在 iOS 上，这些角色映射到对应的 Accessibility Traits。image button 的功能等同于把 trait 同时设为 'image' 和 'button'。更多信息见[无障碍指南](./accessibility.md#accessibilityrole)。

在 Android 上，这些角色在 TalkBack 中的作用，类似于在 iOS 的 Voiceover 中添加 Accessibility Traits

| 类型                                                 |
| ---------------------------------------------------- |
| [AccessibilityRole](./accessibility.md#accessibilityrole) |

### `accessibilityState`

告诉屏幕阅读器把当前聚焦的元素视为处于特定状态。

你可以提供一个状态、不提供状态，或提供多个状态。这些状态必须通过一个对象传入，例如 `{selected: true, disabled: true}`。

| 类型                                                   |
| ------------------------------------------------------ |
| [AccessibilityState](./accessibility.md#accessibilitystate) |

### `accessibilityActions`

无障碍操作允许辅助技术以编程方式调用组件的操作。`accessibilityActions` 属性应包含一组操作对象的列表。每个操作对象应包含 name 和 label 字段。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型  | 是否必填 |
| ----- | -------- |
| array | No       |

### `onAccessibilityAction`

当用户执行某个无障碍操作时调用。事件中包含操作名称。对于 Android 的 `setProgress` 操作，它还可能包含所请求的数值。

更多信息见[无障碍指南](./accessibility.md#accessibility-actions)。

| 类型     | 是否必填 |
| -------- | -------- |
| function | No       |

### `accessible`

当设为 `true` 时，表示该视图是一个无障碍元素。

更多信息见[无障碍指南](./accessibility.md#accessible)。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | `true` |

### `adjustsFontSizeToFit`

指定字体是否应自动缩小以适配给定的样式约束。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `allowFontScaling`

指定字体是否应缩放以遵循“文字大小”无障碍设置。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | `true` |

### `android_hyphenationFrequency` （Android）

设置在 Android API Level 23+ 上确定断词时使用的自动连字符频率。

| 类型                                | 默认值   |
| ----------------------------------- | -------- |
| enum(`'none'`, `'normal'`,`'full'`) | `'none'` |

### `aria-busy`

表示某个元素正在被修改，辅助技术可能希望等到修改完成后再向用户通知该更新。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-checked`

表示可勾选元素的状态。该字段可以取布尔值，或取 "mixed" 字符串来表示混合状态的复选框。

| 类型             | 默认值 |
| ---------------- | ------ |
| boolean, 'mixed' | false  |

### `aria-disabled`

表示该元素可被感知但已禁用，因此不可编辑或以其他方式操作。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-expanded`

表示可展开元素当前是展开还是折叠状态。

| 类型    | 默认值 |
| ------- | ------ |
| boolean | false  |

### `aria-label`

定义一个字符串值，用于为交互元素提供标签。

| 类型   |
| ------ |
| string |

### `aria-selected`

表示可选元素当前是否被选中。

| 类型    |
| ------- |
| boolean |

### `dataDetectorType` （Android）

确定文本元素中哪些类型的数据会被转换为可点击的 URL。默认不检测任何数据类型。

你只能提供一种类型。

| 类型                                                          | 默认值   |
| ------------------------------------------------------------- | -------- |
| enum(`'phoneNumber'`, `'link'`, `'email'`, `'none'`, `'all'`) | `'none'` |

### `disabled` （Android）

出于测试目的指定文本视图的禁用状态。

| 类型 | 默认值  |
| ---- | ------- |
| bool | `false` |

### `dynamicTypeRamp` （iOS）

在 iOS 上应用于该元素的 [Dynamic Type](https://developer.apple.com/documentation/uikit/uifont/scaling_fonts_automatically) 档位。

| 类型                                                                                                                                                     | 默认值   |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| enum(`'caption2'`, `'caption1'`, `'footnote'`, `'subheadline'`, `'callout'`, `'body'`, `'headline'`, `'title3'`, `'title2'`, `'title1'`, `'largeTitle'`) | `'body'` |

### `ellipsizeMode`

当设置了 `numberOfLines` 时，该 prop 定义文本将如何被截断。`numberOfLines` 必须与该 prop 配合设置。

它可以是以下值之一：

- `head` - 显示该行时使末尾适配容器，并用省略号标记该行开头缺失的文本。例如 "...wxyz"
- `middle` - 显示该行时使开头和末尾都适配容器，并用省略号标记中间缺失的文本。"ab...yz"
- `tail` - 显示该行时使开头适配容器，并用省略号标记该行末尾缺失的文本。例如 "abcd..."
- `clip` - 不在文本容器边缘之外绘制内容。

:::note
在 Android 上，当 `numberOfLines` 设为大于 `1` 的值时，只有 `tail` 值能正常工作。
:::

| 类型                                           | 默认值 |
| ---------------------------------------------- | ------ |
| enum(`'head'`, `'middle'`, `'tail'`, `'clip'`) | `tail` |

### `id`

用于从原生代码中定位该视图。其优先级高于 `nativeID` 属性。

| 类型   |
| ------ |
| string |

### `lineBreak` （Android）

设置换行规则的严格程度，包括哪些字符可以在中文和日文文本中作为行的开头或结尾。在 Android 13（API level 33）及更高版本上可用，在更早的 Android 版本上被忽略。

| 类型                                              | 默认值   |
| ------------------------------------------------- | -------- |
| enum(`'auto'`, `'loose'`, `'normal'`, `'strict'`) | `'auto'` |

### `lineBreakStrategyIOS` （iOS）

在 iOS 14+ 上设置换行策略。可选值为 `none`、`standard`、`hangul-word` 和 `push-out`。

| 类型                                                        | 默认值   |
| ----------------------------------------------------------- | -------- |
| enum(`'none'`, `'standard'`, `'hangul-word'`, `'push-out'`) | `'none'` |

### `maxFontSizeMultiplier`

指定在启用 `allowFontScaling` 时字体可达到的最大缩放比例。可选值：

- `null/undefined`：继承父节点或全局默认值（0）
- `0`：无上限，忽略父节点/全局默认值
- `>= 1`：把该节点的 `maxFontSizeMultiplier` 设为该值

| 类型   | 默认值      |
| ------ | ----------- |
| number | `undefined` |

### `minimumFontScale`

指定在启用 `adjustsFontSizeToFit` 时字体可达到的最小缩放比例。（值 0.01-1.0）。

| 类型   |
| ------ |
| number |

### `nativeID`

用于从原生代码中定位该视图。

| 类型   |
| ------ |
| string |

### `numberOfLines`

用于在计算完文本布局（包括换行）后用省略号截断文本，使总行数不超过该数值。把该属性设为 `0` 会取消该值的设置，这意味着不施加任何行数限制。

该 prop 通常与 `ellipsizeMode` 配合使用。

| 类型   | 默认值 |
| ------ | ------ |
| number | `0`    |

### `onLayout`

在挂载时和布局发生变化时调用。

| 类型                                                     |
| -------------------------------------------------------- |
| `md ({nativeEvent: [LayoutEvent](./layoutevent.md)}) => void` |

### `onLongPress`

该函数在长按时被调用。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onMoveShouldSetResponder`

该视图是否想要“认领”触摸响应权？当该 `View` 不是响应者时，每次在它上面的触摸移动都会调用它。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onPress`

用户按下时调用的函数，在 `onPressOut` 之后触发。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressIn`

在触摸开始时立即调用，早于 `onPressOut` 和 `onPress`。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onPressOut`

在触摸被释放时调用。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderGrant`

该 View 现在正在响应触摸事件。此时适合做高亮，向用户展示正在发生什么。

在 Android 上，从该回调返回 true 可以阻止其他原生组件在此响应者终止之前成为响应者。

| 类型                                                              |
| ----------------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void ｜ boolean` |

### `onResponderMove`

用户正在移动手指。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderRelease`

在触摸结束时触发。

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderTerminate`

响应权已从该 `View` 处被取走。它可能在调用 `onResponderTerminationRequest` 之后被其他视图取走，也可能被操作系统直接取走而不询问（例如，iOS 上的控制中心/通知中心就是这种情况）

| 类型                                                   |
| ------------------------------------------------------ |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => void` |

### `onResponderTerminationRequest`

另一个 `View` 想成为响应者，并请求该 `View` 释放它的响应权。返回 `true` 会允许释放。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onStartShouldSetResponderCapture`

如果父 `View` 想阻止子 `View` 在触摸开始时成为响应者，它应提供该处理函数并返回 `true`。

| 类型                                                      |
| --------------------------------------------------------- |
| `md ({nativeEvent: [PressEvent](./pressevent.md)}) => boolean` |

### `onTextLayout`

在 Text 布局变化时调用。

| 类型                                                 |
| ---------------------------------------------------- |
| ([`TextLayoutEvent`](./text.md#textlayoutevent)) => mixed |

### `pressRetentionOffset`

当滚动视图被禁用时，它定义你的触摸可以离开按钮多远才会停用按钮。一旦停用，试着把触摸移回来，你会看到按钮再次被激活！在滚动视图被禁用的情况下，来回移动几次。请确保传入一个常量以减少内存分配。

| 类型                 |
| -------------------- |
| [Rect](./rect.md), number |

### `ref`

一个 ref setter，在挂载时会被赋予一个[元素节点](./element-nodes.md)。

注意 `Text` 组件不提供文本节点，就像 Web 上的段落元素（`<p>`）是元素节点而非文本节点一样。文本节点可以作为它们的子节点找到。

### `role`

`role` 向辅助技术的用户传达组件的用途。其优先级高于 [`accessibilityRole`](./text.md#accessibilityrole) 属性。

| 类型                       |
| -------------------------- |
| [Role](./accessibility.md#role) |

### `selectable`

让用户可以选择文本，从而使用原生的复制粘贴功能。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `selectionColor` （Android）

文本的高亮颜色。

| 类型            |
| --------------- |
| [color](./colors.md) |

### `style`

| 类型                                                                 |
| -------------------------------------------------------------------- |
| [Text Style](./text-style-props.md), [View Style Props](./view-style-props.md) |

### `suppressHighlighting` （iOS）

当为 `true` 时，按下文本不会有任何视觉变化。默认情况下，按下时会出现灰色椭圆高亮。

| 类型    | 默认值  |
| ------- | ------- |
| boolean | `false` |

### `testID`

用于在端到端测试中定位该视图。

| 类型   |
| ------ |
| string |

### `textBreakStrategy` （Android）

在 Android API Level 23+ 上设置文本断行策略，可选值为 `simple`、`highQuality`、`balanced`。

| 类型                                            | 默认值        |
| ----------------------------------------------- | ------------- |
| enum(`'simple'`, `'highQuality'`, `'balanced'`) | `highQuality` |

### `wordBreak` （Android）

设置基于词的断行。`'auto-phrase'` 值会在短语边界处断开日文文本。它取决于设备区域设置，当该区域设置不支持基于短语的断行时不产生效果。在 Android 13（API level 33）及更高版本上可用，在更早的 Android 版本上被忽略。

| 类型                              | 默认值     |
| --------------------------------- | ---------- |
| enum(`'normal'`, `'auto-phrase'`) | `'normal'` |

## 类型定义

### TextLayout

`TextLayout` 对象是 [`TextLayoutEvent`](./text.md#textlayoutevent) 回调的一部分，包含 `Text` 行的测量数据。

#### 示例

```js
{
    capHeight: 10.496,
    ascender: 14.624,
    descender: 4,
    width: 28.224,
    height: 18.624,
    xHeight: 6.048,
    x: 0,
    y: 0
}
```

#### 属性

| 名称      | 类型   | 是否可选 | 描述                                                                |
| --------- | ------ | -------- | ------------------------------------------------------------------- |
| ascender  | number | No       | 文本布局变化后该行的 ascender 高度。                                |
| capHeight | number | No       | 大写字母在基线上方的高度。                                          |
| descender | number | No       | 文本布局变化后该行的 descender 高度。                               |
| height    | number | No       | 文本布局变化后该行的高度。                                          |
| width     | number | No       | 文本布局变化后该行的宽度。                                          |
| x         | number | No       | 该行在 Text 组件内部的 X 坐标。                                     |
| xHeight   | number | No       | 基线到该行中线（x 高度）之间的距离。                                |
| y         | number | No       | 该行在 Text 组件内部的 Y 坐标。                                     |

### TextLayoutEvent

`TextLayoutEvent` 对象作为组件布局变化的结果在回调中返回。它包含一个名为 `lines` 的键，其值是一个数组，其中包含每个已渲染文本行对应的 [`TextLayout`](./text.md#textlayout) 对象。

#### 示例

```js
{
  lines: [
    TextLayout,
    TextLayout,
    // ...
  ];
  target: 1127;
}
```

#### 属性

| 名称   | 类型                                    | 是否可选 | 描述                                |
| ------ | --------------------------------------- | -------- | ----------------------------------- |
| lines  | [TextLayout](./text.md#textlayout) 数组      | No       | 提供每个已渲染行的 TextLayout 数据。 |
| target | number                                  | No       | 该元素的节点 id。                    |
