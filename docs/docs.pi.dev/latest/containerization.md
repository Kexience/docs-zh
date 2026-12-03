---
source_url: https://docs.pi.dev/latest/containerization
source_hash: sha256:e309fcb9a0a7592c0dba000ef8ee90f2d7ef1e01e6a1ac2f0cd9760dd63dee0c
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 在隔离环境中运行 Pi [#run-pi-in-an-isolated-environment]

使用隔离环境，限制生成的命令能访问或影响的文件、凭据、进程和网络服务。

你可以隔离整个 Pi 进程，也可以让 Pi 留在宿主机上，只把选定的工具路由到隔离环境中。

## 选择隔离方式 [#choose-an-isolation-method]

| 方式 | Pi 运行位置 | 隔离内容 | 凭据处理 | 最适合 |
|---|---|---|---|---|
| 纯 Docker | 容器 | Pi、内置工具、`!` 命令和扩展 | 凭据传入容器 | 简单直接的本地容器边界 |
| Docker Sandboxes | 托管沙箱 | Pi、内置工具、`!` 命令和扩展 | 提供商凭据留在宿主机，由代理替换 | 不暴露真实提供商密钥的托管本地隔离 |
| OpenShell | 本地或远程沙箱 | Pi、内置工具、`!` 命令和扩展 | 由策略控制凭据与推理路由 | 文件系统、进程、网络和凭据策略 |
| Gondolin 扩展 | 宿主机 | 内置工具和 `!` 命令 | Pi 凭据留在宿主机，但命令继承宿主机环境变量 | 用本地微虚拟机执行工具，同时保留宿主界面 |

方式会改变扩展的运行位置。当整个 Pi 进程在隔离环境中运行时，其扩展也在那里运行。当宿主上的 Pi 通过 Gondolin 委派内置工具时，其他扩展工具仍运行在宿主机上，除非它们也把工作委派出去。

## 决定 Pi 能访问什么 [#decide-what-pi-can-access]

隔离的进程仍可能影响你暴露给它的资源：

- 可读写的宿主挂载允许 Pi 修改那些宿主文件。
- 挂载 `~/.pi/agent` 会暴露你的 Pi 凭据、设置、扩展和会话。
- 传入容器的环境变量对容器内进程可见。
- 允许网络访问可能让代码或工具输出离开环境。
- 仅隔离工具不会约束宿主上的 Pi 进程，也不会约束不使用隔离后端的扩展工具。

只暴露任务所需的工作目录、凭据和网络目标。不希望写入影响宿主机时，使用只读挂载，或在环境内外复制文件。

## 在纯 Docker 中运行 Pi [#run-pi-in-plain-docker]

纯 Docker 提供最简单的整进程容器边界。

### 构建镜像 [#build-the-image]

创建 `Dockerfile.pi`：

```dockerfile
FROM node:24-bookworm-slim

RUN apt-get update \
  && apt-get install -y --no-install-recommends bash ca-certificates git ripgrep \
  && rm -rf /var/lib/apt/lists/*
RUN npm install -g --ignore-scripts @earendil-works/pi-coding-agent

WORKDIR /workspace
ENTRYPOINT ["pi"]
```

在包含该文件的目录中构建：

```bash
docker build -t pi-sandbox -f Dockerfile.pi .
```

### 启动 Pi [#start-pi]

从希望 Pi 访问的工作目录运行：

```bash
docker run --rm -it \
  -e ANTHROPIC_API_KEY \
  -v "$PWD:/workspace" \
  -v pi-agent-home:/root/.pi/agent \
  pi-sandbox
```

把 `ANTHROPIC_API_KEY` 换成你的提供商所需的凭据。命名卷 `pi-agent-home` 会在多次运行之间保留容器内的设置、凭据和会话。

除非确实希望容器访问宿主机的 Pi 配置和凭据，否则不要挂载宿主机的 `~/.pi/agent`。

### 验证工作区 [#verify-the-workspace]

在 Pi 内运行：

```text
!pwd
```

该命令应报告 `/workspace`。`/workspace` 下的改动会写入挂载的宿主目录。若这不可接受，请移除绑定挂载或改用只读挂载。

## 使用 Docker Sandboxes 运行 Pi [#run-pi-with-docker-sandboxes]

[Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) 在托管沙箱内运行整个 Pi 进程。其代理可以把真实的提供商凭据留在宿主机，并在请求离开沙箱时替换。

创建沙箱之前先配置凭据。不要在沙箱内运行 `/login`，那会把真实凭据写进沙箱。

### 使用 Claude Pro 或 Max 令牌 [#use-a-claude-pro-or-max-token]

在装有 Claude Code 的机器上用 `claude setup-token` 生成令牌。如果已配置 `anthropic` secret，请先移除它，以免代理在 bearer 令牌之外再加一个 API 密钥头：

```bash
sbx secret rm anthropic

sbx secret set-custom \
  --host api.anthropic.com \
  --env ANTHROPIC_OAUTH_TOKEN \
  --placeholder 'sk-ant-oat01-{rand}'
```

`sbx secret set-custom` 从标准输入读取真实令牌。沙箱收到的是一种 OAuth 形式的占位符，代理只在请求发往所配置的主机时替换它。

若使用 Anthropic API 密钥，请改用 `sbx secret set anthropic`。

### 启动 Pi [#start-pi]

在希望挂载的工作目录中运行：

```bash
sbx run --kit "docker.io/sbx/pi-kit:latest" pi
```

对于已有沙箱，以非交互方式运行 Pi：

```bash
sbx exec <sandbox-name> -- pi -p "list the failing tests"
```

其他提供商、故障排查和镜像锁定见 [Pi kit 文档](https://github.com/docker/sbx-kits-contrib/tree/main/pi)。

## 使用 OpenShell 运行 Pi [#run-pi-with-openshell]

[NVIDIA OpenShell](https://docs.nvidia.com/openshell/about/overview) 提供本地或远程沙箱，并带有文件系统、进程、网络、凭据和推理策略。

### 选择网关 [#select-a-gateway]

每个沙箱都需要一个活动网关：

```bash
openshell gateway add <gateway-url> --name <name>
openshell gateway select <name>
```

### 创建沙箱 [#create-the-sandbox]

```bash
openshell sandbox create --name pi-sandbox --from pi -- pi
```

Pi、其内置工具、`!` 命令和扩展工具都在 OpenShell 边界内运行。

### 向远程沙箱传输文件 [#transfer-files-to-a-remote-sandbox]

远程网关不会绑定挂载你的宿主工作目录。请在沙箱内克隆仓库，或显式传输文件：

```bash
openshell sandbox upload pi-sandbox ./working-folder /workspace
openshell sandbox download pi-sandbox /workspace/working-folder ./working-folder-out
```

OpenShell 的推理路由可以把原始模型凭据留在沙箱之外。配置后，把 Pi 指向网关暴露的相应 OpenAI 兼容或 Anthropic 兼容端点。

## 通过 Gondolin 路由工具 [#route-tools-through-gondolin]

[Gondolin](https://github.com/earendil-works/gondolin) 是一个本地 Linux 微虚拟机。其示例扩展把 Pi 进程和基于文件的提供商凭据留在宿主机，同时把内置工具和用户的 `!` 命令路由进虚拟机。

虚拟机内的命令继承宿主进程环境，因此通过环境变量提供的提供商密钥可能在虚拟机内可见。除非移除敏感变量或修改扩展的环境处理，否则不要把这种模式当作凭据边界。

Gondolin 需要 Node.js 23.6 或更高版本，以及通过操作系统包管理器安装的 QEMU。

### 安装扩展 [#install-the-extension]

在 Pi 源码检出中：

```bash
mkdir -p ~/.pi/agent/extensions
cp -R packages/coding-agent/examples/extensions/gondolin ~/.pi/agent/extensions/gondolin
cd ~/.pi/agent/extensions/gondolin
npm install --ignore-scripts
```

### 启动 Pi [#start-pi]

从希望挂载的工作目录运行 Pi：

```bash
cd /path/to/working-folder
pi -e ~/.pi/agent/extensions/gondolin
```

该扩展把宿主工作目录挂载到虚拟机中的 `/workspace`，并覆盖 `read`、`write`、`edit`、`bash`、`grep`、`find` 和 `ls`。`/workspace` 下的文件改动会写入宿主机。

其他扩展工具仍运行在宿主机上，除非它们显式委派操作。添加可能绕过虚拟机边界的工具之前，请先阅读 [Gondolin 示例](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/gondolin/)。
