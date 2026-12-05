---
source_url: https://reactnative.dev/docs/tutorial
source_hash: sha256:7e999bb2dd2d63badc2157a2f79a415bcf2ed86d65d412b6245dbded27d9af93
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 学习基础

React Native 类似于 React，但它使用原生组件而不是 Web 组件作为构建块。所以要理解 React Native 应用的基本结构，你需要理解一些 React 的基本概念，例如 JSX、组件、`state` 和 `props`。如果你已经了解 React，你仍然需要学习一些 React Native 特有的内容，例如原生组件。本教程面向所有读者，无论你是否有 React 经验。

我们开始吧。

## Hello World

按照我们先人的古老传统，我们首先要构建一个除了说 "Hello, world!" 之外什么都不做的应用。它在这里：

```tsx
import {Text, View} from 'react-native';

const HelloWorldApp = () => {
  return (
    <View
      style={{
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
      }}>
      <Text>Hello, world!</Text>
    </View>
  );
};
export default HelloWorldApp;
```

如果你感到好奇，可以直接在 Web 模拟器中玩示例代码。你也可以把它粘贴到你的 `App.js` 文件中，在你的本地机器上创建一个真实的应用。

## 这里发生了什么？

1. 首先，我们需要导入 `React` 才能使用 `JSX`，而它随后会被转换为各平台的原生组件。
2. 在第 2 行，我们从 `react-native` 导入 `Text` 和 `View` 组件

