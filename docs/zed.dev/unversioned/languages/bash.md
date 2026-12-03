---
source_url: https://zed.dev/docs/languages/bash
source_hash: sha256:2f3f6325e09098c363508bf1c37ab12ace3ef07fcc179947d0457357918806ac
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Bash

Zed 原生支持 Bash。

- Tree-sitter：[tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash)
- 语言服务器：[bash-lsp/bash-language-server](https://github.com/bash-lsp/bash-language-server)

## 配置

强烈建议安装 `shellcheck`，因为 `bash-language-server` 依赖它来提供诊断。

### 安装 `shellcheck`：

```sh
brew install shellcheck             # macOS (HomeBrew)
apt-get install shellcheck          # Ubuntu/Debian
pacman -S shellcheck                # ArchLinux
dnf install shellcheck              # Fedora
yum install shellcheck              # CentOS/RHEL
zypper install shellcheck           # openSUSE
choco install shellcheck            # Windows (Chocolatey)
```

并确认它可以从你的 path 中访问：

```sh
which shellcheck
shellcheck --version
```

如果你希望自定义所报告的警告/错误，只需创建一个 `.shellcheckrc` 文件。你可以把它放在项目根目录或主目录（`~/.shellcheckrc`）中。见：[shellcheck 文档](https://github.com/koalaman/shellcheck/wiki/Ignore#ignoring-one-or-more-types-of-errors-forever)了解详情。

### 另见：

- [Zed 文档：语言支持：Shell 脚本](./sh.md)
