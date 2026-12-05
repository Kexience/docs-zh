---
source_url: https://reactnative.dev/docs/legacy/direct-manipulation
source_hash: sha256:e62585abc4ac712b1215e3d8094320661a156e693d4ae02efe97707e5fa33ebc
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 直接操作

有时需要直接修改组件，而不使用 state/props 来触发整个子树的重新渲染。例如在浏览器中使用 React 时，你有时需要直接修改 DOM 节点，移动应用中的视图也是如此。`setNativeProps` 是 React Native 中对应"直接在 DOM 节点上设置属性"的方式。

:::caution
在频繁重新渲染造成性能瓶颈时，才使用 `setNativeProps`！

直接操作不会是你经常用到的工具。通常你只会用它来创建连续动画，以避免渲染组件层级和对大量视图做协调（reconcile）带来的开销。
`setNativeProps` 是命令式的，它把 state 存在原生层（DOM、UIView 等）中，而不是存在你的 React 组件里，这会让你的代码更难以推理。

在使用它之前，先尝试用 `setState` 和 [`shouldComponentUpdate`](https://react.dev/reference/react/Component#shouldcomponentupdate) 解决你的问题。
:::

## 配合 TouchableOpacity 使用 setNativeProps

[TouchableOpacity](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Components/Touchable/TouchableOpacity.js) 内部使用 `setNativeProps` 来更新其子组件的不透明度：

```tsx
const viewRef = useRef<View>();
const setOpacityTo = useCallback(value => {
  // Redacted: animation related code
  viewRef.current.setNativeProps({
    opacity: value,
  });
}, []);
```

这让我们可以写出下面的代码，并确知子组件会随着点按更新其不透明度，而子组件对此一无所知，也不需要修改它的实现：

```tsx
<TouchableOpacity onPress={handlePress}>
  <View>
    <Text>Press me!</Text>
  </View>
</TouchableOpacity>
```

让我们设想一下，假如 `setNativeProps` 不可用。在这个限制下，一种实现方式是把不透明度值存到 state 中，然后在 `onPress` 触发时更新这个值：

```tsx
const [buttonOpacity, setButtonOpacity] = useState(1);
return (
  <TouchableOpacity
    onPressIn={() => setButtonOpacity(0.5)}
    onPressOut={() => setButtonOpacity(1)}>
    <View style={{opacity: buttonOpacity}}>
      <Text>Press me!</Text>
    </View>
  </TouchableOpacity>
);
```

与最初的示例相比，这种做法计算开销更大 —— 每次不透明度变化时 React 都需要重新渲染组件层级，即使该视图及其子组件的其他属性并未改变。通常这点开销不成问题，但在执行连续动画和响应手势时，明智地优化组件可以提升动画的保真度。

如果你看看 [NativeMethodsMixin](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Renderer/implementations/ReactNativeRenderer-prod.js) 中 `setNativeProps` 的实现，你会注意到它是对 `RCTUIManager.updateView` 的包装 —— 这与重新渲染所导致的函数调用完全相同 —— 见 [ReactNativeBaseComponent 中的 receiveComponent](https://github.com/react/react-native/blob/fb2ec1ea47c53c2e7b873acb1cb46192ac74274e/Libraries/Renderer/oss/ReactNativeRenderer-prod.js#L5793-L5813)。

## 组合组件与 setNativeProps

组合组件背后没有原生视图，因此你不能在它们上面调用 `setNativeProps`。看看这个例子：

#### JavaScript

```tsx
import {Text, TouchableOpacity, View} from 'react-native';

const MyButton = props => (
  <View style={{marginTop: 50}}>
    <Text>{props.label}</Text>
  </View>
);

const App = () => (
  <TouchableOpacity>
    <MyButton label="Press me!" />
  </TouchableOpacity>
);

export default App;
```

#### TypeScript

```tsx
import {Text, TouchableOpacity, View} from 'react-native';

const MyButton = (props: {label: string}) => (
  <View style={{marginTop: 50}}>
    <Text>{props.label}</Text>
  </View>
);

const App = () => (
  <TouchableOpacity>
    <MyButton label="Press me!" />
  </TouchableOpacity>
);

export default App;
```

如果运行这段代码，你会立刻看到这个错误：`Touchable child must either be native or forward setNativeProps to a native component`。这是因为 `MyButton` 背后并没有一个可直接设置其不透明度的原生视图。你可以这样理解：如果你用 `createReactClass` 定义了一个组件，你不会指望能在它上面设置 style prop 并让它生效 —— 你需要把 style prop 往下传给子组件，除非你包装的是一个原生组件。类似地，我们要把 `setNativeProps` 转发给一个由原生组件支撑的子组件。

#### 把 setNativeProps 转发给子组件

由于 `setNativeProps` 方法存在于指向 `View` 组件的任何 ref 上，只要把你自定义组件上的 ref 转发给它渲染的某个 `<View />` 组件就够了。这意味着在自定义组件上调用 `setNativeProps`，效果等同于在被包装的 `View` 组件自身上调用 `setNativeProps`。

#### JavaScript

```tsx
import {forwardRef} from 'react';
import {Text, TouchableOpacity, View} from 'react-native';

const MyButton = forwardRef((props, ref) => (
  <View {...props} ref={ref} style={{marginTop: 50}}>
    <Text>{props.label}</Text>
  </View>
));

const App = () => (
  <TouchableOpacity>
    <MyButton label="Press me!" />
  </TouchableOpacity>
);

export default App;
```

#### TypeScript

```tsx
import {forwardRef, ElementRef} from 'react';
import {Text, TouchableOpacity, View} from 'react-native';

const MyButton = forwardRef<ElementRef<typeof View>, {label: string}>(
  (props, ref) => (
    <View {...props} ref={ref} style={{marginTop: 50}}>
      <Text>{props.label}</Text>
    </View>
  ),
);

const App = () => (
  <TouchableOpacity>
    <MyButton label="Press me!" />
  </TouchableOpacity>
);

export default App;
```

现在你就可以在 `TouchableOpacity` 内部使用 `MyButton` 了！

你可能注意到了，我们用 `{...props}` 把所有 props 都往下传给了子视图。原因是 `TouchableOpacity` 实际上是一个组合组件，所以除了依赖其子组件上的 `setNativeProps`，它还要求子组件执行触摸处理。为此，它会传递[各种 props](https://reactnative.dev/docs/legacy/view#onmoveshouldsetresponder)，这些 props 会回调 `TouchableOpacity` 组件。相比之下，`TouchableHighlight` 由原生视图支撑，只要求我们实现 `setNativeProps`。

## 用 setNativeProps 修改 TextInput 的值

`setNativeProps` 另一个非常常见的用法是修改 TextInput 的值。当 `bufferDelay` 较低且用户输入非常快时，TextInput 的 `controlled` prop 有时会丢字符。一些开发者更愿意完全跳过这个 prop，而是在必要时用 `setNativeProps` 直接操作 TextInput 的值。例如，下面的代码演示了点按按钮时修改输入框内容：

#### JavaScript

```tsx
import {useCallback, useRef} from 'react';
import {
  StyleSheet,
  TextInput,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';

const App = () => {
  const inputRef = useRef(null);
  const editText = useCallback(() => {
    inputRef.current.setNativeProps({text: 'Edited Text'});
  }, []);

  return (
    <View style={styles.container}>
      <TextInput ref={inputRef} style={styles.input} />
      <TouchableOpacity onPress={editText}>
        <Text>Edit text</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  input: {
    height: 50,
    width: 200,
    marginHorizontal: 20,
    borderWidth: 1,
    borderColor: '#ccc',
  },
});

export default App;
```

#### TypeScript

```tsx
import {useCallback, useRef} from 'react';
import {
  StyleSheet,
  TextInput,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';

type TextInputInstance = React.ComponentRef<typeof TextInput>;

const App = () => {
  const inputRef = useRef<TextInputInstance>(null);
  const editText = useCallback(() => {
    inputRef.current?.setNativeProps({text: 'Edited Text'});
  }, []);

  return (
    <View style={styles.container}>
      <TextInput ref={inputRef} style={styles.input} />
      <TouchableOpacity onPress={editText}>
        <Text>Edit text</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  input: {
    height: 50,
    width: 200,
    marginHorizontal: 20,
    borderWidth: 1,
    borderColor: '#ccc',
  },
});

export default App;
```

你可以使用 [`clear`](../textinput.md#clear) 方法清空 `TextInput`，它用同样的方式清除当前输入文本。

## 避免与渲染函数冲突

如果你更新的属性同时也由渲染函数管理，你可能会遇到一些难以预测且令人困惑的 bug，因为每当组件重新渲染且该属性发生变化时，之前通过 `setNativeProps` 设置的值都会被完全忽略并覆盖。

## setNativeProps 与 shouldComponentUpdate

通过[明智地应用 `shouldComponentUpdate`](https://react.dev/reference/react/Component#shouldcomponentupdate)，你可以避免协调未变化组件子树所涉及的不必要开销，甚至可能让性能好到足以用 `setState` 代替 `setNativeProps`。

## 其他原生方法

这里描述的方法在 React Native 提供的大多数默认组件上都可用。但请注意，它们在背后没有原生视图直接支撑的组合组件上_不可用_。这通常包括你在自己应用中定义的绝大多数组件。

### measure(callback)

确定给定视图在屏幕上的位置、宽度以及它在视口中的高度，并通过异步回调返回这些值。如果成功，回调会以下列参数被调用：

- x
- y
- width
- height
- pageX
- pageY

注意，这些测量值要等原生侧的渲染完成后才可用。如果你需要尽快拿到测量值，且不需要 `pageX` 和 `pageY`，可以考虑改用 [`onLayout`](https://reactnative.dev/docs/legacy/view#onlayout) 属性。

另外，`measure()` 返回的宽度和高度是该组件在视口中的宽度和高度。如果你需要组件的实际尺寸，可以考虑改用 [`onLayout`](https://reactnative.dev/docs/legacy/view#onlayout) 属性。

### measureInWindow(callback)

确定给定视图在窗口中的位置，并通过异步回调返回这些值。如果 React 根视图被嵌入到另一个原生视图中，这会给出绝对坐标。如果成功，回调会以下列参数被调用：

- x
- y
- width
- height

### measureLayout(relativeToNativeComponentRef, onSuccess, onFail)

与 `measure()` 类似，但相对于某个祖先测量该视图，该祖先由 `relativeToNativeComponentRef` 引用指定。这意味着返回的坐标是相对于祖先视图原点 `x`、`y` 的。

:::note
该方法也可以用 `relativeToNativeNode` 处理器（而不是引用）调用，但在新架构下这种变体已过时。
:::

#### JavaScript

```tsx
import {useEffect, useRef, useState} from 'react';
import {Text, View, StyleSheet} from 'react-native';

const App = () => {
  const textContainerRef = useRef(null);
  const textRef = useRef(null);
  const [measure, setMeasure] = useState(null);

  useEffect(() => {
    if (textRef.current && textContainerRef.current) {
      textRef.current.measureLayout(
        textContainerRef.current,
        (left, top, width, height) => {
          setMeasure({left, top, width, height});
        },
      );
    }
  }, [measure]);

  return (
    <View style={styles.container}>
      <View ref={textContainerRef} style={styles.textContainer}>
        <Text ref={textRef}>Where am I? (relative to the text container)</Text>
      </View>
      <Text style={styles.measure}>{JSON.stringify(measure)}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  textContainer: {
    backgroundColor: '#61dafb',
    justifyContent: 'center',
    alignItems: 'center',
    padding: 12,
  },
  measure: {
    textAlign: 'center',
    padding: 12,
  },
});

export default App;
```

#### TypeScript

```tsx
import {useEffect, useRef, useState} from 'react';
import {Text, View, StyleSheet} from 'react-native';

type Measurements = {
  left: number;
  top: number;
  width: number;
  height: number;
};

type TextInstance = React.ComponentRef<typeof Text>;
type ViewInstance = React.ComponentRef<typeof View>;

const App = () => {
  const textContainerRef = useRef<ViewInstance>(null);
  const textRef = useRef<TextInstance>(null);
  const [measure, setMeasure] = useState<Measurements | null>(null);

  useEffect(() => {
    if (textRef.current && textContainerRef.current) {
      textRef.current?.measureLayout(
        textContainerRef.current,
        (left, top, width, height) => {
          setMeasure({left, top, width, height});
        },
        () => {
          console.error('measurement failed');
        },
      );
    }
  }, [measure]);

  return (
    <View style={styles.container}>
      <View ref={textContainerRef} style={styles.textContainer}>
        <Text ref={textRef}>Where am I? (relative to the text container)</Text>
      </View>
      <Text style={styles.measure}>{JSON.stringify(measure)}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
  },
  textContainer: {
    backgroundColor: '#61dafb',
    justifyContent: 'center',
    alignItems: 'center',
    padding: 12,
  },
  measure: {
    textAlign: 'center',
    padding: 12,
  },
});

export default App;
```

### focus()

请求给定的输入框或视图获得焦点。具体触发什么行为取决于平台和视图类型。

### blur()

移除输入框或视图的焦点。这是 `focus()` 的反操作。
