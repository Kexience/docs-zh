---
source_url: https://zed.dev/docs/ai/agent-panel
source_hash: sha256:692bf57ee2fefd3e67c3a8afc29af142f8e1e93db41480d459fb146c9d75a91c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 智能体面板

智能体面板是你与 AI 智能体交互的地方，它们可以读取、写入并运行你项目中的代码。
它是 Zed 的 AI 代码编辑体验的核心——可用于代码生成、重构、调试、文档编写和一般性提问。

用[命令面板](../command-palette.md)中的 <code class="hljs">agent: new thread</code> 打开它，或点击状态栏中的 ✨ 图标。

## 快速开始 {#getting-started}

如果你是第一次使用智能体面板，请为 [Zed 智能体](./zed-agent.md) 配置一个模型，或配置一个[外部智能体](./external-agents.md)。

- 使用 [LLM 提供方](./llm-providers.md)：Zed 托管的模型、API 访问、订阅、网关以及本地模型。
- 使用[外部智能体](./external-agents.md)：通过 ACP 集成的智能体。
- 如果不确定该选哪条路径，使用 [AI 快速开始](./quick-start.md)。

## 概览 {#overview}

配置好 LLM 提供方或外部智能体后，在消息编辑器中输入内容并按 `enter` 提交。
如果需要更大的空间，用 <kbd class="keybinding">shift-alt-escape&#124;shift-alt-escape</kbd> 展开编辑器。

响应会以流式返回，并带有指示器，显示模型正在使用[哪些工具](./tools.md)。
下面几节介绍你可以在这里做些什么。

> 请注意，某些智能体面板功能并非对所有外部智能体可用。从历史中恢复会话、显示 token 用量等类似功能取决于智能体集成。
> 它们的可用性因智能体而异。

### 创建新会话 {#new-thread}

默认情况下，智能体面板使用 Zed 的第一方智能体。

用 <kbd class="keybinding">cmd-n&#124;ctrl-n</kbd> 开始新会话，或通过左侧的智能体选择按钮（处于空状态时）或面板工具栏右上角的 `+` 图标打开 "New Thread…" 菜单。你也可以用 <kbd class="keybinding">cmd-alt-shift-n&#124;ctrl-alt-shift-n</kbd> 打开该菜单。

在 "New Thread…" 菜单中，你可以：

