---
source_url: https://zed.dev/docs/ai/edit-prediction
source_hash: sha256:a0806b8d96ad0695aef672faf71762277862a8f23525d563c4a6756d81f9c24e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 编辑预测

编辑预测是 Zed 的 AI 代码补全工作方式：LLM 预测你想写的代码。
当你输入时，Zed 向编辑预测提供方请求预测，提供方返回单行或多行建议，你按 `tab` 接受。

默认提供方是 [Zeta，一个由 Zed 开发的开源模型](https://zed.dev/blog/zeta2)，但你也可以使用 [其他提供方](#other-providers)，例如 GitHub Copilot、Mercury Coder 和 Codestral。

关于隐私和训练数据的细节，见
[AI 隐私](./privacy-and-security.md) 和
[反馈与训练数据](./ai-improvement.md#edit-predictions)。

## 配置 Zeta

要使用 Zeta，请[登录](../authentication.md#what-features-require-signing-in)。
登录后，随着你输入就会出现预测。

你可以通过打开[设置编辑器](zed://settings/edit_predictions.providers)（macOS 上为 `Cmd+,`，Linux/Windows 上为 `Ctrl+,`）并搜索 `edit_predictions` 来确认 Zeta 已正确配置。`provider` 字段应设为 `Zed AI`。

或者在 settings.json 中验证：

```json 
{
  "edit_predictions": {
    "provider": "zed"
  }
}
```

状态栏中的 Z 图标也表示 Zeta 处于活动状态。

### 定价与套餐

Zeta 预测包含在 [Zed Pro](../account/plans-and-pricing.md#pro)、[Pro 试用](../account/plans-and-pricing.md#trials) 以及[学生版](../account/plans-and-pricing.md#student)和 [Business](../account/plans-and-pricing.md#business) 套餐中。在免费版套餐中，你可以使用[其他提供方](#other-providers)，例如 GitHub Copilot 或[本地模型](#local-and-self-hosted-models)。详见 [Zed 的定价页面](https://zed.dev/pricing)。

### 切换模式 {#switching-modes}

编辑预测有两种显示模式：

1. `eager`（默认）：只要不与[语言服务器补全](../completions.md)冲突，预测就内联显示
2. `subtle`：只有按住修饰键（默认为 `alt`）时预测才内联出现

通过 `mode` 键在两者之间切换：

```json 
"edit_predictions": {
  "mode": "eager" // or "subtle"
},
```

或者通过状态栏菜单直接从界面切换：

![编辑预测状态栏菜单，带有模式切换开关。](https://zed.dev/img/edit-prediction/status-bar-menu.webp)

> 请注意，编辑预测模式适用于任何预测提供方。

## 默认键绑定

在所有平台上，你都可以用 `alt-tab` 接受编辑预测。在 Linux 和 Windows 上，`alt-tab` 常被系统用于切换窗口，因此在那些平台上 `alt-l` 也被绑定为编辑预测的默认快捷键。

在 `eager` 模式下，你也可以用 `tab` 键接受编辑预测，除非补全菜单处于打开状态，此时 `tab` 会接受 LSP 补全。要用 `tab` 插入空白，你需要先用 <kbd class="keybinding">escape&#124;escape</kbd> 关闭预测，然后再按 `tab`。

<code class="hljs">editor: accept next word edit prediction</code>（<kbd class="keybinding">ctrl-cmd-right&#124;alt-k</kbd>）可用于接受当前编辑预测直到下一个词边界。
<code class="hljs">editor: accept next line edit prediction</code>（<kbd class="keybinding">ctrl-cmd-down&#124;alt-j</kbd>）可用于接受当前编辑预测直到新行边界。

## 配置编辑预测快捷键 {#edit-predictions-keybinding}

### 快捷键示例：始终使用 Tab

要始终用 `tab` 接受编辑预测，无论 LSP 补全菜单是否打开，你可以在键位映射中添加以下内容：

用 <code class="hljs">zed: open keymap</code>（<kbd class="keybinding">cmd-k cmd-s&#124;ctrl-k ctrl-s</kbd>）打开[键位映射编辑器](../key-bindings.md)，搜索 `AcceptEditPrediction`，右键点击 `tab` 的绑定并点击 `edit`。然后把该绑定生效的上下文改为仅 `Editor && edit_prediction` 并保存。

或者，你可以把以下内容放进 `keymap.json`：

```json 
[
  {
    "context": "Editor && edit_prediction",
    "bindings": {
      "tab": "editor::AcceptEditPrediction"
    }
  }
]
```

之后，<kbd class="keybinding">tab&#124;tab</kbd> 仍可用于接受 LSP 补全。

### 快捷键示例：始终使用 Alt-Tab

要停止用 `tab` 接受编辑预测并始终改用 `alt-tab`，请在 eager 编辑预测上下文中解绑默认的 `tab` 绑定：

用 <code class="hljs">zed: open keymap</code>（<kbd class="keybinding">cmd-k cmd-s&#124;ctrl-k ctrl-s</kbd>）打开键位映射编辑器，搜索 `AcceptEditPrediction`，右键点击 `tab` 的绑定并删除它。

或者，你可以把以下内容放进 `keymap.json`：

```json 
[
  {
    "context": "Editor && edit_prediction",
    "unbind": {
      "tab": "editor::AcceptEditPrediction"
    }
  }
]
```

之后，`alt-tab` 仍可用于接受编辑预测，在 Linux 和 Windows 上 `alt-l` 也是如此，除非你解绑它。

### 快捷键示例：重新绑定 Tab 和 Alt-Tab

要把两个默认接受绑定都改到其他按键，请解绑它们并添加你的替代绑定：

用 <code class="hljs">zed: open keymap</code>（<kbd class="keybinding">cmd-k cmd-s&#124;ctrl-k ctrl-s</kbd>）打开键位映射编辑器，搜索 `AcceptEditPrediction`，右键点击 `tab` 的绑定并删除它。然后右键点击 `alt-tab` 的绑定，选择 "Edit"，录制你想要的按键并保存。

或者，你可以把以下内容放进 `keymap.json`：

```json 
[
  {
    "context": "Editor && edit_prediction",
    "unbind": {
      "alt-tab": "editor::AcceptEditPrediction",
      // Add this as well on Windows/Linux
      // "alt-l": "editor::AcceptEditPrediction",
      "tab": "editor::AcceptEditPrediction"
    },
    "bindings": {
      "ctrl-enter": "editor::AcceptEditPrediction"
    }
  }
]
```

在这种情况下，由于该绑定包含修饰键 `ctrl`，它会被用于在 subtle 模式下或补全菜单打开时预览预测。

### 清理旧的键位映射条目

如果你在 Zed `v0.229.0` 之前配置过编辑预测快捷键，你的 `keymap.json` 中可能有些条目现在已经多余。

**旧的 tab 变通方案**：在 `unbind` 出现之前，阻止 `tab` 接受编辑预测的唯一方法是把所有默认的非编辑预测 `tab` 绑定复制到键位映射中，同时添加自定义的 `AcceptEditPrediction` 绑定。如果你的键位映射仍包含这些复制粘贴的条目，请删除它们，改用上面示例中所示的单个 `"unbind"` 条目。

**重命名的上下文**：`edit_prediction_conflict` 上下文已被 `edit_prediction && (showing_completions || in_leading_whitespace)` 取代。Zed 会自动迁移任何使用 `edit_prediction_conflict` 的绑定，因此你无需做任何更改。

## 配置预测防抖

预测防抖控制 Zed 在你停止输入后等待多久才自动请求编辑预测。在所选提供方的设置中以毫秒为单位配置：

```json 
{
  "edit_predictions": {
    "provider": "open_ai_compatible_api",
    "open_ai_compatible_api": {
      "prediction_debounce": 500
    }
  }
}
```

默认防抖取决于提供方：

| 提供方 | 默认值 |
| --------------------- | ------: |
| GitHub Copilot        |   75 ms |
| Codestral             |  150 ms |
| Zed                   |    0 ms |
| Mercury               |    0 ms |
| Ollama                |    0 ms |
| OpenAI 兼容 API        |    0 ms |

把 `prediction_debounce` 设为 `0` 可禁用额外延迟。正常的请求节流仍可能生效。用 <code class="hljs">editor: show edit prediction</code> 显式请求预测会绕过所配置的防抖。

## 禁用自动编辑预测

你可以在多个层级禁用编辑预测，或完全关闭它们。

或者，考虑[使用 Subtle 模式](#switching-modes)。

### 在缓冲区中

要让预测不在你输入时自动出现，请在设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中设置：

```json 
{
  "show_edit_predictions": false
}
```

这会隐藏存在可用预测的所有提示，无论你处于[哪种显示模式](#switching-modes)。
不过，你仍然可以通过执行 <code class="hljs">editor: show edit prediction</code> 或按 <kbd class="keybinding">alt-tab&#124;alt-\\</kbd> 手动触发编辑预测。

### 针对特定语言

要在处理特定语言时让预测不在你输入时自动出现，请在设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中设置：

```json 
{
  "languages": {
    "Python": {
      "show_edit_predictions": false
    }
  }
}
```

### 在特定目录中

要为特定目录或文件禁用编辑预测，请在设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中设置：

```json 
{
  "edit_predictions": {
    "disabled_globs": ["~/.config/zed/settings.json"]
  }
}
```

### 完全关闭

要针对所有提供方完全关闭编辑预测，请把设置显式设为 `none`，如下所示：

```json 
{
  "edit_predictions": {
    "provider": "none"
  }
}
```

## 配置其他提供方 {#other-providers}

编辑预测也可以与其他提供方配合使用。

### GitHub Copilot {#github-copilot}

要使用 GitHub Copilot 作为提供方，请在设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中设置：

```json 
{
  "edit_predictions": {
    "provider": "copilot"
  }
}
```

要登录 GitHub Copilot，请点击状态栏中的 Copilot 图标。会弹出一个窗口显示设备代码。点击复制按钮复制代码，然后点击 "Connect to GitHub" 在浏览器中打开 GitHub 验证页面。在提示时粘贴代码。授权成功后弹窗会自动关闭。

#### 使用 GitHub Copilot Enterprise

如果你的组织使用 GitHub Copilot Enterprise，你可以在设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中指定企业 URI，让 Zed 使用你的企业实例：

```json 
{
  "copilot": {
    "enterprise_uri": "https://your.enterprise.domain"
  }
}
```

把 `"https://your.enterprise.domain"` 替换为你的 GitHub Enterprise 管理员提供的 URL（例如 `https://foo.ghe.com`）。

此设置同时适用于 Copilot 编辑预测和 Copilot Chat。
设置后，Zed 会通过你的企业端点路由 Copilot 请求。
当你点击状态栏中的 Copilot 图标登录时，会被重定向到所配置的企业 URL 以完成认证。
所有其他 Copilot 功能与用法保持不变。

Copilot 可以提供多个补全备选，它们可以用以下操作导航：

- <code class="hljs">editor: next edit prediction</code>（<kbd class="keybinding">alt-tab&#124;alt-]</kbd>）：循环到下一个编辑预测
- <code class="hljs">editor: previous edit prediction</code>（<kbd class="keybinding">alt-shift-tab&#124;alt-[</kbd>）：循环到上一个编辑预测

### Mercury Coder {#mercury-coder}

要使用 Inception Labs 的 [Mercury Coder](https://www.inceptionlabs.ai/) 作为提供方：

1. 打开设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）
2. 搜索 "Edit Predictions" 并点击 **Configure Providers**
3. 找到 Mercury 区域，输入你从
   [Inception Labs 仪表板](https://platform.inceptionlabs.ai/dashboard/api-keys)获取的 API 密钥

或者，点击状态栏中的编辑预测图标，并从菜单中选择
**Configure Providers**。

添加 API 密钥后，Mercury Coder 会出现在状态栏菜单的提供方下拉列表中，你可以在那里选择它。你也可以直接在设置文件中设置它：

```json 
{
  "edit_predictions": {
    "provider": "mercury"
  }
}
```

### Codestral {#codestral}

要使用 Mistral 的 Codestral 作为提供方：

1. 打开设置编辑器（macOS 上为 `Cmd+,`，Linux/Windows 上为 `Ctrl+,`）
2. 搜索 "Edit Predictions" 并点击 **Configure Providers**
3. 找到 Codestral 区域，输入你从
   [Codestral 仪表板](https://console.mistral.ai/codestral)获取的 API 密钥

或者，点击状态栏中的编辑预测图标，并从菜单中选择
**Configure Providers**。

添加 API 密钥后，Codestral 会出现在状态栏菜单的提供方下拉列表中，你可以在那里选择它。你也可以直接在设置文件中设置它：

```json 
{
  "edit_predictions": {
    "provider": "codestral"
  }
}
```

### 本地和自托管模型

你可以通过 Ollama 或任何实现 OpenAI 补全 API 格式的服务器使用本地或自托管的编辑预测模型。这适用于 Ollama、vLLM、llama.cpp server、LocalAI 以及其他兼容服务器。

#### Ollama

把 `ollama` 设为提供方并配置本地模型：

```json 
{
  "edit_predictions": {
    "provider": "ollama",
    "ollama": {
      "api_url": "http://localhost:11434",
      "model": "qwen2.5-coder:7b-base",
      "prompt_format": "infer",
      "max_output_tokens": 512
    }
  }
}
```

#### OpenAI 兼容服务器

把 `open_ai_compatible_api` 设为提供方并配置 API 端点：

```json 
{
  "edit_predictions": {
    "provider": "open_ai_compatible_api",
    "open_ai_compatible_api": {
      "api_url": "http://localhost:8080/v1/completions",
      "model": "deepseek-coder-6.7b-base",
      "prompt_format": "deepseek_coder",
      "max_output_tokens": 512
    }
  }
}
```

`prompt_format` 设置控制代码上下文如何为模型格式化。使用 `"infer"` 从模型名称推断格式，或显式指定一种：

- `zeta` - Zeta 1 格式
- `zeta2` - Zeta 2 格式
- `zeta2_1` - Zeta 2.1 格式
- `code_llama` - CodeLlama 格式：`<PRE> prefix <SUF> suffix <MID>`
- `star_coder` - StarCoder 格式：`<fim_prefix>prefix<fim_suffix>suffix<fim_middle>`
- `deepseek_coder` - 带特殊 unicode 标记的 DeepSeek 格式
- `qwen` - Qwen/CodeGemma 格式：`<|fim_prefix|>prefix<|fim_suffix|>suffix<|fim_middle|>`
- `code_gemma` - CodeGemma 格式：`<|fim_prefix|>prefix<|fim_suffix|>suffix<|fim_middle|>`
- `codestral` - Codestral 格式：`[SUFFIX]suffix[PREFIX]prefix`
- `glm` - 带代码标记的 GLM-4 格式
- `sweep` - [Sweep Next Edit](https://huggingface.co/sweepai/sweep-next-edit-1.5B/blob/main/run_model.py) 重写窗口格式，对相关文件使用 `<|file_sep|>` 文件块、`original/...`、`current/...` 和 `updated/...`。
- `infer` - 从模型名称自动检测（默认）

使用 `"prompt_format": "infer"` 时，Zed 会自动为名为 `zeta2` 的模型使用 Zeta 2 格式，为名为 `zeta2.1` 的模型使用 Zeta 2.1 格式。

例如，要用 Ollama 使用 Zeta 2：

```json 
{
  "edit_predictions": {
    "provider": "ollama",
    "ollama": {
      "api_url": "http://localhost:11434",
      "model": "zeta2",
      "prompt_format": "infer",
      "max_output_tokens": 512
    }
  }
}
```

要用 OpenAI 兼容服务器使用 Zeta 2.1：

```json 
{
  "edit_predictions": {
    "provider": "open_ai_compatible_api",
    "open_ai_compatible_api": {
      "api_url": "http://localhost:8080/v1/completions",
      "model": "zeta2.1",
      "prompt_format": "infer",
      "max_output_tokens": 512
    }
  }
}
```

当模型名称不匹配时，你也可以显式设置 `"prompt_format": "zeta2"` 或 `"prompt_format": "zeta2_1"`。

你的 OpenAI 兼容服务器必须实现 OpenAI 的 `/v1/completions` 端点。编辑预测会以这种格式发送 POST 请求：

```json
{
  "model": "your-model-name",
  "prompt": "formatted-code-context",
  "max_tokens": 256,
  "temperature": 0.2,
  "stop": ["<|endoftext|>", ...]
}
```

## 另见

- [智能体面板](./agent-panel.md)：具备文件读写和终端访问的智能体式编辑
- [行内助手](./inline-assistant.md)：对选中代码进行提示词驱动的转换
