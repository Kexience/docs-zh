---
source_url: https://zed.dev/docs/development
source_hash: sha256:1ca98b65c94a29b133e2f44e2e8e14fead146bfcc1886ef30fc1d105a619043a
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 开发 Zed

从源码构建 Zed 的平台专用说明请参见：

- [macOS](development/macos.md)
- [Linux](development/linux.md)
- [Windows](development/windows.md)

## Zed 鸟瞰 {#birds-eye-view-of-zed}

刚开始时请把 [Zed 术语表](development/glossary.md)放在手边。它解释了你在整个代码库中会看到的结构和术语。

Zed 由若干较小的 crate 组成。以下是你最有可能打交道的那些：

- [`gpui`](https://github.com/zed-industries/zed/tree/main/crates/gpui) 是一个 GPU 加速的 UI 框架，为 Zed 提供所有基础构件。**我们建议你先熟悉根级的 GPUI 文档。**
- [`editor`](https://github.com/zed-industries/zed/tree/main/crates/editor) 包含核心的 `Editor` 类型，它驱动代码编辑器以及 Zed 内所有各种输入字段。它还处理 LSP 功能（例如内联提示或代码补全）的显示层。
- [`project`](https://github.com/zed-industries/zed/tree/main/crates/project) 管理文件树中的文件和导航。它也是 Zed 与 LSP 通信的那一侧。
- [`workspace`](https://github.com/zed-industries/zed/tree/main/crates/workspace) 处理本地状态序列化并把项目分组。
- [`vim`](https://github.com/zed-industries/zed/tree/main/crates/vim) 是在 `editor` 之上对 Vim 工作流的轻量实现。
- [`lsp`](https://github.com/zed-industries/zed/tree/main/crates/lsp) 处理与外部 LSP 服务器的通信。
- [`language`](https://github.com/zed-industries/zed/tree/main/crates/language) 驱动 `editor` 对语言的理解——从提供符号列表到语法映射。
- [`collab`](https://github.com/zed-industries/zed/tree/main/crates/collab) 就是协作服务器本身，驱动项目共享等协作功能。
- [`rpc`](https://github.com/zed-industries/zed/tree/main/crates/rpc) 定义与协作服务器交换的消息。
- [`theme`](https://github.com/zed-industries/zed/tree/main/crates/theme) 定义主题系统并提供默认主题。
- [`ui`](https://github.com/zed-industries/zed/tree/main/crates/ui) 是 Zed 中使用的 UI 组件和通用模式的集合。
- [`cli`](https://github.com/zed-industries/zed/tree/main/crates/cli) 是调用 Zed 二进制的 CLI crate。
- [`zed`](https://github.com/zed-industries/zed/tree/main/crates/zed) 是所有东西汇聚之处，也是 Zed 的 `main` 入口点。

## 钥匙串访问

Zed 把密钥存储在系统钥匙串中。

然而，在 macOS（可能还有其他平台）上运行 Zed 的开发构建时，尝试访问钥匙串会导致大量钥匙串提示，
需要反复输入你的 password。

在 macOS 上，这是由于开发构建没有稳定的身份标识。即使你选择了 "Always Allow"，
操作系统仍会在二进制下次发生变化时再次提示你输入
password。

这很快就会变得烦人，并拖慢开发速度。

这就是为什么默认情况下，运行 Zed 的开发构建时会使用另一种凭据提供方来绕过系统钥匙串。

> **注意：** 这**仅**适用于开发构建。对于所有非开发发布渠道，
> 系统钥匙串始终会被使用。

如果你需要在开发构建中用真实系统钥匙串测试某些东西，请设置以下环境变量运行 Zed：

```
ZED_DEVELOPMENT_USE_KEYCHAIN=1
```

## 性能测量

Zed 内置了帧耗时测量系统，可用于分析每帧渲染所需的时间。这在比较不同版本的渲染性能或优化帧渲染代码时尤其有用。

### 使用 ZED_MEASUREMENTS

要启用性能测量，请设置 `ZED_MEASUREMENTS` 环境变量：

```sh
export ZED_MEASUREMENTS=1
```

启用后，Zed 会把帧渲染耗时信息打印到 stderr，显示每帧渲染所需的时间。

### 性能对比工作流

下面是比较不同版本帧渲染性能的典型工作流：

1. **启用测量：**

   ```sh
   export ZED_MEASUREMENTS=1
   ```

2. **测试第一个版本：**

   - 检出你想测量的提交
   - 以 release 模式运行 Zed 并使用 5-10 秒：`cargo run --release &> version-a`

3. **测试第二个版本：**

   - 检出另一个你想对比的提交
   - 以 release 模式运行 Zed 并使用 5-10 秒：`cargo run --release &> version-b`

4. **生成对比：**

   ```sh
   script/histogram version-a version-b
   ```

`script/histogram` 工具可以接受任意多个测量文件，并会生成直方图可视化，对比所提供版本的帧渲染性能数据。

### 使用 `util_macros::perf`

要对单元测试做基准测试，请用 `util_macros` crate 中的 `#[perf]` 属性标注它们。然后运行 `cargo
perf-test -p $CRATE` 对它们做基准测试。深入示例和解释请参见 `crates/util_macros` 和 `tooling/perf` 上的 rustdoc 文档。

## Windows 上的 ETW 性能分析

Zed 支持使用 Event Tracing for Windows (ETW) 进行性能分析，以捕获包括 CPU、GPU、内存、磁盘和文件 I/O 活动在内的详细性能数据。数据会保存到 `.etl` 文件，可以在标准性能分析工具中打开分析。

ETW 录制可能包含可识别个人身份或涉及安全敏感的信息，例如访问过的文件路径和注册表键，以及进程名称。与他人分享跟踪记录时请留意这一点。

### 录制跟踪

打开命令面板并运行以下之一：

- `zed: record etw trace`：记录 CPU、GPU、内存和 I/O 活动
- `zed: record etw trace with heap tracing`：额外包含 Zed 进程的堆分配数据

Zed 会请求管理员权限。授予后即开始录制。

### 保存或取消

在跟踪录制期间，打开命令面板并运行以下之一：

- `zed: save etw trace`：停止录制并把跟踪保存到磁盘
- `zed: cancel etw trace`：停止录制但不保存

## 贡献者链接

- [CONTRIBUTING.md](https://github.com/zed-industries/zed/blob/main/CONTRIBUTING.md)
- [调试崩溃](development/debugging-crashes.md)
- [行为准则](https://zed.dev/code-of-conduct)
- [Zed 贡献者许可协议](https://zed.dev/cla)
