---
source_url: https://zed.dev/docs/development/glossary
source_hash: sha256:dc9cff6f4a8c4afe21eae5dc4a3249fcde4947635c8bc316566cbd6bd268e266
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# Zed 开发：术语表

本页定义 Zed 代码库中使用的术语和结构。

它是一份尽力整理的清单，仍在完善中。

<!--
TBD: Glossary Improvement

Questions:

- Can we generate this list from doc comments throughout zed?
- We should have a section that shows the various UI parts and their names. (Can't do that in the channel.)
-->

## 命名约定

这些是代码库中常见的命名模式。`Name` 是任意类型名的占位符，
例如 `AnyElement` 或 `LspStore`。

- `AnyName`：_name_ 的类型擦除版本。可以想成 `Box<dyn NameTrait>`。
- `NameStore`：一个包装类型，对操作是在本地运行还是在远程运行做抽象。

## GPUI

### 状态管理

- `App`：持有完整应用状态（包括所有实体）的单例。`App` 不是 `Send`，因此它只存在于创建它的线程上（通常是主线程/UI 线程）。如果你看到 `&mut App`，说明你在 UI 线程上。
- `Context`：对 `App` 的包装，针对特定 `Entity` 有专门行为。你可以把它想成 `(&mut App, Entity<V>)`。例如，`App::spawn` 接受 `AsyncFnOnce(AsyncApp) -> Ret`，而 `Context::spawn` 接受 `AsyncFnOnce(WeakEntity<V>, AsyncApp) -> Ret`。
- `AsyncApp`：供异步上下文使用的 `App` 拥有版本。它仍然不是 `Send`，因此仍在主线程上运行，并且如果 `App` 已经终止，操作可能失败。
  `AsyncApp` 之所以存在，是因为 `App` 通常以 `&mut App` 形式访问，而这种引用很难跨越异步边界持有。
- `AppContext`：一个对 `App`、`AsyncApp`、`Context` 及其测试变体做抽象的特征（trait）。
- `Task`：在后台或前台执行器上运行（或已安排运行）的 future。与普通 future 不同，任务不需要 `.await` 就能开始。但你仍需要 await 它们才能读取结果。
- `Executor`：用于生成在前台或后台线程上运行的任务。请尽量把任务放到后台线程上运行。
  - `BackgroundExecutor`：运行 `Task` 的线程池。
  - `ForegroundExecutor`：运行 `Task` 的主线程。
- `Entity`：对由 gpui 管理的结构体的强类型引用。实际上是指向 `App::EntityMap` 的指针/映射键。
- `WeakEntity`：对可能已不存在的 `Entity` 的运行时检查引用。类似于 [`std::rc::Weak`](https://doc.rust-lang.org/std/rc/struct.Weak.html)。
- `Global`：只有一个值的单例类型，该值存储在 `App` 中。
- `Event`：一种可由 `Entity` 发送给订阅者的数据类型。
- `Action`：代表用户键盘输入、可被监听者处理的事件
  示例：<code class="hljs">file finder: toggle</code>
- `Observing`：对实体已变更的通知做出反应。
- `Subscription`：用于对应用状态变化做出反应的事件处理器。
  1. 处理发出的事件
  2. 观察实体的 `{new,release,on notify}`

### UI

- `View`：一种 `Entity`，可以通过其 `Render` 实现产生一个 `Element`。
- `Element`：一种可以布局并绘制到屏幕上的类型。
- `element expression`：构建元素树的表达式，例如：

```rust
h_flex()
    .id(text[i])
    .relative()
    .when(selected, |this| {
        this.child(
            div()
                .h_4()
                .absolute()
                etc etc
```

- `Component`：一种构建器，渲染时会变成 `Element`。
- `Dispatch tree`：待补充
- `Focus`：最先处理按键的位置
- `Focus tree`：从当前拥有焦点的位置到 UI 根节点的路径。例如 <img> 待补充

## Zed UI

- `Window`：代表你的桌面环境中一个 Zed 窗口的结构体（见下图）。你可以打开多个窗口。这主要用于在渲染时传递。
- `Modal`：浮在其余 UI 之上的 UI 元素
- `Picker`：代表浮在 UI 之上（Modal）的项目列表的结构体。你可以选中并确认某个项目。选中或确认时发生什么由该 picker 的 delegate 决定。（下图中的"Modal"就是一个 picker。）
- `PickerDelegate`：用于为 `Picker` 定制行为的特征（trait）。`Picker` 把 `PickerDelegate` 存在 delegate 字段中。
- `Center`：zed 窗口的中部，center 被拆分为多个 `Pane`。在代码库中它是 `Workspace` 结构体上的一个字段。（见下图）。
- `Pane`：`Center` 中可放置项目（例如编辑器、多重缓冲区或终端）的区域（见下图）。
- `Panel`：实现了 `Panel` 特征的 `Entity`。面板可以放进 `Dock`。下图中：`ProjectPanel` 在左侧停靠区，`DebugPanel` 在底部停靠区，`AgentPanel` 在右侧停靠区。`Editor` 不实现 `Panel`。
- `Dock`：类似 `Pane` 的 UI 元素，可以打开和隐藏。最多可同时打开三个停靠区：左侧、右侧和底部。一个停靠区包含一个或多个 `Panel`，而不是 `Pane`。

<img width="1921" height="auto" alt="Screenshot for the Pane and Dock features" src="https://github.com/user-attachments/assets/2cb1170e-2850-450d-89bb-73622b5d07b2" />

- `Project`：一个或多个 `Worktree`
- `Worktree`：表示本地或远程文件。

<img width="552" height="auto" alt="Screenshot for the Worktree feature" src="https://github.com/user-attachments/assets/da5c58e4-b02e-4038-9736-27e3509fdbfa" />

- [多重缓冲区](../multibuffers.md)：一组编辑器，多重缓冲区允许同时编辑多个文件。当 Zed 中某个操作返回多个位置时（例如*搜索*或*跳转到定义*），会打开一个多重缓冲区。见下图中的项目搜索。

<img width="800" height="auto" alt="Screenshot for the MultiBuffer feature" src="https://github.com/user-attachments/assets/d59dcecd-8ab6-4172-8fb6-b1fc3c3eaf9d" />

## 编辑器

- `Editor`：文本编辑器类型。Zed 中大多数可编辑界面都是 `Editor`，包括单行输入框。上图中每个窗格都包含一个或多个 `Editor` 实例。
- `Workspace`：窗口的根
- `Entry`：一个文件、目录、待定目录或未加载目录。
- `Buffer`：某个"文件"的内存表示，连同语法树、git 状态和诊断等相关数据。
- `pending selection`：你已经按下鼠标并在拖拽，但还没有松开。

## 协作

- `Collab session`：多个用户在一个共享的 `Project` 中工作
- `Upstream client`：共享了自己工作区的 zed 客户端
- `Downstream client`：加入共享工作区的 zed 客户端

## 调试器

- `DapStore`：管理调试器会话的实体
- `debugger::Session`：管理调试会话生命周期以及与 DAP 通信的实体。
- `BreakpointStore`：管理本地和远程 Zed 实例中断点状态的实体
- `DebugSession`：管理调试会话的 UI 和运行状态
- `RunningState`：直接管理调试会话的所有视图

- `VariableList`：调试会话的变量与监视列表视图
- `Console`：待补充
- `Terminal`：待补充
- `BreakpointList`：待补充
