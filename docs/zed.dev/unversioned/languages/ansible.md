---
source_url: https://zed.dev/docs/languages/ansible
source_hash: sha256:337455a72aa08786b9daded3d0aa3081d9d56170837754423bd64738844d8a35
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Ansible

Zed 对 Ansible 的支持由社区维护的 [Ansible 扩展](https://github.com/kartikvashistha/zed-ansible)提供。

- Tree-sitter：[zed-industries/tree-sitter-yaml](https://github.com/zed-industries/tree-sitter-yaml)
- 语言服务器：[ansible/vscode-ansible](https://github.com/ansible/vscode-ansible/tree/main/packages/ansible-language-server)

## 设置

### 文件识别

为避免错误处理非 Ansible 的 YAML 文件，Ansible 语言默认不与任何文件扩展名关联。

要改变这一行为，你可以在项目内的 Zed 设置（`.zed/settings.json`）或 Zed 用户设置（`~/.config/zed/settings.json`）中添加 `"file_types"` 段，以匹配你的文件夹/命名约定。例如：

```json 
{
  "file_types": {
    "Ansible": [
      "**.ansible.yml",
      "**.ansible.yaml",
      "**/defaults/*.yml",
      "**/defaults/*.yaml",
      "**/meta/*.yml",
      "**/meta/*.yaml",
      "**/tasks/*.yml",
      "**/tasks/*.yaml",
      "**/handlers/*.yml",
      "**/handlers/*.yaml",
      "**/group_vars/*.yml",
      "**/group_vars/*.yaml",
      "**/host_vars/*.yml",
      "**/host_vars/*.yaml",
      "**/playbooks/*.yml",
      "**/playbooks/*.yaml",
      "**playbook*.yml",
      "**playbook*.yaml"
    ]
  }
}
```

请根据你的需要随意修改此列表。

#### 清单文件（Inventory）

如果你的 inventory 文件是 YAML 格式，你可以：

- 通过在 inventory 文件顶部添加以下注释，把 `ansible-lint` 的 inventory JSON schema 附加到它上面：

```yml
# yaml-language-server: $schema=https://raw.githubusercontent.com/ansible/ansible-lint/main/src/ansiblelint/schemas/inventory.json
```

- 或者，在你的 Zed 设置中配置 YAML 语言服务器设置，为所有匹配你 inventory 模式的 inventory 文件设置该 schema（[参考](./yaml.md)）：

```json 
{
  "lsp": {
    "yaml-language-server": {
      "settings": {
        "yaml": {
          "schemas": {
            "https://raw.githubusercontent.com/ansible/ansible-lint/main/src/ansiblelint/schemas/inventory.json": [
              "./inventory/*.yaml",
              "hosts.yml"
            ]
          }
        }
      }
    }
  }
}
```

### LSP 配置

默认情况下，以下配置会传给 Ansible 语言服务器。它恰好与 [nvim-lspconfig](https://github.com/neovim/nvim-lspconfig/blob/03bc581e05e81d33808b42b2d7e76d70adb3b595/lua/lspconfig/configs/ansiblels.lua) 为 Ansible 语言服务器设置的默认值一致：

```json
{
  "ansible": {
    "ansible": {
      "path": "ansible"
    },
    "executionEnvironment": {
      "enabled": false
    },
    "python": {
      "interpreterPath": "python3"
    },
    "validation": {
      "enabled": true,
      "lint": {
        "enabled": true,
        "path": "ansible-lint"
      }
    }
  }
}
```

> **注意：** 要让 lint 生效，请确保 `ansible-lint` 已安装并能在你的 `$PATH` 中找到。

需要时，上述任何默认设置都可以在你的 Zed 设置文件的 `"lsp"` 段下覆盖。例如：

```json 
{
  "lsp": {
    // The Zed Ansible extension prefixes all settings with `ansible`
    // so use `ansible.path` instead of `ansible.ansible.path`.
    "ansible-language-server": {
      "settings": {
        "ansible": {
          "path": "ansible"
        },
        "executionEnvironment": {
          "enabled": false
        },
        "python": {
          "interpreterPath": "python3"
        },
        "validation": {
          "enabled": false,
          "lint": {
            "enabled": false,
            "path": "ansible-lint"
          }
        }
      }
    }
  }
}
```

可传给该服务器的选项/设置完整列表可在该项目的页面[这里](https://github.com/ansible/vscode-ansible/blob/main/docs/als/settings.md)找到。
