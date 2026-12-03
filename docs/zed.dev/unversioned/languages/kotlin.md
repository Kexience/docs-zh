---
source_url: https://zed.dev/docs/languages/kotlin
source_hash: sha256:9bf54f3a25f0ea81ece44c60da3cb9ede181d4152b79d1b1b74404f9b6bfcc08
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Kotlin

Zed 中的 Kotlin 语言支持由社区维护的 [Kotlin 扩展](https://github.com/zed-extensions/kotlin)提供。
问题请反馈至：[https://github.com/zed-extensions/kotlin/issues](https://github.com/zed-extensions/kotlin/issues)

- Tree-sitter：[fwcd/tree-sitter-kotlin](https://github.com/fwcd/tree-sitter-kotlin)
- 语言服务器：[kotlin/kotlin-lsp](https://github.com/kotlin/kotlin-lsp)
- 备选语言服务器：[fwcd/kotlin-language-server](https://github.com/fwcd/kotlin-language-server)

## Kotlin LSP

[Kotlin LSP](https://github.com/kotlin/kotlin-lsp) 是 JetBrains 构建的 Kotlin 官方语言服务器。它默认被使用。

它会被自动下载和更新。如果你希望改用手动安装的版本，请在 `settings.json` 中把路径设为发布产物中的 `kotlin-lsp.sh` 脚本：

```json 
{
  "lsp": {
    "kotlin-lsp": {
      "binary": {
        "path": "path/to/kotlin-lsp.sh",
        "arguments": ["--stdio"]
      }
    }
  }
}
```

注意，`kotlin-lsp.sh` 脚本需要在解压后的发布 zip 文件中运行，不应移动到其他位置。

## Kotlin Language Server

社区维护的 [Kotlin Language Server](https://github.com/fwcd/kotlin-language-server) 可以在 `settings.json` 中显式启用，用来替代 Kotlin LSP：

```json 
{
  "languages": {
    "Kotlin": {
      "language_servers": ["kotlin-language-server", "!kotlin-lsp", "..."]
    }
  }
}
```

### 配置

工作区配置选项可以通过 `settings.json` 中的 lsp
设置传递给语言服务器。

lsp `settings` 的完整列表可以在
[这里](https://github.com/fwcd/kotlin-language-server/blob/main/server/src/main/kotlin/org/javacs/kt/Configuration.kt)
的 `class Configuration` 下找到，初始化选项在 `class InitializationOptions` 下。

#### JVM Target

下面的示例把 JVM target 从 `default`（即 1.8）改为
`17`：

```json 
{
  "lsp": {
    "kotlin-language-server": {
      "settings": {
        "compiler": {
          "jvm": {
            "target": "17"
          }
        }
      }
    }
  }
}
```

#### JAVA_HOME

要使用特定的 java 安装，只需用下面的方式指定 `JAVA_HOME` 环境变量：

```json 
{
  "lsp": {
    "kotlin-language-server": {
      "binary": {
        "env": {
          "JAVA_HOME": "/Users/whatever/Applications/Work/Android Studio.app/Contents/jbr/Contents/Home"
        }
      }
    }
  }
}
```
