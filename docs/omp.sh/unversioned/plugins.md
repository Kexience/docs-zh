---
source_url: https://omp.sh/docs/plugins
source_hash: sha256:b0528289adbdaaf228d3ac7aaece28b7a9645e604ea03c965cd73f0125443ba9
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 插件与市场

> 安装打包好的技能、命令、智能体、工具和 MCP 服务器，并保持它们更新。

插件是一个向 omp 一次添加多样东西的包：技能、斜杠命令、子代理、规则、钩子、工具，以及 MCP 或语言服务器配置。想要别人维护的一组相关行为时，安装一个。

市场是插件的目录，通常是一个 Git 仓库。添加一次市场，之后用短名安装它的插件。omp 读取与 Claude Code 相同的目录格式，所以 Claude Code 市场可直接使用。

> **警告：** 插件是受信任的代码。插件能以你的权限运行命令、读文件、使用网络。omp 不审查也不沙箱它们。只从你信任的发布者安装。

## 安装第一个插件

在会话里添加一个市场、浏览它并安装插件：

```text
/marketplace add anthropics/claude-plugins-official
/marketplace
```

`/marketplace` 打开一个浏览器，列出你添加的目录里的每个插件。选一个即可安装。

或者按名字安装：

```text
/marketplace install code-review@claude-plugins-official
/reload-plugins
```

插件总是以 `name@marketplace` 命名。`/reload-plugins` 之后，插件的技能和命令在当前会话里可用。

同样的步骤在 shell 里也有效：

```sh
omp plugin marketplace add anthropics/claude-plugins-official
omp plugin discover claude-plugins-official
omp plugin install code-review@claude-plugins-official
```

## 选择插件的作用范围

| 作用域 | 参数 | 作用于 |
|---|---|---|
| 用户 | `--scope user` | 每个项目。这是默认。 |
| 项目 | `--scope project` | 仅当前项目。 |

```text
/marketplace install --scope project code-review@claude-plugins-official
```

如果插件在两个作用域都装了，omp 加载项目那份。被禁用的项目副本不会隐藏用户副本。两者都存在时，传 `--scope` 说明你要启用、禁用、升级或卸载哪一份。

项目作用域控制插件在哪里加载，不限制插件能做什么。

## 添加市场

`/marketplace add` 接受这些来源：

| 来源 | 示例 |
|---|---|
| GitHub 仓库 | `anthropics/claude-plugins-official` |
| Git URL | `https://github.com/org/repo` 或 `git@github.com:org/repo.git` |
| 以 `.json` 结尾的目录 URL | `https://plugins.example.com/marketplace.json` |
| 本地目录 | `./my-marketplace`、`~/my-marketplace` 或绝对路径 |

添加市场只拉取它的目录，在你安装插件之前什么都不会装。

| 命令 | 作用 |
|---|---|
| `/marketplace list` | 列出你添加的市场。 |
| `/marketplace discover [marketplace]` | 列出可用插件，可选指定一个市场。 |
| `/marketplace update [name]` | 为一个或全部市场拉取最新目录。 |
| `/marketplace remove <name>` | 移除一个市场。你从它安装的插件保持已安装。 |

omp 没有中央商店。`/marketplace discover` 只搜索你添加的目录。市场来源请从发布者自己的站点或仓库获取。

## 从 npm、Git 或本地文件夹安装

插件不必来自市场。在 shell 里：

```sh
omp plugin install @scope/plugin@1.2.3
omp plugin install 'github:org/repo#v1.4.0'
omp plugin install 'https://github.com/org/repo.git#v1.4.0'
omp plugin install ./path/to/plugin
```

`gitlab:`、`bitbucket:`、`codeberg:` 和 `sourcehut:` 前缀的用法与 `github:` 相同。本地路径是链接而不是复制，所以你对文件夹的修改在下次重载时生效。`omp plugin link <path>` 做同样的事。

这些插件总是为每个项目安装。`--scope` 只适用于市场插件。

加 `--dry-run` 可看安装会做什么而不改动任何东西。`omp install <source>` 是 `omp plugin install` 的简写。

## 查看已安装内容

```text
/plugins
```

`/plugins` 列出每个已安装插件及其版本、作用域和是否被禁用。`/extensions` 打开一个仪表板，列出 omp 发现的内容，例如技能、钩子、MCP 服务器和上下文文件，各带来源和一个关闭开关。

在 shell 里，`omp plugin list` 打印同样的列表。加 `--json` 供脚本使用。

## 关闭与打开插件

