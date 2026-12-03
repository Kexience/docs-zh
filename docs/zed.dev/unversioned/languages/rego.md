---
source_url: https://zed.dev/docs/languages/rego
source_hash: sha256:5192ac71eff42dacd4bba7c398d8f5d2846971b1279188d8885e53a3f47520c5
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Rego

Zed 中的 Rego 语言支持由社区维护的 [Rego 扩展](https://github.com/open-policy-agent/zed-rego)提供。

- Tree-sitter：[FallenAngel97/tree-sitter-rego](https://github.com/FallenAngel97/tree-sitter-rego)
- 语言服务器：[open-policy-agent/regal](https://github.com/open-policy-agent/regal)

## 安装

该扩展使用 [Regal](https://www.openpolicyagent.org/projects/regal/language-server) 语言服务器。如果 `regal` 在你的 PATH 中，Zed 会使用它；否则该扩展会自动下载它。更多信息见[快速开始](https://www.openpolicyagent.org/projects/regal#getting-started)说明。

## 配置

该扩展的行为在 `.regal/config.yaml` 文件中配置。下面是一个示例配置，它禁用 `todo-comment` 规则、自定义 `line-length` 规则，并为 `opa-fmt` 规则忽略测试文件：

```yaml
rules:
  style:
    todo-comment:
      # don't report on todo comments
      level: ignore
    line-length:
      # custom rule configuration
      max-line-length: 100
      # warn on too long lines, but don't fail
      level: warning
    opa-fmt:
      # not needed as error is the default, but
      # being explicit won't hurt
      level: error
      # files can be ignored for any individual rule
      # in this example, test files are ignored
      ignore:
        files:
          - "*_test.rego"
```

更多信息见 Regal 的[配置文档](https://www.openpolicyagent.org/projects/regal/configuration)。
