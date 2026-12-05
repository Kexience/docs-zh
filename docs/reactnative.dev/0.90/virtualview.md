---
source_url: https://reactnative.dev/docs/virtualview
source_hash: sha256:463ff38a74cec5d7626566eb85b7ad37dada718ee60b6d542874082fa8cbc13a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# VirtualView 🧪

:::important[实验性 🧪]

**此 API 是实验性的。** 实验性 API 可能包含 bug，并可能在 React Native 的未来版本中发生变化。请不要在生产环境中使用它们。

:::

`VirtualView` 是一个核心组件，行为与 [`View`](./view.md) 类似。

当它是 [`ScrollView`](./scrollview.md) 的后代时，它会获得额外的虚拟化能力，以便在被滚动视口遮挡时减少内存占用。

```tsx
<ScrollView>
  <VirtualView>
    <Text>Hello world!</Text>
  </VirtualView>
</ScrollView>
```

没有祖先 [`ScrollView`](./scrollview.md) 的 `VirtualView` 不具备任何虚拟化能力。

## 虚拟化

当 `VirtualView` 离开 [`ScrollView`](./scrollview.md) 的可见区域时，它会变为隐藏。隐藏时，`VirtualView` 会缓存它最近一次的布局，并可能卸载其子元素——这一过程称为虚拟化。

当 `VirtualView` 返回 [`ScrollView`](./scrollview.md) 的可见区域时，它会变为可见。可见时，其子元素**保证**已被渲染。这一保证是通过阻塞主线程渲染下一个将显露该 `VirtualView` 的帧来实现的，直到它的子元素能够被渲染为止。

![VirtualView 模式与阈值的示意图。](https://reactnative.dev/docs/assets/d_virtualview_modes.svg)

:::note
在未来的开发中，隐藏的 `VirtualView` 可能会改为在 [`<Activity mode="hidden">`](https://react.dev/reference/react/Activity) 中渲染其子元素，以在尽可能保留 state 的同时平衡内存开销。
:::

### 阻塞主线程

这是 React Native 功能集中首次出现渲染 React 组件可以阻塞主线程的情况。这是由[新架构](architecture/landing-page.md)带来的新能力！

阻塞主线程可以通过避免使用 [`FlatList`](./flatlist.md) 之类组件时偶尔出现的空白帧闪烁，提供更好的用户体验。它还可以通过使用主线程优先级（通常也运行在性能更高的核心上）来带来更好的性能。

然而，阻塞主线程也有代价。如果某个更新操作（例如挂载 `VirtualView` 的子元素）耗时过长，现在就可能掉帧。掉落超过几帧会让应用感觉迟滞、无响应，从而带来更差的用户体验。掉落太多帧可能导致操作系统显示一个表示应用无响应的模态框，甚至可能终止你的应用！

:::warning
DevTools 目前不支持调试主线程上的 JavaScript。这意味着如果你使用断点调试从 `onModeChange`（它在主线程上执行）调用的代码，你的调试器可能会卡住。

调试你 JavaScript 代码的所有其他部分应该可以正常工作。我们正在努力在把 `VirtualView` 发布到 React Native 稳定渠道之前弥补这一差距。
:::

### 预渲染

`VirtualView` 让你既能受益于主线程渲染，又能通过在需要之前提前渲染来减轻掉帧带来的缺点。这称为“预渲染”。

默认情况下，每个 `VirtualView` 在接近 [`ScrollView`](./scrollview.md) 的可见区域时会预渲染其子元素。此时，其子元素会在后台线程上以更低的优先级渲染（使用一个[过渡](https://react.dev/reference/react/startTransition)）。这确保主线程和 React 能以更高优先级处理其他关键的用户交互。

:::note
`VirtualView` 的预渲染逻辑目前不可配置。用于确定它的算法正在积极进行设计迭代，并可能在未来的版本中变化。
:::

## Props

### `children`

要在这个 `VirtualView` 内渲染的内容。

| 类型                     |
| ------------------------ |
| [React Node](./react-node.md) |

### `onModeChange`

当 `VirtualView` 改变其渲染子元素的方式时调用。

如果提供了回调，它可能会根据内部状态变化而从不同的线程和优先级被调用。这可以通过检查事件上的 `mode` 属性来辨别：

- 如果 `mode` 是 [`VirtualViewMode.Visible`](#virtualviewmode)，回调是从主线程以立即优先级调用的。
- 如果 `mode` 是 [`VirtualViewMode.Prerender`](#virtualviewmode) 或 [`VirtualViewMode.Hidden`](#virtualviewmode)，回调是从后台线程以过渡优先级调用的。

回调永远不会以相同的 `mode` 值连续调用。不过，对于事件顺序几乎没有保证。另外，如果子元素已成功预渲染，即使它变为可见，回调也可能永远不会以 [`VirtualViewMode.Visible`](#virtualviewmode) 被调用。

| 类型                                               |
| -------------------------------------------------- |
| `md ([ModeChangeEvent](#modechangeevent)) => void` |

### `nativeID`

一个标识符，用于从原生类中定位此视图。

| 类型   |
| ------ |
| string |

### `style`

| 类型                           |
| ------------------------------ |
| [View Style](./view-style-props.md) |

## 类型定义

### `ModeChangeEvent`

传给 [`onModeChange`](#onmodechange) 的参数。

| 类型   |
| ------ |
| object |

**属性：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| mode | [VirtualViewMode](#virtualviewmode) | `VirtualView` 的新模式。 |
| target | element | 发出此事件的 `VirtualView`。 |
| targetRect | [Rect](./rect.md) | `target` 相对于最近的祖先 `ScrollView` 的布局。 |
| thresholdRect | [Rect](./rect.md) | 触发此事件的阈值相对于最近的祖先 `ScrollView` 的布局。 |

:::note
例如，如果某个 `VirtualView` 进入 [`ScrollView`](./scrollview.md) 的可见区域……

- `mode` 会是 [`VirtualViewMode.Visible`](#virtualviewmode)
- `thresholdRect` 会描述最近祖先 [`ScrollView`](./scrollview.md) 的可见视口
- `targetRect` 会是 `target` 中与 `thresholdRect` 重叠的那部分布局（即它位于 [`ScrollView`](./scrollview.md) 的可见区域内）

:::

### `VirtualViewMode`

`VirtualView` 可能的模式。

| 名称      | 值    | 描述                             |
| --------- | ----- | -------------------------------- |
| Visible   | `0`   | 目标视图可见。                   |
| Prerender | `1`   | 目标视图隐藏，但可以预渲染。     |
| Hidden    | `2`   | 目标视图隐藏。                   |

## 静态方法

### `createHiddenVirtualView()`

```tsx
static createHiddenVirtualView(height: number): typeof VirtualView;
```

`VirtualView` 初始会将其子元素渲染为可见，即使它一开始就被祖先 [`ScrollView`](./scrollview.md) 遮挡。这是因为组件初始渲染时，祖先 [`ScrollView`](./scrollview.md) 是否存在——更不用说它的尺寸和滚动位置——都是未知的。

对于高级用例，`createHiddenVirtualView()` 会创建一个组件，它渲染一个初始隐藏的 `VirtualView`，并使用提供的估算布局。

```tsx
const HiddenVirtualView = createHiddenVirtualView(100);

<ScrollView>
  <HiddenVirtualView>
    <Text>Hello world!</Text>
  </HiddenVirtualView>
</ScrollView>;
```

**参数：**

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| height Required | number | 初始渲染的 `VirtualView` 的估算高度。 |
