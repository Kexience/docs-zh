---
source_url: https://reactnative.dev/contributing/changelogs-in-pull-requests
source_hash: sha256:12f7b2aade9dac407ae15bdbf707a8280accb23ebbe2c4362b65ee56db6ed7c6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Pull Request 中的变更日志

pull request 中的变更日志条目相当于你这次改动的一个“tl;dr”：它影响 Android 吗？是破坏性变更吗？有没有新增什么？

用标准格式提供变更日志，有助于发布协调者撰写发布说明。请在你 pull request 的描述中包含变更日志。如果该 pull request 被合并，它的描述会被用作提交信息。

### 格式

变更日志条目的格式如下：

```
## Changelog:

[Category] [Type] - Message
```

“Category”字段可以是：

- **Android**，用于影响 Android 的变更。
- **iOS**，用于影响 iOS 的变更。
- **General**，用于不属于其他任何类别的变更。
- **Internal**，用于对阅读发布说明的开发者无关的变更。

“Type”字段可以是：

- **Breaking**，用于破坏性变更。
- **Added**，用于新特性。
- **Changed**，用于现有功能的变更。
- **Deprecated**，用于即将移除的功能。
- **Removed**，用于已移除的功能。
- **Fixed**，用于任何 bug 修复。
- **Security**，用于安全漏洞相关的情况。

最后，“Message”字段在功能层面上回答“改了什么、为什么改”。用它简要告诉 React Native 用户有哪些值得注意的变更。

更多细节见[如何写好变更日志？](https://keepachangelog.com/en/1.0.0/#how)与[为什么要维护变更日志？](https://keepachangelog.com/en/1.0.0/#why)

### 示例

- `[General] [Added] - Add snapToOffsets prop to ScrollView component`
- `[General] [Fixed] - Fix various issues in snapToInterval on ScrollView component`
- `[iOS] [Fixed] - Fix crash in RCTImagePicker`

### 常见问题

#### 如果我的 pull request 同时包含 Android 和 JavaScript 的改动怎么办？

使用 Android 类别。

#### 如果我的 pull request 同时包含 Android 和 iOS 的改动怎么办？

如果改动是在同一个 pull request 中完成的，使用 General 类别。

#### 如果我的 pull request 同时包含 Android、iOS 和 JavaScript 的改动怎么办？

如果改动是在同一个 pull request 中完成的，使用 General 类别。

#### 如果……？

有任何变更日志条目都比没有好。如果你不确定类别是否选对，就用“message”字段简洁地描述你的改动。

这些条目会由 [`@rnx-kit/rn-changelog-generator`](https://github.com/microsoft/rnx-kit/tree/main/incubator/rn-changelog-generator) 脚本用来生成粗略草稿，再由发布协调者编辑。

你的记录会被用来把改动放进最终发布说明的正确位置。