禁用插件可停止加载它，而不删除它的文件或设置：

```text
/plugins disable code-review@claude-plugins-official
/plugins enable code-review@claude-plugins-official
```

两个命令都会刷新当前会话。在 shell 里用 `omp plugin disable <plugin>` 和 `omp plugin enable <plugin>`。

有些 npm 插件有可选功能，可以单独开关：

```sh
omp plugin features @scope/plugin
omp plugin features @scope/plugin --enable search,web
omp plugin features @scope/plugin --disable web
```

想在安装时挑功能，把它们放进方括号并给参数加引号：`omp plugin install '@scope/plugin[search,web]'`。`[*]` 表示全部功能，`[]` 表示都不要。

声明设置的插件用 `omp plugin config` 存储它们：

```sh
omp plugin config list @scope/plugin
omp plugin config set @scope/plugin apiKey sk-example
```

## 更新插件

更新市场和升级插件是两步。前者拉取目录，后者替换已安装的代码。

```text
/marketplace update
/marketplace upgrade
/reload-plugins
```

`/marketplace upgrade` 升级每个在其目录里有更新版本的市场插件。传 `name@marketplace` 只升级一个。在 shell 里，`omp update --plugins` 做同样的事，`omp update --plugins --check` 列出会有什么变化。

对 npm 和 Git 插件，按包名升级，或安装指定版本：

```sh
omp plugin upgrade @scope/plugin
omp plugin install @scope/plugin@1.3.0
```

`upgrade` 把 npm 插件移到最新发布版本，并按你安装时的 ref 重新拉取 Git 插件。

omp 启动时也会检查插件更新：

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `marketplace.autoUpdate` | `notify` | `off` 不检查。`notify` 在启动时刷新目录但不安装任何东西；运行 `/marketplace upgrade` 应用更新。`auto` 检查并安装更新。 |

想先读每一处改动再让它运行，就用 `off`。`auto` 会让发布者不经提示就把新代码送到你这里。

## 移除插件

```text
/marketplace uninstall code-review@claude-plugins-official
```

不带名字的 `/marketplace uninstall` 打开选择器。在 shell 里：

```sh
omp plugin uninstall code-review@claude-plugins-official
omp plugin uninstall @scope/plugin
```

移除市场不会卸载它的插件。如果你不再信任该来源，先卸载它们。

## 重载还是重启

对插件的改动不一定能到达已经在运行的会话。

| 你改了什么 | 这样做 |
|---|---|
| 技能、斜杠命令、子代理或 MCP 服务器 | 运行 `/reload-plugins`。 |
| 钩子、自定义工具或扩展代码 | 重启 omp。 |
| 在 shell 里做的任何改动 | 在打开的会话里运行 `/reload-plugins`，或重启它们。 |

`/reload-plugins` 会报告 **Reloaded skills, slash commands, task agents, and MCP servers. Extension hooks and tools are unchanged; restart omp to apply their changes.** 拿不准时就重启。

## 安装前检查插件

- 确认仓库或域名属于你预期的发布者。
- 读市场的目录文件，并追踪每个插件的来源。你信任的目录也可能指向别人的仓库。
- 查看插件的钩子、服务器命令和扩展代码。
- 先在项目作用域试。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 市场添加成功但没出现插件 | 运行 `/marketplace update <name>`，然后 `/marketplace discover <name>`。用目录声明的名字，它可能与仓库名不同。 |
| 找不到目录 | 仓库根需要 `.omp-plugin/marketplace.json` 或 `.claude-plugin/marketplace.json`。相对本地路径请以 `./` 开头。 |
| 已安装的插件没有任何作用 | 运行 `/marketplace installed` 确认名字和作用域，然后 `/reload-plugins`。若插件添加钩子或工具，重启 omp。 |
| `/marketplace update` 没改变插件 | 它只拉取目录。运行 `/marketplace upgrade name@marketplace`。 |
| `omp plugin install name@marketplace` 去找 npm 包 | 先用 `omp plugin marketplace add` 添加市场。用 `omp plugin marketplace list` 核对名字。 |
| npm 插件加载失败 | 运行 `omp plugin doctor` 检查插件目录和已安装的包。加 `--fix` 让它修复能修的部分。 |

## 相关

- [扩展 omp 的方式](extend.md)：在插件、技能、MCP 服务器和扩展之间做选择。
- [技能](skills.md)：多数插件附带的操作手册。
- [MCP 服务器](mcp.md)：插件可以添加的服务器。
- [编写扩展](extension-authoring.md)：构建并发布你自己的插件或市场。
