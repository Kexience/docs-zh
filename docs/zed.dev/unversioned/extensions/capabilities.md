---
source_url: https://zed.dev/docs/extensions/capabilities
source_hash: sha256:76fb1cf9e1c26cd2377f74a35acf21f796a5ea8275ad9a490ad2113219160fc4
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 扩展能力

Zed 扩展能够执行的操作由能力（capability）系统管辖。

## 限制能力

作为用户，你可以选择限制授予扩展的能力。

这通过 `granted_extension_capabilities` 设置项控制。

限制或移除某项能力后，当扩展在没有足够能力的情况下尝试调用对应的扩展 API 时，会返回错误。

例如，要只允许从 GitHub 下载文件，为 `download_file` 能力设置 `host`：

```diff
{
  "granted_extension_capabilities": [
    { "kind": "process:exec", "command": "*", "args": ["**"] },
-   { "kind": "download_file", "host": "*", "path": ["**"] },
+   { "kind": "download_file", "host": "github.com", "path": ["**"] },
    { "kind": "npm:install", "package": "*" }
  ]
}
```

如果你不希望扩展能够执行 _任何_ 能力，可以移除所有已授予的能力：

```json
{
  "granted_extension_capabilities": []
}
```

> 请注意，这很可能使许多扩展无法工作，至少在其默认配置下如此。

## 能力

### `process:exec`

`process:exec` 能力授予扩展使用 [`zed_extension_api::process::Command`](https://docs.rs/zed_extension_api/latest/zed_extension_api/process/struct.Command.html) 调用命令的能力。

#### 示例

允许用任意参数执行任意命令：

```toml
{ kind = "process:exec", command = "*", args = ["**"] }
```

允许用任意参数执行特定命令（例如 `gem`）：

```toml
{ kind = "process:exec", command = "gem", args = ["**"] }
```

### `download_file`

`download_file` 能力授予扩展使用 [`zed_extension_api::download_file`](https://docs.rs/zed_extension_api/latest/zed_extension_api/fn.download_file.html) 下载文件的能力。

#### 示例

允许下载任意文件：

```toml
{ kind = "download_file", host = "*", path = ["**"] }
```

允许从 `github.com` 下载任意文件：

```toml
{ kind = "download_file", host = "github.com", path = ["**"] }
```

允许从特定的 GitHub 仓库下载任意文件：

```toml
{ kind = "download_file", host = "github.com", path = ["zed-industries", "zed", "**"] }
```

### `npm:install`

`npm:install` 能力授予扩展使用 [`zed_extension_api::npm_install_package`](https://docs.rs/zed_extension_api/latest/zed_extension_api/fn.npm_install_package.html) 安装 npm 包的能力。

#### 示例

允许安装任意 npm 包：

```toml
{ kind = "npm:install", package = "*" }
```

允许安装特定的 npm 包（例如 `typescript`）：

```toml
{ kind = "npm:install", package = "typescript" }
```
