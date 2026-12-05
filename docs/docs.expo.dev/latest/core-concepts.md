---
source_url: https://docs.expo.dev/core-concepts
source_hash: sha256:155ecc5ec51dc4b05cdcd4b4201f560fa5f352bcbb40b839aedb5f098b130975
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 核心概念

Expo 工具、功能与服务的概览。

Expo 是一个[开源框架](https://github.com/expo/expo/)，用于构建在 Android、iOS 和 Web 上原生运行的应用。Expo 把移动端与 Web 的优势结合在一起，为实现构建和扩展应用所需的许多重要能力提供了支持。

`expo` npm 包为 React Native 应用带来了一整套出色的功能。`expo` 包几乎可以安装到**任何 React Native 项目**中。

## 工具与功能

[Expo SDK](https://docs.expo.dev/versions/latest.md) — 一套经过充分测试的 React Native 模块，可在 Android、iOS 和 Web 上运行。

[用 Expo 开发应用](workflow/overview.md) — 构建 Expo 应用的开发流程概览，帮助你建立对核心开发循环的整体认识。

[Expo Modules API](https://docs.expo.dev/modules/overview.md) — 使用现代的 Swift 和 Kotlin API 编写高性能的原生代码。

[Prebuild](workflow/continuous-native-generation.md) — 把 React 与原生部分分离，从而可以在任何电脑上开发、轻松升级、做白标应用，并维护更大的项目。

[Expo CLI](https://docs.expo.dev/more/expo-cli.md) — 管理依赖、编译原生应用、面向 Web 开发，并通过强大的开发服务器连接到任何设备。

[Expo Go](get-started/set-up-your-environment.md) — 供学生和初学者在模拟器或设备上体验 React Native 的演练场。

> 所有功能都是免费、可选的，并且可以彼此独立使用。未使用的功能不会给你的应用增加任何额外的体积负担。

| 功能 | 使用 `expo` | 不使用 `expo`（现有 React Native） |
| --- | --- | --- |
| **完全**用 JavaScript 开发复杂应用。 | ✓ | ✗ |
| 用 Swift 和 Kotlin 编写 JSI 原生模块。 | ✓ | ✗ |
| 无需 Xcode 或 Android Studio 即可开发应用。 | ✓ | ✗ |
| 在浏览器中用 [Snack](https://snack.expo.dev/) 创建并分享示例应用。 | ✓ | ✗ |
| 无需改动原生代码即可完成大版本升级。 | ✓ | ✗ |
| 一流的 TypeScript 支持。 | ✓ | ✗ |
| 从命令行安装原生兼容的库。 | ✓ | ✗ |
| 用同一套代码库开发高性能网站。 | ✓ | ✗ |
| 把开发服务器[打通隧道](https://docs.expo.dev/more/expo-cli.md#tunneling)到任何设备。 | ✓ | ✗ |

## 服务

Expo 团队还提供 **Expo Services**——深度集成的云服务，用于构建、提交和更新你的 React Native 应用。无论是否使用 `expo`，Expo Services 都可以用于**任何 React Native 应用**。

[Expo Services](https://docs.expo.dev/eas.md) — 构建、部署和更新原生应用最简便的方式。
