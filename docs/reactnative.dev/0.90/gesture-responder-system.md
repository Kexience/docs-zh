---
source_url: https://reactnative.dev/docs/gesture-responder-system
source_hash: sha256:2bf9f237d015af8910efa0108c66845b47ee9397a9aac9bcc0f49ccd201c6932
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 手势响应系统

手势响应系统管理应用中手势的生命周期。一次触摸可能经历多个阶段，因为应用要判断用户的意图。例如，应用需要判断这次触摸是在滚动、在某个控件上滑动，还是点按。这甚至在一次触摸的过程中也会变化。同时还可能存在多个并发的触摸。

触摸响应系统让各个组件能够协商这些触摸交互，而无需了解其父组件或子组件的任何额外信息。

### 最佳实践

要让应用用起来舒服，每个操作都应具备以下特性：

- 反馈/高亮——告诉用户是哪个元素在处理触摸，以及松开手势后会发生什么
- 可取消性——执行操作时，用户应能在触摸过程中把手指拖开以中止操作

这些特性让用户使用应用时更放心，因为人们可以放心尝试、交互，而不必担心犯错。

### TouchableHighlight 与 Touchable\*

响应系统用起来可能很复杂。因此我们为那些应当“可点按”的东西提供了一个抽象的 `Touchable` 实现。它基于响应系统，让你能以声明式的方式配置点按交互。凡是 Web 上会用按钮或链接的地方，都可以用 `TouchableHighlight`。

## 响应者生命周期

视图只要实现正确的协商方法，就能成为触摸响应者。有两个方法用来询问视图是否想成为响应者：

- `View.props.onStartShouldSetResponder: evt => true,` - 这个视图想在触摸开始时成为响应者吗？
- `View.props.onMoveShouldSetResponder: evt => true,` - 当该 View 不是响应者时，每次触摸移动都会调用：这个视图想“认领”触摸响应权吗？

如果 View 返回 true 并尝试成为响应者，将发生以下情况之一：

- `View.props.onResponderGrant: evt => {}` - 该 View 现在开始响应触摸事件。此时应当高亮，并向用户展示正在发生的事情
- `View.props.onResponderReject: evt => {}` - 当前有其他东西是响应者，且不会释放

如果该视图正在响应，则会调用以下处理函数：

- `View.props.onResponderMove: evt => {}` - 用户正在移动手指
- `View.props.onResponderRelease: evt => {}` - 在触摸结束时触发，即 "touchUp"
- `View.props.onResponderTerminationRequest: evt => true` - 有其他东西想成为响应者。这个视图应该释放响应权吗？返回 true 表示允许释放
- `View.props.onResponderTerminate: evt => {}` - 响应权已从该 View 被拿走。可能是其他视图在调用 `onResponderTerminationRequest` 后拿走的，也可能是操作系统未询问就直接拿走的（在 iOS 上控制中心/通知中心就会这样）

`evt` 是一个合成的触摸事件，形式如下：

- `nativeEvent`
  - `changedTouches` - 自上一个事件以来所有发生变化的触摸事件数组
  - `identifier` - 该触摸的 ID
  - `locationX` - 触摸点相对于该元素的 X 位置
  - `locationY` - 触摸点相对于该元素的 Y 位置
  - `pageX` - 触摸点相对于根元素的 X 位置
  - `pageY` - 触摸点相对于根元素的 Y 位置
  - `target` - 接收该触摸事件的元素的节点 id
  - `timestamp` - 该触摸的时间标识，可用于计算速度
  - `touches` - 屏幕上当前所有触摸的数组

### Capture ShouldSet 处理函数

`onStartShouldSetResponder` 和 `onMoveShouldSetResponder` 以冒泡模式调用，最深的节点最先被调用。这意味着当多个 View 的 `*ShouldSetResponder` 处理函数都返回 true 时，最深的组件会成为响应者。这在大多数情况下是理想的，因为它能确保所有控件和按钮都可用。

不过，有时父级会希望确保自己成为响应者。这可以用捕获阶段来处理。在响应系统从最深的组件向上冒泡之前，会先执行捕获阶段，触发 `on*ShouldSetResponderCapture`。因此，如果父 View 想阻止子元素在触摸开始时成为响应者，它应提供一个返回 true 的 `onStartShouldSetResponderCapture` 处理函数。

- `View.props.onStartShouldSetResponderCapture: evt => true,`
- `View.props.onMoveShouldSetResponderCapture: evt => true,`

### PanResponder

若需要更高层的手势解析，请看 [PanResponder](./panresponder.md)。
