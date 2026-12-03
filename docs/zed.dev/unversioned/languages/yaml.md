---
source_url: https://zed.dev/docs/languages/yaml
source_hash: sha256:c3d728d9b5f47808a019a8fd3e92e2371db2fea8a21b1a5e61397c376b28abe3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# YAML

Zed 原生支持 YAML。

- Tree-sitter：[zed-industries/tree-sitter-yaml](https://github.com/zed-industries/tree-sitter-yaml)
- 语言服务器：[redhat-developer/yaml-language-server](https://github.com/redhat-developer/yaml-language-server)

## 配置

你可以把各种 [yaml-language-server 设置](https://github.com/redhat-developer/yaml-language-server?tab=readme-ov-file#language-server-settings)加到 Zed settings.json 中 `lsp` 键下的 `yaml-language-server` 段里。

你可以用相对路径配置自定义 YAML schema。Zed 会相对于项目根目录解析路径：

```json 
  "lsp": {
    "yaml-language-server": {
      "settings": {
        "yaml": {
          "keyOrdering": true,
          "format": {
            "singleQuote": true
          },
          "schemas": {
              "https://getcomposer.org/schema.json": ["/*"],
              "./schemas/kubernetes.yaml": "k8s/**/*.yaml",
              "~/global-schemas/docker-compose.yaml": "docker-compose*.yml"
          }
        }
      }
    }
  }
```

以 `./` 开头的路径相对于工作树根目录解析。以 `~/` 开头的路径会展开到你的主目录。

注意，设置键必须嵌套，因此 `yaml.keyOrdering` 要写成 `{"yaml": { "keyOrdering": true }}`。

## 格式化

默认情况下，Zed 使用 Prettier 格式化 YAML 文件。

### Prettier 格式化

你可以自定义 Prettier 的格式化行为。例如要在 yaml 文件中使用单引号，请把以下内容加到 `.prettierrc` 配置文件：

```json
{
  "overrides": [
    {
      "files": ["*.yaml", "*.yml"],
      "options": {
        "singleQuote": false
      }
    }
  ]
}
```

### yaml-language-server 格式化

要改用 `yaml-language-server` 而不是 Prettier 来格式化 YAML，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > YAML 下配置，或添加到你的设置文件：

```json 
  "languages": {
    "YAML": {
      "formatter": "language_server"
    }
  }
```

## Schema

默认情况下，yaml-language-server 会尝试为给定的 yaml 文件确定正确的 schema，并从 [Json Schema Store](https://schemastore.org/) 获取相应的 JSON Schema。

你可以通过 `schemas` 设置键（见上文示例）覆盖任何自动检测到的 schema，或通过在 yaml 文件顶部用 modeline 注释提供[内联 schema](https://github.com/redhat-developer/yaml-language-server#using-inlined-schema) 引用：

```yaml
# yaml-language-server: $schema=https://www.schemastore.org/github-action.json
name: Issue Assignment
on:
  issues:
    types: [opened]
```

如有需要，你可以禁用从 JSON Schema Store 自动检测和获取 schema：

```json 
  "lsp": {
    "yaml-language-server": {
      "settings": {
        "yaml": {
          "schemaStore": {
            "enable": false
          }
        }
      }
    }
  }
```

## 自定义标签

yaml-language-server 支持[自定义标签](https://github.com/redhat-developer/yaml-language-server#adding-custom-tags)，可用于在运行时向你的 yaml 文件注入自定义的应用功能。

例如 Amazon CloudFormation YAML 使用了许多自定义标签，要支持这些标签，你可以把以下内容加到 settings.json：

```json 
  "lsp": {
    "yaml-language-server": {
      "settings": {
        "yaml": {
          "customTags": [
            "!And scalar",
            "!And mapping",
            "!And sequence",
            "!If scalar",
            "!If mapping",
            "!If sequence",
            "!Not scalar",
            "!Not mapping",
            "!Not sequence",
            "!Equals scalar",
            "!Equals mapping",
            "!Equals sequence",
            "!Or scalar",
            "!Or mapping",
            "!Or sequence",
            "!FindInMap scalar",
            "!FindInMap mapping",
            "!FindInMap sequence",
            "!Base64 scalar",
            "!Base64 mapping",
            "!Base64 sequence",
            "!Cidr scalar",
            "!Cidr mapping",
            "!Cidr sequence",
            "!Ref scalar",
            "!Ref mapping",
            "!Ref sequence",
            "!Sub scalar",
            "!Sub mapping",
            "!Sub sequence",
            "!GetAtt scalar",
            "!GetAtt mapping",
            "!GetAtt sequence",
            "!GetAZs scalar",
            "!GetAZs mapping",
            "!GetAZs sequence",
            "!ImportValue scalar",
            "!ImportValue mapping",
            "!ImportValue sequence",
            "!Select scalar",
            "!Select mapping",
            "!Select sequence",
            "!Split scalar",
            "!Split mapping",
            "!Split sequence",
            "!Join scalar",
            "!Join mapping",
            "!Join sequence",
            "!Condition scalar",
            "!Condition mapping",
            "!Condition sequence"
          ]
        }
      }
    }
  }
```
