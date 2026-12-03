---
source_url: https://zed.dev/docs/dev-containers
source_hash: sha256:a06b941ebbcb493252da8b0615c660d628c91bddaae06dd376221d54af088295
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 开发容器

开发容器通过在容器配置中定义项目的依赖、工具和设置，提供一致、可复现的开发环境。

如果你的仓库包含 `.devcontainer/devcontainer.json` 文件，Zed 可以在开发容器内打开项目。

## 要求

- 必须已安装 Docker 或 Podman，且它们在你的 `PATH` 中可用。如果使用 `podman`，你必须在 Zed 的 settings.json 中把 `use_podman` 设置设为 true。
- 你的项目必须包含 `.devcontainer/devcontainer.json` 目录/文件。

当 `docker buildx` 插件可用时，Zed 默认使用 BuildKit 构建开发容器镜像。如果你的 Docker 兼容引擎缺少集成的 BuildKit（例如通过 Docker API 桥接访问的 Apple Container），请在 settings.json 中设置 `"dev_container_use_buildkit": false`，以改用经典的 Docker 构建器。

## 在 Zed 中使用开发容器

### 自动提示

当你打开包含 `.devcontainer/devcontainer.json` 目录/文件的项目时，Zed 会显示提示，询问是否在开发容器内打开该项目。选择 "Open in Container" 将会：

1. 构建开发容器镜像（如需要）。
2. 启动容器。
3. 重新打开项目并连接到容器环境。

### 手动打开

如果你忽略了该提示，或之后想再次在容器内打开项目，可以使用 Zed 的命令面板运行 "Project: Open Remote" 命令，并选择在开发容器中打开项目的选项。
或者，你也可以打开 Remote Projects 模态窗口（通过 <kbd class="keybinding">ctrl-cmd-shift-o&#124;alt-ctrl-shift-o</kbd> 快捷键），然后选择 "Connect Dev Container" 选项。

## 编辑开发容器配置

如果你修改了 `.devcontainer/devcontainer.json`，Zed 目前不会自动重新构建或重新加载容器。更改配置后：

- 手动停止或杀掉现有容器（例如通过 `docker kill <container>`）。
- 在容器中重新打开项目。

## 在开发容器中工作

连接之后，Zed 会在容器环境中执行任务、终端和语言服务器。
文件会根据开发容器规范从你的工作区链接到容器中。

## 扩展

你可以在 `.devcontainer/devcontainer.json` 的 "customizations" 字段中指定扩展，如下所示：

```json
{
  ...
  "customizations": {
    "zed": {
      "extensions": ["vue", "ruby"],
    },
    "vscode": {
      ...
    },
    "codespaces": {
      ...
    },
  }
}
```

注意扩展是为 Zed 会话加载的，因此这些扩展在你的本地 Zed 实例上也会存在。

## 已知限制

> **注意：** 此功能仍在开发中。

- **配置更改：** 对 `devcontainer.json` 的更新不会触发自动重新构建或重新加载；容器必须手动重启。

## 另见

- [远程开发](./remote-development.md)，通过 SSH 连接到远程服务器。
- [任务](./tasks.md)，在集成终端中运行命令。
