---
source_url: https://nextjs.org/docs
source_hash: sha256:d0733671c3be9153505f0568968138b8bb14d874d1d9689ac0b237175b715d89
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 文档

## 什么是 Next.js？

Next.js 是一个用于构建全栈 Web 应用的 React 框架。你使用 React 组件构建用户界面，并使用 Next.js 获得额外的功能与优化。

它还会自动配置打包器、编译器之类的底层工具。这样你就能专注于构建产品并快速交付。

无论你是独立开发者还是大型团队的一员，Next.js 都能帮助你构建交互性强、动态且快速的 React 应用。

## 如何使用本文档

文档分为三个部分：

- [入门指南](app/getting-started.md)：分步教程，帮助你创建新应用并学习 Next.js 的核心功能。
- [指南](app/guides.md)：针对特定用例的教程，选择与你相关的内容。
- [API 参考](app/api-reference.md)：每项功能的详细技术参考。

使用侧边栏在各部分之间导航，或使用搜索（`Ctrl+K` 或 `Cmd+K`）快速查找页面。

## App Router 与 Pages Router

Next.js 有两个不同的路由：

- **App Router**：较新的路由，支持服务器组件等新的 React 功能。
- **Pages Router**：最初的路由，仍在支持并持续改进。

在侧边栏顶部，你会看到一个下拉菜单，可在 [App Router](https://nextjs.org/docs/app) 和 [Pages Router](https://nextjs.org/docs/pages) 文档之间切换。

### React 版本的处理方式

App Router 与 Pages Router 处理 React 版本的方式不同：

- **App Router**：内置使用 [React canary 版本](https://react.dev/blog/2023/05/03/react-canaries)，其中包含 React 19 的所有稳定变更，以及在新的 React 版本发布之前正在框架中验证的较新功能。

- **Pages Router**：使用你项目 `package.json` 中安装的 React 版本。

这种方式既确保新的 React 功能在 App Router 中可靠运行，又为现有的 Pages Router 应用保持向后兼容。

## 前置知识

我们的文档假定你对 Web 开发有一定了解。在开始之前，如果你熟悉以下内容会更有帮助：

- HTML
- CSS
- JavaScript
- React

如果你是 React 新手或需要复习，我们建议从 [React 基础课程](https://nextjs.org/learn/react-foundations)开始，以及边学边构建应用的 [Next.js 基础课程](https://nextjs.org/learn/dashboard-app)。

## 无障碍

为在使用屏幕阅读器时获得最佳体验，我们建议使用 Firefox 和 NVDA，或 Safari 和 VoiceOver。

## 加入我们的社区

如果你对 Next.js 相关的一切有疑问，欢迎在 [GitHub Discussions](https://github.com/vercel/next.js/discussions)、[Discord](https://discord.com/invite/bUG2bvbtHy)、[X（Twitter）](https://x.com/nextjs) 和 [Reddit](https://www.reddit.com/r/nextjs) 上向我们的社区提问。

## 后续步骤

创建你的第一个应用并学习 Next.js 的核心功能。

- [入门指南](app/getting-started.md)：学习如何使用 Next.js App Router 构建全栈 Web 应用。
