---
source_url: https://opencode.ai/docs/plugins/
source_hash: sha256:e8244263e1f08b84f78a28f6729e9d87751d5b3e360c5027adf0c61b0bb8860a
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# 插件

将已发布的包、带版本的包、作用域包或本地插件目录添加到 `opencode.json(c)`。

## 配置

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-plugin",
    "opencode-acme-plugin@1.2.0",
    "@acme/opencode-plugin",
    "./plugins/local",
    "../shared/plugin",
    "/absolute/path/plugin",
    "file:///home/me/plugins/local",
    {
      "package": "@acme/opencode-plugin",
      "options": {
        "agent": "reviewer",
        "strict": true,
      },
    },
  ],
}
```

相对路径从包含该条目的配置文件所在位置解析。

配置的本地路径必须是目录。指向单个文件的路径会被跳过。有关 OpenCode 如何在目录中查找各个部分，请参阅[加载](../build/plugins/index.md#load)。

来自适用配置文件的插件数组按优先级从低到高应用，而不是相互替换。

```text
~/.config/opencode/opencode.jsonc
./opencode.jsonc
./.opencode/opencode.jsonc
```

## 发现

OpenCode 还会从每个已发现的 `.opencode/plugins/` 目录中加载直接的 `.ts` 和 `.js` 文件以及直接子级插件包目录。

```text
.opencode/
└── plugins/
    ├── concise.ts
    ├── reviewer.js
    └── acme-package/
```

全局插件在 OpenCode 配置目录下使用相同的发现布局。

```text
~/.config/opencode/plugins/
```

项目根目录 `opencode.json(c)` 旁的 `plugins/` 目录不会被自动发现；请显式配置其插件目录，或将其移到 `.opencode/` 下。

```jsonc title="opencode.jsonc"
{
  "plugins": ["./plugins/local"]
}
```

## 控制

插件条目按顺序处理。在 ID 或通配符前加 `-` 可禁用它，使用 `*` 表示所有插件，使用 `.*` 匹配某个 ID 前缀。后面的 ID 会重新启用插件。

```jsonc title="opencode.jsonc"
{
  "plugins": ["*", "-opencode.provider.*", "opencode.provider.openai", "-acme.reviewer"]
}
```

要禁用添加到新 fork 的提示，请将 `"-opencode.fork-notice"` 添加到 `plugins`。

两个内置插件会忽略移除操作，以便仓库无法关闭[策略](../policies/index.md)强制执行：`opencode.config.policy` 和 `opencode.provider.opencode`，后者是传递组织策略的 Console 连接。

## 管理

使用 CLI 安装、列出、检查、更新或移除全局包插件。

```sh
opencode plugin add opencode-acme-plugin@1.2.0
opencode plugin list
opencode plugin list --builtin
opencode plugin check
opencode plugin update
opencode plugin update opencode-acme-plugin
opencode plugin remove opencode-acme-plugin@1.2.0
```

`plugin check` 检查服务端、仅 GUI 和仅 TUI 的包插件是否有更新。`plugin update` 更新所有过时的包；传入已配置的包目标可仅检查或更新该包。本地插件和精确的包修订版本会被跳过。

当包声明了要跟随的目标时，它会自行更新：`name@latest`、版本范围（如 `name@^1.2.0`、`name@~1.2.0`、`name@1.x` 或 `name@>=1.2.0 <2`）、Git 分支（如 `github:acme/plugin#main`）或 Git `semver:` 范围。OpenCode 会在启动时以及每 24 小时检查一次，安装较新版本并重新加载它。版本范围只会移动到该范围内的版本。如果新版本加载失败，旧版本会继续运行并保持安装状态。

裸名称（`name`）或仓库（`github:acme/plugin`）会停留在其安装的版本上。其他 npm 标签（如 `name@next`）和 Git 标签也是如此。`plugin check` 仍会报告它们的更新，`plugin update` 会安装这些更新。精确版本和提交哈希会被固定。

包安装接受带版本、标签或范围的 npm 名称，以及兼容 npm 的 Git 包规范。Git 仓库可以使用托管平台快捷写法、HTTPS 或 SSH，包括可通过现有 Git 凭据访问的私有仓库。

```sh
opencode plugin add @acme/opencode-plugin@latest
opencode plugin add github:acme/opencode-plugin
opencode plugin add git+ssh://git@github.com/acme/opencode-plugin.git#main
opencode plugin add 'github:acme/plugins#main::path:packages/opencode-plugin'
```

支持分支、标签、完整提交哈希，以及 npm 的 `::path:` 仓库子目录选择器。请直接配置本地路径；`plugin add` 不接受 tarball 和 npm 别名目标。

## 重新加载

受监视配置目录下的更改会自动重新加载。服务端启动时会立即加载缓存的包插件，在后台安装缺失的包，并检查未固定的 npm 和 Git 插件是否有更新。精确的 npm 版本和完整的 Git 提交哈希会保持固定。对未监视的本地依赖项的更改可能仍需要重启 OpenCode。

```sh
touch .opencode/plugins/concise/index.ts
opencode service restart
```

## 桌面端

导出指向 `plugin.toml` 的 `./gui-experimental` 的插件还会向 OpenCode Desktop 添加面板、命令或设置。该应用从全局 `opencode.json(c)`、经你批准后生效的本地项目 `opencode.json(c)` 文件，以及 `~/.config/opencode/plugins` 等本地文件夹加载 GUI 插件。

```jsonc title="~/.config/opencode/opencode.jsonc"
{
  "plugins": ["opencode-acme-plugin"],
}
```

当选择应用自身的服务端时，**Settings > Extensions > Plugins** 会列出它们。插件的开关只会关闭其桌面端 UI，**Reload** 会在失败后再次加载它。要关闭整个插件，请将 `-` 及其 ID 添加到 `plugins`，例如 `"-acme"`。

## 终端

仅 TUI 插件单独配置，并在连接到远程服务端时保持活动。

```json title="cli.json"
{
  "plugins": ["opencode-acme-cli"]
}
```

<Card title="Build a plugin" href="../build/plugins/index.md">
  创建可添加工具、hooks、集成、命令、agent 及其他行为的插件。
</Card>
