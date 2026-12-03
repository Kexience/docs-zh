---
source_url: https://zed.dev/docs/languages/r
source_hash: sha256:d762611a4ac5e5e14c750c68f50f7672a454417b32235bc71efd36078534c903
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# R

R 支持可通过多个 R Zed 扩展获得：

- [ocsmit/zed-r](https://github.com/ocsmit/zed-r)

  - Tree-sitter：[r-lib/tree-sitter-r](https://github.com/r-lib/tree-sitter-r)
  - 语言服务器：[REditorSupport/languageserver](https://github.com/REditorSupport/languageserver)

- [posit-dev/air](https://github.com/posit-dev/air/tree/main/editors/zed)
  - 格式化器：[posit-dev/air](https://posit-dev.github.io/air/)

## 安装

1. [下载并安装 R](https://cloud.r-project.org/)。
2. 安装 R 包 `languageserver` 和 `lintr`：

```R
install.packages("languageserver")
install.packages("lintr")
```

3. 通过 Zed 的扩展管理器安装 [R](https://github.com/ocsmit/zed-r) 扩展，以获得基本的 R 语言支持（语法高亮、tree-sitter 支持）以及 [REditorSupport/languageserver](https://github.com/REditorSupport/languageserver) 支持。

4. 通过 Zed 的扩展管理器安装 [Air](https://posit-dev.github.io/air/) 扩展，以便通过 Air 格式化 R 代码。

## Lint

`REditorSupport/languageserver` 捆绑了对 linter [r-lib/lintr](https://github.com/r-lib/lintr) 的支持。可以通过在项目内（或主目录中以获得全局默认值）使用 `.lintr` 来配置它。

```r
linters: linters_with_defaults(
    line_length_linter(120),
    commented_code_linter = NULL
  )
exclusions: list(
    "inst/doc/creating_linters.R" = 1,
    "inst/example/bad.R",
    "tests/testthat/exclusions-test"
  )
```

或者把它排除在所有 lint 之外，

```r
exclusions: list(".")
```

选项的完整列表请参见[使用 lintr](https://lintr.r-lib.org/articles/lintr.html)，

## 格式化

### Air

[Air](https://posit-dev.github.io/air/) 为 R 提供代码格式化，包括保存时格式化支持。[Air 的 Zed 文档](https://posit-dev.github.io/air/editor-zed.html)包含在 Zed 中运行 Air 的最新建议。

请确保你同时安装了 [ocsmit/zed-r](https://github.com/ocsmit/zed-r) 扩展（用于让 Zed 具备通用的 R 语言感知）和 [Air](https://posit-dev.github.io/air/) 扩展。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > R 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "R": {
      "language_servers": ["air"]
    }
  }
}
```

如果你使用 `REditorSupport/languageserver` 中的 `"r_language_server"`，但仍希望用 Air 进行格式化，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > R 下配置，或添加到你的设置文件：

```json 
{
  "languages": {
    "R": {
      "language_servers": ["air", "r_language_server"],
      "use_on_type_format": false
    }
  }
}
```

注意 `"air"` 必须排在这个列表的最前面，否则会通过 `"r_language_server"` 调用 [r-lib/styler](https://github.com/r-lib/styler)。

`"r_language_server"` 提供的输入时格式化与 Air 的格式规则不同。要完全避免这一点并让 Air 全权负责格式化你的 R 文件，还要按上面的示例设置 `"use_on_type_format": false`。

#### 配置 Air

Air 可以通过放在项目根文件夹中的 `air.toml` 文件进行最低限度的配置：

```toml
[format]
line-width = 80
indent-width = 2
```

更多细节请参见 Air 关于[配置](https://posit-dev.github.io/air/configuration.html)的文档。

### Styler

`REditorSupport/languageserver` 捆绑了对格式化器 [r-lib/styler](https://github.com/r-lib/styler) 的支持。关于如何自定义其行为，请参见[自定义 Styler](https://cran.r-project.org/web/packages/styler/vignettes/customizing_styler.html)。

<!--
待办：让这部分可用

### REditorSupport/languageserver 配置

你可以通过 Zed 项目设置 `.zed/settings.json` 或 Zed 用户设置 `~/.config/zed/settings.json` 配置 [R languageserver 设置](https://github.com/REditorSupport/languageserver#settings)：

例如，禁用 Lintr lint 并关闭代码片段建议（两者默认启用）：

```json 
{
  "lsp": {
    "r_language_server": {
      "settings": {
        "r": {
          "lsp": {
            "diagnostics": false,
            "snippet_support": false
          }
        }
      }
    }
  }
}
```

-->

<!--
待办：R REPL 文档

## REPL

### 安装 Ark

要在 R 中使用 [Zed REPL](../repl.md)，你需要安装 [Ark](https://github.com/posit-dev/ark)，这是一个用于 Jupyter 应用的 R 内核。
你可以从 [Ark GitHub Releases](https://github.com/posit-dev/ark/releases) 下载最新版本，然后把 `ark` 二进制文件解压到 `PATH` 中的某个目录。

例如，安装最新的非调试构建：

```sh
# macOS
cd /tmp
curl -L -o ark-latest-darwin.zip \
    $(curl -s "https://api.github.com/repos/posit-dev/ark/releases/latest" | \
    jq -r '.assets[] | select(.name | contains("darwin-universal") and (contains("debug") | not)) | .browser_download_url')
unzip ark-latest-darwin.zip ark
sudo mv /tmp/ark /usr/local/bin/
```

```sh
# Linux X86_64
cd /tmp
curl -L -o ark-latest-linux.zip \
    $(curl -s "https://api.github.com/repos/posit-dev/ark/releases/latest" \
        | jq -r '.assets[] | select(.name | contains("linux-x64") and (contains("debug") | not)) | .browser_download_url'
    )
unzip ark-latest-linux.zip ark
sudo mv /tmp/ark /usr/local/bin/
```

-->
