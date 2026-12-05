---
source_url: https://docs.expo.dev/get-started/next-steps
source_hash: sha256:6f9c4391bd43f2f8f7e521c95ea856f8c1a0825cd311f5e2aa3c3f11100a7354
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 后续步骤

开发、审查并提交你的项目。

以下是继续构建应用的后续步骤：

### 重置项目

你可以删除样板代码，用新项目重新开始。运行以下命令重置项目：

```sh
# npm
npm run reset-project

# yarn
yarn run reset-project

# pnpm
pnpm run reset-project

# bun
bun run reset-project
```

该命令会询问是把现有的 **src** 和 **scripts** 目录移动到 **example** 还是直接删除，然后创建一个新的 **src/app** 目录，其中包含 **index.tsx** 和 **_layout.tsx** 文件。

### 开发、审查与部署

阅读“开发”章节中的文档来学习如何开发：你会了解如何创建 [UI 元素](../develop/user-interface/splash-screen-and-app-icon.md)、添加[单元测试](https://docs.expo.dev/develop/unit-testing.md)、引入[原生模块](https://docs.expo.dev/config-plugins/introduction.md)等等。

应用开发完成后，你可以分享给队友进行[审查](https://docs.expo.dev/review/overview.md)。

最后，你可以[构建](../deploy/build-project.md)并[提交](../deploy/submit-to-app-stores.md)项目到应用商店。

### 分步指南

如需从零开始、按步骤完成的 Expo 应用构建演练，请参阅[教程](https://docs.expo.dev/tutorial/introduction.md)。
