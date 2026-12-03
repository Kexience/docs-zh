---
source_url: https://zed.dev/docs/reference/cli
source_hash: sha256:50dc19853554c9b8817250fbc9e7c8ef5fe2881a30294dece98d1695a494c9dd
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# CLI 参考

使用 Zed 的命令行接口（CLI）打开文件和目录、与其他工具集成，以及从脚本中控制 Zed。

## 安装

**macOS：** 从命令面板（<kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd>）运行 <code class="hljs">cli: install cli binary</code> 命令，把 `zed` CLI 安装到 `/usr/local/bin/zed`。

**Linux：** CLI 随 Zed 软件包一起提供。二进制名称可能因发行版而异（通常是 `zed` 或 `zeditor`）。

**Windows：** CLI 随 Zed 一起提供。把 Zed 的安装目录添加到 PATH，或使用 `zed.exe` 的完整路径。

## 用法

```sh
zed [OPTIONS] [PATHS]...
```

## 打开文件与目录

打开文件：

```sh
zed myfile.txt
```

把目录作为工作区打开：

```sh
zed ~/projects/myproject
```

打开多个文件或目录：

```sh
zed file1.txt file2.txt ~/projects/myproject
```

在指定的行和列打开文件：

```sh
zed myfile.txt:42        # Open at line 42
zed myfile.txt:42:10     # Open at line 42, column 10
```

## 选项

### `-w`、`--wait`

等待所有打开的文件关闭后 CLI 才退出。打开目录时，会等到该窗口关闭。

这对于把 Zed 与那些期望编辑器阻塞到编辑完成的工具集成很有用（例如 `git commit`）：

```sh
export EDITOR="zed --wait"
git commit  # Opens Zed and waits for you to close the commit message file
```

### `-n`、`--new`

在新的工作区窗口中打开路径，即使这些路径已经在现有窗口打开：

```sh
zed -n ~/projects/myproject
```

### `-a`、`--add`

把路径添加到现有项目中，优先选择匹配的项目，然后是
聚焦窗口的活动本地项目。如果没有打开任何本地项目，
则打开新窗口：

```sh
zed -a newfile.txt
```

### `-r`、`--reuse`

复用现有窗口，用新路径替换它当前的工作区：

```sh
zed -r ~/projects/different-project
```

### `-e`、`--existing`

在现有 Zed 窗口中打开路径，而不是创建新窗口：

```sh
zed -e myfile.txt
```

默认情况下（不带 `-n`、`-a`、`-r` 或 `-e`），目录会在当前窗口的侧栏中打开。你可以用 `cli_default_open_behavior` 设置修改这一默认行为。更多细节请参见[窗口与项目](../windows-and-projects.md)。

### `--diff <OLD_PATH> <NEW_PATH>`

打开比较两个文件的差异视图。可以多次指定：

```sh
zed --diff file1.txt file2.txt
zed --diff old.rs new.rs --diff old2.rs new2.rs
```

### `--foreground`

以前台方式运行 Zed，保持终端附着。便于调试：

```sh
zed --foreground
```

### `--user-data-dir <DIR>`

为所有用户数据（数据库、扩展、日志）使用自定义目录，而不是默认位置：

```sh
zed --user-data-dir ~/.zed-custom
```

默认位置：

- **macOS：** `~/Library/Application Support/Zed`
- **Linux：** `$XDG_DATA_HOME/zed`（通常是 `~/.local/share/zed`）
- **Windows：** `%LOCALAPPDATA%\Zed`

### `-v`、`--version`

打印 Zed 版本并退出：

```sh
zed --version
```

### `--completions <SHELL>`

为 `zed` CLI 生成 shell 补全：

#### Bash

添加到 `~/.bashrc`：

```bash
eval "$(zed --completions bash)"
```

#### Elvish

添加到 `~/.config/elvish/rc.elv`：

```elvish
set edit:completion:arg-completer[zed] = { |@args|
    eval (zed --completions elvish | slurp)
    $edit:completion:arg-completer[zed] $@args
}
```

#### Fish

添加到 `~/.config/fish/config.fish`：

```fish
zed --completions fish | source
```

#### Nushell

添加到 `~/.config/nushell/config.nu`：

```nu
mkdir ($nu.data-dir | path join "vendor/autoload")
^zed --completions nushell | save --force ($nu.data-dir | path join "vendor/autoload/zed.nu")
```

#### Powershell

添加到 `$PROFILE`：

```powershell
(&zed --completions powershell) | Out-String | Invoke-Expression
```

#### Zsh

添加到 `~/.zshrc`：

```zsh
eval "$(zed --completions zsh)"
```

### `--uninstall`

卸载 Zed 并删除所有相关文件（仅 macOS 和 Linux）：

```sh
zed --uninstall
```

### `--zed <PATH>`

为 Zed 应用或二进制指定自定义路径：

```sh
zed --zed /path/to/Zed.app myfile.txt
```

## 从标准输入读取

通过把 `-` 作为路径传入，从 stdin 读取内容：

```sh
echo "Hello, World!" | zed -
cat myfile.txt | zed -
ps aux | zed -
```

这会用 stdin 的内容创建一个临时文件并在 Zed 中打开它。

## URL 处理

CLI 可以打开 `zed://`、`file://` 和 `ssh://` URL：

```sh
zed zed://settings
zed file:///Users/whatever/.zshrc
zed ssh://me@example.com/abs/path
zed ssh://me@example.com:/abs/path
zed ssh://me@example.com/~/project
zed ssh://me@example.com:~/project
```

## 把 Zed 用作默认编辑器

把 Zed 设为 Git 及其他工具的默认编辑器：

```sh
export EDITOR="zed --wait"
export VISUAL="zed --wait"
```

把这些行添加到你的 shell 配置文件中（例如 `~/.bashrc`、`~/.zshrc`）。

## macOS：切换发布渠道

在 macOS 上，你可以把渠道名称作为第一个参数传入，以启动特定的发布渠道：

```sh
zed --stable myfile.txt
zed --preview myfile.txt
zed --nightly myfile.txt
```

## WSL 集成（Windows）

在 Windows 上，CLI 支持打开 WSL 发行版中的路径。从 WSL 内部启动 Zed 时会自动处理这一点。

## 退出码

| 代码 | 含义                              |
| ---- | --------------------------------- |
| `0`  | 成功                              |
| `1`  | 错误（详细信息打印到 stderr）      |

使用 `--wait` 时，退出码反映文件是否在关闭前被保存。
