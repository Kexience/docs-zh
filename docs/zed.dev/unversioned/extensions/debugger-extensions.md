---
source_url: https://zed.dev/docs/extensions/debugger-extensions
source_hash: sha256:6bb9340d5c0584a5356a0061ce287c8547a3cd72fab8ade59924157ccc9d4e4c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 调试器扩展

[Debug Adapter Protocol](https://microsoft.github.io/debug-adapter-protocol) 服务器可以以扩展形式暴露，供[调试器](../debugger.md)使用。

## 定义调试器扩展

一个扩展可以提供一个或多个 DAP 服务器。
每个 DAP 服务器都必须在 `extension.toml` 中注册：

```toml
[debug_adapters.my-debug-adapter]
# Optional relative path to the JSON schema for the debug adapter configuration schema. Defaults to `debug_adapter_schemas/$DEBUG_ADAPTER_NAME_ID.json`.
# Note that while this field is optional, a schema is mandatory.
schema_path = "relative/path/to/schema.json"
```

然后，在你扩展的 Rust 代码中，为你的扩展实现 `get_dap_binary` 方法：

```rust
impl zed::Extension for MyExtension {
    fn get_dap_binary(
        &mut self,
        adapter_name: String,
        config: DebugTaskDefinition,
        user_provided_debug_adapter_path: Option<String>,
        worktree: &Worktree,
    ) -> Result<DebugAdapterBinary, String>;
}
```

此方法应返回启动调试适配器协议服务器的命令，以及它运行所需的任何参数或环境变量。

如果你需要从外部来源（GitHub Releases、npm 等）下载 DAP 服务器，也可以在这个函数中进行。请确保只定期检查更新，因为每当用户用你的调试适配器启动新的调试会话时都会调用该函数。

你还必须实现 `dap_request_kind`。该函数用于判断给定的调试场景是要 _启动_ 新的调试目标还是 _附加_ 到已有的目标。
我们也用它来判断给定的调试场景是否需要运行 _定位器_。

```rust
impl zed::Extension for MyExtension {
    fn dap_request_kind(
        &mut self,
        _adapter_name: String,
        _config: Value,
    ) -> Result<StartDebuggingRequestArgumentsRequest, String>;
}
```

这两个函数足以在基于 `debug.json` 的用户工作流中暴露你的调试适配器，但你应当强烈考虑同时实现 `dap_config_to_scenario`。

```rust
impl zed::Extension for MyExtension {
    fn dap_config_to_scenario(
        &mut self,
        _adapter_name: DebugConfig,
    ) -> Result<DebugScenario, String>;
}
```

当用户通过 new process modal 界面启动会话时会使用 `dap_config_to_scenario`。概括来说，它接受一个通用的调试配置（不针对任何
调试适配器），并尝试把它转换为你适配器的具体调试场景。
换句话说，它应当回答这个问题："给定一个程序、一组参数、当前工作目录和环境变量，启动此调试适配器的配置会是什么样子？"。

## 定义调试定位器

Zed 提供了一种通过 _调试定位器_ 自动创建调试场景的方式。
定位器负责定位调试目标，并弄清楚如何为它启动调试会话。得益于定位器，我们可以自动把已有的用户任务（例如 `cargo run`）转换为调试场景（例如先 `cargo build`，然后以 `target/debug/my_program` 作为要调试的程序启动调试器）。

> 你的扩展即使不暴露调试适配器，也可以定义自己的调试定位器。当你的扩展已经暴露语言任务时，我们强烈建议这样做，因为它让用户无需手动配置调试适配器就能启动调试会话。

定位器可以（但并非必须）与使用它的调试适配器无关。它们负责定位调试目标并弄清楚如何为它启动调试会话。这让扩展可以在多个适配器之间共享定位器逻辑。

你的扩展可以定义一个或多个调试定位器。每个调试定位器都必须在 `extension.toml` 中注册：

```toml
[debug_locators.my-debug-locator]
```

定位器有两个组成部分。
首先，每个定位器会在每个可用任务上运行，以判断是否有任何可用定位器能为给定任务提供调试场景。这通过调用 `dap_locator_create_scenario` 完成。

```rust
impl zed::Extension for MyExtension {
    fn dap_locator_create_scenario(
        &mut self,
        _locator_name: String,
        _build_task: TaskTemplate,
        _resolved_label: String,
        _debug_adapter_name: String,
    ) -> Option<DebugScenario>;
}
```

当某个场景为给定用户任务定义了调试对应物时，此函数应返回 `Some` 调试场景。
请注意，`DebugScenario` 可以包含[构建任务](../debugger.md#build-tasks)。如果包含，我们会在构建任务成功完成后执行 `run_dap_locator`。

```rust
impl zed::Extension for MyExtension {
    fn run_dap_locator(
        &mut self,
        _locator_name: String,
        _build_task: TaskTemplate,
    ) -> Result<DebugRequest, String>;
}
```

当你无法确定性地判定构建目标时，`run_dap_locator` 很有用。有些构建系统生成的产物名称无法预先得知。
但请注意，你 _不_ 需要走两阶段解析；如果你仅用 `dap_locator_create_scenario` 就能确定完整的调试配置，可以在返回的 `DebugScenario` 中省略 `build` 属性。还请留意，你的定位器**会**被用一些它不太可能接受的任务调用；因此你应当尽力在任何开销较大的操作之前尽早返回 `None`。

## 可用的扩展

在 [Zed 网站](https://zed.dev/extensions?filter=debug-adapters)上查看以扩展形式发布的 DAP 服务器。

浏览它们的仓库以了解常见的实现模式和结构。

## 测试

要测试你新的 Debug Adapter Protocol 服务器扩展，你可以[把它作为开发扩展安装](./developing-extensions.md#developing-an-extension-locally)。
