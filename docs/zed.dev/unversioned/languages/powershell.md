---
source_url: https://zed.dev/docs/languages/powershell
source_hash: sha256:224c8df9ab9504373599fdd76609521e593f0896f4072615eba2e839fb8b74d4
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# PowerShell

Zed 中的 PowerShell 语言支持由社区维护的 [Zed PowerShell 扩展](https://github.com/wingyplus/zed-powershell)提供。请将问题反馈至：[github.com/wingyplus/zed-powershell/issues](https://github.com/wingyplus/zed-powershell/issues)

- Tree-sitter：[airbus-cert/tree-sitter-powershell](https://github.com/airbus-cert/tree-sitter-powershell)
- 语言服务器：[PowerShell/PowerShellEditorServices](https://github.com/PowerShell/PowerShellEditorServices)

## 设置

### 安装 PowerShell 7+ {#powershell-install}

- macOS：`brew install powershell/tap/powershell`
- Alpine：[在 Alpine Linux 上安装 PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/install-alpine)
- Debian：[在 Debian Linux 上安装 PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/install-debian)
- RedHat：[在 RHEL 上安装 PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/install-rhel)
- Ubuntu：[在 RHEL 上安装 PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/install-ubuntu)
- Windows：[在 Windows 上安装 PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/install/installing-powershell-on-windows)

Zed PowerShell 扩展默认会使用你 path 中的 `pwsh` 可执行文件。

### 安装 PowerShell Editor Services（可选） {#powershell-editor-services}

Zed PowerShell 扩展会尝试自动下载 [PowerShell Editor Services](https://github.com/PowerShell/PowerShellEditorServices)。

如果你想使用特定的二进制文件，可以在 Zed 的 settings.json 中指定：

```json 
  "lsp": {
    "powershell-es": {
      "binary": {
        "path": "/path/to/PowerShellEditorServices"
      }
    }
  }
```
