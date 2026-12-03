---
source_url: https://zed.dev/docs/development/macos
source_hash: sha256:808f6f1490aea981a8fc5c6dfae80ce850a367ad4ebf4cde2397bf80f4927c65
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 为 macOS 构建 Zed

## 仓库

克隆 [Zed 仓库](https://github.com/zed-industries/zed)。

## 依赖

- 安装 [rustup](https://www.rust-lang.org/tools/install)

- 从 macOS App Store 或 [Apple Developer](https://developer.apple.com/download/all/) 网站安装 [Xcode](https://apps.apple.com/us/app/xcode/id497799835?mt=12)。从 Apple Developer 下载需要开发者账户。

> 安装完成后启动 Xcode 并安装 macOS 组件（默认选项）。

- 安装 [Xcode 命令行工具](https://developer.apple.com/xcode/resources/)

  ```sh
  xcode-select --install
  ```

- 确保 Xcode 命令行工具使用的是你新安装的 Xcode：

  ```sh
  sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer
  sudo xcodebuild -license accept
  ```

- 安装 `cmake`（[某个依赖](https://docs.rs/wasmtime-c-api-impl/latest/wasmtime_c_api/)需要它）

  ```sh
  brew install cmake
  ```

用 `script/bundle-mac` 进行发布打包需要 macOS 26 SDK 或更新版本，由 Xcode 26 或更新版本提供。
打包后的应用需要 macOS 12.0（Monterey）或更高版本。

## 从源码构建 Zed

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

## 视觉回归测试

Zed 包含视觉回归测试，会截取真实 Zed 窗口的截图并与基准图像比较。这些测试需要 macOS 和屏幕录制权限。

### 前置条件

你必须为终端授予屏幕录制权限：

1. 运行一次视觉测试运行器——macOS 会提示请求权限
2. 或者手动操作：System Settings > Privacy & Security > Screen Recording
3. 启用你的终端应用（例如 Terminal.app、iTerm2、Ghostty）
4. 授予权限后重启终端

### 运行视觉测试

```sh
cargo run -p zed --bin zed-visual-test-runner --features visual-tests
```

### 基准图像

基准图像存储在 `crates/zed/test_fixtures/visual_tests/` 中，但被
**gitignore 忽略**，以避免仓库体积膨胀。你必须在运行测试前在本地生成它们。

#### 初始设置

在做任何 UI 改动之前，先从一个已知良好的状态生成基准图像：

```sh
git checkout origin/main
UPDATE_BASELINE=1 cargo run -p zed --bin zed-visual-test-runner --features visual-tests
git checkout -
```

这会创建反映当前预期 UI 的基准。

#### 更新基准

当 UI 改动是有意为之的，请在做完改动后更新基准图像：

```sh
UPDATE_BASELINE=1 cargo run -p zed --bin zed-visual-test-runner --features visual-tests
```

> **注意：** 将来基准图像可能会存储在外部。目前它们
> 仅保留在本地，以保持 git 仓库轻量。

## 对已发布构建采样

如何从已发布的（非开发）Zed 实例获取带符号的 CPU 性能分析。当 Zed 占用大量 CPU 时使用这一方法。

已发布的 macOS 二进制会被剥离本地符号，因此 `sample` 和 Instruments 对大多数栈帧只显示原始地址。
每次发布的调试符号都会被归档：`script/bundle-mac` 会在剥离前把 `zed.dwarf` 上传到 Sentry。

### 事发期间

- 运行 `sample Zed 10 -f zed-sample.txt`（对 Preview 或 Nightly 调整进程名）。
- 获取确切的构建版本：在命令面板中输入 <code class="hljs">zed: about</code> 并复制版本和提交。

`zed-sample.txt` 文件可以连同确切的版本一起发送给 Zed。

### 事后

这可以由 Zed 员工完成。

- 在采样输出底部的 `Binary Images` 部分找到二进制 UUID。
- 在 Sentry 项目的 Debug Files 页面中搜索该 UUID，下载匹配的 `zed.dwarf`。
- 解析地址：
  `atos -o zed.dwarf -l <load address> <address...>`
  采样输出中每个未解析的栈帧都会打印它的 `load address` 和绝对地址。

要在你自己的机器上用完整符号分析已发布构建，请下载匹配的 `zed.dwarf`，把它转换成 Spotlight 可以索引的 `.dSYM` 包，然后重新运行 `sample`：

```sh
mkdir -p Zed.dSYM/Contents/Resources/DWARF
cp zed.dwarf Zed.dSYM/Contents/Resources/DWARF/zed
```

之后栈帧就会自动解析，包括文件和行信息。

## 故障排查

### 编译 metal 着色器出错

```sh
error: failed to run custom build command for gpui v0.1.0 (/Users/path/to/zed)`**

xcrun: error: unable to find utility "metal", not a developer tool or in PATH
```

尝试 `sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer`

如果你使用 macOS 26，请尝试 `xcodebuild -downloadComponent MetalToolchain`。
如果该命令失败，请运行 `xcodebuild -runFirstLaunch` 并再次尝试下载该工具链。

### Cargo 报错称某个依赖使用了不稳定特性

尝试 `cargo clean` 然后 `cargo build`。

### 错误：找不到 'dispatch/dispatch.h' 文件

如果你遇到类似下面的错误：

```sh
src/platform/mac/dispatch.h:1:10: fatal error: 'dispatch/dispatch.h' file not found

Caused by:
  process didn't exit successfully

  --- stdout
  cargo:rustc-link-lib=framework=System
  cargo:rerun-if-changed=src/platform/mac/dispatch.h
  cargo:rerun-if-env-changed=TARGET
  cargo:rerun-if-env-changed=BINDGEN_EXTRA_CLANG_ARGS_aarch64-apple-darwin
  cargo:rerun-if-env-changed=BINDGEN_EXTRA_CLANG_ARGS_aarch64_apple_darwin
  cargo:rerun-if-env-changed=BINDGEN_EXTRA_CLANG_ARGS
```

该文件属于 Xcode。请确保已安装 Xcode 命令行工具并且路径设置正确：

```sh
xcode-select --install
sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer
```

此外，设置 `BINDGEN_EXTRA_CLANG_ARGS` 环境变量：

```sh
export BINDGEN_EXTRA_CLANG_ARGS="--sysroot=$(xcrun --show-sdk-path)"
```

然后清理并重新构建项目：

```sh
cargo clean
cargo run
```

### 因 `Too many open files (os error 24)` 导致测试失败

该错误似乎由操作系统资源限制引起。安装 `cargo-nextest` 并用它运行测试应该能解决该问题。

- `cargo install cargo-nextest --locked`
- `cargo nextest run --workspace --no-fail-fast`

## 技巧与提示

### 避免持续重新构建

如果 Zed 不断重新构建根 crate，可能是因为你在开发构建中打开了 Zed 代码库本身。

这会造成问题，因为 `cargo run` 会导出一批环境
变量，它们会被 Zed 开发构建中运行的 `rust-analyzer` 读取。
这些环境变量又会被传给 `cargo check`，从而使我们依赖的某些 crate 的构建缓存失效。

要避免这一点，请用构建好的二进制去运行另一个项目，例如 `cargo run ~/path/to/other/project`。

### 加快验证

如果你频繁构建 Zed，macOS 可能会不断验证新构建，这会让每次迭代多花几秒钟。

解决办法：

- 运行 `sudo spctl developer-mode enable-terminal` 以在 System Settings 中启用 Developer Tools 面板。
- 在 System Settings 中搜索 "Developer Tools"，并把你的终端（例如 iTerm 或 Ghostty）添加到 "Allow applications to use developer tools" 下的列表中
- 重启终端。

感谢 nextest 的开发者发布了[这篇文档](https://nexte.st/docs/installation/macos/#gatekeeper)。
