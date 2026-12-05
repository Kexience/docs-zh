---
source_url: https://reactnative.dev/docs/intro-react
source_hash: sha256:27ac763d3f8001b1cd963f1afc44c2dbd80be5973f52b4975a537095ca89f5ab
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# React 基础

React Native 运行在 [React](https://react.dev/) 之上，后者是一个用 JavaScript 构建用户界面的流行开源库。要吃透 React Native，先理解 React 本身会很有帮助。这一节既可以让初学者入门，也可以当作复习课。

我们要讲的是 React 背后的核心概念：

- 组件（components）
- JSX
- props
- state

如果你想更深入地学习，我们建议看看 [React 的官方文档](https://react.dev/learn)。

## 你的第一个组件

下面介绍 React 的其余部分时，示例里会用到猫：友善、平易近人的小生灵，它们需要名字，还需要一家可以待着的咖啡馆。这是你的第一个 Cat 组件：

```tsx
import {Text} from 'react-native';

const Cat = () => {
  return <Text>Hello, I am your cat!</Text>;
};

export default Cat;
```

写法是这样的：要定义 `Cat` 组件，先用 JavaScript 的 [`import`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import) 引入 React Native 的 [`Text`](https://reactnative.dev/docs/next/text) 核心组件：

```tsx
import {Text} from 'react-native';
```

你的组件最初是一个函数：

```tsx
const Cat = () => {};
```

你可以把组件看作蓝图。函数组件返回什么，就会渲染成什么，即一个 **React 元素（React element）**。React 元素让你可以描述希望在屏幕上看到的内容。

这里 `Cat` 组件会渲染出一个 `<Text>` 元素：

```tsx
const Cat = () => {
  return <Text>Hello, I am your cat!</Text>;
};
```

你可以用 JavaScript 的 [`export default`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/export) 导出函数组件，供整个应用使用，就像这样：

```tsx
const Cat = () => {
  return <Text>Hello, I am your cat!</Text>;
};

export default Cat;
```

:::tip
这只是导出组件的众多方式之一。这种导出方式在 Snack Player 里用起来很顺。不过，根据应用的文件结构，你可能需要用别的约定。这份[关于 JavaScript 导入导出的小抄](https://medium.com/dailyjs/javascript-module-cheatsheet-7bd474f1d829)可能会有帮助。
:::

现在再仔细看看那个 `return` 语句。`<Text>Hello, I am your cat!</Text>` 使用了一种让写元素变得很方便的 JavaScript 语法：JSX。

## JSX

React 和 React Native 使用 **JSX**，这种语法让你能像这样在 JavaScript 里写元素：`<Text>Hello, I am your cat!</Text>`。React 文档里有一份[详尽的 JSX 指南](https://react.dev/learn/writing-markup-with-jsx)，想了解更多可以去看。由于 JSX 就是 JavaScript，你可以在其中使用变量。下面你给猫声明了一个名字 `name`，并用花括号把它嵌进 `<Text>` 里。

```tsx
import {Text} from 'react-native';

const Cat = () => {
  const name = 'Maru';
  return <Text>Hello, I am {name}!</Text>;
};

export default Cat;
```

花括号之间可以放任何 JavaScript 表达式，包括函数调用，例如 `{getFullName("Rum", "Tum", "Tugger")}`：

#### JavaScript

```tsx
import {Text} from 'react-native';

const getFullName = (firstName, secondName, thirdName) => {
  return firstName + ' ' + secondName + ' ' + thirdName;
};

const Cat = () => {
  return <Text>Hello, I am {getFullName('Rum', 'Tum', 'Tugger')}!</Text>;
};

export default Cat;
```

#### TypeScript

```tsx
import {Text} from 'react-native';

const getFullName = (
  firstName: string,
  secondName: string,
  thirdName: string,
) => {
  return firstName + ' ' + secondName + ' ' + thirdName;
};

const Cat = () => {
  return <Text>Hello, I am {getFullName('Rum', 'Tum', 'Tugger')}!</Text>;
};

export default Cat;
```

你可以把花括号看作 JSX 里通向 JavaScript 功能的一扇传送门！

## 自定义组件

你已经见过 [React Native 的核心组件](./intro-react-native-components.md)了。React 让你可以把这些组件互相嵌套，组成新的组件。这些可嵌套、可复用的组件正是 React 范式的核心。

例如，你可以把 [`Text`](./text.md) 和 [`TextInput`](./textinput.md) 嵌套进下面的 [`View`](./view.md) 中，React Native 会把它们一起渲染出来：

```tsx
import {Text, TextInput, View} from 'react-native';

const Cat = () => {
  return (
    <View>
      <Text>Hello, I am...</Text>
      <TextInput
        style={{
          height: 40,
          borderColor: 'gray',
          borderWidth: 1,
        }}
        defaultValue="Name me!"
      />
    </View>
  );
};

export default Cat;
```

#### 开发者说明

#### Web

:::info
如果你熟悉 Web 开发，`<View>` 和 `<Text>` 可能会让你想起 HTML！可以把它们看作应用开发里的 `<div>` 和 `<p>` 标签。
:::

#### Android

:::info
在 Android 上，你通常把视图放进 `LinearLayout`、`FrameLayout`、`RelativeLayout` 等容器，来定义视图的子元素在屏幕上如何排列。在 React Native 中，`View` 用 Flexbox 来布局子元素。更多内容见我们的[Flexbox 布局指南](./flexbox.md)。
:::

你可以用 `<Cat>` 在多个位置多次渲染这个组件，而无需重复代码：

```tsx
import {Text, View} from 'react-native';

const Cat = () => {
  return (
    <View>
      <Text>I am also a cat!</Text>
    </View>
  );
};

const Cafe = () => {
  return (
    <View>
      <Text>Welcome!</Text>
      <Cat />
      <Cat />
      <Cat />
    </View>
  );
};

export default Cafe;
```

任何渲染其他组件的组件都是**父组件（parent component）**。这里 `Cafe` 是父组件，每个 `Cat` 都是一个**子组件（child component）**。

咖啡馆里想放多少只猫就放多少只。每个 `<Cat>` 都会渲染一个独立的元素——你可以用 props 来定制它。

## Props

**Props** 是 “properties” 的简称。Props 让你可以定制 React 组件。例如，下面你给每个 `<Cat>` 传入不同的 `name`，供 `Cat` 渲染：

#### JavaScript

```tsx
import {Text, View} from 'react-native';

const Cat = props => {
  return (
    <View>
      <Text>Hello, I am {props.name}!</Text>
    </View>
  );
};

const Cafe = () => {
  return (
    <View>
      <Cat name="Maru" />
      <Cat name="Jellylorum" />
      <Cat name="Spot" />
    </View>
  );
};

export default Cafe;
```

#### TypeScript

```tsx
import {Text, View} from 'react-native';

type CatProps = {
  name: string;
};

const Cat = (props: CatProps) => {
  return (
    <View>
      <Text>Hello, I am {props.name}!</Text>
    </View>
  );
};

const Cafe = () => {
  return (
    <View>
      <Cat name="Maru" />
      <Cat name="Jellylorum" />
      <Cat name="Spot" />
    </View>
  );
};

export default Cafe;
```

React Native 的大多数核心组件同样可以用 props 定制。例如使用 [`Image`](./image.md) 时，你传入一个名为 [`source`](./image.md#source) 的 prop 来指定它显示哪张图片：

```tsx
import {Text, View, Image} from 'react-native';

const CatApp = () => {
  return (
    <View>
      <Image
        source={{
          uri: 'https://reactnative.dev/docs/assets/p_cat1.png',
        }}
        style={{width: 200, height: 200}}
      />
      <Text>Hello, I am your cat!</Text>
    </View>
  );
};

export default CatApp;
```

`Image` 有[许多不同的 props](./image.md#props)，其中包括 [`style`](./image.md#style)，它接受一个与设计和布局相关的属性-值对组成的 JS 对象。

:::note
注意 `style` 的 width 和 height 外面那两层花括号 `{{ }}`。在 JSX 中，JavaScript 值用 `{}` 引用。当你要把字符串之外的东西作为 props 传入时，这一点很方便，比如数组或数字：`<Cat food={["fish", "kibble"]} age={2} />`。然而，JS 对象**同样**用花括号表示：`{width: 200, height: 200}`。因此，要在 JSX 中传入一个 JS 对象，你必须用**另一对**花括号把对象包起来：`{{width: 200, height: 200}}`
:::

用 props 加上核心组件 [`Text`](./text.md)、[`Image`](./image.md) 和 [`View`](./view.md)，你可以搭出很多东西！但要做出可交互的东西，你还需要 state。

## State

props 可以看作你用来配置组件如何渲染的参数，而 **state** 更像是组件自己的私有数据存储。state 适合用来处理会随时间变化、或来自用户交互的数据。State 让组件拥有了记忆！

:::info
一条通用规则：用 props 配置组件在渲染时的样子，用 state 记录你预期会随时间变化的组件数据。
:::

下面的示例发生在一家猫咪咖啡馆里，两只饿着肚子的猫正等着被喂食。它们的饥饿程度（与名字不同，我们预期它会随时间变化）被存为 state。要喂猫，就按它们身上的按钮——这会更新它们的 state。

调用 [React 的 `useState` Hook](https://react.dev/learn/state-a-components-memory) 就能给组件添加 state。Hook 是一类函数，让你能“钩入”React 的各项特性。例如 `useState` 就是一个让你给函数组件添加 state 的 Hook。你可以在 [React 文档中了解其他种类的 Hook](https://react.dev/reference/react)。

#### JavaScript

```tsx
import {useState} from 'react';
import {Button, Text, View} from 'react-native';

const Cat = props => {
  const [isHungry, setIsHungry] = useState(true);

  return (
    <View>
      <Text>
        I am {props.name}, and I am {isHungry ? 'hungry' : 'full'}!
      </Text>
      <Button
        onPress={() => {
          setIsHungry(false);
        }}
        disabled={!isHungry}
        title={isHungry ? 'Give me some food, please!' : 'Thank you!'}
      />
    </View>
  );
};

const Cafe = () => {
  return (
    <>
      <Cat name="Munkustrap" />
      <Cat name="Spot" />
    </>
  );
};

export default Cafe;
```

#### TypeScript

```tsx
import {useState} from 'react';
import {Button, Text, View} from 'react-native';

type CatProps = {
  name: string;
};

const Cat = (props: CatProps) => {
  const [isHungry, setIsHungry] = useState(true);

  return (
    <View>
      <Text>
        I am {props.name}, and I am {isHungry ? 'hungry' : 'full'}!
      </Text>
      <Button
        onPress={() => {
          setIsHungry(false);
        }}
        disabled={!isHungry}
        title={isHungry ? 'Give me some food, please!' : 'Thank you!'}
      />
    </View>
  );
};

const Cafe = () => {
  return (
    <>
      <Cat name="Munkustrap" />
      <Cat name="Spot" />
    </>
  );
};

export default Cafe;
```

首先，你要从 React 里引入 `useState`，像这样：

```tsx
import {useState} from 'react';
```

然后，在组件的函数内部调用 `useState` 来声明组件的 state。在这个示例中，`useState` 创建了一个 `isHungry` 状态变量：

```tsx
const Cat = (props: CatProps) => {
  const [isHungry, setIsHungry] = useState(true);
  // ...
};
```

:::tip
你可以用 `useState` 追踪任何类型的数据：字符串、数字、布尔值、数组、对象。例如，你可以用 `const [timesPetted, setTimesPetted] = useState(0)` 记录某只猫被摸过多少次！
:::

调用 `useState` 做了两件事：

- 创建一个带有初始值的“状态变量”——这里状态变量是 `isHungry`，初始值为 `true`
- 创建一个用于设置该状态变量值的函数——`setIsHungry`

用什么名字并不重要。不过把这种模式记成 `[<getter>, <setter>] = useState(<initialValue>)` 会很有帮助。

接下来，你加上 [`Button`](./button.md) 核心组件，并给它传一个 `onPress` prop：

```tsx
<Button
  onPress={() => {
    setIsHungry(false);
  }}
  //..
/>
```

现在，当有人按下按钮时，`onPress` 会被触发，调用 `setIsHungry(false)`。这会把状态变量 `isHungry` 设为 `false`。当 `isHungry` 为 false 时，`Button` 的 `disabled` prop 被设为 `true`，它的 `title` 也会随之改变：

```tsx
<Button
  //..
  disabled={!isHungry}
  title={isHungry ? 'Give me some food, please!' : 'Thank you!'}
/>
```

:::info
你可能注意到了：虽然 `isHungry` 是用 [const](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Statements/const) 声明的，看起来却像是可以被重新赋值！这里的 `const` 关键字并不意味着 state 本身不可变，而是意味着指向那个包含 state 及更新函数的对象的引用不会改变。
实际发生的是：当类似 `setIsHungry` 这样的状态设置函数被调用时，它所在的组件会重新渲染。在这种情况下，`Cat` 函数会再次执行——这一次，`useState` 会把 `isHungry` 的新值交给我们。
:::

最后，把你的猫放进 `Cafe` 组件里：

```tsx
const Cafe = () => {
  return (
    <>
      <Cat name="Munkustrap" />
      <Cat name="Spot" />
    </>
  );
};
```

:::info
看到上面的 `<>` 和 `</>` 了吗？这些 JSX 片段是[片段（fragment）](https://react.dev/reference/react/Fragment)。相邻的 JSX 元素必须包在一个外层标签里。片段让你无需多套一层像 `View` 这样不必要的包装元素，就能做到这一点。
:::

现在你已经了解了 React 和 React Native 的核心组件，接下来我们通过[处理 `<TextInput>`](./handling-text-input.md) 来更深入地看看其中一些核心组件。
