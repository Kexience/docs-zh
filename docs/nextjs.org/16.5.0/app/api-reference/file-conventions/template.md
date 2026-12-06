---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/template
source_hash: sha256:b18097c877f7a9022d0c35fd8022f53bee574caf83d41c5b1c05a7dbc7d8771f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# template.js

**template** 文件与[布局](../../getting-started/layouts-and-pages.md#creating-a-layout)类似，都会包裹布局或页面。与在路由之间持续存在并保持状态的布局不同，模板会被赋予唯一的 key，这意味着其子客户端组件在导航时会重置状态。

在以下情况下它们很有用：

- 在导航时重新同步 `useEffect`。
- 在导航时重置子客户端组件的状态。例如输入框。
- 改变框架的默认行为。例如布局内的 Suspense 边界只在首次加载时显示回退内容，而模板在每次导航时都会显示。

## 约定

可以通过从 `template.js` 文件导出一个默认的 React 组件来定义模板。该组件应接受 `children` prop。

![template.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/template-special-file.png)

**TypeScript**

```tsx title="app/template.tsx" 
export default function Template({ children }: { children: React.ReactNode }) {
  return <div>{children}</div>
}
```

**JavaScript**

```jsx title="app/template.js" 
export default function Template({ children }) {
  return <div>{children}</div>
}
```

在嵌套关系上，`template.js` 渲染在布局与其子节点之间。下面是简化后的输出：

```jsx title="Output"
<Layout>
  {/* Note that the template is given a unique key. */}
  <Template key={routeParam}>{children}</Template>
</Layout>
```

在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`template.js` 渲染在 `layout.js` 和 `error.js` 之间。它包裹 `error.js`、`loading.js`、`not-found.js` 和 `page.js`，但**不会**包裹同一段中的 `layout.js`。

## Props

### `children`（必填）

模板接受 `children` prop。

```jsx title="Output"
<Layout>
  {/* Note that the template is automatically given a unique key. */}
  <Template key={routeParam}>{children}</Template>
</Layout>
```

## 行为

- **服务器组件**：默认情况下，模板是服务器组件。
- **导航时**：模板在自身所在的段层级会获得唯一的 key。当该段（包括其动态参数）发生变化时会重新挂载。更深层段内的导航不会重新挂载更高层级的模板。搜索参数不会触发重新挂载。
- **状态重置**：模板内的任何客户端组件在导航时都会重置其状态。
- **副作用重新执行**：诸如 `useEffect` 之类的副作用会随着组件重新挂载而重新同步。
- **DOM 重置**：模板内的 DOM 元素会被完全重新创建。

### 导航与重新挂载期间的模板行为

本节说明模板在导航期间的行为。它逐步展示每次路由变化时哪些模板会重新挂载，以及原因。

使用下面这棵项目树：

```
app
├── about
│   ├── page.tsx
├── blog
│   ├── [slug]
│   │   └── page.tsx
│   ├── page.tsx
│   └── template.tsx
├── layout.tsx
├── page.tsx
└── template.tsx
```

从 `/` 开始，React 树大致如下。

> 注意：示例中展示的 `key` 值是示意性的，你应用中的值可能不同。

```jsx title="Output"
<RootLayout>
  {/* app/template.tsx */}
  <Template key="/">
    <Page />
  </Template>
</RootLayout>
```

导航到 `/about`（第一个段发生变化），根模板的 key 变化，它重新挂载：

```jsx title="Output"
<RootLayout>
  {/* app/template.tsx */}
  <Template key="/about">
    <AboutPage />
  </Template>
</RootLayout>
```

导航到 `/blog`（第一个段发生变化），根模板的 key 变化，它重新挂载，同时 blog 层级的模板挂载：

```jsx title="Output"
<RootLayout>
  {/* app/template.tsx (root) */}
  <Template key="/blog">
    {/* app/blog/template.tsx */}
    <Template key="/blog">
      <BlogIndexPage />
    </Template>
  </Template>
</RootLayout>
```

在同一个第一个段内导航到 `/blog/first-post`（子段发生变化），根模板的 key 不变，但 blog 层级的模板 key 变化，它重新挂载：

```jsx title="Output"
<RootLayout>
  {/* app/template.tsx (root) */}
  <Template key="/blog">
    {/* app/blog/template.tsx */}
    {/* remounts because the child segment at this level changed */}
    <Template key="/blog/first-post">
      <BlogPostPage slug="first-post" />
    </Template>
  </Template>
</RootLayout>
```

导航到 `/blog/second-post`（同一个第一个段，不同的子段），根模板的 key 不变，但 blog 层级的模板 key 变化，它再次重新挂载：

```jsx title="Output"
<RootLayout>
  {/* app/template.tsx (root) */}
  <Template key="/blog">
    {/* app/blog/template.tsx */}
    {/* remounts again due to changed child segment */}
    <Template key="/blog/second-post">
      <BlogPostPage slug="second-post" />
    </Template>
  </Template>
</RootLayout>
```

## 版本历史

| 版本      | 变更                |
| --------- | ------------------- |
| `v13.0.0` | 引入 `template`。   |
