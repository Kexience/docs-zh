---
source_url: https://zed.dev/docs/languages/php
source_hash: sha256:940743d6302978f8ea5a3db85c34457866fb9f55522cdc52b1ec3c79adc4cf62
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# PHP

PHP 支持可通过 [PHP 扩展](https://github.com/zed-extensions/php)获得。

- Tree-sitter：[tree-sitter/tree-sitter-php](https://github.com/tree-sitter/tree-sitter-php)
- 语言服务器：[phpactor/phpactor](https://github.com/phpactor/phpactor)
- 备选语言服务器：[bmewburn/vscode-intelephense](https://github.com/bmewburn/vscode-intelephense/)

## 安装 PHP

PHP 扩展要求已安装 PHP 并且它在你 `PATH` 中可用：

```sh
# macOS via Homebrew
brew install php

# Debian/Ubuntu
sudo apt-get install php-cli

# CentOS 8+/RHEL
sudo dnf install php-cli

# Arch Linux
sudo pacman -S php

# check PHP path
## macOS and Linux
which php

## Windows
where php
```

## 选择语言服务器

PHP 扩展使用 [LSP 语言服务器](https://microsoft.github.io/language-server-protocol)，默认是 Phpactor。如果你想使用 Zed 支持的其他语言服务器（例如 Intelephense、PHP Tools 或 PHPantom），请务必遵循相关文档来完成接入。

### Intelephense

[Intelephense](https://intelephense.com/) 是一款采用免费增值模式的 [专有](https://github.com/bmewburn/vscode-intelephense/blob/master/LICENSE.txt#L29) PHP 语言服务器。某些功能需要购买[高级许可证](https://intelephense.com/buy)。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > PHP 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "PHP": {
      "language_servers": [
        "intelephense",
        "!phpactor",
        "!phptools",
        "!phpantom",
        "..."
      ]
    }
  }
}
```

要使用高级功能，你可以把许可证文件放在主目录中：macOS 和 Linux 上是 `~/intelephense/licence.txt`，Windows 上是 `%USERPROFILE%/intelephense/licence.txt`。

或者，你可以把许可证密钥或包含许可证密钥的文件路径作为初始化选项传入。为此，请把以下内容添加到你的 `settings.json`：

```json 
{
  "lsp": {
    "intelephense": {
      "initialization_options": {
        "licenceKey": "/path/to/licence.txt"
      }
    }
  }
}
```

### PHP Tools

[PHP Tools](https://www.devsense.com/) 是一款提供免费和高级功能的专有语言服务器。你需要[购买许可证](https://www.devsense.com/en/purchase)才能激活高级功能。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > PHP 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "PHP": {
      "language_servers": [
        "phptools",
        "!intelephense",
        "!phpactor",
        "!phpantom",
        "..."
      ]
    }
  }
}
```

要使用高级功能，你可以在 `settings.json` 的 `initialization_options` 中添加许可证：

```json 
{
  "lsp": {
    "phptools": {
      "initialization_options": {
        "0": "your_license_key"
      }
    }
  }
}
```

或者在项目的 `.env` 文件中设置环境变量 `DEVSENSE_PHP_LS_LICENSE`。

```env
DEVSENSE_PHP_LS_LICENSE="your_license_key"
```

更多细节请查看 [PHP Tools for Zed](https://docs.devsense.com/other/zed/) 的文档。

### Phpactor

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > PHP 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "PHP": {
      "language_servers": [
        "phpactor",
        "!intelephense",
        "!phptools",
        "!phpantom",
        "..."
      ]
    }
  }
}
```

### PHPantom

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > PHP 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "PHP": {
      "language_servers": [
        "phpantom",
        "!phpactor",
        "!intelephense",
        "!phptools",
        "..."
      ]
    }
  }
}
```

## PHPDoc

Zed 支持 PHPDoc 注释的语法高亮。

- Tree-sitter：[claytonrcarter/tree-sitter-phpdoc](https://github.com/claytonrcarter/tree-sitter-phpdoc)

## 调试

PHP 扩展通过 Xdebug 为 PHP 提供调试适配器。有几种使用方式：

```json
[
  {
    "label": "PHP: Listen to Xdebug",
    "adapter": "Xdebug",
    "request": "launch",
    "port": 9003
  },
  {
    "label": "PHP: Debug this test",
    "adapter": "Xdebug",
    "request": "launch",
    "program": "vendor/bin/phpunit",
    "args": ["--filter", "$ZED_SYMBOL"]
  }
]
```

以下是常见的排查建议，供你遇到问题时参考：

- 确保你为正在运行的 PHP 版本安装了 Xdebug。
- 确保 Xdebug 被配置为在 `debug` 模式下运行。
- 确保 Xdebug 确实启动了调试会话。
- 确保 Xdebug 与 Zed 之间的主机和端口一致。
- 在你尝试调试的页面中使用 `xdebug_info()` 函数查看诊断日志。

## 在 PHP 中使用 Tailwind CSS 语言服务器

要在 PHP 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道去哪里查找 CSS 类，方法是把以下内容添加到你的 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "php": "html"
        },
        "experimental": {
          "classRegex": [
            "class=\"([^\"]*)\"",
            "class='([^']*)'",
            "class=\\\"([^\\\"]*)\\\""
          ]
        }
      }
    }
  }
}
```

有了这些设置，你就能在 PHP 文件内 HTML 属性中获得 Tailwind CSS 类的补全。示例：

```php
<?php
// PHP file with HTML:
?>
<div class="flex items-center <completion here>">
  <p class="text-lg font-bold <completion here>">Hello World</p>
</div>
```

### Laravel/Blade

对于 Laravel/Blade 文件，你可能需要额外配置来处理 Blade 指令：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "php": "html",
          "blade": "html"
        },
        "experimental": {
          "classRegex": [
            "class=\"([^\"]*)\"",
            "class='([^']*)'",
            "class=\\\"([^\\\"]*)\\\"",
            "@class\\(\\[([^\\]]*)\\]\\)"
          ]
        }
      }
    }
  }
}
```

这也会在如下 Blade 指令中提供补全：

```blade
{{-- Blade file --}}
<div class="flex {{ $customClass }} <completion here>">
  @class(['flex', 'items-center', '<completion here>'])
</div>
```
