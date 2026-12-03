---
source_url: https://zed.dev/docs/development/windows
source_hash: sha256:e9966eacf815a67555e213868534d6c14946f4533f020b08e1e70f6ddcdeab7a
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 为 Windows 构建 Zed

> 以下命令可以在任意 shell 中执行。

## 仓库

克隆 [Zed 仓库](https://github.com/zed-industries/zed)。

## 依赖

- 安装 [rustup](https://www.rust-lang.org/tools/install)

- 安装 [Visual Studio](https://visualstudio.microsoft.com/downloads/) 并勾选可选组件 `MSVC v*** - VS YYYY C++ x64/x86 build tools` 和 `MSVC v*** - VS YYYY C++ x64/x86 Spectre-mitigated libs (latest)`（`v***` 是你的 VS 版本，`YYYY` 是发布年份。按需调整架构）。
- 或者，如果你希望更轻量的安装，只安装 [Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)（加上上面的库）以及 "Desktop development with C++" 工作负载。
  rustup 不会自动识别这种安装方式。编译之前，请通过启动开始菜单或 Windows 终端中安装的开发者 shell（cmd/PowerShell）来初始化环境变量。
- 为你的系统安装 Windows 11 或 10 SDK，并确保至少安装了 `Windows 10 SDK version 2104 (10.0.20348.0)`。你可以从 [Windows SDK 存档](https://developer.microsoft.com/windows/downloads/windows-sdk/)下载它。
- 安装 [CMake](https://cmake.org/download)（[某个依赖](https://docs.rs/wasmtime-c-api-impl/latest/wasmtime_c_api/)需要它）。或者你可以通过 Visual Studio Installer 安装它，然后手动把 `bin` 目录添加到 `PATH`，例如：`C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin`。

> 从 Visual Studio 2026（或 MSVC 14.50）开始，你需要安装可选组件 `MSVC Build Tools for x64/x86 (Latest)` 和 `C++ Spectre-mitigated libraries for x64/x86 (Latest MSVC)`，因为 Microsoft 已把 MSVC 版本与 Visual Studio 版本解耦。传统命名格式 `MSVC v*** - VS YYYY C++ x64/x86 ...` 将不再适用于更新的 MSVC 工具链。更多细节请参见[这篇博客](https://devblogs.microsoft.com/cppblog/new-release-cadence-and-support-lifecycle-for-msvc-build-tools/)。

如果无法编译 Zed，请确保 Visual Studio 安装至少包含以下组件：

```json
{
  "version": "1.0",
  "components": [
    "Microsoft.VisualStudio.Component.CoreEditor",
    "Microsoft.VisualStudio.Workload.CoreEditor",
    "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
    "Microsoft.VisualStudio.ComponentGroup.WebToolsExtensions.CMake",
    "Microsoft.VisualStudio.Component.VC.CMake.Project",
    "Microsoft.VisualStudio.Component.Windows11SDK.26100",
    "Microsoft.VisualStudio.Component.VC.Runtimes.x86.x64.Spectre"
  ],
  "extensions": []
}
```

如果你只使用 Build Tools，请确保安装了这些组件：

```json
{
  "version": "1.0",
  "components": [
    "Microsoft.VisualStudio.Component.Roslyn.Compiler",
    "Microsoft.Component.MSBuild",
    "Microsoft.VisualStudio.Component.CoreBuildTools",
    "Microsoft.VisualStudio.Workload.MSBuildTools",
    "Microsoft.VisualStudio.Component.Windows10SDK",
    "Microsoft.VisualStudio.Component.VC.CoreBuildTools",
    "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
    "Microsoft.VisualStudio.Component.VC.Redist.14.Latest",
    "Microsoft.VisualStudio.Component.Windows11SDK.26100",
    "Microsoft.VisualStudio.Component.VC.CMake.Project",
    "Microsoft.VisualStudio.Component.TextTemplating",
    "Microsoft.VisualStudio.Component.VC.CoreIde",
    "Microsoft.VisualStudio.ComponentGroup.NativeDesktop.Core",
    "Microsoft.VisualStudio.Workload.VCTools",
    "Microsoft.VisualStudio.Component.VC.Runtimes.x86.x64.Spectre"
  ],
  "extensions": []
}
```

你可以按以下方式导出该组件列表：

- 打开 Visual Studio Installer
- 在 `Installed` 选项卡中点击 `More`
- 点击 `Export configuration`

### 说明

把 `data` 目录中的 `pg_hba.conf` 更新为对 `host` 方法使用 `trust` 而不是 `scram-sha-256`。否则连接会因 `password authentication failed` 而失败。该文件通常位于 `C:\Program Files\PostgreSQL\17\data\pg_hba.conf`。修改后它应该像这样：

```conf
# IPv4 local connections:
host    all             all             127.0.0.1/32            trust
# IPv6 local connections:
host    all             all             ::1/128                 trust
```

如果你使用非拉丁语的 Windows 区域设置，请把 `postgresql.conf`（位于 `data` 目录）中的 `lc_messages` 参数设为 `English_United States.1252`（或你的系统上可用的其他 UTF-8 兼容编码）。否则数据库可能会 panic。该文件应该像这样：

```conf
# lc_messages = 'Chinese (Simplified)_China.936' # locale for system error message strings
lc_messages = 'English_United States.1252'
```

之后重启 `postgresql` 服务。按 `Win`+`R` 打开运行对话框，输入 `services.msc`，然后点击 **OK**。在服务管理器中找到 `postgresql-x64-XX`，右键单击它并选择 **Restart**。

## 从源码构建

依赖安装完成后，你就可以用 [Cargo](https://doc.rust-lang.org/cargo/) 构建 Zed 了。

debug 构建：

```sh
cargo run
```

release 构建：

```sh
cargo run --release
```

运行测试：

```sh
cargo test --workspace
```

> **注意：** 视觉回归测试目前仅支持 macOS，并且需要屏幕录制权限。细节请参见[为 macOS 构建 Zed](./macos.md#visual-regression-tests)。

## 从 msys2 安装

Zed 不支持为 Mingw-w64 构建的非官方 MSYS2 Zed 软件包。如果你对 [mingw-w64-zed](https://packages.msys2.org/base/mingw-w64-zed) 有任何问题，请报告到 [msys2/MINGW-packages/issues](https://github.com/msys2/MINGW-packages/issues?q=is%3Aissue+is%3Aopen+zed)。

请先参阅 [MSYS2 文档](https://www.msys2.org/docs/ides-editors/#zed)。

## 故障排查

### 设置 `RUSTFLAGS` 环境变量会破坏构建

如果你设置了 `RUSTFLAGS` 环境变量，它会覆盖 `.cargo/config.toml` 中的 `rustflags` 设置，而后者是正确构建 Zed 所必需的。

由于这些设置会随时间变化，由此产生的构建错误可能各不相同，从链接器失败到其他难以诊断的错误。

如果你需要额外的 Rust 标志，请在 `.cargo/config.toml` 中使用以下方法之一：

在通用 target 段中添加你的标志

```toml
[target.'cfg(all())']
rustflags = ["-C", "symbol-mangling-version=v0", "--cfg", "tokio_unstable"]
```

在 windows target 段中添加你的标志

```toml
[target.'cfg(target_os = "windows")']
rustflags = [
    "--cfg",
    "windows_slim_errors",
    "-C",
    "target-feature=+crt-static",
]
```

或者，在 Zed 仓库的父目录中新建一个 `.cargo/config.toml`（见下文）。这在 CI 中很有用，因为你不需要修改仓库原有的 `.cargo/config.toml`。

```
upper_dir
├── .cargo          // <-- Make this folder
│   └── config.toml // <-- Make this file
└── zed
    ├── .cargo
    │   └── config.toml
    └── crates
        ├── assistant
        └── ...
```

在新的（上面的）`.cargo/config.toml` 中，如果我们想给 rustflags 加上 `--cfg gles`，它会像这样

```toml
[target.'cfg(all())']
rustflags = ["--cfg", "gles"]
```

### Cargo 报错称某个依赖使用了不稳定特性

尝试 `cargo clean` 然后 `cargo build`。

### `STATUS_ACCESS_VIOLATION`

如果你使用 "rust-lld.exe" 链接器，就可能出现该错误。考虑改用其他链接器。

如果你使用全局配置，考虑把 Zed 仓库移到嵌套目录中，并在父目录中添加一个带自定义链接器配置的 `.cargo/config.toml`。

更多信息请参见这个 issue [#12041](https://github.com/zed-industries/zed/issues/12041)

### 选择的 RC 路径无效

有时，取决于应用于你笔记本电脑的安全规则，编译 Zed 时可能会出现以下错误：

```
error: failed to run custom build command for `zed(C:\Users\USER\src\zed\crates\zed)`

Caused by:
  process didn't exit successfully: `C:\Users\USER\src\zed\target\debug\build\zed-b24f1e9300107efc\build-script-build` (exit code: 1)
  --- stdout
  cargo:rerun-if-changed=../../.git/logs/HEAD
  cargo:rustc-env=ZED_COMMIT_SHA=25e2e9c6727ba9b77415588cfa11fd969612adb7
  cargo:rustc-link-arg=/stack:8388608
  cargo:rerun-if-changed=resources/windows/app-icon.ico
  package.metadata.winresource does not exist
  Selected RC path: 'bin\x64\rc.exe'

  --- stderr
  The system cannot find the path specified. (os error 3)
warning: build failed, waiting for other jobs to finish...
```

要解决该问题，请手动把 `ZED_RC_TOOLKIT_PATH` 环境变量设为 RC 工具链路径。通常为：
`C:\Program Files (x86)\Windows Kits\10\bin\<SDK_version>\x64`。

更多信息请参见这个 [issue](https://github.com/zed-industries/zed/issues/18393)。

### 构建失败：路径太长

构建时你可能会收到类似以下的错误

```
error: failed to get `pet` as a dependency of package `languages v0.1.0 (D:\a\zed-windows-builds\zed-windows-builds\crates\languages)`

Caused by:
  failed to load source for dependency `pet`

Caused by:
  Unable to update https://github.com/microsoft/python-environment-tools.git?rev=ffcbf3f28c46633abd5448a52b1f396c322e0d6c#ffcbf3f2

Caused by:
  path too long: 'C:/Users/runneradmin/.cargo/git/checkouts/python-environment-tools-903993894b37a7d2/ffcbf3f/crates/pet-conda/tests/unix/conda_env_without_manager_but_found_in_history/some_other_location/conda_install/conda-meta/python-fastjsonschema-2.16.2-py310hca03da5_0.json'; class=Filesystem (30)
```

要解决这个问题，请为 Git 和 Windows 都启用长路径支持。

对 git：`git config --system core.longpaths true`

对 Windows，用这条 PS 命令：

```powershell
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```

关于这方面的更多信息，请参见 [win32 文档](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation?tabs=powershell)

（启用长路径支持后需要重启系统。）

### 图形问题

#### Zed 无法启动

Zed 目前在 Windows 上使用 Vulkan 作为其图形 API。如果 Zed 无法启动，Vulkan 是常见原因。

你可以在下面的位置查看 Zed 日志：
`C:\Users\YOU\AppData\Local\Zed\logs\Zed.log`

如果你看到类似这样的消息：

- `Zed failed to open a window: NoSupportedDeviceFound`
- `ERROR_INITIALIZATION_FAILED`
- `GPU Crashed`
- `ERROR_SURFACE_LOST_KHR`

那么 Vulkan 可能没有在你的系统上正常工作。更新 GPU 驱动通常能解决这个问题。

如果日志中没有任何与 Vulkan 相关的内容，而你恰好安装了 Bandicam，请尝试卸载它。Zed 目前与 Bandicam 不兼容。
