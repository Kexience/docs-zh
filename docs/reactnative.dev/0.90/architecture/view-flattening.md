---
source_url: https://reactnative.dev/architecture/view-flattening
source_hash: sha256:7a2895c6d146365ef47fb9c5b6d4eaee2091a1d54e09112caa2bde05919ead08
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 视图扁平化

:::caution

本文档介绍的是[新架构](./fabric-renderer.md)，它正在逐步推行中。

:::

#### 视图扁平化是 React Native 渲染器为避免布局树过深而采用的一项优化。

React API 通过组合的方式实现声明式与可复用，这为直观的开发提供了很好的模型。但在实现层面，这些特性会导致生成很深的 [React 元素树](https://reactnative.dev/architecture/architecture-glossary#react-element-tree-and-react-element)，其中绝大多数 React 元素节点只影响某个 View 的布局，而不在屏幕上渲染任何内容。我们把这类节点称为**“仅布局”**节点。

从概念上讲，React 元素树的每个节点与屏幕上的一个视图一一对应，因此渲染一棵由大量“仅布局”节点组成的深层 React 元素树会导致渲染性能不佳。

下面是一个受“仅布局”视图开销影响的常见用例。

设想你要渲染一张图片和一个由 `TitleComponent` 处理的标题，并把该组件作为子元素放进带有一些 margin 样式的 `ContainerComponent` 中。把组件拆解之后，React 代码看起来会是这样：

```jsx
function MyComponent() {
  return (
    <View>                          // ReactAppComponent
      <View style={{margin: 10}} /> // ContainerComponent
        <View style={{margin: 10}}> // TitleComponent
          <Image {...} />
          <Text {...}>This is a title</Text>
        </View>
      </View>
    </View>
  );
}
```

在渲染过程中，React Native 会生成下面这样的树：

![图一](https://reactnative.dev/docs/assets/Architecture/view-flattening/diagram-one.png)

注意视图 (2) 和 (3) 就是“仅布局”视图，因为它们虽然渲染到了屏幕上，但只是在子元素之上渲染了 `10 px` 的 `margin`。

为了提升这类 React 元素树的性能，渲染器实现了一套视图扁平化机制，把这类节点合并或扁平化，从而降低屏幕上所渲染的[宿主视图](https://reactnative.dev/architecture/architecture-glossary#host-view-tree-and-host-view)层级的深度。该算法会考虑 `margin`、`padding`、`backgroundColor`、`opacity` 等属性。

视图扁平化算法在设计上就集成在渲染器的 diff 阶段中，这意味着我们不会为优化这类视图的 React 元素树扁平化而额外消耗 CPU 周期。与核心的其他部分一样，视图扁平化算法用 C++ 实现，其收益在所有受支持的平台上默认共享。

在上面的例子中，视图 (2) 和 (3) 会在“diff 算法”中被扁平化，结果是它们的样式被合并进视图 (1)：

![图二](https://reactnative.dev/docs/assets/Architecture/view-flattening/diagram-two.png)

需要强调的是，这项优化让渲染器避免了创建和渲染两个宿主视图。从用户的角度看，屏幕上看不出任何变化。
