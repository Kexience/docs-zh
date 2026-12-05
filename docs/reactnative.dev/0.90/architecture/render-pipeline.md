---
source_url: https://reactnative.dev/architecture/render-pipeline
source_hash: sha256:186fd2e2e9433e940fd6cb275a216049626b41259b12c0890b048c8fe70b0f5b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 渲染、提交与挂载

:::caution

本文档介绍的是[新架构](./fabric-renderer.md)，它正在逐步推行中。

:::

React Native 渲染器要通过一系列工作，把 React 逻辑渲染到[宿主平台](https://reactnative.dev/architecture/architecture-glossary#host-platform)上。这一系列工作称为渲染流水线，无论是初始渲染还是对 UI 状态的更新都会经历它。本文介绍渲染流水线，以及它在这些场景中的差异。

渲染流水线大体可以分为三个阶段：

1. **渲染（Render）：** React 执行产品逻辑，在 JavaScript 中创建一棵 [React 元素树](https://reactnative.dev/architecture/architecture-glossary#react-element-tree-and-react-element)。渲染器据此在 C++ 中创建一棵 [React 影子树](https://reactnative.dev/architecture/architecture-glossary#react-shadow-tree-and-react-shadow-node)。
2. **提交（Commit）：** React 影子树完整创建后，渲染器触发一次提交。这一步把 React 元素树与新建的 React 影子树**提升**为即将挂载的“下一棵树”。它同时安排计算布局信息。
3. **挂载（Mount）：** React 影子树（此时已带有布局计算的结果）被转换成[宿主视图树](https://reactnative.dev/architecture/architecture-glossary#host-view-tree-and-host-view)。

> 渲染流水线的各个阶段可能发生在不同线程上。详见[线程模型](./threading-model.md)文档。

![React Native 渲染器的数据流](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/data-flow.jpg)

## 初始渲染

设想你想渲染下面这段内容：

```jsx
function MyComponent() {
  return (
    <View>
      <Text>Hello, World</Text>
    </View>
  );
}

// <MyComponent />
```

在上面的例子中，`<MyComponent />` 是一个 [React 元素](https://reactnative.dev/architecture/architecture-glossary#react-element-tree-and-react-element)。React 通过反复调用这个 *React 元素*（如果是以 JavaScript 类实现的，则调用它的 `render` 方法），把它递归归约为终态的 [React 宿主组件](https://reactnative.dev/architecture/architecture-glossary#react-host-components-or-host-components)，直到每个 *React 元素*都无法再归约。此时你就得到了一棵由 [React 宿主组件](https://reactnative.dev/architecture/architecture-glossary#react-host-components-or-host-components)组成的 *React 元素树*。

### 阶段 1：渲染

![阶段一：渲染](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-one-render.png)

在元素归约的过程中，随着每个 *React 元素*被调用，渲染器也会同步创建一个 [React 影子节点](https://reactnative.dev/architecture/architecture-glossary#react-shadow-tree-and-react-shadow-node)。这只会发生在 *React 宿主组件*上，而不会发生在 [React 组合组件](https://reactnative.dev/architecture/architecture-glossary#react-composite-components)上。在上面的例子中，`<View>` 会创建 `ViewShadowNode` 对象，而
`<Text>` 会创建 `TextShadowNode` 对象。值得注意的是，永远不会有一个直接代表 `<MyComponent>` 的 *React 影子节点*。

每当 React 在两个 *React 元素节点*之间建立父子关系，渲染器就会在对应的 *React 影子节点*之间建立同样的关系。*React 影子树*就是这样组装起来的。

**补充细节**

- 这些操作（创建 *React 影子节点*、在两个 *React 影子节点*之间建立父子关系）都是同步且线程安全的操作，从 React（JavaScript）进入渲染器（C++）执行，通常发生在 JavaScript 线程上。
- *React 元素树*（及其构成的 *React 元素节点*）不会永久存在。它是一种由 React 中的“fiber”实体化的临时表示。每个代表宿主组件的“fiber”都保存着一个指向 *React 影子节点*的 C++ 指针，这是借助 JSI 实现的。[在这份文档中进一步了解“fiber”。](https://github.com/acdlite/react-fiber-architecture#what-is-a-fiber)
- *React 影子树*是不可变的。为了更新任何 *React 影子节点*，渲染器会创建一棵新的 *React 影子树*。不过渲染器提供了克隆操作，让状态更新更高效（详见[ React 状态更新](./render-pipeline.md#react-state-updates)）。

在上面的例子中，渲染阶段的结果是这样的：

![步骤一](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-1.png)

*React 影子树*完成后，渲染器触发对 *React 元素树*的提交。

### 阶段 2：提交

![阶段二：提交](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-two-commit.png)

提交阶段包含两个操作：*布局计算*与*树提升*。

- **布局计算：** 这个操作计算每个 *React 影子节点*的位置与尺寸。在 React Native 中，这会调用 Yoga 来计算每个 *React 影子节点*的布局。实际计算需要每个 *React 影子节点*的样式，这些样式来源于 JavaScript 中的 *React 元素*；还需要 *React 影子树*根部的布局约束，它决定了最终节点可占用的空间大小。

![步骤二](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-2.png)

- **树提升（新树 → 下一棵树）：** 这个操作把新的 *React 影子树*提升为待挂载的“下一棵树”。这次提升表明新的 *React 影子树*已具备挂载所需的全部信息，并代表 *React 元素树*的最新状态。“下一棵树”会在 UI 线程的下一个“tick”挂载。

**补充细节**

- 这些操作在后台线程上异步执行。
- 大部分布局计算完全在 C++ 中执行。不过某些组件的布局计算依赖*宿主平台*（例如 `Text`、`TextInput` 等）。文本的尺寸与位置是每个*宿主平台*特有的，需要在*宿主平台*层计算。为此，Yoga 会调用一个由*宿主平台*定义的函数来计算该组件的布局。

### 阶段 3：挂载

![阶段三：挂载](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-three-mount.png)

挂载阶段把 *React 影子树*（此时已包含布局计算的数据）转换成屏幕上渲染出像素的*宿主视图树*。提醒一下，*React 元素树*看起来是这样：

```jsx
<View>
  <Text>Hello, World</Text>
</View>
```

在较高层面上，React Native 渲染器会为每个 *React 影子节点*创建对应的[宿主视图](https://reactnative.dev/architecture/architecture-glossary#host-view-tree-and-host-view)并挂载到屏幕上。在上面的例子中，渲染器为 `<View>` 创建一个 `android.view.ViewGroup` 实例，为 `<Text>` 创建一个 `android.widget.TextView` 实例，并填入 "Hello World"。iOS 上类似，会创建一个 `UIView`，并通过调用 `NSLayoutManager` 填入文本。随后每个宿主视图会被配置为使用其 React 影子节点上的 props，并用计算出的布局信息配置尺寸与位置。

![步骤二](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-3.png)

更详细地说，挂载阶段包含以下三步：

- **树 diff：** 这一步完全在 C++ 中计算“上一次渲染的树”与“下一棵树”之间的差异。结果是一系列要在宿主视图上执行的原子变更操作（例如 `createView`、`updateView`、`removeView`、`deleteView` 等）。这一步也是 React 影子树被扁平化的地方，以避免创建不必要的宿主视图。关于这个算法见[视图扁平化](./view-flattening.md)。
- **树提升（下一棵树 → 已渲染树）**：这一步以原子方式把“下一棵树”提升为“上一次渲染的树”，好让下一次挂载阶段与正确的树做 diff。
- **视图挂载**：这一步把原子变更操作应用到对应的宿主视图上。该步骤在 *宿主平台*的 UI 线程上执行。

**补充细节**

- 这些操作在 UI 线程上同步执行。如果提交阶段在后台线程执行，挂载阶段会被安排到 UI 线程的下一个“tick”。反之，如果提交阶段在 UI 线程执行，挂载阶段会在同一线程上同步执行。
- 挂载阶段的调度、实现与执行高度依赖 *宿主平台*。例如，目前挂载层的渲染器架构在 Android 与 iOS 上就不同。
- 在初始渲染期间，“上一次渲染的树”是空的。因此树 diff 得到的结果，是一组仅包含创建视图、设置 props 以及把视图互相添加的变更操作。在处理 [React 状态更新](#react-state-updates)时，树 diff 对性能的重要性会更高。
- 在目前的生产测试中，一棵 *React 影子树*通常包含约 600–1000 个 *React 影子节点*（视图扁平化之前），扁平化之后会缩减到约 200 个节点。在 iPad 或桌面应用上，这个数量可能增加到 10 倍。

## React 状态更新

我们来看看当一棵 *React 元素树*的状态被更新时，渲染流水线各个阶段的情况。假设你在初始渲染中渲染了下面这个组件：

```jsx
function MyComponent() {
  return (
    <View>
      <View
        style={{backgroundColor: 'red', height: 20, width: 20}}
      />
      <View
        style={{backgroundColor: 'blue', height: 20, width: 20}}
      />
    </View>
  );
}
```

按照[初始渲染](#initial-render)一节的描述，你会预期创建出下面这样的树：

![渲染流水线 4](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-4.png)

注意**节点 3** 映射到一个**红色背景**的宿主视图，而**节点 4** 映射到一个**蓝色背景**的宿主视图。假设由于 JavaScript 产品逻辑中的某次状态更新，第一个嵌套 `<View>` 的背景从 `'red'` 变成 `'yellow'`。新的 *React 元素树*可能看起来是这样：

```jsx
<View>
  <View
    style={{backgroundColor: 'yellow', height: 20, width: 20}}
  />
  <View
    style={{backgroundColor: 'blue', height: 20, width: 20}}
  />
</View>
```

**React Native 是如何处理这次更新的？**

发生状态更新时，渲染器需要在概念上更新 *React 元素树*，以更新已经挂载的宿主视图。但为了保持线程安全，*React 元素树*与 *React 影子树*都必须不可变。这意味着 React 不能就地修改当前的 *React 元素树*与 *React 影子树*，而要分别为每棵树创建一份包含新 props、样式和子元素的新副本。

我们来看看状态更新期间渲染流水线的各个阶段。

### 阶段 1：渲染

![阶段一：渲染](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-one-render.png)

当 React 创建一棵包含新状态的 *React 元素树*时，它必须克隆每一个受这次变更影响的 *React 元素*与 *React 影子节点*。克隆之后，新的 *React 影子树*会被提交。

React Native 渲染器利用结构共享（structural sharing）把不可变性的开销降到最低。当某个 *React 元素*被克隆以包含新状态时，从它到根路径上的每个 *React 元素*都会被克隆。**React 只在某个 React 元素需要更新其 props、样式或子元素时才会克隆它。** 任何未被这次状态更新改变的 *React 元素*都由新旧两棵树共享。

在上面的例子中，React 通过以下操作创建新树：

1. CloneNode(**节点 3**, `{backgroundColor: 'yellow'}`) → **节点 3'**
2. CloneNode(**节点 2**) → **节点 2'**
3. AppendChild(**节点 2'**, **节点 3'**)
4. AppendChild(**节点 2'**, **节点 4**)
5. CloneNode(**节点 1**) → **节点 1'**
6. AppendChild(**节点 1'**, **节点 2'**)

这些操作之后，**节点 1'** 代表新 *React 元素树*的根。我们把“上一次渲染的树”记为 **T**，“新树”记为 **T'**：

![渲染流水线 5](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-5.png)

注意 **T** 和 **T'** 都共享**节点 4**。结构共享能提升性能并减少内存占用。

### 阶段 2：提交

![阶段二：提交](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-two-commit.png)

React 创建好新的 *React 元素树*与 *React 影子树*之后，必须提交它们。

- **布局计算：** 与[初始渲染](#initial-render)期间的布局计算类似。一个重要区别是，布局计算可能导致共享的 *React 影子节点*被克隆。原因是，如果某个共享 *React 影子节点*的父节点发生了布局变化，该共享 *React 影子节点*的布局也可能随之变化。
- **树提升（新树 → 下一棵树）：** 与[初始渲染](#initial-render)期间的树提升类似。

### 阶段 3：挂载

![阶段三：挂载](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-three-mount.png)

- **树提升（下一棵树 → 已渲染树）**：这一步以原子方式把“下一棵树”提升为“上一次渲染的树”，好让下一次挂载阶段与正确的树做 diff。
- **树 diff：** 这一步计算“上一次渲染的树”（**T**）与“下一棵树”（**T'**）之间的差异。结果是一系列要在 *宿主视图*上执行的原子变更操作。
  - 在上面的例子中，这些操作是：`UpdateView(**节点 3**, {backgroundColor: 'yellow'})`
  - 对任何当前已挂载的树与任何新树都可以计算 diff。渲染器可以跳过某些中间的树版本。
- **视图挂载**：这一步把原子变更操作应用到对应的 *宿主视图*上。在上面的例子中，只有 **视图 3** 的 `backgroundColor` 会被更新（改为黄色）。

![渲染流水线 6](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/render-pipeline-6.png)

## React Native 渲染器的状态更新

对于 *影子树* 中的大部分信息，React 是唯一的所有者和唯一的事实来源。所有数据都源自 React，数据是单向流动的。

不过有一个例外也是重要机制：C++ 中的组件可以持有不直接暴露给 JavaScript 的状态，此时 JavaScript 不是事实来源。C++ 与*宿主平台*掌控这类 *C++ 状态*。一般而言，只有你在开发需要 *C++ 状态*的复杂*宿主组件*时才与此相关。绝大多数*宿主组件*都不需要这个能力。

例如，`ScrollView` 就利用这套机制让渲染器知道当前偏移量。这个更新由*宿主平台*触发，具体来自代表 `ScrollView` 组件的宿主视图。偏移量的信息会用在类似 [measure](https://reactnative.dev/docs/legacy/direct-manipulation#measurecallback) 的 API 中。由于这个更新源自宿主平台，且不影响 React 元素树，这类状态数据便由 *C++ 状态*保存。

从概念上讲，*C++ 状态*更新与上面介绍的 [React 状态更新](./render-pipeline.md#react-state-updates)类似。
但有两个重要区别：

1. 它们跳过“渲染阶段”，因为 React 不参与其中。
2. 更新可以源自并发生在任意线程上，包括主线程。

### 阶段 2：提交

![阶段二：提交](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-two-commit.png)

执行 *C++ 状态*更新时，一段代码会请求更新某个 `ShadowNode`（**N**），把 *C++ 状态*设为值 **S**。React Native 渲染器会反复尝试获取 **N** 的最新已提交版本，用新状态 **S** 克隆它，并把 **N'** 提交到树上。如果在此期间 React 或另一个 *C++ 状态*更新已经执行了提交，这次 *C++ 状态*提交就会失败，渲染器会重试很多次，直到某次提交成功。这避免了事实来源冲突和竞争。

### 阶段 3：挂载

![阶段三：挂载](https://reactnative.dev/docs/assets/Architecture/renderer-pipeline/phase-three-mount.png)

*挂载阶段*与 [React 状态更新的挂载阶段](#react-state-updates)几乎完全相同。渲染器仍然需要重新计算布局、执行树 diff 等等。细节见上面的小节。
