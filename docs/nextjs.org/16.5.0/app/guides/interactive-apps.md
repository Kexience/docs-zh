---
source_url: https://nextjs.org/docs/app/guides/interactive-apps
source_hash: sha256:58a6ca9e01e91b32717f02c5eddd554e9b8cf93c36e72acd3b30bb5df60acb9a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 构建交互式应用

当用户交互需要服务器端工作时，结果不会立即可用。网络请求完成所需的时间未知，并且可能成功或失败。在等待期间，客户端应提供反馈并响应这些状态。否则，用户只能盯着过时的数据，还可能怀疑是否发生了什么。

本指南为一个名为 *Taskboard* 的任务管理应用添加响应式反馈。每一步处理一种不同类型的待处理工作，从流式渲染慢速读取，到在服务器响应前确认变更。

> **Good to know：**
>
> 本指南中的模式也能改善 [Core Web Vitals](https://web.dev/articles/vitals)。用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 进行流式渲染，可以让外壳先绘制、慢速读取稍后完成，从而降低 [FCP](https://web.dev/articles/fcp) 和 [LCP](https://web.dev/articles/lcp)。乐观 UI 和 transition 通过保持点击帧的快速来降低 [INP](https://web.dev/articles/inp)。预取下一个路由可以让目标页面上的 FCP、LCP 和 INP 近乎即时。这些模式有帮助，但它们不能替代常规的 INP 工作：减少发送的客户端 JavaScript，并避免交互期间出现阻塞式往返。

## 示例

这些模式按顺序构建：在加载边界之后流式渲染慢速数据、添加即时的优先级切换、构建一个带回调 prop 的可复用筛选器、在评论被确认之前就显示它们、在拖放时把卡片在列之间移动、在创建对话框中管理表单生命周期，并把待删除状态告知父组件。最后一步会缓存可复用的读取，让导航保持即时。

配套的 [Taskboard 演示](https://async-react-demo.labs.vercel.dev)（[源码](https://github.com/nextjs/async-react-demo)）让你可以看到本指南中每个模式的实际效果。

应用按功能组织。任务领域的所有内容（查询、服务器函数和组件）都位于 `features/task/` 下。共享的 UI 基础组件位于 `components/ui/`，而 `app/` 中的页面负责组合功能组件。本指南中出现的文件路径都遵循这一结构。

起点是一个服务器组件应用：它从数据库读取任务和评论，没有 [`<Suspense>`](./streaming.md) 边界，也没有缓存。客户端组件调用[服务器函数](../getting-started/mutating-data.md)来变更这些数据。每次变更之后，服务器函数会调用 [`refresh()`](../api-reference/functions/refresh.md)，让服务器用新数据重新渲染：

```ts title="features/task/task-actions.ts"
'use server'

import { refresh } from 'next/cache'
import { PRIORITY_CYCLE } from '@/lib/data'
import { getTaskById, updateTaskPriority } from '@/lib/db'

export async function cyclePriority(taskId: string) {
  const task = await getTaskById(taskId)
  if (!task) return null
  const newPriority = PRIORITY_CYCLE[task.priority]
  await updateTaskPriority(taskId, newPriority)
  refresh()
  return newPriority
}
```

### 第 1 步：用 Suspense 流式渲染慢速数据

任务详情页会读取任务及其评论。当两者都在页面组件顶部被 await 时，整个页面会阻塞，直到最慢的读取完成。

```tsx title="app/task/[id]/page.tsx"
import { getTask } from '@/features/task/task-queries'
import { TaskDetail } from '@/features/task/components/task-detail'
import { CommentSection } from '@/features/task/components/comment-section'

export default async function TaskPage({ params }) {
  const { id } = await params
  const task = await getTask(id)

  return (
    <div>
      <TaskDetail task={task} />
      <CommentSection taskId={id} />
    </div>
  )
}
```

在这个版本中，`getTask` 解析完成之前什么都不会渲染，而且评论的读取要等到它完成之后才开始。

把读取拆到不同的组件中，给每个组件传入一个 promise，并用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹它们。这样页面变为同步的，立即返回外壳，服务器则在各部分数据解析完成时把它们流式传输进来：

```tsx title="app/task/[id]/page.tsx"
import { Suspense } from 'react'
import {
  TaskDetail,
  TaskDetailSkeleton,
} from '@/features/task/components/task-detail'
import {
  CommentSection,
  CommentSectionSkeleton,
} from '@/features/task/components/comment-section'

export default function TaskPage({ params }) {
  return (
    <div>
      <Suspense fallback={<TaskDetailSkeleton />}>
        {params.then(({ id }) => (
          <>
            <TaskDetail id={id} />
            <Suspense fallback={<CommentSectionSkeleton />}>
              <CommentSection taskId={id} />
            </Suspense>
          </>
        ))}
      </Suspense>
    </div>
  )
}
```

每个区块组件各自 await 自己的数据：

```tsx title="features/task/components/task-detail.tsx"
export async function TaskDetail({ id }) {
  const task = await getTask(id)
  return <TaskHeader task={task} />
}
```

在 JSX 中内联调用 `params.then()` 可以让页面保持同步。外层的 `<Suspense>` 覆盖 params 的解析和任务详情的读取。一旦 `TaskDetail` 解析完成，React 就会揭示任务标题和嵌套的 `<Suspense>` 边界，后者在评论加载期间显示 `CommentSectionSkeleton`。

现在页面外壳立即绘制，任务标题在 `getTask` 解析完成时流式传输进来，评论区块则在 `getComments` 解析完成后随之出现。

关于流式渲染模式的更多内容，请参阅[流式渲染](./streaming.md)指南。

### 第 2 步：即时响应切换

每张任务卡片都有一个优先级指示器，点击时会在低、中、高之间循环。

该按钮渲染的是来自服务器的 `priority` prop。调用服务器函数会开始变更，但不会改变当前渲染中的这个 prop。

下面直接调用服务器函数：

```tsx title="features/task/components/task-card.tsx"
'use client'

import { cyclePriority } from '@/features/task/task-actions'

export function TaskCard({ id, priority }) {
  return (
    <button onClick={() => cyclePriority(id)} className={priorityDot[priority]}>
      {priority}
    </button>
  )
}
```

如果你点击这个圆点，服务器函数会运行，但按钮会继续渲染旧的 `priority` prop，直到下一次服务器渲染到达。

把直接调用替换为 [`useOptimistic`](https://react.dev/reference/react/useOptimistic) 和 [`useTransition`](https://react.dev/reference/react/useTransition)。`useOptimistic` 提供一个值来替代过时的 prop 进行渲染，而 `useTransition` 把服务器函数作为 transition 的一部分运行。这个乐观值会在这个 transition 处于待处理状态的整个期间生效：

```tsx title="features/task/components/task-card.tsx"
'use client'

import { useOptimistic, useTransition } from 'react'
import { cyclePriority } from '@/features/task/task-actions'
import { PRIORITY_CYCLE } from '@/lib/data'

export function TaskCard({ id, priority }) {
  const [optimisticPriority, setOptimisticPriority] = useOptimistic(priority)
  const [, startTransition] = useTransition()

  function handlePriority() {
    startTransition(async () => {
      setOptimisticPriority(PRIORITY_CYCLE[optimisticPriority])
      await cyclePriority(id)
    })
  }

  return (
    <button
      onClick={handlePriority}
      className={priorityDot[optimisticPriority]}
    >
      {optimisticPriority}
    </button>
  )
}
```

`setOptimisticPriority` 调用会在当前帧用循环中的下一个值更新 UI。读取 `optimisticPriority` 而不是 prop，意味着快速双击也能正确循环，而不会读到过时的闭包值。

当 transition 结束、新数据到达时，乐观值会回退为新的服务器渲染 prop。如果 `useTransition` 中的服务器函数抛出错误，该错误会被转发到最近的[错误边界](../api-reference/file-conventions/error.md)，无需手写 `try`/`catch`。

现在颜色会在鼠标抬起的那一刻改变。再次点击会循环到下一个值，而不会等待第一次变更完成。

### 第 3 步：带待处理反馈的筛选

看板有标签筛选按钮（Design、Frontend、Backend）。点击某个按钮会更新一个查询参数以筛选任务列表。

选中的筛选值来自 URL。调用 `router.push()` 会开始一次客户端导航，服务器会用新的搜索参数重新渲染看板。在这次导航完成之前，页面会继续渲染旧的 URL 状态。

下面直接调用 `router.push()`：

```tsx title="features/task/components/label-filter.tsx"
'use client'

import { useRouter, useSearchParams } from 'next/navigation'

export function LabelFilter() {
  const router = useRouter()
  const searchParams = useSearchParams()

  function handleFilter(value: string | null) {
    const params = new URLSearchParams(searchParams.toString())
    if (value) params.set('label', value)
    else params.delete('label')
    router.push(`/?${params.toString()}`)
  }

  // ...render chips with onClick={handleFilter}
}
```

在这个版本中，`router.push()` 会开始导航，但没有本地的待处理状态。按钮会继续渲染旧的 URL 值，看板也不会给出任何正在加载新的服务器渲染的迹象。

把筛选器拆成两个组件。`LabelFilter` 负责更新查询字符串，并把导航回调传给可复用的 `ChipGroup`，由后者处理所有待处理反馈：

```tsx title="features/task/components/label-filter.tsx"
'use client'

import { useRouter, useSearchParams } from 'next/navigation'
import { ChipGroup } from '@/components/ui/chip-group'

const labels = [
  { label: 'Design', value: 'design' },
  { label: 'Frontend', value: 'frontend' },
  { label: 'Backend', value: 'backend' },
]

export function LabelFilter() {
  const router = useRouter()
  const searchParams = useSearchParams()
  const current = searchParams.get('label') ?? null

  function filterAction(value: string | null) {
    const params = new URLSearchParams(searchParams.toString())
    if (value) {
      params.set('label', value)
    } else {
      params.delete('label')
    }
    router.push(`/?${params.toString()}`)
  }

  return (
    <ChipGroup items={labels} value={current} changeAction={filterAction} />
  )
}
```

`LabelFilter` 决定应用导航到哪里，自身不持有任何待处理状态。

#### 在内部处理待处理反馈

`ChipGroup` 接受一个 `changeAction` prop，并在自己的 `startTransition` 中调用它。它使用两个 `useOptimistic` hook：一个用于选中的按钮，另一个用于 `data-pending` 属性，祖先组件可以针对该属性设置样式：

```tsx title="components/ui/chip-group.tsx"
'use client'

import { startTransition, useOptimistic } from 'react'

export function ChipGroup({ items, value, changeAction }) {
  const [optimisticValue, setOptimisticValue] = useOptimistic(value)
  const [isPending, setIsPending] = useOptimistic(false)

  function handleClick(newValue) {
    startTransition(async () => {
      setOptimisticValue(newValue)
      setIsPending(true)
      await changeAction(newValue)
    })
  }

  return (
    <div className="flex gap-1.5" data-pending={isPending ? '' : undefined}>
      {items.map((item) => (
        <button
          key={item.value}
          onClick={() =>
            handleClick(item.value === optimisticValue ? null : item.value)
          }
          className={item.value === optimisticValue ? 'active' : ''}
        >
          {item.label}
        </button>
      ))}
    </div>
  )
}
```

消费方传入一个回调（`changeAction`），而设计组件在 transition 中运行它。按惯例，名为 `action` 或以 `Action` 结尾的 prop 表示这种行为。这种模式的说明请参阅 React 文档中的[从组件暴露 `action` prop](https://react.dev/reference/react/useTransition#exposing-action-props-from-components)。

`ChipGroup` 根元素上的 `data-pending` 属性让祖先组件无需任何协调即可通过 CSS 做出反应。首页的看板使用 `group-has-data-pending:opacity-50` 在 transition 运行期间变暗，而不必用骨架屏替换看板。因为 `ChipGroup` 渲染在 `group` 元素内部，任何祖先都可以使用该属性进行样式设置。

> **Good to know：**
>
> `group-has-data-pending:` 和 `has-data-pending:` 会编译为 CSS 的 [`:has()`](https://developer.mozilla.org/en-US/docs/Web/CSS/:has) 选择器，每当 `data-pending` 切换时浏览器都会在锚定的子树上重新求值。这里的开销很低，因为看板对每次筛选只切换它两次，而拖拽（第 5 步）会有意跳过它。当宽泛的 `:has()` 锚点在拖拽或滚动这类高频交互上切换时，请改用客户端状态，因为对大子树重复重新计算的开销会累积起来。

现在“Frontend”按钮会在当前帧高亮。看板在筛选后的数据加载期间变暗，随后用筛选后的任务更新。

### 第 4 步：带即时反馈地添加评论

任务详情页有一个评论区块。提交评论会在服务器上写入新数据，但服务器组件渲染的是已持久化的列表，因此在下次服务器渲染到达之前无法包含这条新评论。

下面这个评论表单用受控状态管理输入，并直接调用服务器函数：

```tsx title="features/task/components/comment-form.tsx"
'use client'

import { useState } from 'react'
import { addComment } from '@/features/task/task-actions'

export function CommentForm({ taskId }) {
  const [content, setContent] = useState('')

  async function handleSubmit() {
    if (!content.trim()) return
    await addComment(taskId, content)
    setContent('')
  }

  return (
    <div>
      <input
        value={content}
        onChange={(e) => setContent(e.target.value)}
        placeholder="Write a comment..."
      />
      <button onClick={handleSubmit}>Send</button>
    </div>
  )
}
```

在这个版本中，服务器函数会在提交时运行，但输入框会保持已填写的内容，列表也不会变化，直到服务器响应。

把评论列表拆成两部分。一个服务器组件渲染已持久化的评论，一个客户端组件只跟踪**待处理**的评论，使用 `useOptimistic([])` 并以空数组作为初始值。当 transition 完成、带着新数据的新渲染到达时，待处理列表会重置为空，真实评论会出现在服务器渲染的列表中：

```tsx title="features/task/components/optimistic-comments.tsx"
'use client'

import { useOptimistic, useRef } from 'react'
import { addComment } from '@/features/task/task-actions'
import { CommentCard } from './comment-card'

export function OptimisticComments({ taskId }) {
  const [pendingComments, setPendingComments] = useOptimistic([])
  const formRef = useRef(null)

  return (
    <>
      <form
        ref={formRef}
        action={async (formData) => {
          const content = formData.get('content')?.trim()
          if (!content) return
          formRef.current?.reset()

          const id = crypto.randomUUID()
          setPendingComments((current) => [
            {
              id,
              content,
              userName: 'You',
              createdAt: new Date().toISOString(),
            },
            ...current,
          ])

          await addComment(taskId, content)
        }}
      >
        <input name="content" placeholder="Write a comment..." required />
        <button type="submit">Send</button>
      </form>
      {pendingComments.map((comment) => (
        <CommentCard key={comment.id} comment={comment} pending />
      ))}
    </>
  )
}
```

提交时会发生三件事：

1. `formRef.current?.reset()` 通过直接操作 DOM 清空输入。在 transition 中，[`useState`](https://react.dev/reference/react/useState) 的 setter 会被推迟到 transition 完成时，但 `useOptimistic` 的 setter 和 `formRef.reset()` 这类直接的 DOM 调用会在当前帧生效。
2. `setPendingComments` 用客户端生成的 UUID 把新评论加入待处理列表。
3. 表单的 `action` 在 transition 中运行处理函数。

服务器组件在旁边渲染真实的列表：

```tsx title="features/task/components/comment-section.tsx"
import { getComments } from '@/features/task/task-queries'
import { CommentCard } from './comment-card'
import { OptimisticComments } from './optimistic-comments'

async function CommentSection({ taskId }) {
  const comments = await getComments(taskId)

  return (
    <div>
      <OptimisticComments taskId={taskId} />
      {comments.map((comment) => (
        <CommentCard key={comment.id} comment={comment} />
      ))}
    </div>
  )
}
```

现在输入框会在提交时清空，一张淡出的评论卡片会出现在列表顶部。当服务器确认后，淡出的卡片消失，真实评论在服务器渲染的列表中取代它的位置。

### 第 5 步：在列之间移动卡片

看板有三列：Todo、In Progress 和 Done。每列渲染来自服务器提供的 `tasks` prop 的任务。

放下卡片会启动一个写入新状态的服务器函数。`tasks` prop 要等到下一次服务器渲染到达才会改变，因此客户端需要一个临时的任务列表来表示待处理的移动。

下面在放下时直接调用服务器函数：

```tsx title="features/task/components/board.tsx"
'use client'

import { use } from 'react'
import { updateStatus } from '@/features/task/task-actions'

export function Board({ tasksPromise }) {
  const tasks = use(tasksPromise)

  function handleDrop(targetStatus, taskId) {
    updateStatus(taskId, targetStatus)
  }

  // ...render columns from tasks
}
```

该组件从父服务器组件接收一个 promise（参见第 1 步的 `<Suspense>` 边界），并用 [`use`](https://react.dev/reference/react/use) 解包它。在这个版本中，从“Todo”拖到“In Progress”的卡片会在服务器处理更新期间停留在原来的列，然后在响应到达后跳到新列。

用带 reducer 的 `useOptimistic` 在当前帧重新映射卡片的状态。reducer 接收完整的任务列表和一个描述哪张卡片移动到了哪里的动作：

```tsx title="features/task/components/board.tsx"
'use client'

import { startTransition, use, useOptimistic } from 'react'
import { toast } from 'sonner'
import { updateStatus } from '@/features/task/task-actions'

export function Board({ tasksPromise }) {
  const tasks = use(tasksPromise)
  const [optimisticTasks, moveTask] = useOptimistic(
    tasks,
    (currentTasks, action: { taskId: string; status: Status }) =>
      currentTasks.map((t) =>
        t.id === action.taskId ? { ...t, status: action.status } : t
      )
  )

  function handleDrop(targetStatus, taskId) {
    startTransition(async () => {
      moveTask({ taskId, status: targetStatus })
      const result = await updateStatus(taskId, targetStatus)
      if (!result.success) toast.error(result.error)
    })
  }

  return (
    <div className="grid grid-cols-3 gap-4">
      {columns.map((col) => (
        <Column
          key={col.status}
          tasks={optimisticTasks.filter((t) => t.status === col.status)}
          onDrop={(taskId) => handleDrop(col.status, taskId)}
        />
      ))}
    </div>
  )
}
```

reducer 遍历任务列表，更新被拖拽卡片的状态，其余保持不变。如果拖拽过程中到达了后台刷新（例如来自轮询或其他用户的变更），React 会用更新后的基础数据重新运行 reducer，让乐观移动叠加在最新数据之上。当任务已不存在时，服务器函数会返回错误结果，客户端会以 toast 显示。

这一步使用独立的 `startTransition` 而不是 `useTransition`，因为该 hook 的 `isPending` 会触发第 3 步中的看板变暗效果。乐观移动已经提供了视觉反馈，因此不需要额外的待处理指示器。如果服务器函数返回预期内的错误，卡片会回退。意外错误会被转发到最近的[错误边界](../getting-started/error-handling.md)。

现在把卡片从“Todo”拖到“In Progress”时，你松手的那一刻它就会落在目标列。

### 第 6 步：管理表单生命周期

看板有一个“New Task”按钮，会打开一个创建对话框。表单 action 在服务器上创建任务，然后刷新看板。

对话框在 action 待处理期间需要协调三部分客户端状态：提交按钮、字段值，以及对话框是否打开。[`useActionState`](https://react.dev/reference/react/useActionState) 可以处理这三者。

下面这个表单手动管理提交状态，并在 `onSubmit` 处理函数中调用服务器函数：

```tsx title="features/task/components/create-task-modal.tsx"
'use client'

import { useState } from 'react'
import { createTask } from '@/features/task/task-actions'

export function CreateTaskModal() {
  const [isOpen, setIsOpen] = useState(false)
  const [isSubmitting, setIsSubmitting] = useState(false)

  async function handleSubmit(e) {
    e.preventDefault()
    const formData = new FormData(e.currentTarget)
    const title = formData.get('title')
    if (!title.trim()) return

    setIsSubmitting(true)
    await createTask({ title /* ... */ })
    setIsSubmitting(false)
    setIsOpen(false)
  }

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <form onSubmit={handleSubmit}>
        <input name="title" placeholder="Task title..." required />
        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? 'Creating...' : 'Create Task'}
        </button>
      </form>
    </Dialog>
  )
}
```

在这个版本中，提交处理函数会运行，但有两个独立的 `useState` 调用管理待处理状态。对话框会在看板显示新任务之前关闭，因为 `setIsOpen(false)` 是在 transition 之外触发的。表单字段也会在多次提交之间保持其值，除非你自己跟踪一个重置键。

`useActionState` 处理了这三个关注点：用于按钮的 `isPending`、用于字段的基于 key 的重置，以及对对话框关闭的包裹：

```tsx title="features/task/components/create-task-modal.tsx"
'use client'

import { useActionState, startTransition, useState } from 'react'
import { createTask } from '@/features/task/task-actions'

export function CreateTaskModal() {
  const [isOpen, setIsOpen] = useState(false)

  const [{ key }, formAction, isPending] = useActionState(
    async (prev, formData) => {
      const title = String(formData.get('title'))
      if (!title.trim()) return prev

      await createTask({
        title,
        description: String(formData.get('description')),
        status: 'todo',
        priority: 'medium',
      })

      startTransition(() => setIsOpen(false))
      return { key: prev.key + 1 }
    },
    { key: 0 }
  )

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <form action={formAction}>
        <div key={key}>
          <input name="title" placeholder="Task title..." required />
          <input name="description" placeholder="Describe the task..." />
        </div>
        <button type="submit" disabled={isPending}>
          {isPending ? 'Creating...' : 'Create Task'}
        </button>
      </form>
    </Dialog>
  )
}
```

返回状态中的 `key` 控制表单重置。成功时 `key` 会递增，从而重新挂载 `<div key={key}>` 并重置其中的每个输入框。

`useActionState` 会把 action 作为 transition 运行，因此对话框会保持打开，`isPending` 在 `createTask` 运行期间保持为 `true`。`await` 之后的状态更新不会自动成为该 transition 的一部分，所以把 `setIsOpen(false)` 包在 `startTransition` 中，可以让关闭操作作为该 transition 的一部分运行。

有了这层包裹，React 会把对话框关闭与 `createTask` 内部 `refresh()` 触发的看板更新批处理在一起，于是新任务会在对话框关闭的那一刻出现。没有这层包裹，对话框会先关闭，而看板会晚一帧更新。

> **Good to know：**
>
> 这一限制在 React 文档中有说明：[React 不会把我的 `await` 之后的状态更新当作 transition](https://react.dev/reference/react/useTransition#react-doesnt-treat-my-state-update-after-await-as-a-transition)。在它被修复之前，把 `await` 之后的状态更新包在 `startTransition` 中是推荐的变通方式。

同样是在 `await` 之后的窗口，才适合放 toast 之类的副作用：

```tsx
await createTask({
  /* … */
})

startTransition(() => setIsOpen(false))
toast.success('Task created')
```

不影响渲染状态的副作用，例如分析、toast 和焦点变化，会在 `await` 解析之后运行。它们不需要 transition，因为它们不更新 React 状态。

现在按钮文字会在提交时变为“Creating...”，并变暗。当服务器响应后，字段清空、对话框关闭、新任务出现在看板上，toast 会确认该操作。

> **Good to know：**
>
> 配套应用还为模态框添加了状态、优先级、指派人和标签选择器。模式是相同的：用隐藏输入跟踪每个选择器的状态，并在成功时用 `key` 重置它们全部。

### 第 7 步：把待处理的删除告知父组件

每张评论卡片都有一个删除按钮，会在服务器上移除该评论，而评论会在下一次渲染之后从列表中消失。

从点击到那次渲染之间，卡片仍然显示旧数据。列表本身无法显示待处理的移除，所以这个信号必须来自按钮。

这一步复用了第 3 步的 `data-pending` CSS 钩子，但改用 `useOptimistic(false)` 而不是 `useTransition` 的 `isPending` 来驱动它。

下面直接调用服务器函数：

```tsx title="features/task/components/delete-button.tsx"
'use client'

import { Trash2 } from 'lucide-react'
import { deleteComment } from '@/features/task/task-actions'

export function DeleteButton({ commentId }) {
  return (
    <button
      onClick={() => deleteComment(commentId)}
      aria-label="Delete comment"
    >
      <Trash2 className="size-3" />
    </button>
  )
}
```

在这个版本中，评论会一直完全可见，直到下一次服务器渲染。

把 action 包裹在 `<form>` 中，用 `useOptimistic(false)` 跟踪待处理状态，并通过 `data-pending` 属性暴露它。把 action 作为 `deleteAction` prop 接收，让父评论卡片可以用 CSS 做出反应：

```tsx title="features/task/components/delete-button.tsx"
'use client'

import { useOptimistic } from 'react'
import { Trash2 } from 'lucide-react'

export function DeleteButton({
  deleteAction,
}: {
  deleteAction: () => void | Promise<void>
}) {
  const [isPending, setIsPending] = useOptimistic(false)

  return (
    <form
      action={async () => {
        setIsPending(true)
        await deleteAction()
      }}
    >
      <button
        type="submit"
        disabled={isPending}
        data-pending={isPending ? '' : undefined}
        aria-label="Delete comment"
      >
        <Trash2 className="size-3" />
      </button>
    </form>
  )
}
```

父评论卡片使用 Tailwind 的 `has-data-pending:` 变体，在任何后代设置 `data-pending` 属性时让自身淡出。按钮是唯一知道删除是否待处理的组件，因此把这个状态暴露为 CSS 属性，可以让任何祖先在不提升状态、也不逐层传递回调的情况下让自己变暗：

```tsx title="features/task/components/comment-card.tsx"
<div className="rounded-lg px-3 transition-all has-data-pending:opacity-30">
  {/* comment content */}
  {deleteAction && <DeleteButton deleteAction={deleteAction} />}
</div>
```

父服务器组件把服务器函数与评论 ID 绑定，这让 `DeleteButton` 保持可复用：

```tsx title="features/task/components/comment-section.tsx"
<CommentCard
  comment={comment}
  deleteAction={
    comment.userName === 'You'
      ? deleteComment.bind(null, comment.id)
      : undefined
  }
/>
```

现在卡片会在点击被记录的瞬间淡出到 30% 不透明度。当服务器确认并且下一次渲染到达时，卡片会从列表中卸载。

### 第 8 步：让重复导航变得即时

到目前为止的每个模式都只优化单次交互。在多次导航之间，相同的读取会重新运行，相同的 fallback 会再次绘制。[缓存](../getting-started/caching.md)这些可复用的读取，并用真实请求[预取](./prefetching.md)它们，可以在不把数据模型搬到浏览器的情况下弥合这个差距。

这一步使用 Next.js 16 引入的 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md)。第 1 步到第 7 步不依赖它。如果你没有使用 Cache Components，请参阅[不使用 Cache Components 的缓存](./caching-without-cache-components.md)。

在 `next.config.ts` 中启用它：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

启用 Cache Components 会在每一条路由上应用预渲染校验，而不只是这一步中的路由。如果某条路由在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 之外读取 `cookies()`、`headers()` 或 `searchParams` 等请求数据，现在会阻塞预渲染，需要按第 1 步的方式处理。要在现有应用中开启它，请参阅[迁移到 Cache Components](./migrating-to-cache-components.md)。

#### 缓存可复用的读取

对每个服务器端读取，都要问：它是否应该跨请求复用，以及每次写入能否精确地令其失效。任务是足够稳定的，可以缓存，而且有清晰的按 ID 标签：

```ts title="features/task/task-queries.ts"
import { cacheLife, cacheTag } from 'next/cache'
import { getTaskById } from '@/lib/db'

export async function getTask(id: string) {
  'use cache'
  cacheLife('hours')
  cacheTag('tasks', `task-${id}`)

  return getTaskById(id)
}
```

按 ID 的标签 `task-${id}` 给单个任务提供了一个独立的句柄。更宽泛的 `tasks` 标签覆盖整个列表。关于缓存作用域（`'use cache: private'`、`'use cache: remote'`）、缓存生命周期和标签模式，请参阅[缓存指南](../getting-started/caching.md)。

#### 在变更中使其失效

[`refresh()`](../api-reference/functions/refresh.md) 会重新运行动态工作，但会保留缓存条目。对每次写入涉及的标签，改用 [`updateTag`](../api-reference/functions/updateTag.md)：

```ts title="features/task/task-actions.ts"
'use server'

import { updateTag } from 'next/cache'
import { updateTaskStatus } from '@/lib/db'

export async function updateStatus(taskId: string, newStatus: Status) {
  const updated = await updateTaskStatus(taskId, newStatus)
  if (!updated) {
    return { success: false as const, error: 'Task no longer exists' }
  }

  updateTag('tasks')
  updateTag(`task-${taskId}`)
  return { success: true as const, status: newStatus }
}
```

每个服务器函数都遵循相同的形态：先执行写入，然后对发生变化的缓存读取调用 `updateTag`。动态读取没有可失效的标签，因此这类变更请使用 `refresh()`。

在这个演示中，评论线程保持动态，因为读者期望在打开的任务页面上当前讨论能立即更新。添加或删除评论会调用 `refresh()`，它会针对当前路由重新运行动态的评论读取，同时保留任务缓存。关于标签模式、基于时间的重新验证以及从路由处理器按需失效，请参阅[重新验证指南](../getting-started/revalidating.md)。

#### 用真实请求预取目标页面

在 [Partial Prefetching](./adopting-partial-prefetching.md)（Next.js 16.3 及更高版本）下，`<Link>` 会预取目标的 [App Shell](../glossary.md#app-shell)：即当前用户在各链接之间共享的路由输出。该外壳不包含 [URL 数据](../glossary.md#url-data)，因为 `params` 和 `searchParams` 是链接特定的。用 `prefetch={true}` 让该链接选择[按链接预取](./optimizing-prefetching.md)，以便在点击之前解析这些 URL 数据：

```tsx title="features/task/components/task-card.tsx"
<Link href={`/task/${id}`} prefetch={true}>
  {/* … */}
</Link>
```

当目标页面存在用户接下来很可能需要的、与 URL 相关的工作时，按链接预取最有价值。缓存的读取让预取的输出可以被复用，并能在[客户端缓存](../glossary.md#client-cache)中按标签失效；动态读取仍可在点击之前完成解析，但每次预取都可能做真实的服务器工作。在配套应用中，任务卡片在滚动进入视口时预取详情页，因此用户点击时它已经立即绘制好了。

## 后续步骤

本指南中的模式组合了少量基础能力：

| 情形                                                       | 使用方式                                                                                                                                                                                                                                                                    |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 慢速数据应流式传入而不阻塞页面                             | [`<Suspense>`](https://react.dev/reference/react/Suspense)                                                                                                                                                                                                                  |
| 异步工作运行时某个值应更新                                 | [`useOptimistic`](https://react.dev/reference/react/useOptimistic)                                                                                                                                                                                                          |
| 异步工作需要待处理状态、错误处理或协调一致的 UI 更新       | [`useTransition`](https://react.dev/reference/react/useTransition)                                                                                                                                                                                                          |
| 表单需要待处理、重置和结果状态                             | [`useActionState`](https://react.dev/reference/react/useActionState)                                                                                                                                                                                                        |
| 祖先组件应为别处发生的工作显示待处理状态                   | 用 CSS 设置样式的 [`data-pending`](https://react.dev/reference/react-dom/components/form#props) 属性                                                                                                                                                                       |
| 可复用的读取应跨请求存活，并在写入后保持最新               | [`'use cache'`](../api-reference/directives/use-cache.md) 配合 [`cacheTag`](../api-reference/functions/cacheTag.md)，由 [`updateTag`](../api-reference/functions/updateTag.md) 或 [`revalidateTag`](../api-reference/functions/revalidateTag.md) 重新验证 |
| 交互式应用各页面之间的导航应感觉即时                       | [`<Link>`](../api-reference/components/link.md) 配合 [Partial Prefetching](./adopting-partial-prefetching.md) 的预取，并对依赖 URL 数据的内容用 `prefetch={true}` 启用[按链接预取](./optimizing-prefetching.md)                                |

大多数模式会混合使用其中两个或更多的基础能力。挑选最适合你所要解决的约束的那一个。

相关指南：

- [客户端数据获取](./client-side-data-fetching.md)：用于直接从浏览器获取、从服务器组件提供初始数据以及客户端缓存协调
- [流式渲染](./streaming.md)：用于加载边界和 `<Suspense>` 模式
- [即时导航](./instant-navigation.md)：用于验证导航保持即时
- [View Transitions](./view-transitions.md)：用于为状态变化添加动画
- [单页应用](./single-page-applications.md#mutating-data-with-server-actions)：用于共享 reducer 的 `useOptimistic` 示例，让客户端和服务器端的列表更新保持同步

进一步了解本指南中使用的 API。

- [refresh](../api-reference/functions/refresh.md)：refresh 函数的 API 参考。
- [use cache](../api-reference/directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [cacheTag](../api-reference/functions/cacheTag.md)：了解如何使用 cacheTag 函数管理 Next.js 应用中的缓存失效。
- [updateTag](../api-reference/functions/updateTag.md)：updateTag 函数的 API 参考。
