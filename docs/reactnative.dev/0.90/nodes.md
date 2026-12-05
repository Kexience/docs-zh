---
source_url: https://reactnative.dev/docs/nodes
source_hash: sha256:7a0f8b054076340c0115f2d0cfe2d75e1b5381cdc48ce3ebaa892def7aefa13b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 通过 ref 获取的节点

React Native 应用会渲染一棵代表 UI 的原生视图树，这与 React DOM 在 Web 上的做法类似（即 DOM 树）。React Native 通过 [ref](https://react.dev/learn/manipulating-the-dom-with-refs) 提供对这棵树的命令式访问，所有原生组件都会返回 ref（包括由 [`View`](https://reactnative.dev/docs/next/view) 这类内置组件渲染出来的组件）。

React Native 提供 3 种节点：

- [元素（Elements）](https://reactnative.dev/docs/next/element-nodes)：元素节点代表原生视图树中的原生组件（类似 Web 上的 [Element](https://developer.mozilla.org/en-US/docs/Web/API/Element) 节点）。所有原生组件都通过 ref 提供它们。
- [文本（Text）](https://reactnative.dev/docs/next/text-nodes)：文本节点代表树上的原始文本内容（类似 Web 上的 [`Text`](https://developer.mozilla.org/en-US/docs/Web/API/Text) 节点）。它们无法通过 `refs` 直接访问，但可以通过元素 ref 上的 [`childNodes`](https://developer.mozilla.org/en-US/docs/Web/API/Node/childNodes) 之类的方法访问。
- [文档（Documents）](https://reactnative.dev/docs/next/document-nodes)：文档节点代表一整棵原生视图树（类似 Web 上的 [`Document`](https://developer.mozilla.org/en-US/docs/Web/API/Document) 节点）。与文本节点一样，它们只能通过其他节点访问，例如使用 [`ownerDocument`](https://developer.mozilla.org/en-US/docs/Web/API/Node/ownerDocument) 这类属性。

和 Web 上一样，这些节点可用于遍历已渲染的 UI 树、访问布局信息，或执行 `focus` 这类命令式操作。

:::info
**与 Web 不同的是，这些节点不允许修改**（例如：[`node.appendChild`](https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild)），因为树的内容完全由 React 渲染器管理。
:::
