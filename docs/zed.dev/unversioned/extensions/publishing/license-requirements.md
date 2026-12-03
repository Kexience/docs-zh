---
source_url: https://zed.dev/docs/extensions/publishing/license-requirements
source_hash: sha256:202c9f31d8bd2d957a1239892e6d16a4c50281a45a510ddbf1eee15edfa5edff
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 扩展许可证要求 {#extension-license-requirements}

自 2025 年 10 月 1 日起，扩展仓库必须包含许可证。
以下许可证被接受：

- [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [BSD 2-Clause](https://opensource.org/license/bsd-2-clause)
- [BSD 3-Clause](https://opensource.org/license/bsd-3-clause)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- [GNU GPLv3](https://www.gnu.org/licenses/gpl-3.0.en.html)
- [GNU LGPLv3](https://www.gnu.org/licenses/lgpl-3.0.en.html)
- [MIT](https://opensource.org/license/mit)
- [Unlicense](https://unlicense.org)
- [zlib](https://opensource.org/license/zlib)

这使我们能够把由你的扩展代码生成的二进制分发给我们的用户。
没有有效许可证，用于添加或更新扩展的拉取请求将无法通过 CI。

你的许可证文件应位于扩展的根目录，但不一定位于仓库的根目录。如果你的扩展在仓库中的某个子目录里，许可证必须放在该子目录内；放在仓库根目录的许可证不起作用。你可以把已有许可证符号链接到扩展目录，也可以为扩展代码另选一个被接受的许可证。

任何以 `LICENCE` 或 `LICENSE` 开头（不区分大小写）的文件名都会被检查，以确保它与某个被接受的许可证匹配。见[许可证校验源代码](https://github.com/zed-industries/extensions/blob/main/src/lib/license.js)。

请注意：

- 该许可证要求仅适用于你的扩展代码本身（即会被编译进扩展二进制的代码）。
- 它不适用于你的扩展可能下载或交互的任何工具，例如语言服务器或其他外部依赖。
- 如果你的仓库同时包含扩展代码和其他项目（例如一个语言服务器），你不需要为那些其他项目重新授权；只有扩展代码需要采用上述被接受的许可证之一。
