---
source_url: https://reactnative.dev/docs/global-__DEV__
source_hash: sha256:0951c7bbf1266a7c11440c372a1f19ded7bed0a04ae86a81988e275eb9fc1595
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ✨ __DEV__

你可以在代码库中使用伪全局变量 `__DEV__`，用它包住只在开发环境执行的代码块。

它在编译期间被内联，并且在压缩后的构建中会连同它包住的 `if` 块一起被完全剔除。
