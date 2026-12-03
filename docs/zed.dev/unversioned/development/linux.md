---
source_url: https://zed.dev/docs/development/linux
source_hash: sha256:6c042d9bc3d67a79004a5046905ea3ab9cae384c639ecc9dc1efae0b37c77748
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 为 Linux 构建 Zed

## 仓库

克隆 [Zed 仓库](https://github.com/zed-industries/zed)。

## 依赖

- 安装 [rustup](https://www.rust-lang.org/tools/install)

- 安装必要的系统库：

  ```sh
  script/linux
  ```

  如果你更愿意手动安装系统库，可以在 `script/linux` 文件中找到所需的软件包列表。

## 从源码构建

依赖安装完成后，你就可以用 [Cargo](https://doc.rust-lang.org/cargo/) 构建 Zed 了。

编辑器的 debug 构建：

```sh
cargo run
```

运行测试：

```sh
cargo test --workspace
```

在 release 模式下，主要的用户界面是 `cli` crate。你可以在开发时这样运行它：

```sh
cargo run -p cli
```

## 安装开发构建

你可以这样在本机安装本地构建：

```sh
./script/install-linux
```

这会以 release 模式构建 `zed` 和 `cli`，把二进制安装到 `~/.local/bin/zed`，并把 `.desktop` 文件安装到 `~/.local/share`。

## Wayland 与 X11

Zed 同时支持 X11 和 Wayland。默认情况下，我们在运行时选择能找到的那个。如果你在 Wayland 上却想以 X11 模式运行，请使用环境变量 `WAYLAND_DISPLAY=''`。

## 打包 Zed 的注意事项

本节面向打包 Zed 的发行版维护者。

### 技术要求

Zed 有两个主要二进制文件：

- 你需要构建 `crates/cli`，并让它的二进制以 `zed` 为名出现在 `$PATH` 中。
- 你需要构建 `crates/zed` 并把它放到 `$PATH/to/cli/../../libexec/zed-editor`。例如，如果你要把 cli 放在 `~/.local/bin/zed`，就把 zed 放在 `~/.local/libexec/zed-editor`。由于一些 Linux 发行版（尤其是 Arch）不鼓励使用 `libexec`，你也可以把这个二进制放在 `$PATH/to/cli/../../lib/zed/zed-editor`（例如 `~/.local/lib/zed/zed-editor`）。
- 如果你要提供 `.desktop` 文件，可以在 `crates/zed/resources/zed.desktop.in` 中找到模板，并使用 `envsubst` 填入所需的值。该文件还应重命名为 `$APP_ID.desktop`，以便让文件[遵循 FreeDesktop 标准](https://github.com/zed-industries/zed/issues/12707#issuecomment-2168742761)。你还应让这个 desktop 文件可执行（`chmod 755`）。
- 你需要确保安装了必要的库。你可以在自己的系统上[检查构建出的二进制](https://github.com/zed-industries/zed/blob/935cf542aebf55122ce6ed1c91d0fe8711970c82/script/bundle-linux#L65-L67)来获取当前列表。
- 完整构建脚本的示例见 [script/bundle-linux](https://github.com/zed-industries/zed/blob/935cf542aebf55122ce6ed1c91d0fe8711970c82/script/bundle-linux)。
- 你可以禁用 Zed 的自动更新，并通过用环境变量 `ZED_UPDATE_EXPLANATION` 构建（或运行）Zed，为尝试手动更新 Zed 的用户提供说明。例如：`ZED_UPDATE_EXPLANATION="Please use flatpak to update zed."`。
- 请务必把 `crates/zed/RELEASE_CHANNEL` 文件的内容更新为 'nightly'、'preview' 或 'stable'，且不带换行。这会让 Zed 使用凭据管理器记住用户的登录状态。

### 其他需要注意的事项

Zed 迭代很快，而发行版维护者往往有不同约束和优先级。以下几点描述了当前的取舍：

- Zed 是一个快速发展的项目。我们通常每周发布 2-3 个构建，以解决报告的问题并交付较大的改动。
- Linux 系统上可能还有其他几个 `zed` 二进制（[1](https://openzfs.github.io/openzfs-docs/man/v2.2/8/zed.8.html)、[2](https://zed.brimdata.io/docs/commands/zed)）。如果你想因为这些问题重命名我们的 CLI 二进制，我们建议使用 `zedit`、`zeditor` 或 `zed-cli`。
- Zed 会像 rustup/rbenv/pyenv 那样自动安装常见开发者工具。这一行为在[这里](https://github.com/zed-industries/zed/issues/12589)讨论过。
- 用户可以在本地以及从 [zed-industries/extensions](https://github.com/zed-industries/extensions) 安装扩展。扩展可能会安装语言服务器等额外工具。计划中的安全改进在[这里](https://github.com/zed-industries/zed/issues/12358)跟踪。
- Zed 默认会连接若干在线服务（AI、遥测、协作）。AI 和遥测可以由你的用户通过他们的 zed 设置或修改我们的[默认设置文件](https://github.com/zed-industries/zed/blob/main/assets/settings/default.json)来禁用。
- 由于上述几点，Zed 目前在沙箱中表现不佳。参见[这个讨论](https://github.com/zed-industries/zed/pull/12006#issuecomment-2130421220)。

## Flatpak

> Zed 当前的 Flatpak 集成会在启动时退出沙箱。依赖 Flatpak 沙箱的工作流可能无法按预期工作。

要在本地构建并安装 Flatpak 软件包，请按以下步骤操作：

1. 按[这里](https://flathub.org/setup)的说明为你的发行版安装 Flatpak。
2. 运行 `script/flatpak/deps` 脚本以安装所需依赖。
3. 运行 `script/flatpak/bundle-flatpak`。
4. 现在软件包已安装，并在 `target/release/{app-id}.flatpak` 处有可用的 bundle。

## 内存分析

[`heaptrack`](https://github.com/KDE/heaptrack) 对诊断内存泄漏很有用。安装它：

```sh
$ sudo apt install heaptrack heaptrack-gui
$ cargo install cargo-heaptrack
```

然后，在挂载分析器的情况下构建并运行 Zed：

```sh
$ cargo heaptrack -b zed
```

当这个 zed 实例退出时，终端输出会包含一条命令，用于运行 `heaptrack_interpret` 把 `*.raw.zst` 性能分析数据转换为 `*.zst` 文件，该文件可以交给 `heaptrack_gui` 查看。

## Perf 记录

如何从正在运行的 Zed 实例获取带解析符号的火焰图。当 Zed 占用大量 CPU 时使用这一方法。它对卡死没有帮助。

### 事发期间

- 用以下命令找到 PID（进程 ID）：
  `ps -eo size,pid,comm | grep zed | sort | head -n 1 | cut -d ' ' -f 2`
  或者在 htop/btop/top 之类工具中找到 RAM 占用最高的 `zed-editor` 的 PID。

- 安装 perf：
  在 Ubuntu（及其衍生版）上运行 `sudo apt install linux-tools`。

- 记录 perf：
  运行 `sudo perf record -g --call-graph dwarf -p <pid you just found>`，等几秒收集数据，然后按 Ctrl+C。此时你应该有一个 `perf.data` 文件。
  `--call-graph dwarf` 选项会记录每个被采样函数的调用者，并通过剥离后的 release 二进制中保留的 `.eh_frame` 数据展开调用栈；没有帧指针时，单纯的 `-g` 无法工作。

- 把输出文件改为归用户所有：
  运行 `sudo chown $USER:$USER perf.data`

- 获取构建信息：
  再次运行 zed 并在命令面板中输入 <code class="hljs">zed: about</code> 获取确切的提交。

`perf.data` 文件可以连同确切的提交一起发送给 Zed。

### 事后

这可以由 Zed 员工完成。

已发布的 Linux 二进制会被剥离，但每次发布的未剥离二进制都归档在 Sentry 中（由 `script/bundle-linux` 上传）。
在 Sentry 项目的 Debug Files 页面中下载它（按发布版本或二进制的 build id 搜索），然后继续下面的 `perf buildid-cache` 步骤。
剥离会保留 build id，因此下载的二进制与用户的 `perf.data` 匹配。

或者，用符号重新构建二进制：

- 检出之前找到的提交并修改 `Cargo.toml`。
  应用以下 diff，然后做一次 release 构建。

```diff
[profile.release]
-debug = "limited"
+debug = "full"
```

- 把符号添加到 perf 数据库：
  `perf buildid-cache -v -a <path to release zed binary>`

- 从数据库中解析符号：
  `perf inject -i perf.data -o perf_with_symbols.data`

- 安装 flamegraph：
  `cargo install cargo-flamegraph`

- 渲染火焰图：
  `flamegraph --perfdata perf_with_symbols.data`

## 故障排查

### Cargo 报错称某个依赖使用了不稳定特性

尝试 `cargo clean` 然后 `cargo build`。
