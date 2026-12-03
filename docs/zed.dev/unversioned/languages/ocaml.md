---
source_url: https://zed.dev/docs/languages/ocaml
source_hash: sha256:5f8c7d8a7ad29b6ff19800c95f1257a3aced4d135060ef7fadc841465a0eb834
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# OCaml

OCaml 支持可通过 [OCaml 扩展](https://github.com/zed-extensions/ocaml)获得。

- Tree-sitter：[tree-sitter/tree-sitter-ocaml](https://github.com/tree-sitter/tree-sitter-ocaml)
- 语言服务器：[ocaml/ocaml-lsp](https://github.com/ocaml/ocaml-lsp)

## 设置说明

如果你已经搭好开发环境，可以跳到[启动 Zed](#launching-zed)

### 使用 Opam

Opam 是 OCaml 的官方包管理器，强烈推荐用它来开始使用 OCaml。要开始使用 Opam，请按其[这里](https://ocaml.org/install)提供的说明操作。

按照说明安装好 opam 并创建带有你开发环境的 switch 后，就可以继续了。

### 启动 Zed

现在你应该已经安装了 `ocamllsp`，可以在终端中运行下面的命令来确认

```sh
ocamllsp --help
```

如果你看到帮助信息，说明一切就绪。如果没有，请重新查看 `ocamllsp` 的安装说明，确认它已正确安装。

解决了这一点，我们就可以启动 Zed 了。考虑到 OCaml 包管理器的工作方式，我们需要你从终端启动 Zed，因此请确保你已安装 [Zed cli](https://zed.dev/features#cli)（如果还没有的话）。

安装好 cli 后，只需在终端中进入你的项目并运行

```sh
zed .
```

现在你应该就有一个支持 OCaml 的 Zed 在运行了，无需任何额外设置。
