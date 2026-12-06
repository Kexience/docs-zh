---
source_url: https://nextjs.org/docs/app/guides/view-transitions
source_hash: sha256:3f1101ccb873399ab23c48f58df86b13e94fdb016a3fe5c2747c8729f52384e8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 设计视图过渡

在 Web 应用中，路由变化会一次性替换整个页面。一组元素消失，另一组出现，两者之间没有任何视觉关联。用户点选一张照片缩略图，在另一个页面上查看它的详情。它们其实是同一张图，但屏幕上没有任何东西传达这一点。

需要这类过渡的应用通常依赖复杂的动画库：它们管理挂载/卸载生命周期、跨路由跟踪元素位置、手动协调时序，以此实现元素进入、退出以及在状态之间移动的动画。

React 的 `<ViewTransition>` 组件与浏览器的 [View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) 集成，以声明式的方式处理这些工作。你只需为应当保持连续的元素命名，浏览器就会在它们的新旧位置之间做动画。

本指南介绍四种覆盖最常见场景的模式：共享元素形变、加载状态动画、方向性导航，以及在同一路由内对内容做交叉淡入淡出。

## 借助 agent 添加视图过渡

[`vercel-react-view-transitions`](https://skills.sh/vercel-labs/agent-skills/vercel-react-view-transitions) 技能会把本指南中的模式教给编码 agent，同时还会教它把这些模式应用到现有应用时所需的 CSS 配方和排查方法。

安装该技能：

```bash title="Terminal"
npx skills add vercel-labs/agent-skills --skill vercel-react-view-transitions
```

然后用类似下面的提示词交给 agent：

使用 vercel-react-view-transitions 技能为这个应用添加视图过渡。

也可以针对具体的过渡提出请求，例如：

- 把缩略图形变为主视觉大图
- 在路由之间做前进与后退的滑动
- 在同一路由内对内容做交叉淡入淡出

如果想自己动手应用这些模式，请按下面的逐步讲解操作。

## 示例

作为示例，我们来构建一个名为 *Frames* 的摄影图库。

我们会先把缩略图形变为主视觉大图（共享元素），然后把加载骨架动画为真实内容（Suspense 显示），再为前进和后退导航添加方向性滑动（路由过渡），最后用交叉淡入淡出在摄影师标签页之间切换（同路由过渡）。

你可以在下面找到本示例用到的资源：

- [演示](https://react-view-transitions-demo.labs.vercel.dev)
- [代码](https://github.com/nextjs/react-view-transitions-demo)

视图过渡在 App Router 中无需配置即可使用。React 19.3 包含本指南使用的 `<ViewTransition>` 组件和 `addTransitionType` API。

> **Note:**
>
> React 的集成使用了较新的 View Transitions API 特性（过渡类型和 `view-transition-class`），这些特性在 Chromium 125+ 以及较新版本的 Safari 和 Firefox 中可用。某些动画在 Safari 中表现可能不同。浏览器不支持时，应用仍会正常工作，只是过渡不会产生动画。

从 React 导入 `ViewTransition` 组件：

```tsx
import { ViewTransition } from 'react'
```

`<ViewTransition>` 动画由 [Transition](https://react.dev/reference/react/useTransition)、[`<Suspense>`](https://react.dev/reference/react/Suspense) 和 [`useDeferredValue`](https://react.dev/reference/react/useDeferredValue) 触发。普通的 `setState` 调用不会触发它们。在 Next.js 中，使用 `<Link>`、`router.push()` 和 `router.replace()` 进行的导航都是 transition，因此 `<ViewTransition>` 动画会自动激活。[浏览器历史导航](#browser-history-navigation)不会触发这些动画。

### 第 1 步：把缩略图形变为主视觉大图

图库以网格形式展示照片。点击某张照片会打开详情页，显示同一张图片的更大版本。没有过渡时，缩略图消失、大图出现，两者之间毫无关联。用户只能在详情页里反复确认自己点的是不是那张照片。

在动效设计中，当一个对象跨越剪辑点保持连续，就传达了连贯性。观看者明白自己看到的是同一个事物，而不是替代品。这是最重要的过渡模式：**共享元素形变**。

用相同的 `name` 把网格中的缩略图和详情页的主图都包裹在 `<ViewTransition>` 中：

```tsx title="components/photo-grid.tsx"
import { ViewTransition } from 'react'
import Image from 'next/image'
import Link from 'next/link'

function PhotoGrid({ photos }) {
  return (
    <div className="grid grid-cols-3 gap-3">
      {photos.map((photo) => (
        <Link key={photo.id} href={`/photo/${photo.id}`}>
          <ViewTransition name={`photo-${photo.id}`}>
            <Image src={photo.src} alt={photo.title} />
          </ViewTransition>
        </Link>
      ))}
    </div>
  )
}
```

```tsx title="app/photo/[id]/photo-content.tsx"
import { ViewTransition } from 'react'
import Image from 'next/image'

async function PhotoContent({ id }) {
  const photo = await getPhoto(id)

  return (
    <ViewTransition name={`photo-${photo.id}`}>
      <div style={{ position: 'relative', aspectRatio: '3 / 2' }}>
        <Image src={photo.src} alt={photo.title} fill />
      </div>
    </ViewTransition>
  )
}
```

`name` prop 建立了身份标识。React 会在旧页面和新页面上找到同名元素，然后自动在它们的大小和位置之间做动画。形变无需任何额外 props 即可生效。

如果现在点击一个缩略图，图片会从网格单元缩放并重新定位到主图位置。通过 `<Link href="/">` 返回图库会反向播放该形变。用户看到的是一个对象在移动，而不是两个对象在互换。

当目标内容与导航在同一次提交中渲染时，形变才会播放，预取（已缓存）的页面属于这种情况。如果目标内容先挂起到回退内容，就不会形成配对，内容到达时会改为播放它自己的进入动画。

#### 自定义形变动画

形变无需任何 CSS 即可工作。要自定义它，请添加 `share="morph"` 以及 `default="none"`。`share` prop 会把 `morph` 类赋给该视图过渡，你可以用 CSS 伪元素来定位它。例如，用 [`blur`](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/blur) 关键帧让形变在飞行途中更柔和：

```tsx
<ViewTransition name={`photo-${photo.id}`} share="morph" default="none">
  <Image src={photo.src} alt={photo.title} />
</ViewTransition>
```

给第 1 步的两个代码段（`photo-grid.tsx` 和 `photo-content.tsx`）都加上相同的 props。`default="none"` 会阻止每个具名图片在任何无关过渡中播放自己的交叉淡入淡出。否则，页面上任何过渡运行时，每个具名的 `<ViewTransition>` 都会播放动画。给具名配对加上 `default="none"` 时，必须同时保留显式的 `share`。只有 `default="none"` 而没有 `share` prop 时，这个配对会静默地停止形变。

```css title="app/globals.css"
::view-transition-group(.morph) {
  animation-duration: 400ms;
}
::view-transition-image-pair(.morph) {
  animation-name: via-blur;
}
@keyframes via-blur {
  30% {
    filter: blur(3px);
  }
}
```

模糊隐藏了过渡期间的像素级插值瑕疵。400ms 时，形变慢到足以被感知，又快到显得直接。

### 第 2 步：用 Suspense 显示为加载状态添加动画

照片详情页会异步加载内容。数据在途中时，Suspense 边界显示骨架屏。数据解析完成后，骨架屏被真实内容替换。

没有过渡时，替换是瞬间的：骨架屏消失，内容弹出。

在动效设计中，垂直方向编码了层级关系。内容向上滑动表示到达，向下滑动表示离开。二者配合形成一次交接：占位内容让位于真实内容。

把 Suspense 回退内容包裹在带有退出动画的 `ViewTransition` 中，把内容包裹在带有进入动画的 `ViewTransition` 中：

```tsx title="app/photo/[id]/page.tsx"
import { Suspense, ViewTransition } from 'react'

export default async function PhotoPage({ params }) {
  const { id } = await params

  return (
    <Suspense
      fallback={
        <ViewTransition exit="slide-down" default="none">
          <PhotoContentSkeleton />
        </ViewTransition>
      }
    >
      <ViewTransition enter="slide-up" default="none">
        <PhotoContent id={id} />
      </ViewTransition>
    </Suspense>
  )
}
```

与第 1 步一样，`default="none"` 防止这个 `ViewTransition` 在无关过渡（例如共享元素形变）中播放动画。

这些 CSS 动画使用非对称时序。退出很快（150ms）。进入的淡入更慢（210ms），并延迟到退出完成之后才开始，而它的滑动位移持续更久（400ms）：

```css title="app/globals.css"
:root {
  --duration-exit: 150ms;
  --duration-enter: 210ms;
  --duration-move: 400ms;
}

::view-transition-old(.slide-down) {
  animation:
    var(--duration-exit) ease-out both fade reverse,
    var(--duration-exit) ease-out both slide-y reverse;
}
::view-transition-new(.slide-up) {
  animation:
    var(--duration-enter) ease-in var(--duration-exit) both fade,
    var(--duration-move) ease-in both slide-y;
}

@keyframes fade {
  from {
    filter: blur(3px);
    opacity: 0;
  }
  to {
    filter: blur(0);
    opacity: 1;
  }
}
@keyframes slide-y {
  from {
    transform: translateY(10px);
  }
  to {
    transform: translateY(0);
  }
}
```

这种非对称是有意为之。旧内容应快速离开，以免争夺注意力；新内容应更柔和地到达，让用户有时间感知它。进入淡入上的 `var(--duration-exit)` 延迟意味着新内容会等旧内容完全离开后才变为可见。

如果我们刷新页面，骨架屏会向下滑动并淡出，稍后真实内容向上滑动并淡入。

### 第 3 步：为导航添加方向性运动

图库现在有了形变的图片和带加载动画的状态。但在页面之间导航仍然没有方向信号。前进和后退导航看起来完全一样。用户无法从动画判断自己是深入了应用，还是回到了之前的页面。

在电影和动画中，水平方向编码了空间位置。向左移动表示前进（就像从左到右的语言中翻页）。向右移动表示返回。这个约定如此根深蒂固，违反它会让人感到迷失方向。

使用 `<Link>` 上的 `transitionTypes` prop 为前进导航打标记：

```tsx title="components/photo-grid.tsx"
<Link href={`/photo/${photo.id}`} transitionTypes={['nav-forward']}>
  {/* photo thumbnail */}
</Link>
```

同样的模式也适用于应用内的其他链接。例如，照片详情页上的上一张/下一张箭头可以用 `nav-back` 和 `nav-forward` 来在对应方向上播放动画。

对于把用户带回之前页面的链接，使用 `nav-back`：

```tsx title="app/photo/[id]/page.tsx"
<Link href="/" transitionTypes={['nav-back']}>
  ← Gallery
</Link>
```

过渡类型不是自动的。你需要根据应用的导航层级，决定哪些链接是"前进"、哪些是"后退"。

然后把页面内容包裹在一个 `ViewTransition` 中，把过渡类型映射到方向性动画：

```tsx title="app/photo/[id]/page.tsx"
<ViewTransition
  enter={{
    'nav-forward': 'nav-forward',
    'nav-back': 'nav-back',
    default: 'none',
  }}
  exit={{
    'nav-forward': 'nav-forward',
    'nav-back': 'nav-back',
    default: 'none',
  }}
  default="none"
>
  {/* page content */}
</ViewTransition>
```

`enter` 和 `exit` props 接受一个以过渡类型为键的对象。当导航携带 `nav-forward` 类型时，退出动画把旧内容向左滑出，进入动画让新内容从右侧滑入。`default: "none"` 确保不带类型的过渡（`router.refresh()`、Suspense 显示）不产生方向性动画。

用同样的方式包裹每个参与的页面。要让图库在前进导航时滑出、在 `nav-back` 时滑回，它的页面也需要同样的包裹。把这个包裹放在各自的 `page.tsx` 中，而不是布局中。布局在导航之间保持存在，因此进入和退出动画在布局中永远不会触发：

```tsx title="app/page.tsx"
<ViewTransition
  enter={{
    'nav-forward': 'nav-forward',
    'nav-back': 'nav-back',
    default: 'none',
  }}
  exit={{
    'nav-forward': 'nav-forward',
    'nav-back': 'nav-back',
    default: 'none',
  }}
  default="none"
>
  <PhotoGrid photos={photos} />
</ViewTransition>
```

方向性滑动的 CSS：

```css title="app/globals.css"
::view-transition-old(.nav-forward) {
  --slide-offset: -60px;
  animation:
    150ms ease-in both fade reverse,
    400ms ease-in-out both slide reverse;
}
::view-transition-new(.nav-forward) {
  --slide-offset: 60px;
  animation:
    210ms ease-out 150ms both fade,
    400ms ease-in-out both slide;
}

::view-transition-old(.nav-back) {
  --slide-offset: 60px;
  animation:
    150ms ease-in both fade reverse,
    400ms ease-in-out both slide reverse;
}
::view-transition-new(.nav-back) {
  --slide-offset: -60px;
  animation:
    210ms ease-out 150ms both fade,
    400ms ease-in-out both slide;
}

@keyframes slide {
  from {
    translate: var(--slide-offset);
  }
  to {
    translate: 0;
  }
}
```

60px 的位移足以传达方向，又不至于让用户去追踪一个快速掠过屏幕的元素。

#### 锚定页头

在方向性滑动期间，页头不应移动。滑动的页头会破坏用户的空间锚点。他们需要一个固定的参照点，才能理解是*内容*在移动，而不是整个视口。

给页头指定 `viewTransitionName`，并在 CSS 中抑制它的动画：

```tsx title="components/header.tsx"
<header style={{ viewTransitionName: 'site-header' }}>
  {/* navigation links */}
</header>
```

```css title="app/globals.css"
::view-transition-group(site-header) {
  animation: none;
  z-index: 100;
}
::view-transition-old(site-header) {
  display: none;
}
::view-transition-new(site-header) {
  animation: none;
}
```

在旧快照上设置 `display: none` 可以避免新旧页头同时短暂可见的闪烁。`z-index: 100` 确保页头渲染在滑动内容之上。

如果我们前进到某张照片，内容向左滑动。如果我们点击"← Gallery"链接（标记为 `nav-back`），内容向右滑动。页头在两次过渡中始终固定不动。

#### 浏览器历史导航

浏览器的后退和前进按钮、历史滑动手势、`router.back()` 和 `router.forward()` 都不会触发视图过渡动画，包括共享元素形变。Next.js 通过 `popstate` 处理这些导航，React 对这类导航[会跳过视图过渡动画](https://react.dev/reference/react/ViewTransition#building-view-transition-enabled-routers)，以保留滚动和表单状态的恢复。匹配的 `name` props 也不会改变这一行为。

要为返回图库添加动画，请使用上面的 `<Link href="/">`。它会发起一次新的导航，而不是遍历浏览器历史。匹配的 `name` props 会启用共享元素形变，`transitionTypes={['nav-back']}` 会选择方向性滑动。

#### 保持页面可交互

过渡进行期间，`::view-transition` 覆盖层会捕获指针事件，因此动画期间的点击会丢失。让这些事件穿透到实时页面：

```css title="app/globals.css"
::view-transition {
  pointer-events: none;
}
```

这样可以为未具名的内容恢复交互。在过渡持续期间，命中测试仍会跳过具名的参与者（如被锚定的页头），因此请保持过渡简短，并避免为用户会快速点击的元素命名。

#### 遵循减少动效偏好

方向性滑动模拟了跨越视口的物理移动，这是最容易触发动效敏感的方式。形变、显示和交叉淡入淡出的风险较低，因为它们影响的区域更小，或依赖不透明度而非位置。

最简单的做法是禁用所有动画时长：

```css title="app/globals.css"
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(*),
  ::view-transition-new(*),
  ::view-transition-group(*) {
    animation-duration: 0s !important;
    animation-delay: 0s !important;
  }
}
```

没有动画时，内容会瞬间替换，这也是浏览器的默认行为。更精细的做法是保留交叉淡入淡出和不透明度过渡，同时去掉位置移动。更多内容请参阅["No Motion Isn't Always prefers-reduced-motion"](https://css-tricks.com/nuking-motion-with-prefers-reduced-motion/)。

### 第 4 步：在同一路由内交叉淡入淡出内容

图库有一个带标签页的摄影师区块。每个标签页展示不同摄影师的照片，但路由结构相同：`/collection/[slug]`。在标签页之间点击不像是在导航到新页面，更像是同一个容器内切换内容。

这里用方向性滑动是错误的。滑动传达"去往新地方"，交叉淡入淡出传达"同一地点，不同内容"。容器保持连续，只有内部的网格发生切换。

使用把 `key` 设为当前 slug 的 `ViewTransition`。当 key 变化时，React 会在新旧内容之间触发一次过渡：

```tsx title="app/collection/[slug]/page.tsx"
import { Suspense, ViewTransition } from 'react'

export default async function CollectionPage({ params }) {
  const { slug } = await params

  return (
    <Suspense fallback={<CollectionGridSkeleton />}>
      <ViewTransition
        key={slug}
        name="collection-content"
        share="auto"
        enter="auto"
        default="none"
      >
        <CollectionGrid slug={slug} />
      </ViewTransition>
    </Suspense>
  )
}
```

`share="auto"` 和 `enter="auto"` props 告诉 React 使用它默认的交叉淡入淡出动画。`name` prop 给容器一个身份，让 React 知道要对什么做动画。导航触发过渡；`key={slug}` 的变化让 React 把新旧内容当作一对退出/进入来处理（从而激活 `share`），而不是原地更新。

如果我们在摄影师标签页之间点击，网格会交叉淡入淡出。标签栏和周围的布局不会移动。只有照片网格在状态之间过渡。

## 后续步骤

现在你已经知道如何使用视图过渡在导航期间传达含义。共享元素传达跨路由的连贯性。Suspense 显示为加载交接添加动画。方向性滑动编码导航历史。交叉淡入淡出表示同一位置内的内容变化。

每种模式都回答了用户的一个不同问题：

| 模式               | 传达的信息                      |
| ------------------ | ------------------------------- |
| 共享元素（形变）   | "同一个东西，深入一层"          |
| Suspense 显示      | "数据已加载"                    |
| 方向性滑动         | "前进 / 返回"                   |
| 同路由交叉淡入淡出 | "同一地点，不同内容"            |

API 细节与更多模式：

- [Link 的 `transitionTypes` prop](../api-reference/components/link.md#transitiontypes)
- [`useRouter`](../api-reference/functions/use-router.md)，它在 `push()` 和 `replace()` 中同样支持 `transitionTypes`
- [React 的 `ViewTransition` 组件](https://react.dev/reference/react/ViewTransition)
- [本指南的完整 CSS](https://github.com/nextjs/react-view-transitions-demo/blob/main/src/app/globals.css)——所有关键帧和视图过渡规则都在这一个文件里