然后我们定义了 `HelloWorldApp` 函数，它是一个[函数组件](https://react.dev/reference/react/Component)，行为与 Web 版 React 中相同。该函数返回一个带有些样式的 `View` 组件，以及一个作为其子元素的 `Text`。

`Text` 组件让我们可以渲染文本，而 `View` 组件渲染一个容器。这个容器应用了几个样式，我们来分析每个样式的作用。

我们遇到的第一个样式是 `flex: 1`，[`flex`](./layout-props.md#flex) 属性定义了你的项目在主轴上如何“填充”可用空间。由于我们只有一个容器，它会占据父组件的全部可用空间。在这个例子中，它是唯一的组件，所以它会占据整个可用屏幕空间。

下一个样式是 [`justifyContent`](./layout-props.md#justifycontent): "center"。这会把容器的子元素在容器主轴方向上居中对齐。最后是 [`alignItems`](./layout-props.md#alignitems): "center"，它把容器的子元素在容器交叉轴方向上居中对齐。

这里的某些内容可能看起来不像 JavaScript。别慌。*这就是未来*。

首先，ES2015（也称为 ES6）是一系列对 JavaScript 的改进，现在已是正式标准的一部分，但尚未被所有浏览器支持，所以在 Web 开发中往往还没有被使用。React Native 自带 ES2015 支持，因此你可以使用这些内容而不必担心兼容性。上面示例中的 `import`、`export`、`const` 和 `from` 都是 ES2015 的特性。如果你不熟悉 ES2015，你大概可以通过阅读像本教程这样的示例代码来掌握它。如果你愿意，[这一页](https://babeljs.io/learn-es2015/)对 ES2015 特性有很好的概览。

这个代码示例中另一个不寻常的地方是 `<View><Text>Hello world!</Text></View>`。这是 JSX——一种在 JavaScript 中嵌入 XML 的语法。许多框架使用专门的模板语言，让你把代码嵌入标记语言中。在 React 中，情况正好相反。JSX 让你在代码中编写标记语言。它看起来像 Web 上的 HTML，只不过你不用 `<div>` 或 `<span>` 之类的 Web 元素，而是使用 React 组件。在这里，`<Text>` 是一个显示文本的[核心组件](./intro-react-native-components.md)，而 `View` 类似于 `<div>` 或 `<span>`。

## 组件

所以这段代码定义了一个新的 `Component`：`HelloWorldApp`。当你构建 React Native 应用时，你会经常创建新组件。你在屏幕上看到的任何东西都是某种组件。

## Props

大多数组件在创建时都可以用不同的参数进行定制。这些创建参数称为 props。

你自己的组件也可以使用 `props`。这让你可以创建一个组件，在应用中的许多不同位置使用它，而每个位置的属性略有不同。在函数组件中引用 `props.YOUR_PROP_NAME`，在类组件中引用 `this.props.YOUR_PROP_NAME`。下面是一个示例：

#### JavaScript

```tsx
import {Text, View, StyleSheet} from 'react-native';

const styles = StyleSheet.create({
  center: {
    alignItems: 'center',
  },
});

const Greeting = props => {
  return (
    <View style={styles.center}>
      <Text>Hello {props.name}!</Text>
    </View>
  );
};

const LotsOfGreetings = () => {
  return (
    <View style={[styles.center, {top: 50}]}>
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
import {Text, View, StyleSheet} from 'react-native';

const styles = StyleSheet.create({
  center: {
    alignItems: 'center',
  },
});

type GreetingProps = {
  name: string;
};

const Greeting = (props: GreetingProps) => {
  return (
    <View style={styles.center}>
      <Text>Hello {props.name}!</Text>
    </View>
  );
};

const LotsOfGreetings = () => {
  return (
    <View style={[styles.center, {top: 50}]}>
      <Greeting name="Rexxar" />
      <Greeting name="Jaina" />
      <Greeting name="Valeera" />
    </View>
  );
};

export default LotsOfGreetings;
```

把 `name` 用作 prop 让我们可以定制 `Greeting` 组件，从而使我们能为每个问候复用该组件。这个示例还在 JSX 中使用了 `Greeting` 组件。这种能力正是 React 如此酷的原因。

这里另一个新内容是 [`View`](./view.md) 组件。[`View`](./view.md) 适合作为其他组件的容器，以帮助控制样式和布局。

借助 `props` 以及基础的 [`Text`](./text.md)、[`Image`](./image.md) 和 [`View`](./view.md) 组件，你可以构建各种各样的静态屏幕。要学习如何让你的应用随时间变化，你需要[了解 State](#state)。

## State

与 [props 是只读的](https://react.dev/reference/react/Component#props)、不应被修改不同，`state` 允许 React 组件随时间改变其输出，以响应用户操作、网络响应以及其他任何事情。

#### React 中 state 和 props 有什么区别？

在 React 组件中，props 是我们从父组件传给子组件的变量。类似地，state 也是变量，区别在于它们不作为参数传递，而是由组件内部初始化和管理。

#### React 和 React Native 处理 state 的方式有区别吗？

```tsx
// React Counter Example using Hooks!

import {useState} from 'react';



const App = () => {
  const [count, setCount] = useState(0);

  return (
    <div className="container">
      <p>You clicked {count} times</p>
      <button
        onClick={() => setCount(count + 1)}>
        Click me!
      </button>
    </div>
  );
};


// CSS
.container {
  display: flex;
  justify-content: center;
  align-items: center;
}

```

```tsx
// React Native Counter Example using Hooks!

import {useState} from 'react';
import {View, Text, Button, StyleSheet} from 'react-native';

const App = () => {
  const [count, setCount] = useState(0);

  return (
    <View style={styles.container}>
      <Text>You clicked {count} times</Text>
      <Button
        onPress={() => setCount(count + 1)}
        title="Click me!"
      />
    </View>
  );
};

// React Native Styles
const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});
```

如上所示，[React](https://react.dev/learn/state-a-components-memory) 与 `React Native` 在处理 `state` 方面没有区别。你可以在类组件和函数组件中使用组件的 state，使用 [hook](https://react.dev/reference/react/useState)！

在下面的示例中，我们将用类组件展示上面同样的计数器示例。

```tsx
import {Component} from 'react';
import {StyleSheet, TouchableOpacity, Text, View} from 'react-native';

class App extends Component {
  state = {
    count: 0,
  };

  onPress = () => {
    this.setState({
      count: this.state.count + 1,
    });
  };

  render() {
    return (
      <View style={styles.container}>
        <TouchableOpacity style={styles.button} onPress={this.onPress}>
          <Text>Click me</Text>
        </TouchableOpacity>
        <View>
          <Text>You clicked {this.state.count} times</Text>
        </View>
      </View>
    );
  }
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  button: {
    alignItems: 'center',
    backgroundColor: '#DDDDDD',
    padding: 10,
    marginBottom: 10,
  },
});

export default App;
```
