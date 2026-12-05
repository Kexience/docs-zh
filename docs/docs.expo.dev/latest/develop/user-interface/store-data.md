---
source_url: https://docs.expo.dev/develop/user-interface/store-data
source_hash: sha256:abe3480e0c852a1a32db9b22fdb00464efd76b4f80f3fd269825417aff8533c5
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 存储数据

了解在 Expo 项目中可用于存储数据的各种库。

存储数据对于移动应用中实现的许多功能都至关重要。根据你要存储的数据类型和应用的安全要求，Expo 项目有不同的数据保存方式。本页列出了多种库，帮助你判断哪种方案最适合你的项目。

## Expo SecureStore

`expo-secure-store` 提供在设备本地加密、安全地存储键值对的方式，适用于令牌、密钥等机密类的小数据。

[Expo SecureStore API 参考](https://docs.expo.dev/versions/latest/sdk/securestore.md) — 关于如何安装和使用 expo-secure-store 的更多信息，见其 API 文档。

## Expo FileSystem

`expo-file-system` 提供对设备本地文件系统的访问。在 Expo Go 中，每个项目都有独立的文件系统，无法访问其他 Expo 项目的文件；但它可以把其他项目分享的内容保存到本地文件系统，也可以与其他项目分享本地文件。它还能从网络 URL 上传和下载文件。

[Expo FileSystem API 参考](https://docs.expo.dev/versions/latest/sdk/filesystem.md) — 关于如何安装和使用 expo-file-system 的更多信息，见其 API 文档。

## Expo SQLite

`expo-sqlite` 包让应用可以访问一个可通过类似 WebSQL 的 API 查询的数据库。数据库在应用重启之间会持久保留。你可以用它导入现有数据库、打开数据库、创建表、插入条目、查询并展示结果，以及使用预编译语句。

[Expo SQLite API 参考](https://docs.expo.dev/versions/latest/sdk/sqlite.md) — 关于如何安装和使用 expo-sqlite 的更多信息，见其 API 文档。

## Async Storage

[Async Storage](https://react-native-async-storage.github.io/2.0/Installation/#install) 是 React Native 应用的异步、未加密的持久键值存储。它的 API 简单，适合存储少量数据，也适合存储不需要加密的数据，例如用户偏好或应用状态。

[Async Storage 文档](https://react-native-async-storage.github.io/2.0/Usage/) — 关于如何安装和使用 Async Storage 的更多信息，见其文档。

## 其他库

还有其他用于不同数据存储目的的库。例如，你的项目可能不需要加密，或者你在寻找类似 Async Storage 但更快的方案。

我们建议查看 [React Native 的库列表](https://reactnative.directory/?search=storage)，帮助你存储项目数据。
