---
source_url: https://docs.pi.dev/latest/nvidia-rtx-llama-cpp
source_hash: sha256:ebb5e1c1441aa27295447f09d566f9a5266be1ac78f3afd4eafc4da96c249843
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 在 NVIDIA RTX 上用 llama.cpp 运行 Pi [#run-pi-with-nvidia-rtx-and-llamacpp]

[NVIDIA 本地 AI 推理配方](https://nvidia.github.io/local-ai-inference-recipes/index.html)提供了针对特定 NVIDIA 硬件和模型调优的 llama.cpp 配置。每个配方给出单模型的 `llama-server` 命令。Pi 使用 llama.cpp 路由器，可以服务并管理多个模型，因此本指南把配方命令转换为路由器预设，并用 `llama serve` 启动。`llama serve` 接受与 `llama-server` 相同的选项。

以下示例使用 Windows PowerShell。Pi 完整的路由器与模型管理参考见[用 llama.cpp 运行本地模型](llama-cpp.md)。

## 开始之前 [#before-you-begin]

1. 打开[配方目录](https://nvidia.github.io/local-ai-inference-recipes/index.html)，选择硬件、操作系统和模型，然后选择 **llama.cpp**。检查前置条件和内存需求。保留配方的启动命令，供下面转换使用。
2. 按配方的安装说明安装 llama.cpp。配方中的设置依赖于其构建版本，例如 CUDA 支持或投机解码选项。
3. 运行 `llama serve --help`，确认其中列出 `--models-preset`。如果该构建没有 `llama` 程序或缺少该选项，就无法把配方作为路由器预设加载。请使用仍满足配方要求的更新构建。
4. 按[快速入门](quickstart.md)安装 Pi。原生 Windows 环境另见[在 Windows 上运行 Pi](windows.md)。

## 把配方转换为预设 [#convert-the-recipe-to-a-preset]

预设列出一个或多个模型的设置。每个小节名会成为 Pi 中显示的模型 ID。把预设保存在 llama.cpp 文件夹中，或在启动路由器时传入其完整路径。

将配方命令中的每个选项转换为一行预设：

- 去掉前导短横线：`--ctx-size 65536` 变成 `ctx-size = 65536`。
- 无值选项写成 `true`：`--jinja` 变成 `jinja = true`。
- 去掉值周围的引号和 PowerShell 行续接反引号。
- 省略 `--host` 和 `--port`，它们属于路由器命令行。
- 加上 `load-on-startup = true`，让路由器启动时加载该模型。
- 把模型文件的短选项替换为对应的长预设键：

| 配方选项 | 预设键 |
|---|---|
| `-hf` | `hf-repo` |
| `-hff` | `hf-file` |
| `-hfrd` | `hf-repo-draft` |
| `--spec-draft-model` | `spec-draft-model` |

例如，下面这条配方命令：

```powershell
llama-server.exe -hf "unsloth/Qwen3.8-27B-GGUF" `
  -hff "Qwen3.8-27B-UD-Q4_K_M.gguf" `
  -hfrd "z-lab/Qwen3.8-27B-DFlash2-GGUF" `
  --spec-draft-model "Qwen3.8-27B-DFlash2-Q4_K_M.gguf" `
  --no-mmproj `
  --host 127.0.0.1 `
  --port 9931 `
  --batch-size 4096 `
  --ubatch-size 1024 `
  --ctx-size 65536 `
  --parallel 1 `
  -ngl 999 `
  --jinja `
  --chat-template-kwargs '{"preserve_thinking":true}' `
  --spec-type draft-dflash `
  --spec-draft-n-max 7 `
  --spec-draft-backend-sampling
```

会变成 `qwen3.8-27b.ini`：

```ini
version = 1

[qwen3.8-27b]
load-on-startup = true
hf-repo = unsloth/Qwen3.8-27B-GGUF
hf-file = Qwen3.8-27B-UD-Q4_K_M.gguf
hf-repo-draft = z-lab/Qwen3.8-27B-DFlash2-GGUF
spec-draft-model = Qwen3.8-27B-DFlash2-Q4_K_M.gguf
no-mmproj = true
batch-size = 4096
ubatch-size = 1024
ctx-size = 65536
parallel = 1
ngl = 999
jinja = true
chat-template-kwargs = {"preserve_thinking":true}
spec-type = draft-dflash
spec-draft-n-max = 7
spec-draft-backend-sampling = true
```

## 启动路由器 [#start-the-router]

在 llama.cpp 文件夹中打开 PowerShell 并运行：

```powershell
.\llama.exe serve --models-preset qwen3.8-27b.ini --host 127.0.0.1
```

如果配方需要 Hugging Face 令牌，请在同一 PowerShell 窗口中先设置 `$env:HF_TOKEN`，再启动路由器。首次启动时，路由器会下载模型文件。

使用[路由器健康检查](llama-cpp.md#troubleshooting)确认服务器已就绪。在 Windows PowerShell 中请用 `curl.exe` 而不是 `curl`，后者被 PowerShell 映射到另一个命令。当 `/models` 列出 `qwen3.8-27b` 且状态为 `loaded` 时，模型即可用。

## 在 Pi 中使用该模型 [#use-the-model-in-pi]

按[配置 Pi](llama-cpp.md#configure-pi)连接到 `http://127.0.0.1:9931`。预设的小节名就是模型 ID，因此本例在 `/model` 中选择 `qwen3.8-27b`。

NVIDIA 配方的内存设置假定只有所选模型使用 GPU。如果 `/llama` 显示其他已加载模型，请在使用配方模型前卸载它们。
