---
source_url: https://reactnative.dev/docs/state
source_hash: sha256:61dc3922b5aef9082119cc43abcea5d09b874b40432b7a1e763de22ab13d8fe4
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# State

控制组件的数据有两类：`props` 和 `state`。`props` 由父元素设置，并在组件的整个生命周期中保持不变。而对于会变化的数据，我们就得使用 `state`。

一般来说，你应该在构造函数中初始化 `state`，然后在需要修改时调用 `setState`。

例如，假设我们要做一段一直闪烁的文字。文字内容本身在闪烁组件创建时就设定好了，所以文字本身是一个 `prop`。而“文字当前是显示还是隐藏”会随时间变化，所以它应该放在 `state` 里。

#### JavaScript

```tsx
import {useState, useEffect} from 'react';
import {Text, View} from 'react-native';

const Blink = props => {
  const [isShowingText, setIsShowingText] = useState(true);

  useEffect(() => {
    const toggle = setInterval(() => {
      setIsShowingText(!isShowingText);
    }, 1000);

    return () => clearInterval(toggle);
  });

  if (!isShowingText) {
    return null;
  }

  return <Text>{props.text}</Text>;
};

const BlinkApp = () => {
  return (
    <View style={{marginTop: 50}}>
      <Blink text="I love to blink" />
      <Blink text="Yes blinking is so great" />
      <Blink text="Why did they ever take this out of HTML" />
      <Blink text="Look at me look at me look at me" />
    </View>
  );
};

export default BlinkApp;
```

#### TypeScript

```tsx
import {useState, useEffect} from 'react';
import {Text, View} from 'react-native';

type BlinkProps = {
  text: string;
};

const Blink = (props: BlinkProps) => {
  const [isShowingText, setIsShowingText] = useState(true);

  useEffect(() => {
    const toggle = setInterval(() => {
      setIsShowingText(!isShowingText);
    }, 1000);

    return () => clearInterval(toggle);
  });

  if (!isShowingText) {
    return null;
  }

  return <Text>{props.text}</Text>;
};

const BlinkApp = () => {
  return (
    <View style={{marginTop: 50}}>
      <Blink text="I love to blink" />
      <Blink text="Yes blinking is so great" />
      <Blink text="Why did they ever take this out of HTML" />
      <Blink text="Look at me look at me look at me" />
    </View>
  );
};

export default BlinkApp;
```

在真实应用里，你大概不会用定时器来设置 state。你可能是在从服务器拿到新数据时，或收到用户输入时设置 state。你也可以用 [Redux](https://redux.js.org/) 或 [MobX](https://mobx.js.org/) 之类的状态容器来管理数据流。那种情况下，你会用 Redux 或 MobX 修改状态，而不是直接调用 `setState`。

调用 setState 时，BlinkApp 会重新渲染它的组件。通过在定时器中调用 setState，组件会在每次定时器触发时重新渲染。

state 的用法与 React 中完全一致，所以关于处理 state 的更多细节，可以看 [React.Component API](https://react.dev/reference/react/Component#setstate)。讲到这里，你可能已经注意到我们的示例大多使用默认的文字颜色。要定制文字颜色，你需要[了解 Style](./style.md)。