- 选择 **Zed Agent** 或任何已安装的[外部智能体](./external-agents.md)，用该智能体开始新会话。
- 选择 **New From Summary**，用当前对话的摘要作为种子开启一个全新的 Zed Agent 会话——当你接近上下文窗口上限时，这对压缩长会话很有用。
- 选择 **Terminal**，直接在智能体面板中打开终端会话——详见[终端会话](#terminal-threads)。

<code class="hljs">agent: new external agent thread</code> 会用指定的外部智能体 id 创建新会话。

你也可以从[会话侧栏](./parallel-agents.md#threads-sidebar)开始新会话，并限定在某个特定项目中——见[运行多个会话](./parallel-agents.md#running-multiple-threads)。

### 管理多个会话 {#multiple-threads}

你可以同时运行多个智能体会话，每个会话独立工作，拥有各自的智能体、上下文窗口和对话历史。用 <kbd class="keybinding">cmd-alt-j&#124;ctrl-alt-j</kbd> 打开会话侧栏，查看按项目分组的全部会话。点击任意会话即可切换过去，或使用会话切换器（<kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd>）在最近的会话之间循环，无需打开侧栏。

不再继续处理的会话可以归档：在侧栏中悬停在会话上并点击归档图标，或选中后按 <kbd class="keybinding">shift-backspace&#124;shift-backspace</kbd>。会话历史保存你所有项目中的全部会话，按时间排序，你可以随时恢复它们。

如果两个会话可能编辑同一批文件，你可以把其中一个隔离到新的 Git 工作树中。使用标题栏中的工作树选择器选择智能体在哪个工作树中运行，或创建一个新的工作树。详见[工作树隔离](./parallel-agents.md#worktree-isolation)。

关于会话侧栏和管理多个项目的更多细节，见[并行智能体](./parallel-agents.md)。

### 编辑消息 {#editing-messages}

你发送给模型的任何消息都可以编辑。
你可以点击包含你消息的卡片，用调整后的提示词和/或新的上下文重新提交。

### 排队消息

智能体处于生成状态时发送的消息，默认会排队。

默认情况下，排队消息会在智能体完成生成后发送。如果你希望排队消息更早送达 Zed 智能体——在它的下一步（通常是工具调用与响应之间）中断它，而不是等它完成——请在该消息上打开 "Steer"。引导（Steer）仅适用于 Zed 智能体，因为 Zed 无法检测外部智能体的轮次边界。

你可以编辑或删除（单条或全部）排队消息。
如果你愿意，也仍然可以立即中断智能体：点击停止按钮，或在排队消息上点击 "Send Now"（连按两次 enter）。

### 上下文菜单 {#context-menu}

在会话视图中右键点击任意智能体响应，可以打开包含以下操作的上下文菜单：

- **Copy**：将当前选中的文本以纯文本复制（选中文本时可用）。
- **Copy as Markdown**：将当前选中的文本以 Markdown 复制（选中文本时可用）。
- **Copy This Agent Response**：复制你右键点击的那条智能体响应的完整文本。
- **Scroll to Top / Scroll to Bottom**：根据当前位置滚动到会话开头或结尾。
- **Open Thread as Markdown**：在新标签页中以 Markdown 文件打开整个会话。

### 在会话中导航 {#navigating-the-thread}

在长对话中，使用面板底部的滚动箭头按钮跳到最近的提示词或会话的最开头。当会话窗格获得焦点时，你也可以用方向键、Page Up/Down、Home/End 和 Shift+Page Up/Down 滚动会话，在消息之间跳转。

当焦点在消息编辑器中时，你还可以用 <kbd class="keybinding">ctrl-pageup&#124;ctrl-pageup</kbd>、<kbd class="keybinding">ctrl-pagedown&#124;ctrl-pagedown</kbd>、<kbd class="keybinding">ctrl-home&#124;ctrl-home</kbd>、<kbd class="keybinding">ctrl-end&#124;ctrl-end</kbd>、<kbd class="keybinding">ctrl-alt-up&#124;ctrl-alt-up</kbd> 和 <kbd class="keybinding">ctrl-alt-down&#124;ctrl-alt-down</kbd> 导航会话，或用 <kbd class="keybinding">ctrl-alt-pageup&#124;ctrl-alt-shift-pageup</kbd> 和 <kbd class="keybinding">ctrl-alt-pagedown&#124;ctrl-alt-shift-pagedown</kbd> 在你的提示词之间跳转。

### 会话标题 {#thread-titles}

会话标题会根据对话内容自动生成。
但你也可以手动编辑：点击标题并输入，或点击面板右上角省略号菜单中的 "Regenerate Thread Title" 按钮重新生成。
要阻止自动生成 Zed 智能体会话标题，把 `agent.auto_generate_thread_titles` 设为 `false`。此后会话会使用你第一条消息的第一行作为标题。

### 跟随智能体 {#following-the-agent}

点击面板左下角的十字准星图标，可以跟随智能体读取和编辑文件的过程。
你的编辑器会跳到智能体触及的每个文件。

你也可以在提交消息时按住 `cmd`/`ctrl` 来自动跟随。

### 保持系统唤醒 {#prevent-idle-sleep}

智能体会话运行期间，Zed 会请求操作系统不要空闲休眠，这样即使你离开，长时间运行的轮次也不会被打断。
显示器仍可关闭，屏幕仍可锁定；只有系统休眠被阻止，且仅在会话生成期间生效，会话等待你确认时不会生效。

用 `agent.prevent_idle_sleep` 设置项关闭此行为。
如果操作系统拒绝了该请求，Zed 会记录原因并在没有该请求的情况下继续。

### 获取通知 {#get-notified}

如果你向智能体发送提示词后把 Zed 切到后台，可以选择在生成结束时收到通知，方式包括：

- 来自操作系统的桌面视觉通知
- 声音通知

这些通知可以同时使用，也可以单独使用，你可以用 `agent.notify_when_agent_waiting` 和 `agent.play_sound_when_agent_done` 设置键来自定义，包括将两者完全关闭。

### 审查更改 {#reviewing-changes}

智能体对你的项目做出更改后，面板会显示哪些文件被编辑、涉及多少个文件以及编辑了多少行。

要查看具体哪些文件被编辑，展开消息编辑器正上方出现的折叠栏，或点击 `Review Changes` 按钮（<kbd class="keybinding">shift-ctrl-r&#124;ctrl-shift-r</kbd>），它会在特殊的多重缓冲区标签页中打开所有更改。

你可以接受或拒绝每个单独的更改块，或智能体做出的整组更改。

编辑差异也可以和多重缓冲区审查窗格一样，以相同的
保留/拒绝更改块控件内联显示在单个文件中。审查处于活动状态时，这会临时覆盖缓冲区的 git diff。在设置中把 `agent.single_file_review` 设为 `true` 即可启用。

## 终端会话 {#terminal-threads}

智能体面板可以在智能体会话之外承载终端会话。关于打开、关闭、通知、终端标题以及 CLI/TUI 相关的设置，见[终端会话](./terminal-threads.md)。

## 添加上下文 {#adding-context}

智能体可以搜索你的代码库以找到相关上下文，但显式提供上下文能提高响应质量并降低延迟。

在消息编辑器中输入 `@` 来添加上下文。
你可以提及文件、目录、符号、历史会话、[技能](./skills.md)、诊断、分支差异以及要抓取的 URL。

当你粘贴从缓冲区复制的多行代码片段时，Zed 会自动把它们格式化为带文件上下文的 @ 提及。
如果不想使用这种自动格式化，用 <kbd class="keybinding">cmd-shift-v&#124;ctrl-shift-v</kbd> 直接粘贴原始文本。

### 将选区作为上下文

此外，你还可以在缓冲区或终端中选中文本，用 <kbd class="keybinding">cmd->&#124;ctrl-></kbd> 快捷键、运行 <code class="hljs">agent: add selection to thread</code> 操作，或在消息编辑器的 `+` 菜单中选择 "Selection" 项来把它添加为上下文。

### 将图片作为上下文

对于支持视觉模型的提供方，你也可以在提示词中附加图片。
OpenAI GPT-4o 及更新版本、Anthropic Claude 3 及更新版本、Google Gemini 1.5 和 2.0，以及 Bedrock 视觉模型（Claude 3+、Amazon Nova Pro 和 Lite、Meta Llama 3.2 Vision、Mistral Pixtral）都支持图片输入。

要添加图片，你可以在项目的文件夹中通过 @ 提及搜索它，或把它从文件系统直接拖到智能体面板的消息编辑器中。
复制图片并粘贴同样受支持。

## Token 用量与压缩 {#token-usage}

Zed 会在面板消息编辑器中的配置档选择器附近显示当前活动会话消耗的 token 数量。

当 Zed 智能体会话接近配置的 token 阈值时，Zed 会自动压缩长会话。压缩会总结较早的消息，并在模型上下文中用该摘要替换它们，为下一轮留出更多空间。会话中会显示一条 **Context Compacted** 条目，你可以展开它查看摘要。你也可以在消息编辑器中输入 `/compact` 手动压缩。

如果所选模型的上下文窗口太小，无法自动压缩（小于 80000 token），当你接近 token 上限时，消息编辑器上方会出现一条横幅。使用该横幅中的 **Start New Thread**，或从 New Thread 菜单（右上角的 `+` 按钮）选择 **New From Summary**，在一个以摘要为种子的新会话中继续。你也可以在新会话中 @ 提及过去的会话。

用 `agent.auto_compact` 配置自动压缩。选项见[智能体设置](./agent-settings.md#automatic-compaction)。

## 切换模型 {#changing-models}

配置好 LLM 提供方之后——无论是通过 [API 访问](./use-api-access.md) 还是通过 [Zed 托管模型](../account/zed-hosted-models.md)——你可以点击消息编辑器上的模型选择器，或使用 <kbd class="keybinding">cmd-alt-/&#124;ctrl-alt-/</kbd> 快捷键在它们的模型之间切换。

在 Zed 智能体中选择模型也会把它保存为 `agent.default_model`，因此新会话会以它开始。当会话使用你的默认模型时，思考、努力程度和快速模式的更改也会被保存。

如果只想为当前会话更改模型、配置档或思考努力程度，用 <kbd class="keybinding">cmd-enter&#124;alt-enter</kbd> 而不是 `Enter` 来选择，或者在 macOS 上按住 `Cmd`（Linux 和 Windows 上按住 `Ctrl`）点击它。此时会话变为仅限本会话：你在其中所做的任何更改都不会被保存为默认值，选择器旁边会出现一个圆点。要退出仅限本会话模式，点击该圆点并选择 Reset to Defaults（<code class="hljs">agent: reset thread to defaults</code>）回到默认值，或选择 Save as Default（<code class="hljs">agent: save thread as defaults</code>）把该会话当前的设置设为你的新默认值。

> 同一个模型可以通过多个提供方提供——例如 Claude Sonnet 4.5 可通过 Zed Pro、OpenRouter、Anthropic 直连等多种渠道使用。
> 请确保为你想使用的模型选择了正确的模型 **_provider_**，它由模型选择器中模型左侧的徽标标示。

### 收藏模型

你可以通过模型选择器（悬停模型时出现的星形图标按钮）或通过设置中的 `agent.favorite_models` 设置键把特定模型标记为收藏。

用 <kbd class="keybinding">alt-tab&#124;alt-l</kbd> 在收藏之间循环，无需打开模型选择器。这也会把该模型保存为你的默认模型，除非会话处于仅限本会话模式。

## 使用工具与配置档 {#using-tools}

智能体面板支持工具调用，从而实现智能体式编辑。Zed 内置了用于搜索代码库、编辑文件、运行终端命令等的[内置工具](./tools.md)。

使用[智能体配置档](./agent-profiles.md) 选择在 Zed 智能体会话中哪些内置工具和 MCP 工具可用。使用[工具权限](./tool-permissions.md) 控制受权限门控的工具调用是允许、拒绝还是需要确认。

你可以通过 [MCP 服务器](./mcp.md) 添加外部工具。

### 模型支持 {#model-support}

工具调用需要每个模型和模型提供方单独支持。
因此，尽管存在内置工具，某些模型可能无法使用它们。
如果你选择的模型属于这种情况，应该会看到 "No tools" 标签。

所有 [Zed 托管模型](../account/zed-hosted-models.md) 开箱即支持工具调用。

### MCP 服务器 {#mcp-servers}

与内置工具类似，某些模型可能不支持给定 MCP 服务器中的全部工具。
Zed 的界面会通过模型选择器附近出现的警告图标告知你这一点。

## 错误与调试 {#errors-and-debugging}

如果遇到错误或异常的 LLM 行为，用 <code class="hljs">agent: open active thread as markdown</code> 把会话以 Markdown 打开，并附加到你的 GitHub issue 中。

当焦点在面板的编辑器上时，你也可以点击拇指向下按钮右侧的文件图标按钮，把会话以 Markdown 打开。

## 反馈 {#feedback}

你可以评价智能体响应，以帮助改进 Zed 的系统提示词和工具。

> **警告：** 评价 AI 响应会把对话会话发送给 Zed。该
> 对话会话包含你的消息、AI 响应以及会话元数据。
> 更多信息见[反馈与训练数据](./ai-improvement.md) 和
> [AI 隐私](./privacy-and-security.md)。
> **_如果你不希望数据保存在 Zed 的服务器上，请不要评价_**。
> 未经你明确评价响应，我们不会收集用于改进 Zed 智能体体验的数据。

为帮助改进 Zed 的系统提示词和工具，请使用每条响应末尾的拇指向下/向上控件评价响应。
如果是拇指向下，会出现一个新的文本区域，你可以在其中补充更多细节说明发生了什么。

你可以在智能体响应之后任意时间对会话提供反馈，并且同一个会话中可以多次提供。
