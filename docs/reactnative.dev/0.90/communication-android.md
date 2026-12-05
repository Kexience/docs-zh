---
source_url: https://reactnative.dev/docs/communication-android
source_hash: sha256:6a98b206c8f2c008cc3d68a7cac33df4e0b605c9eddc279bcee0bba331566e66
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生与 React Native 之间的通信

在[与现有应用集成指南](./integration-with-existing-apps.md)和[原生 UI 组件指南](legacy/native-components-android.md)中，我们学习了如何把 React Native 嵌入原生组件中，以及反过来怎么做。当我们混合使用原生组件和 React Native 组件时，最终总会需要在这两个世界之间通信。其他指南中已经提到了一些实现方式。本文总结了可用的技术。

## 简介

React Native 受 React 启发，因此信息流的基本思路是相似的。React 中的数据流是单向的。我们维护一个组件层级，其中每个组件只依赖于其父组件和自身内部的 state。我们通过属性来实现这一点：数据以自顶向下的方式从父组件传给子组件。如果某个祖先组件依赖于其后代的 state，就应该向下传递一个回调，由后代用它来更新祖先。

同样的概念也适用于 React Native。只要我们的应用纯粹在框架内构建，就可以用属性和回调来驱动它。但是，当我们将 React Native 与原生组件混合使用时，就需要一些特定的跨语言机制，以便在它们之间传递信息。

## 属性

属性是跨组件通信最直接的方式。因此我们需要一种既能从原生向 React Native 传属性，又能从 React Native 向原生传属性的方式。

### 从原生向 React Native 传递属性

你可以通过在你的主 activity 中提供 `ReactActivityDelegate` 的自定义实现，把属性向下传给 React Native 应用。该实现应重写 `getLaunchOptions`，返回一个带有目标属性的 `Bundle`。

#### Java

```java
public class MainActivity extends ReactActivity {
  @Override
  protected ReactActivityDelegate createReactActivityDelegate() {
    return new ReactActivityDelegate(this, getMainComponentName()) {
      @Override
      protected Bundle getLaunchOptions() {
        Bundle initialProperties = new Bundle();
        ArrayList<String> imageList = new ArrayList<String>(Arrays.asList(
                "https://dummyimage.com/600x400/ffffff/000000.png",
                "https://dummyimage.com/600x400/000000/ffffff.png"
        ));
        initialProperties.putStringArrayList("images", imageList);
        return initialProperties;
      }
    };
  }
}
```

#### Kotlin

```kotlin
class MainActivity : ReactActivity() {
    override fun createReactActivityDelegate(): ReactActivityDelegate {
        return object : ReactActivityDelegate(this, mainComponentName) {
            override fun getLaunchOptions(): Bundle {
                val imageList = arrayListOf("https://dummyimage.com/600x400/ffffff/000000.png", "https://dummyimage.com/600x400/000000/ffffff.png")
                val initialProperties = Bundle().apply { putStringArrayList("images", imageList) }
                return initialProperties
            }
        }
    }
}
```

```tsx
import {View, Image} from 'react-native';

export default class ImageBrowserApp extends React.Component {
  renderImage(imgURI) {
    return <Image source={{uri: imgURI}} />;
  }
  render() {
    return <View>{this.props.images.map(this.renderImage)}</View>;
  }
}
```

`ReactRootView` 提供一个可读写属性 `appProperties`。设置 `appProperties` 之后，React Native 应用会用新的属性重新渲染。只有在更新后的新属性与之前的属性不同时才会执行更新。

#### Java

```java
Bundle updatedProps = mReactRootView.getAppProperties();
ArrayList<String> imageList = new ArrayList<String>(Arrays.asList(
        "https://dummyimage.com/600x400/ff0000/000000.png",
        "https://dummyimage.com/600x400/ffffff/ff0000.png"
));
updatedProps.putStringArrayList("images", imageList);

mReactRootView.setAppProperties(updatedProps);
```

#### Kotlin

```kotlin
var updatedProps: Bundle = reactRootView.getAppProperties()
var imageList = arrayListOf("https://dummyimage.com/600x400/ff0000/000000.png", "https://dummyimage.com/600x400/ffffff/ff0000.png")
```

随时更新属性都可以。但更新必须在主线程上执行。getter 可以在任意线程使用。

无法一次只更新少数几个属性。我们建议你改为把它构建到你自己的包装里。

:::info
目前，顶层 RN 组件的 JS 函数 `componentWillUpdateProps` 不会在 prop 更新后被调用。不过，你可以在 `componentDidMount` 函数中访问新的 props。
:::

### 从 React Native 向原生传递属性

暴露原生组件属性的问题在[这篇文章](legacy/native-components-android.md#3-expose-view-property-setters-using-reactprop-or-reactpropgroup-annotation)中有详细介绍。简而言之，要在 JavaScript 中体现的属性需要以一个用 `@ReactProp` 注解的 setter 方法暴露出来，然后在 React Native 中像使用普通 React Native 组件那样使用它们。

### 属性的局限

跨语言属性的主要缺点是它们不支持回调，而回调能让我们处理自底向上的数据绑定。想象你有一个小的 RN 视图，你希望在某个 JS 操作之后把它从原生父视图中移除。用 props 无法做到这一点，因为信息需要自底向上传递。

尽管我们有一种跨语言回调（[在此处介绍](legacy/native-modules-android.md#callbacks)），但这些回调并不总是我们需要的。主要问题是它们并不打算作为属性传递。相反，这种机制让我们能从 JS 触发一个原生操作，并在 JS 中处理该操作的结果。

## 其他跨语言交互方式（事件与原生模块）

如上一章所述，使用属性有一些限制。有时属性不足以驱动我们应用的逻辑，我们需要一个更灵活的解决方案。本章介绍 React Native 中可用的其他通信技术。它们既可用于内部通信（RN 中 JS 层与原生层之间），也可用于外部通信（RN 与你应用中“纯原生”部分之间）。

React Native 让你可以执行跨语言的函数调用。你可以从 JS 执行自定义原生代码，反之亦然。不幸的是，取决于我们所在的一侧，我们以不同的方式达到同样的目标。对于原生侧——我们使用事件机制来安排在 JS 中执行处理器函数，而对于 React Native 侧，我们直接调用原生模块导出的方法。

### 从原生调用 React Native 函数（事件）

事件在[这篇文章](legacy/native-components-android.md#events)中有详细介绍。请注意，使用事件无法对执行时间做出保证，因为事件是在单独的线程上处理的。

事件很强大，因为它们让我们无需持有 React Native 组件的引用就能改变它们。然而，使用它们时有一些可能陷入的陷阱：

- 由于事件可以从任何地方发送，它们可能给项目引入意大利面条式的依赖关系。
- 事件共享命名空间，这意味着你可能会遇到一些命名冲突。冲突不会被静态检测出来，这使得它们难以调试。
- 如果你使用同一个 React Native 组件的多个实例，并希望从事件的角度区分它们，你很可能需要引入标识符，并把它们随事件一起传递（你可以使用原生视图的 `reactTag` 作为标识符）。

### 从 React Native 调用原生函数（原生模块）

原生模块是可在 JS 中使用的 Java/Kotlin 类。通常每个 JS 桥会为每个模块创建一个实例。它们可以向 React Native 导出任意函数和常量。[这篇文章](legacy/native-modules-android.md)已详细介绍过它们。

:::warning
所有原生模块共享同一个命名空间。创建新模块时要注意命名冲突。
:::
