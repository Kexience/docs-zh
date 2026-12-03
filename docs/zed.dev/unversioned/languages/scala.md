---
source_url: https://zed.dev/docs/languages/scala
source_hash: sha256:6c8a4177f4826df837cd95cfe3b2361c5440e438a2983058e0bcfa5bb9333a2c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Scala

Zed 中的 Scala 语言支持由社区维护的 [Scala 扩展](https://github.com/scalameta/metals-zed)提供。
请把问题报告到：[https://github.com/scalameta/metals-zed/issues](https://github.com/scalameta/metals-zed/issues)

- Tree-sitter：[tree-sitter/tree-sitter-scala](https://github.com/tree-sitter/tree-sitter-scala)
- 语言服务器：[scalameta/metals](https://github.com/scalameta/metals)

## 设置

- 用 `cs setup`（Coursier）安装 Scala：https://www.scala-lang.org/download/
  - `brew install coursier/formulas/coursier && cs setup`
- REPL（Almond）配置说明 https://almond.sh/docs/quick-start-install
  - `brew install --cask temurin`（Eclipse 基金会官方 OpenJDK 二进制）
  - `brew install coursier/formulas/coursier && cs setup`
  - `coursier launch --use-bootstrap almond -- --install`

## 配置

Metals 语言服务器的行为可以通过以下方式控制：

- `.scalafix.conf` 文件 - 见 [Scalafix 配置](https://scalacenter.github.io/scalafix/docs/users/configuration.html)
- `.scalafmt.conf` 文件 - 见 [Scalafmt 配置](https://scalameta.org/scalafmt/docs/configuration.html)

你可以把这些文件放在项目根目录，或在 Metals 配置中指定它们的位置。更多信息见 [Metals 用户配置](https://scalameta.org/metals/docs/editors/user-configuration)。

<!--
TBD: Provide LSP configuration example for metals in Zed settings.json. metals.{javaHome,excludedPackages,customProjectRoot} etc.
-->
