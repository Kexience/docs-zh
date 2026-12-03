---
source_url: https://zed.dev/docs/languages/ruby
source_hash: sha256:3c4eeabae36eb4ff8c83a68ca7eb6bcfef544abffd0f4f40531dc5890c59b80e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Ruby

Ruby 支持可通过 [Ruby 扩展](https://github.com/zed-extensions/ruby)获得。

- Tree-sitters：
  - [tree-sitter-ruby](https://github.com/tree-sitter/tree-sitter-ruby)
  - [tree-sitter-embedded-template](https://github.com/tree-sitter/tree-sitter-embedded-template)
- 语言服务器：
  - [ruby-lsp](https://github.com/Shopify/ruby-lsp)
  - [solargraph](https://github.com/castwide/solargraph)
  - [rubocop](https://github.com/rubocop/rubocop)
  - [Herb](https://herb-tools.dev)
  - [kanayago](https://github.com/S-H-GAMELINKS/kanayago)
  - [fuzzy-ruby-server](https://github.com/doompling/fuzzy_ruby_server)
- 调试适配器：[`rdbg`](https://github.com/ruby/debug)

Ruby 扩展还为 ERB 文件提供支持。

## 语言服务器

Ruby 有多种可用的语言服务器。Zed 支持以下两种：

- [solargraph](https://github.com/castwide/solargraph)
- [ruby-lsp](https://github.com/Shopify/ruby-lsp)

它们的功能集有重叠，都提供自动补全、诊断、代码操作等，具体用哪一个由你决定。注意你不能同时使用两者。

除了这两个语言服务器，Zed 还支持：

- [rubocop](https://github.com/rubocop/rubocop)，它是 Ruby 的静态代码分析器和 linter。底层上 Zed 也把它当作语言服务器使用，但它的功能与 solargraph 和 ruby-lsp 互补。
- [sorbet](https://sorbet.org/)，它是 Ruby 的静态类型检查器，带有自定义的渐进式类型系统。
- [steep](https://github.com/soutaro/steep)，它是使用 Ruby Signature (RBS) 的 Ruby 静态类型检查器。
- [Herb](https://herb-tools.dev)，它是 ERB 文件的语言服务器。
- [kanayago](https://github.com/S-H-GAMELINKS/kanayago)，它是一个把 Ruby 解析器作为 gem 提供的 Ruby 语言服务器。
- [fuzzy-ruby-server](https://github.com/doompling/fuzzy_ruby_server)，它是面向大型代码库的 Ruby 语言服务器，使用全文搜索来提供快速、模糊、接近 Ruby 行为的结果。

配置语言服务器时，用 'dev: Open Language Server Logs' 命令打开 LSP 日志窗口会很有帮助。然后你可以选择对应的语言实例查看已记录的信息。

## 配置语言服务器

[Ruby 扩展](https://github.com/zed-extensions/ruby)同时支持 `solargraph` 和 `ruby-lsp` 语言服务器。

### 语言服务器启用逻辑

对于所有受支持的 Ruby 语言服务器（`solargraph`、`ruby-lsp`、`rubocop`、`sorbet` 和 `steep`），Ruby 扩展遵循以下启用顺序：

1. 如果该语言服务器出现在项目 `Gemfile` 中，将通过 `bundle exec` 使用它。
2. 如果 `Gemfile` 中没有，Ruby 扩展会在系统 `PATH` 中查找该可执行文件。
3. 如果两处都找不到，Ruby 扩展会自动把它安装为全局 gem（注意：这不会安装到你当前的 Ruby gemset）。

你可以在设置中把 `use_bundler` 设为 `false`，跳过第 1 步并强制使用系统中的可执行文件：

```json 
{
  "lsp": {
    "<SERVER_NAME>": {
      "settings": {
        "use_bundler": false
      }
    }
  }
}
```

### 使用 `solargraph`

`solargraph` 在 Ruby 扩展中默认启用。

### 使用 `ruby-lsp`

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Ruby 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": ["ruby-lsp", "!solargraph", "!rubocop", "..."]
    },
    // Enable herb and ruby-lsp for *.html.erb files
    "HTML+ERB": {
      "language_servers": ["herb", "ruby-lsp", "..."]
    },
    // Enable ruby-lsp for *.js.erb files
    "JS+ERB": {
      "language_servers": ["ruby-lsp", "..."]
    },
    // Enable ruby-lsp for *.yaml.erb files
    "YAML+ERB": {
      "language_servers": ["ruby-lsp", "..."]
    }
  }
}
```

这会禁用 `solargraph` 和 `rubocop`，并使用 `ruby-lsp`。

### 使用 `rubocop`

Ruby 扩展还为 `rubocop` 语言服务器提供支持，用于检测问题并自动修正。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Ruby 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": ["ruby-lsp", "rubocop", "!solargraph", "..."]
    }
  }
}
```

或者反过来，你可以禁用 `ruby-lsp` 并启用 `solargraph` 和 `rubocop`：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": ["solargraph", "rubocop", "!ruby-lsp", "..."]
    }
  }
}
```

## 配置 `solargraph`

Solargraph 默认禁用了格式化和诊断。我们可以通过把以下内容加到 `settings.json` 来让 Zed 启用它们：

```json 
{
  "lsp": {
    "solargraph": {
      "initialization_options": {
        "diagnostics": true,
        "formatting": true
      }
    }
  }
}
```

### 配置

Solargraph 从项目根目录下名为 `.solargraph.yml` 的文件读取配置。关于该文件的更多信息见 [Solargraph 配置文档](https://solargraph.org/guides/configuration)。

## 配置 `ruby-lsp`

你可以把 Ruby LSP 配置传给 `initialization_options`，例如

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": ["ruby-lsp", "!solargraph", "..."]
    }
  },
  "lsp": {
    "ruby-lsp": {
      "initialization_options": {
        "enabledFeatures": {
          // "someFeature": false
        }
      }
    }
  }
}
```

完整配置选项见 [Ruby LSP 网站](https://shopify.github.io/ruby-lsp/editors.html)。

LSP 的 `settings` 和 `initialization_options` 也可以按项目设置。例如要在某个项目中使用 [standardrb/standard](https://github.com/standardrb/standard) 作为格式化和 linter，请把以下内容加到项目仓库内的 `.zed/settings.json`：

```json 
{
  "lsp": {
    "ruby-lsp": {
      "initialization_options": {
        "formatter": "standard",
        "linters": ["standard"]
      }
    }
  }
}
```

## 配置 `rubocop` LSP

Rubocop 默认禁用了不安全的自动修正。我们可以通过把以下内容加到 `settings.json` 来让 Zed 启用它：

```json 
{
  "languages": {
    "Ruby": {
      // Use ruby-lsp as the primary language server and rubocop as the secondary.
      "language_servers": ["ruby-lsp", "rubocop", "!solargraph", "..."]
    }
  },
  "lsp": {
    "rubocop": {
      "initialization_options": {
        "safeAutocorrect": false
      }
    },
    "ruby-lsp": {
      "initialization_options": {
        "enabledFeatures": {
          "diagnostics": false
        }
      }
    }
  }
}
```

## 配置 Sorbet

[Sorbet](https://sorbet.org/) 是一个流行的 Ruby 静态类型检查器，其中包含语言服务器。

要启用 Sorbet，请把 `\"sorbet\"` 加到 Ruby 的 `language_servers` 列表中。如果 Sorbet 将作为你的主要 LSP，或者你打算把它与另一个 LSP 配合用于类型检查之类的特定功能，你可能需要禁用其他语言服务器。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Ruby 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": [
        "ruby-lsp",
        "sorbet",
        "!rubocop",
        "!solargraph",
        "..."
      ]
    }
  }
}
```

关于安装 Sorbet、在项目中配置它以及配置其行为的各方面内容，请参阅 [Sorbet 官方文档](https://sorbet.org/docs/overview)。

## 配置 Steep

[Steep](https://github.com/soutaro/steep) 是一个使用 RBS 文件定义类型的 Ruby 静态类型检查器。

要启用 Steep，请把 `\"steep\"` 加到 Ruby 的 `language_servers` 列表中。你可能需要根据期望的配置调整顺序或禁用其他 LSP。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Ruby 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": [
        "ruby-lsp",
        "steep",
        "!solargraph",
        "!rubocop",
        "..."
      ]
    }
  }
}
```

## 配置 Herb

`Herb` 对 `HTML+ERB` 语言默认启用。

## 在 Ruby 中使用 Tailwind CSS 语言服务器

要在 Ruby/ERB 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道到哪里查找 CSS 类名，把以下内容添加到 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "experimental": {
          "classRegex": ["\\bclass:\\s*['\"]([^'\"]*)['\"]"]
        }
      }
    }
  }
}
```

使用这些设置，你就能在 ERB 文件中的 HTML 属性里，以及 Ruby/ERB 字符串中 `class:` 键之后的位置获得 Tailwind CSS 类的补全。示例：

```rb
# Ruby file:
def method
  div(class: "pl-2 <completion here>") do
    p(class: "mt-2 <completion here>") { "Hello World" }
  end
end

# ERB file:
<%= link_to "Hello", "/hello", class: "pl-2 <completion here>" %>
<a href="/hello" class="pl-2 <completion here>">Hello</a>
```

## 运行测试

要在 Ruby 项目中运行测试，你可以在本地的 `.zed/tasks.json` 配置文件中设置自定义任务。这些任务可以定义为配合不同的测试框架工作，例如 Minitest、RSpec、quickdraw 和 tldr。下面是一些示例，展示如何设置这些任务以便在编辑器内运行测试。

### 配合 Rails 使用 Minitest

```json 
[
  {
    "label": "test $ZED_RELATIVE_FILE -n /$ZED_CUSTOM_RUBY_TEST_NAME/",
    "command": "bin/rails",
    "args": [
      "test",
      "$ZED_RELATIVE_FILE",
      "-n",
      "\"$ZED_CUSTOM_RUBY_TEST_NAME\""
    ],
    "cwd": "$ZED_WORKTREE_ROOT",
    "tags": ["ruby-test"]
  }
]
```

### Minitest

纯 minitest 不支持按行号运行测试，只支持按名称运行，因此我们需要改用 `$ZED_CUSTOM_RUBY_TEST_NAME`：

```json 
[
  {
    "label": "-Itest $ZED_RELATIVE_FILE -n /$ZED_CUSTOM_RUBY_TEST_NAME/",
    "command": "bundle",
    "args": [
      "exec",
      "ruby",
      "-Itest",
      "$ZED_RELATIVE_FILE",
      "-n",
      "\"$ZED_CUSTOM_RUBY_TEST_NAME\""
    ],
    "cwd": "$ZED_WORKTREE_ROOT",
    "tags": ["ruby-test"]
  }
]
```

### RSpec

```json 
[
  {
    "label": "test $ZED_RELATIVE_FILE:$ZED_ROW",
    "command": "bundle",
    "args": ["exec", "rspec", "\"$ZED_RELATIVE_FILE:$ZED_ROW\""],
    "cwd": "$ZED_WORKTREE_ROOT",
    "tags": ["ruby-test"]
  }
]
```

其他测试框架（例如 `quickdraw` 或 `tldr`）也可以使用类似的任务语法。

## 调试

Ruby 扩展提供了一个调试适配器，用于调试 Ruby 代码。在 Zed 中该适配器的名称（在 UI 和 `debug.json` 中）是 `rdbg`，底层使用 [`debug`](https://github.com/ruby/debug) gem。该扩展使用与语言服务器[相同的启用逻辑](#language-server-activation)。

### 示例

#### 调试 Ruby 脚本

```json 
[
  {
    "label": "Debug current file",
    "adapter": "rdbg",
    "request": "launch",
    "script": "$ZED_FILE",
    "cwd": "$ZED_WORKTREE_ROOT"
  }
]
```

#### 调试 Rails 服务器

```json 
[
  {
    "label": "Debug Rails server",
    "adapter": "rdbg",
    "request": "launch",
    "command": "./bin/rails",
    "args": ["server"],
    "cwd": "$ZED_WORKTREE_ROOT",
    "env": {
      "RUBY_DEBUG_OPEN": "true"
    }
  }
]
```

## 格式化器

### `erb-formatter`

要格式化 ERB 模板，你可以使用 `erb-formatter` 格式化器。该格式化器使用 [`erb-formatter`](https://rubygems.org/gems/erb-formatter) gem 来格式化 ERB 模板。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > HTML+ERB 下配置格式化，或添加到你的设置文件：

```json 
{
  "languages": {
    "HTML+ERB": {
      "formatter": {
        "external": {
          "command": "erb-formatter",
          "arguments": ["--stdin-filename", "{buffer_path}"]
        }
      }
    }
  }
}
```
