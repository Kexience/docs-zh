---
source_url: https://zed.dev/docs/extensions/publishing/prerequisites
source_hash: sha256:d7757473cfb48f8ba48c75e7c964b660da3f2e8fe3359979450b3201023e9fa4
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 扩展发布前置条件 {#extension-publishing-prerequisites}

在提交扩展以供发布之前，请确保它满足以下要求。

注意，维护者会在发布过程中指出不合规之处。如果你选择不遵守这些要求，发布将被延迟，或可能直接被拒绝。

## 通用要求

- 在你提交的那个子模块提交上，在 Zed 中手动测试你的扩展。
- 发布扩展注册表中尚未提供的功能。
  - 如果你在使用某个现有扩展时遇到问题，请先尝试向该现有扩展贡献代码。关于该要求的更多细节见[常见问题](./faq.md#reporting-issues-and-improvements)。
- 不要滥用扩展 API 来绕过其当前的限制。
  - 在极少数情况下，我们可能接受合理的变通方案。
  - 是否接受变通方案由维护者自行判断。
- 为你的扩展使用合适的 ID。该 ID 必须：
  - 唯一
  - 采用 kebab-case
  - 不包含 `zed` 或 `extension` 这两个词
  - 能很好地表明你的扩展提供什么（详见下文）
- 只包含扩展运行所需的资源。
- 以一个[被允许的许可证](./license-requirements.md)为你的扩展授权。
- 所有面向用户的文本都用英文书写。
- 不要读取或修改 Zed 为你的扩展指定的环境之外的任何内容。
  - 使用 [Zed Rust 扩展 API](https://docs.rs/zed_extension_api/latest/zed_extension_api/)读取和修改该环境。
  - 使用 Rust 标准库方法读取和修改提供给扩展的工作目录。
  - 请用户自己完成其他所有必需的改动。

## 语言扩展

- 只为你扩展所针对的语言，以及与该语言直接相关的方言提供支持。
- 在扩展的 `extension.toml` 中为你提供的每种语言定义一个[语法](../languages.md#grammar)。
- 你也可以为该语言提供语言服务器、调试器和代码片段。
- 选择与你要添加的主要语言名称相近或相同的扩展 ID 和名称。
- 如果你的扩展不同时提供语言服务器，则不要包含任何 Rust 代码。

## 语言服务器扩展

- 如果你的扩展只提供语言服务器，请确保扩展 ID 反映这一点（例如加上 `-language-server` 或 `-lsp` 后缀）。
- 不要把语言服务器打包进扩展。请通过 [Zed Rust 扩展 API](https://docs.rs/zed_extension_api/latest/zed_extension_api/)下载它，或在用户环境中检查它。

## 调试器扩展

- 如果你的扩展只提供调试器，请确保扩展 ID 反映这一点（例如加上 `-debugger` 后缀）。
- 不要把调试适配器打包进扩展。请通过 [Zed Rust 扩展 API](https://docs.rs/zed_extension_api/latest/zed_extension_api/)下载它，或在用户环境中检查它。

## 主题扩展

- 只提供主题，不提供其他任何内容。
- 确保你的扩展 ID 表明它是一个主题（例如加上 `-theme` 后缀）。

## 图标主题扩展

- 只提供图标主题，不提供其他任何内容。
- 确保你的扩展 ID 表明它是一个图标主题（例如加上 `-icon-theme` 或 `-icons` 后缀）。

## 代码片段扩展

- 如果你的扩展只提供代码片段，请确保扩展 ID 反映这一点（例如加上 `-snippets` 后缀）。
- 仅在合适时把代码片段限定为全局作用域。把语言专属的代码片段限定到相应语言。

## MCP 服务器扩展

MCP 服务器扩展正被弃用，改用 MCP 注册表。进展记录在 [#59351](https://github.com/zed-industries/zed/issues/59351) 中。

因此，为方便迁移，目前不再接受新的 MCP 扩展提交。

希望发布其 MCP 支持的作者需要跟进该 issue。关于如何让通过注册表发布的 MCP 服务器在 Zed 中可用，将随迁移进展公布。

## 智能体服务器与斜杠命令扩展

智能体服务器扩展和斜杠命令扩展已被弃用，不再接受提交。如果你打算让某个智能体服务器在 Zed 中可用，请改为把它发布到 [ACP 注册表](https://agentclientprotocol.com/registry)。

---

以上都通过了？那就来[发布你的扩展吧！](./publishing-guide.md)
