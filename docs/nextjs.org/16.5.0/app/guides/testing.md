---
source_url: https://nextjs.org/docs/app/guides/testing
source_hash: sha256:7baf54ff1e013ca2a5b4d05e67e5bba0358cdfbb9f598701848471a4fbab42ef
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 测试

在 React 和 Next.js 中，你可以编写几种不同类型的测试，每种都有各自的目的和适用场景。本页概述这些测试类型，以及可用于测试应用的常用工具。

## 测试类型

- **单元测试**：以隔离的方式测试单个单元（或代码块）。在 React 中，一个单元可以是单个函数、hook 或组件。
- **组件测试**：单元测试的一种更聚焦的形式，测试的主要对象是 React 组件。这可能涉及测试组件如何渲染、如何与 props 交互，以及如何响应用户事件。
- **集成测试**：测试多个单元如何协同工作。它可以是组件、hook 和函数的组合。
- **端到端（E2E）测试**：在模拟真实用户场景的环境（例如浏览器）中测试用户流程。这意味着要在类生产环境中测试特定任务（例如注册流程）。
- **快照测试**：捕获组件渲染后的输出并保存到快照文件。运行测试时，会把组件当前的渲染输出与保存的快照进行比对。快照的变化用于指示出现了非预期的行为变化。

## 异步服务器组件

由于 `async` 服务器组件对 React 生态来说是新事物，一些工具尚未完全支持它们。在工具跟进之前，对于 `async` 组件，我们建议使用**端到端测试**而不是**单元测试**。

## 指南

参阅以下指南，了解如何为 Next.js 配置这些常用测试工具：

- [Cypress](testing/cypress.md)：了解如何为 Next.js 配置 Cypress，以进行端到端（E2E）测试和组件测试。
- [Jest](testing/jest.md)：了解如何为 Next.js 配置 Jest，以进行单元测试和快照测试。
- [Playwright](testing/playwright.md)：了解如何为 Next.js 配置 Playwright，以进行端到端（E2E）测试。
- [Vitest](testing/vitest.md)：了解如何为 Next.js 配置 Vitest，以进行单元测试。
