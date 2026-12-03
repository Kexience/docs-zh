---
source_url: https://zed.dev/docs/extensions/mcp-extensions
source_hash: sha256:61dc13aaf0b331a79a3580b04e137b5b9e335a804a18297fffdc51ec9503c104
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# MCP 服务器扩展

> 我们计划弃用 MCP 服务器扩展，改用[官方 MCP registry](https://registry.modelcontextprotocol.io/)。为了让你的 MCP 服务器在 Zed 中继续可用，请同时把它发布到官方 registry。你可以在[跟踪 issue](https://github.com/zed-industries/zed/issues/59351) 中了解我们的弃用进展。

[Model Context Protocol 服务器](../ai/mcp.md)可以以扩展形式暴露，供智能体面板使用。

## 定义 MCP 扩展

一个扩展可以提供一个或多个 MCP 服务器。
每个 MCP 服务器都必须在 `extension.toml` 中注册：

```toml
[context_servers.my-context-server]
```

然后，在你扩展的 Rust 代码中，为你的扩展实现 `context_server_command` 方法：

```rust
impl zed::Extension for MyExtension {
    fn context_server_command(
        &mut self,
        context_server_id: &ContextServerId,
        project: &zed::Project,
    ) -> Result<zed::Command> {
        Ok(zed::Command {
            command: get_path_to_context_server_executable()?,
            args: get_args_for_context_server()?,
            env: get_env_for_context_server()?,
        })
    }
}
```

此方法应返回启动 MCP 服务器的命令，以及它运行所需的任何参数或环境变量。

如果你需要从外部来源（GitHub Releases、npm 等）下载 MCP 服务器，也可以在这个函数中进行。

> 请注意，目前这只适用于以二进制文件或通过 NPM 发布的服务器。远程上下文服务器应通过界面原生添加，见 [MCP 文档中的相关章节](../ai/mcp.md#as-custom-servers)。

## 可用的扩展

在 [Zed 网站](https://zed.dev/extensions?filter=context-servers)上查看以扩展形式发布的 MCP 服务器。

浏览它们的仓库以了解常见的实现模式和结构。

## 测试

要测试你新的 MCP 服务器扩展，你可以[把它作为开发扩展安装](./developing-extensions.md#developing-an-extension-locally)。
