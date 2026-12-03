---
source_url: https://zed.dev/docs/languages/sh
source_hash: sha256:795aec02904d07a032bca5a4678ef89aaf5c28ddf0ad78738e09a7446722268c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Shell 脚本

Shell 脚本（bash、zsh、dash、sh）由 Zed 原生支持。

- Tree-sitter：[tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash)

## 设置

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Shell Script 下配置设置，或添加到你的设置文件：

```json 
  "languages": {
    "Shell Script": {
      "tab_size": 2,
      "hard_tabs": false
    }
  }
```

### 格式化

Zed 支持使用 [`shfmt`](https://github.com/mvdan/sh) 之类的外部工具自动格式化 Shell 脚本。

1. 安装 `shfmt`：

```sh
brew install shfmt            # macos (homebrew)
sudo apt-get install shfmt    # debian/ubuntu
dnf install shfmt             # fedora
yum install shfmt             # redhat
pacman -Sy shfmt              # archlinux
choco install shfmt           # windows (chocolatey)
```

2. 确保 `shfmt` 在你的路径中可用，并检查版本：

```sh
which shfmt
shfmt --version
```

3. 在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Shell Script 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "Shell Script": {
      "format_on_save": "on",
      "formatter": {
        "external": {
          "command": "shfmt",
          // Change `--indent 2` to match your preferred tab_size
          "arguments": ["--filename", "{buffer_path}", "--indent", "2"]
        }
      }
    }
  }
```

## 另见：

- [Zed 文档：语言支持：Bash](./bash.md)
- [Zed 文档：语言支持：Env](./env.md)
- [Zed 文档：语言支持：Fish](./fish.md)
