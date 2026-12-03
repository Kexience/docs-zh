---
source_url: https://zed.dev/docs/linux
source_hash: sha256:e2ea5e63609e27c6cceb34918e28d5653a4e7a4e25709d04663100c40d023d11
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Linux 上的 Zed

## 标准安装

[下载](https://zed.dev/download)页面上的安装脚本是安装 Zed 最快的方式：

```sh
curl -f https://zed.dev/install.sh | sh
```

我们还提供 Zed 的预览版构建，它比稳定版提前大约一周收到更新。你可以用它安装：

```sh
curl -f https://zed.dev/install.sh | ZED_CHANNEL=preview sh
```

该脚本安装的 Zed 最适合满足以下条件的系统：

- 有可用的 Vulkan 兼容 GPU（例如在 M 系列 MacBook 上运行的 Linux）
- 有系统级 glibc
  - x86_64（Intel/AMD）：glibc 版本 >= 2.31（Ubuntu 20 及更新版本）
  - aarch64（ARM）：glibc 版本 >= 2.35（Ubuntu 22 及更新版本）

NixOS 默认没有系统级 glibc。如果你想在 NixOS 上使用我们的构建，安装 [nix-ld](https://github.com/Mic92/nix-ld) 之类的 glibc 兼容层后它们也许可以工作。

以下情况你需要从源码构建：

- 64 位 Intel 或 64 位 ARM 以外的架构（例如 32 位或 RISC-V 机器）
- 所有架构上的 Redhat Enterprise Linux 8.x、Rocky Linux 8、AlmaLinux 8、Amazon Linux 2
- aarch64 上的 Redhat Enterprise Linux 9.x、Rocky Linux 9.3、AlmaLinux 8、Amazon Linux 2023（x86_x64 没问题）

## 在 Linux 上安装 Zed 的其他方式

Zed 是开源的，[你也可以从源码安装](development/linux.md)。

### 通过包管理器安装

针对各种 Linux 发行版和包管理器有若干第三方 Zed 软件包，有时名为 `zed-editor`。可用性因发行版而异，但你也许可以通过下列软件包之一安装 Zed：

- Arch：[`zed`](https://archlinux.org/packages/extra/x86_64/zed/)
- Arch（AUR）：[`zed-git`](https://aur.archlinux.org/packages/zed-git)、[`zed-preview`](https://aur.archlinux.org/packages/zed-preview)、[`zed-preview-bin`](https://aur.archlinux.org/packages/zed-preview-bin)
- Fedora/Ultramarine（Terra）：[`zed`](https://github.com/terrapkg/packages/tree/frawhide/anda/devs/zed/stable)、[`zed-preview`](https://github.com/terrapkg/packages/tree/frawhide/anda/devs/zed/preview)、[`zed-nightly`](https://github.com/terrapkg/packages/tree/frawhide/anda/devs/zed/nightly)
- Homebrew：[`zed`](https://formulae.brew.sh/cask/zed)、[`zed@preview`](https://formulae.brew.sh/cask/zed@preview)
- Manjaro：[`zed`](https://manjaristas.org/branch_compare?q=zed)
- Conda：[`zed`](https://anaconda.org/conda-forge/zed)
- Nix：`zed-editor`（[unstable](https://search.nixos.org/packages?channel=unstable&show=zed-editor)）
- Solus：[`zed`](https://github.com/getsolus/packages/tree/main/packages/z/zed)
- Parabola：[`zed`](https://www.parabola.nu/packages/extra/x86_64/zed/)
- ALT Linux（Sisyphus）：[`zed`](https://packages.altlinux.org/en/sisyphus/srpms/zed/)
- AOSC OS：[`zed`](https://packages.aosc.io/packages/zed)
- Flathub：[`dev.zed.Zed`](https://flathub.org/apps/dev.zed.Zed)

各种仓库中 Zed 软件包的最新列表请参见 [Repology](https://repology.org/project/zed-editor/versions)。

### 社区

安装第三方软件包时请留意，它可能不是完全最新的，也可能与我们打包的 Zed 略有差异（常见的改动是重命名二进制文件为 `zedit` 或 `zeditor`，以避免与其他软件包冲突）。

我们很乐意你帮助我们让每个人都能用上 Zed。如果你的包管理器还没有提供 Zed，而你想解决这个问题，我们有一些关于[如何做到](development/linux.md#notes-for-packaging-zed)的说明。

本节中的软件包为 Zed 提供二进制安装，但并非对应发行版内的官方软件包。这些软件包由社区成员维护，因此安装时应更加谨慎。

### 手动下载

如果你愿意，也可以下载我们预构建的 .tar.gz 来安装 Zed。这与安装脚本使用的是同一个产物，但你可以通过修改下面的说明来自定义安装位置：

下载 `.tar.gz` 文件：

- [zed-linux-x86_64.tar.gz](https://cloud.zed.dev/releases/stable/latest/download?asset=zed&arch=x86_64&os=linux&source=docs)
  （[预览版](https://cloud.zed.dev/releases/preview/latest/download?asset=zed&arch=x86_64&os=linux&source=docs)）
- [zed-linux-aarch64.tar.gz](https://cloud.zed.dev/releases/stable/latest/download?asset=zed&arch=aarch64&os=linux&source=docs)
  （[预览版](https://cloud.zed.dev/releases/preview/latest/download?asset=zed&arch=aarch64&os=linux&source=docs)）

然后确保压缩包中的 `zed` 二进制文件在你的 path 上。最简单的做法是解压压缩包并创建一个符号链接：

```sh
mkdir -p ~/.local
# extract zed to ~/.local/zed.app/
tar -xvf <path/to/download>.tar.gz -C ~/.local
# link the zed binary to ~/.local/bin (or another directory in your $PATH)
ln -sf ~/.local/zed.app/bin/zed ~/.local/bin/zed
```

如果你希望与兼容 XDG 的桌面环境集成，还需要安装 `.desktop` 文件：

```sh
install -D ~/.local/zed.app/share/applications/dev.zed.Zed.desktop -t ~/.local/share/applications
sed -i "s|Icon=zed|Icon=$HOME/.local/zed.app/share/icons/hicolor/512x512/apps/zed.png|g" ~/.local/share/applications/dev.zed.Zed.desktop
sed -i "s|Exec=zed|Exec=$HOME/.local/zed.app/bin/zed|g" ~/.local/share/applications/dev.zed.Zed.desktop
```

## 卸载 Zed

### 标准卸载

如果 Zed 是通过默认安装脚本安装的，只需给 `zed` shell 命令加上 `--uninstall` 参数即可卸载：

```sh
zed --uninstall
```

注意，这会卸载符号链接所指向的那个 Zed 变体。如果你有多个并行安装（例如同时安装了 Stable 和 Preview），则应改用其绝对路径，详见本节后面的说明。

如果没有错误，shell 随后会询问你是想保留偏好设置还是删除它们。做出选择后，你应该会看到 Zed 已成功卸载的消息。

如果无法在 PATH 中找到 `zed` shell 命令，你可以尝试下列命令之一：

```sh
$HOME/.local/bin/zed --uninstall
```

或者使用你安装位置的绝对路径，例如

```sh
$HOME/.local/zed.app/bin/zed --uninstall
```

第一种情况可能会失败，如果 `$HOME/.local/bin/zed` 与 `$HOME/.local/zed.app/bin/zed` 之间没有正确建立符号链接，或者符号链接被并行安装的不同版本 Zed 覆盖了。但只要 Zed 安装在默认位置，第二条命令就应该总能工作。

如果 Zed 安装到了其他位置（例如 `zed-preview.app` 变体），你必须调用该安装目录中的 `zed` 二进制文件，并按前面命令的相同格式给它传递 `--uninstall` 参数。

### 包管理器

如果 Zed 是通过包管理器安装的，请查阅该包管理器的文档了解如何卸载软件包。

## 故障排查

Linux 可在大量配置各异的系统上运行。我们主要在原生 Ubuntu 环境上测试 Zed，因为这是用户最常用的发行版。不过我们也期待它能在各种机器上工作。

### Zed 无法启动

如果你看到类似 "/lib64/libc.so.6: version 'GLIBC_2.29' not found" 的错误，说明你的发行版 glibc 版本太旧。你可以升级系统，或[从源码安装 Zed](development/linux.md)。

### 图形问题

#### Zed 无法打开窗口

Zed 需要 GPU 才能高效运行。底层我们使用 [Vulkan](https://www.vulkan.org/) 与你的 GPU 通信。如果你遇到性能问题，或者 Zed 无法加载，问题可能就出在 Vulkan 上。

如果你看到提示 `Zed failed to open a window: NoSupportedDeviceFound`，这意味着 Vulkan 找不到兼容的 GPU。你可以尝试运行 [vkcube](https://github.com/krh/vkcube)（通常作为 `vulkaninfo` 或 `vulkan-tools` 软件包的一部分在各发行版中提供）来排查问题出在哪里，例如：

```
vkcube
```

> **_注意_**：尝试分别在 X11 和 wayland 模式下运行，命令为 `vkcube -m [x11|wayland]`。某些版本的 `vkcube` 在 X11 下用 `vkcube` 运行，在 wayland 下用 `vkcube-wayland` 运行。

它应该输出一行描述你当前图形环境的文字，并显示一个旋转的立方体。如果这样不行，你大概可以通过安装兼容 Vulkan 的 GPU 驱动来解决，不过在有些情况下目前还没有 Vulkan 支持。

你可以查看 Zed 日志（`~/.local/share/zed/logs/Zed.log`）中的 `Using GPU: ...` 来了解 Zed 正在使用哪块显卡。

如果你看到 `ERROR_INITIALIZATION_FAILED`、`GPU Crashed` 或 `ERROR_SURFACE_LOST_KHR` 之类的错误，可以尝试为你的 GPU 安装不同的驱动，或选择另一块 GPU 来运行，也许可以绕过问题。（见 [#14225](https://github.com/zed-industries/zed/issues/14225)）

在某些系统上，可以用 `/etc/prime-discrete` 文件通过 [PRIME](https://wiki.archlinux.org/title/PRIME) 强制使用独立 GPU。具体取决于你的设置细节，你可能需要把该文件内容改为 "on"（强制独立显卡）或 "off"（强制集成显卡）。

在其他系统上，你可以在运行 Zed 时设置 `DRI_PRIME=1` 环境变量来强制使用独立 GPU。

如果你使用的是 AMD GPU，可能会遇到 'Broken Pipe' 错误。请尝试使用 RADV 或 Mesa 驱动。（见 [#13880](https://github.com/zed-industries/zed/issues/13880)）

如果你使用的是 `amdvlk`（默认的开源 AMD 图形驱动），你可能会发现 Zed 始终无法启动。这是某些用户已知的问题，例如在 Omarchy 上（见 issue [#28851](https://github.com/zed-industries/zed/issues/28851)）。要解决这个问题，你需要换用其他驱动。我们建议移除 `amdvlk` 和 `lib32-amdvlk` 软件包，改为安装 `vulkan-radeon`（见 issue [#14141](https://github.com/zed-industries/zed/issues/14141)）。

更多信息可参见 [Arch 的 Vulkan 指南](https://wiki.archlinux.org/title/Vulkan)，其中的一些步骤可以很好地迁移到大多数发行版。

#### 强制 Zed 使用特定 GPU

有几种不同的方法可以强制 Zed 使用特定的 GPU：

##### 选项 A

你可以使用 `ZED_DEVICE_ID={device_id}` 环境变量指定希望 Zed 使用的 GPU 的设备 ID。

你可以通过运行 `lspci -nn | grep VGA` 获取 GPU 的设备 ID，它会每行输出一块 GPU，例如：

```
08:00.0 VGA compatible controller [0300]: NVIDIA Corporation GA104 [GeForce RTX 3070] [10de:2484] (rev a1)
```

这里的设备 ID 是 `2484`。该值是十六进制的，因此要强制 Zed 使用这块特定 GPU，你可以这样设置环境变量：

```
ZED_DEVICE_ID=0x2484 zed
```

如果你选择在 `.bashrc` 或类似文件中全局定义该变量，请确保将其导出。

##### 选项 B

如果你使用的是 Mesa，可以运行 `MESA_VK_DEVICE_SELECT=list zed --foreground` 获取可用 GPU 列表，然后导出 `MESA_VK_DEVICE_SELECT=xxxx:yyyy` 来选择特定设备。此外，你还可以额外导出 `WAYLAND_DISPLAY=""` 来回退到 xwayland。

##### 选项 C

使用 [vkdevicechooser](https://github.com/jiriks74/vkdevicechooser)。

#### 报告图形问题

如果 Vulkan 配置正确，而 Zed 对你来说仍然无法工作，请[提交 issue](https://github.com/zed-industries/zed)并尽可能提供更多信息。

在 GitHub 上报告 Zed 因图形初始化错误而无法启动的问题时，你可能无法像我们在 issue 模板中指示的那样运行 <code class="hljs">zed: copy system specs into clipboard</code> 命令。针对这种情况，我们提供了另一种专门收集系统规格的方式。

像这样给 Zed 传递 `--system-specs` 参数

```sh
zed --system-specs
```

会把系统规格像这样打印到终端。强烈建议把输出原样复制到 GitHub 的 issue 中，因为它使用了 Markdown 格式，能确保输出可读。

此外，报告此类问题时提供 Zed 日志的内容也非常有帮助。日志通常位于 `~/.local/share/zed/logs/Zed.log`。生成有用日志文件的推荐流程如下：

```sh
truncate -s 0 ~/.local/share/zed/logs/Zed.log # Clear the log file
ZED_LOG=wgpu=info zed .
cat ~/.local/share/zed/logs/Zed.log
# copy the output
```

或者，如果你已配置好 Zed CLI，可以这样做

```sh
ZED_LOG=wgpu=info /path/to/zed/cli --foreground .
# copy the output
```

把日志粘贴到 github issue 时，也非常推荐使用以下模板：

> **_注意_**：模板中的空白字符很重要，如果没有保留会导致格式错误。

````
<details><summary>Zed Log</summary>

```
{zed log contents}
```

</details>
````

这会让日志默认折叠起来，使 issue 更易阅读。

### 我无法打开任何文件

### 点击链接没有反应

这些功能由 XDG 桌面门户提供，具体是：

- `org.freedesktop.portal.FileChooser`
- `org.freedesktop.portal.OpenURI`

某些窗口管理器（例如 `Hyprland`）默认不提供文件选择器。可以从[这个列表](https://wiki.archlinux.org/title/XDG_Desktop_Portal#List_of_backends_and_interfaces)开始寻找替代方案。

### Zed 记不住我的 API 密钥

### Zed 记不住我的登录状态

该功能同样需要 XDG 桌面门户，具体是：

- `org.freedesktop.portal.Secret` 或
- `org.freedesktop.Secrets`

Zed 需要一个安全的地方来存储密钥，例如你的 Zed 登录 cookie 或 OpenAI API 密钥，我们使用系统提供的钥匙串来完成这件事。提供该功能的软件包包括 `gnome-keyring`、`KWallet` 和 `keepassxc` 等。

### 无法启动 inotify

Zed 依赖 inotify 监视文件系统的变化。如果你无法启动 inotify，Zed 将无法可靠工作。

如果你看到 "too many open files"，请先尝试 `sysctl fs.inotify`。

- 你应该看到 max_user_instances 为 128 或更高（可以用 `sudo sysctl fs.inotify.max_user_instances=1024` 修改该限制）。Zed 只需要 1 个 inotify 实例。
- 你应该看到 `max_user_watches` 为 8000 或更高（可以用 `sudo sysctl fs.inotify.max_user_watches=64000` 修改该限制）。Zed 需要为所有打开项目中的每个目录保留一个监视，加上每个 git 仓库一个，再加上少量用于设置、主题、键位映射和扩展的监视。

也可能是因为你的文件描述符耗尽。你可以用 `ulimit` 检查限制，并通过编辑 `/etc/security/limits.conf` 来更新它们。

### 没有声音或输出设备不正确

如果你在 Zed 中听不到任何声音，或者音频被路由到了错误的设备，这可能是音频系统不匹配导致的。Zed 依赖 ALSA，而你的系统可能在使用 PipeWire 或 PulseAudio。要解决这个问题，你需要配置 ALSA，让音频通过 PipeWire/PulseAudio 路由。

如果你的系统使用 PipeWire：

1. **安装 PipeWire ALSA 插件**

   在基于 Debian 的系统上，运行：

   ```bash
   sudo apt install pipewire-alsa
   ```

2. **配置 ALSA 使用 PipeWire**

   把以下配置添加到你的 ALSA 设置文件。你可以使用 `~/.asoundrc`（用户级）或 `/etc/asound.conf`（系统级）：

   ```bash
   pcm.!default {
       type pipewire
   }

   ctl.!default {
       type pipewire
   }
   ```

3. **重启系统**

### 强制设置 X11 缩放因子

在 X11 系统上，Zed 会自动检测高 DPI 显示器合适的缩放因子。缩放因子按以下优先级确定：

1. `GPUI_X11_SCALE_FACTOR` 环境变量（如果已设置）
2. X 资源数据库（xrdb）中的 `Xft.dpi`
3. 通过 RandR 基于显示器分辨率和物理尺寸自动检测

如果你想在 Zed 自动检测的基础上自定义缩放因子，有几种选择：

#### 查看当前缩放因子

你可以确认是否设置了 `Xft.dpi`：

```sh
xrdb -query | grep Xft.dpi
```

如果该命令没有输出，说明 Zed 正在使用 RandR（X11 的显示器管理扩展）根据你显示器报告的分辨率和物理尺寸自动计算缩放因子。

#### 选项 1：设置 Xft.dpi（X Resources 数据库）

`Xft.dpi` 是一个标准 X11 设置，许多应用都用它来获得一致的字体和界面缩放。设置它可以确保 Zed 与其他遵循该设置的 X11 应用以相同方式缩放。

编辑或创建 `~/.Xresources` 文件：

```sh
vim ~/.Xresources
```

用你想要的 DPI 添加这一行：

```sh
Xft.dpi: 96
```

常见 DPI 值：

- `96` 对应标准 1 倍缩放
- `144` 对应 1.5 倍缩放
- `192` 对应 2 倍缩放
- `288` 对应 3 倍缩放

加载配置：

```sh
xrdb -merge ~/.Xresources
```

重启 Zed 使改动生效。

#### 选项 2：使用 GPUI_X11_SCALE_FACTOR 环境变量

这个 Zed 专用的环境变量会直接设置缩放因子，绕过所有自动检测。

```sh
GPUI_X11_SCALE_FACTOR=1.5 zed
```

你可以使用小数值（例如 `1.25`、`1.5`、`2.0`），或者设置 `GPUI_X11_SCALE_FACTOR=randr`，即使在设置了 `Xft.dpi` 的情况下也强制使用基于 RandR 的检测。

要让它永久生效，请把它添加到你的 shell 配置档或桌面入口中。

#### 选项 3：调整系统级 RandR DPI

这会改变你整个 X11 会话报告的 DPI，影响 RandR 为所有使用它的应用计算缩放的方式。

把以下内容添加到你的 `.xprofile` 或 `.xinitrc` 中：

```sh
xrandr --dpi 192
```

把 `192` 替换为你想要的 DPI 值。这会在全局影响系统，并且在未设置 `Xft.dpi` 时会被 Zed 的自动 RandR 检测使用。

### 字体渲染参数

在 Linux 上，Zed 会读取 `ZED_FONTS_GAMMA` 和 `ZED_FONTS_GRAYSCALE_ENHANCED_CONTRAST` 环境变量，作为字体渲染使用的值。

`ZED_FONTS_GAMMA` 对应 [getgamma](https://learn.microsoft.com/en-us/windows/win32/api/dwrite/nf-dwrite-idwriterenderingparams-getgamma) 的值。
允许范围 [1.0, 2.2]，其他值会被裁剪。
默认值：1.8

`ZED_FONTS_GRAYSCALE_ENHANCED_CONTRAST` 对应 [getgrayscaleenhancedcontrast](https://learn.microsoft.com/en-us/windows/win32/api/dwrite_1/nf-dwrite_1-idwriterenderingparams1-getgrayscaleenhancedcontrast) 的值。
允许范围：[0.0, ..)，其他值会被裁剪。
默认值：1.0
