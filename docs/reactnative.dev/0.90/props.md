---
source_url: https://reactnative.dev/docs/props
source_hash: sha256:98c597f95a3c0b14c4ccf74c8165e8a979415171569492639b264dce1d1a3642
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Props

大多数组件在创建时都可以用不同的参数进行定制。这些创建参数称为 `props`，即 properties 的缩写。

例如，React Native 的一个基础组件是 `Image`。当你创建一张图片时，你可以使用一个名为 `source` 的 prop 来控制它显示哪张图片。

```tsx
import {Image} from 'react-native';

const Bananas = () => {
  let pic = {
    uri: 'https://upload.wikimedia.org/wikipedia/commons/d/de/Bananavarieties.jpg',
  };
  return (
    <Image source={pic} style={{width: 193, height: 110, marginTop: 50}} />
  );
};

export default Bananas;
```

注意包围 `{pic}` 的花括号——它们把变量 `pic` 嵌入到 JSX 中。你可以在 JSX 的花括号中放入任何 JavaScript 表达式。

你自己的组件也可以使用 `props`。这让你可以创建一个组件，在应用中的许多不同位置使用它，只需在你的 `render` 函数中引用 `props`，就能让它在每个位置的属性略有不同。下面是一个示例：

#### JavaScript

```tsx
import {Text, View} from 'react-native';

const Greeting = props => {
  return (
    <View style={{alignItems: 'center'}}>
      <Text>Hello {props.name}!</Text>
    </View>
  );
};

const LotsOfGreetings = () => {
  return (
    <View style={{alignItems: 'center', top: 50}}>
      <Greeting name="Rexxar" />
      <Greeting name="Jaina" />
      <Greeting name="Valeera" />
    </View>
  );
};

export default LotsOfGreetings;
```

#### TypeScript

```tsx
import {Text, View} from 'react-native';

type GreetingProps = {
  name: string;
};

const Greeting = (props: GreetingProps) => {
  return (
    <View style={{alignItems: 'center'}}>
      <Text>Hello {props.name}!</Text>
    </View>
  );
};

const LotsOfGreetings = () => {
  return (
    <View style={{alignItems: 'center', top: 50}}>
      <Greeting name="Rexxar" />
      <Greeting name="Jaina" />
      <Greeting name="Valeera" />
    </View>
  );
};

export default LotsOfGreetings;
```

把 `name` 用作 prop 让我们可以定制 `Greeting` 组件，从而使我们能为每个问候复用该组件。这个示例还在 JSX 中使用了 `Greeting` 组件，类似于[核心组件](./intro-react-native-components.md)。这种能力正是 React 如此酷的原因——如果你发现自己希望有一套不同的 UI 原语可用，你可以自己发明新的。

这里另一个新内容是 [`View`](./view.md) 组件。[`View`](./view.md) 适合作为其他组件的容器，以帮助控制样式和布局。

借助 `props` 以及基础的 [`Text`](./text.md)、[`Image`](./image.md) 和 [`View`](./view.md) 组件，你可以构建各种各样的静态屏幕。要学习如何让你的应用随时间变化，你需要[了解 State](./state.md)。
