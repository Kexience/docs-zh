---
source_url: https://zed.dev/docs/languages/sml
source_hash: sha256:14e583db82570e8c037ed4a81b3bfb5c9042985253431b483c829857a965fe5b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Standard ML

Standard ML 支持可通过社区维护的 [Standard ML 扩展](https://github.com/omarjatoi/zed-sml)获得。

- Tree-sitter：[MatthewFluet/tree-sitter-sml](https://github.com/MatthewFluet/tree-sitter-sml)
- 语言服务器：[Millet](https://github.com/azdavis/millet)

## 设置

1. 安装一个 Standard ML 实现（例如 [SML/NJ](https://www.smlnj.org/) 或 [MLton](http://mlton.org/)）以编译并运行你的代码。
2. [安装 Millet](https://github.com/azdavis/millet#install) 并确保 `millet-ls` 在你的 `$PATH` 中。

## 项目设置

对于有多个源文件的项目，Millet 期望有一个根组文件。在你在 Zed 中打开的目录里创建 `millet.toml`：

```toml
version = 1
[workspace]
root = "sources.mlb"
```

根文件必须是 [ML Basis (MLB)](http://mlton.org/MLBasis) 文件（`.mlb`，配合 MLton 使用）或 [SML/NJ Compilation Manager (CM)](https://www.smlnj.org/doc/CM/new.pdf) 文件（`.cm`，配合 SML/NJ 使用）。从根文件无法传递到达的文件不会被分析。更多选项见 [Millet 手册](https://github.com/azdavis/millet/blob/main/docs/manual.md)。
