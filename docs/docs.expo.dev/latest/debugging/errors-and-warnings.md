---
source_url: https://docs.expo.dev/debugging/errors-and-warnings
source_hash: sha256:d616573d878331c23beb03169142d2afb338dc085981bf79ab6fcd18d225d55b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 错误与警告

了解 Expo 项目中的 Redbox 错误和堆栈跟踪。

用 Expo 开发应用时，你会遇到 **Redbox** 错误或 **Yellowbox** 警告。这些日志体验由 React Native 的 [LogBox](https://reactnative.dev/blog/2020/07/06/version-0.63) 提供。

## Redbox 错误与 Yellowbox 警告

当致命错误导致应用无法运行时，会显示 Redbox 错误。Yellowbox 警告用于告知你存在潜在问题，最好在发布应用之前解决它。

你也可以用 `console.warn("Warning message")` 和 `console.error("Error message")` 自行创建警告和错误。触发 Redbox 的另一种方式是抛出错误且不捕获：`throw Error("Error message")`。

> 这里只是用 Expo CLI 调试 React Native 应用的简要介绍，深入内容见[调试](./runtime-issues.md)。

## 堆栈跟踪

开发过程中遇到错误时，你会看到错误信息和**堆栈跟踪**——它是应用崩溃时最近调用链的报告。这条堆栈跟踪会同时显示在终端以及 Expo Go 应用（或你创建的开发构建）中。

堆栈跟踪**非常有价值**，因为它给出了错误发生的位置。例如在下面的图片中，错误来自 **HomeScreen.js** 文件，出现在该文件第 7 行。

图片：React Native 应用中堆栈跟踪的示例。

查看该文件的第 7 行，你会看到一个名为 `renderDescription` 的变量被引用了。错误信息说明找不到该变量，因为它没有在 **HomeScreen.js** 中声明。这是一个典型例子，说明只要你愿意花时间解读，错误信息和堆栈跟踪能提供多大帮助。

调试错误是开发中最令人沮丧、却也最有成就感的环节之一。请记住你并不孤单。**Expo 社区**以及 React 与 React Native 社区都是遇到困难时极好的求助资源，很可能已经有人遇到了和你完全一样的错误。务必阅读文档，并在[论坛](https://chat.expo.dev/)、[GitHub issues](https://github.com/expo/expo/issues/) 和 [Stack Overflow](https://stackoverflow.com/) 上搜索。
