---
source_url: https://zed.dev/docs/all-actions
source_hash: sha256:d5cc2d02dc2f5bd7a01bd1edb8bee80afd3a498e4cda8809d682f3b5010d7bc7
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 所有操作

<dl style="line-height: 1.8;">
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>action: sequence</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行一串操作。

注意：这**不会**等待异步操作完成后再运行下一个操作。<br>
键位映射名：<code>action::Sequence</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>activity indicator: show error message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在状态栏中显示来自语言服务器的错误消息。<br>
键位映射名：<code>activity_indicator::ShowErrorMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: add selection to thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前选区作为智能体面板中会话的上下文添加。<br>
键位映射名：<code>agent::AddSelectionToThread</code><br>
弃用别名：<code>assistant::QuoteSelection</code>, <code>agent::QuoteSelection</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: allow always</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
允许此操作并记住该选择。<br>
键位映射名：<code>agent::AllowAlways</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: allow once</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
仅此次允许该操作。<br>
键位映射名：<code>agent::AllowOnce</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: archive selected thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
归档当前选中的会话。<br>
键位映射名：<code>agent::ArchiveSelectedThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: authorize tool call</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用指定的权限选项授权一次工具调用的操作。
权限粒度下拉框用它来授权工具调用。<br>
键位映射名：<code>agent::AuthorizeToolCall</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: chat</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
与智能体开始一段聊天对话。<br>
键位映射名：<code>agent::Chat</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: chat with follow</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始一段启用后续追问的聊天对话。<br>
键位映射名：<code>agent::ChatWithFollow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: clear message queue</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清空队列中的所有消息。<br>
键位映射名：<code>agent::ClearMessageQueue</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: copy thread to clipboard</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前会话以 JSON 形式复制到剪贴板，用于调试。<br>
键位映射名：<code>agent::CopyThreadToClipboard</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: create skill from url</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开技能创建窗口，从 GitHub URL 导入技能。<br>
键位映射名：<code>agent::CreateSkillFromUrl</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle favorite models</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 ACP 模型选择器中循环切换已收藏的模型。<br>
键位映射名：<code>agent::CycleFavoriteModels</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle mode selector</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
循环切换可用的会话模式。<br>
键位映射名：<code>agent::CycleModeSelector</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle next inline assist</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到下一个行内助手建议。<br>
键位映射名：<code>agent::CycleNextInlineAssist</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle previous inline assist</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到上一个行内助手建议。<br>
键位映射名：<code>agent::CyclePreviousInlineAssist</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle response speed</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在启用更快响应时于 Fast 和 Ultrafast 之间切换。<br>
键位映射名：<code>agent::CycleResponseSpeed</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: cycle thinking effort</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
循环切换当前模型可用的思考强度级别。<br>
键位映射名：<code>agent::CycleThinkingEffort</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: dismiss thread search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭会话搜索栏。<br>
键位映射名：<code>agent::DismissThreadSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: edit first queued message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
编辑队列中的第一条消息（下一条要发送的消息）。<br>
键位映射名：<code>agent::EditFirstQueuedMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: expand message editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把消息编辑器展开为全尺寸。<br>
键位映射名：<code>agent::ExpandMessageEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: focus agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>agent::FocusAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: follow</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跟随智能体的建议。<br>
键位映射名：<code>agent::Follow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: import threads from other channels</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从其他 Zed 发布通道（例如 Preview、Nightly）导入智能体会话。<br>
键位映射名：<code>agent::ImportThreadsFromOtherChannels</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: keep</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
保留当前建议或改动。<br>
键位映射名：<code>agent::Keep</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: keep all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
保留所有建议或改动。<br>
键位映射名：<code>agent::KeepAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: load thread from clipboard</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从剪贴板中的 JSON 加载会话，用于调试。<br>
键位映射名：<code>agent::LoadThreadFromClipboard</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: logout agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
退出当前外部智能体<br>
键位映射名：<code>agent::LogoutAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: manage profiles</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开配置档管理界面，用于配置智能体工具和设置。<br>
键位映射名：<code>agent::ManageProfiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: manage skills</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在设置窗口中打开技能管理器。<br>
键位映射名：<code>agent::ManageSkills</code><br>
弃用别名：<code>agent::OpenRulesLibrary</code>, <code>assistant::OpenRulesLibrary</code>, <code>assistant::DeployPromptLibrary</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: new external agent thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
新建一个外部智能体对话会话。<br>
键位映射名：<code>agent::NewExternalAgentThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: new native agent thread from summary</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>agent::NewNativeAgentThreadFromSummary</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: new terminal thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
启动一个新的终端会话。<br>
键位映射名：<code>agent::NewTerminalThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: new thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
新建一个对话会话，可选择基于已有会话创建。<br>
键位映射名：<code>agent::NewThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open active thread as markdown</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把活动会话作为 markdown 文件打开。<br>
键位映射名：<code>agent::OpenActiveThreadAsMarkdown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open add context menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在消息编辑器中打开 "Add Context" 菜单。<br>
键位映射名：<code>agent::OpenAddContextMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open agent diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开智能体 diff 视图以审查改动。<br>
键位映射名：<code>agent::OpenAgentDiff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open global AGENTS.md rules</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开用户全局的 AGENTS.md 规则文件。<br>
键位映射名：<code>agent::OpenGlobalAGENTS.mdRules</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open onboarding modal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开智能体新手引导模态窗口。<br>
键位映射名：<code>agent::OpenOnboardingModal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open permission dropdown</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开当前工具调用的权限粒度下拉框。<br>
键位映射名：<code>agent::OpenPermissionDropdown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open project AGENTS.md rules</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目的 AGENTS.md 规则文件。<br>
键位映射名：<code>agent::OpenProjectAGENTS.mdRules</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开智能体设置界面。<br>
键位映射名：<code>agent::OpenSettings</code><br>
弃用别名：<code>agent::OpenConfiguration</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: open skill creator</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开技能创建窗口以创建新技能。<br>
键位映射名：<code>agent::OpenSkillCreator</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: paste raw</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
粘贴剪贴板内容且不带任何格式。<br>
键位映射名：<code>agent::PasteRaw</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reauthenticate agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Gemini 上触发重新认证<br>
键位映射名：<code>agent::ReauthenticateAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reject</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
拒绝当前建议或改动。<br>
键位映射名：<code>agent::Reject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reject all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
拒绝所有建议或改动。<br>
键位映射名：<code>agent::RejectAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reject once</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
仅此次拒绝该操作。<br>
键位映射名：<code>agent::RejectOnce</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: remove first queued message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从队列中移除第一条消息（下一条要发送的消息）。<br>
键位映射名：<code>agent::RemoveFirstQueuedMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: remove selected thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除当前选中的会话。<br>
键位映射名：<code>agent::RemoveSelectedThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: rename selected thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重命名当前选中的会话。<br>
键位映射名：<code>agent::RenameSelectedThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: rerun rules to skills migration</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新运行从规则到技能的迁移。<br>
键位映射名：<code>agent::RerunRulesToSkillsMigration</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset agent zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置智能体面板的缩放级别（智能体 UI 和缓冲区字体大小）。<br>
键位映射名：<code>agent::ResetAgentZoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset fast mode warnings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为所有提供方和模型重新启用快速模式警告。<br>
键位映射名：<code>agent::ResetFastModeWarnings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset onboarding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置智能体新手引导状态。<br>
键位映射名：<code>agent::ResetOnboarding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset thread to defaults</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把仅针对该会话的设置重置为你的默认配置档、模型和模型选项。<br>
键位映射名：<code>agent::ResetThreadToDefaults</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset trial end upsell</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置试用结束的升级提示通知。<br>
键位映射名：<code>agent::ResetTrialEndUpsell</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: reset trial upsell</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置试用升级提示通知。<br>
键位映射名：<code>agent::ResetTrialUpsell</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: resolve conflicted files with agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个新的智能体会话，用于解决指定文件路径中的合并冲突。<br>
键位映射名：<code>agent::ResolveConflictedFilesWithAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: resolve conflicts with agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个新的智能体会话，用于解决特定的合并冲突。<br>
键位映射名：<code>agent::ResolveConflictsWithAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: review branch diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
带着给定的分支 diff 打开一个新的智能体会话以供审查。<br>
键位映射名：<code>agent::ReviewBranchDiff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: save thread as defaults</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把仅针对该会话的配置档、模型和模型选项保存为你的默认值。<br>
键位映射名：<code>agent::SaveThreadAsDefaults</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出向下滚动三行。<br>
键位映射名：<code>agent::ScrollOutputLineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出向上滚动三行。<br>
键位映射名：<code>agent::ScrollOutputLineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出向下一页滚动。<br>
键位映射名：<code>agent::ScrollOutputPageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出向上一页滚动。<br>
键位映射名：<code>agent::ScrollOutputPageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output to bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出滚动到底部。<br>
键位映射名：<code>agent::ScrollOutputToBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output to next message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出滚动到下一个用户消息。<br>
键位映射名：<code>agent::ScrollOutputToNextMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output to previous message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出滚动到上一个用户消息。<br>
键位映射名：<code>agent::ScrollOutputToPreviousMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: scroll output to top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把输出滚动到顶部。<br>
键位映射名：<code>agent::ScrollOutputToTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: select agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择智能体面板中新建会话所用的智能体，但不打开
该面板。所选的智能体会在下次打开面板时
被启动。<br>
键位映射名：<code>agent::SelectAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: select next thread match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中会话搜索的下一个匹配项。<br>
键位映射名：<code>agent::SelectNextThreadMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: select permission granularity</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从下拉框中选择一个权限粒度选项的操作。
这会更新所选的粒度，但不会触发授权。<br>
键位映射名：<code>agent::SelectPermissionGranularity</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: select previous thread match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中会话搜索的上一个匹配项。<br>
键位映射名：<code>agent::SelectPreviousThreadMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: send immediately</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
中断当前生成并立即发送消息。<br>
键位映射名：<code>agent::SendImmediately</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: send next queued message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
立即发送队列中的下一条消息。<br>
键位映射名：<code>agent::SendNextQueuedMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换智能体面板。<br>
键位映射名：<code>agent::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle command pattern</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换权限下拉框中某个命令模式复选框的操作。<br>
键位映射名：<code>agent::ToggleCommandPattern</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle fast mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为支持快速模式的模型切换该模式。<br>
键位映射名：<code>agent::ToggleFastMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>agent::ToggleFocus</code><br>
弃用别名：<code>assistant::ToggleFocus</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle model selector</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语言模型选择器下拉框。<br>
键位映射名：<code>agent::ToggleModelSelector</code><br>
弃用别名：<code>assistant::ToggleModelSelector</code>, <code>assistant2::ToggleModelSelector</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle new thread menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换用于创建新智能体会话的菜单。<br>
键位映射名：<code>agent::ToggleNewThreadMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle options menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换智能体设置与偏好的选项菜单。<br>
键位映射名：<code>agent::ToggleOptionsMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle profile selector</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换配置档或模式选择器，用于在智能体配置档之间切换。<br>
键位映射名：<code>agent::ToggleProfileSelector</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前智能体会话的内容上开启或关闭会话内搜索。<br>
键位映射名：<code>agent::ToggleSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle steer first queued message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换队列中第一条消息的引导（steering）：开启时会
在智能体下一步时打断它，而不是等它完成。<br>
键位映射名：<code>agent::ToggleSteerFirstQueuedMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle thinking effort menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开或关闭思考强度选择器菜单。<br>
键位映射名：<code>agent::ToggleThinkingEffortMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: toggle thinking mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为支持扩展思考的模型切换思考模式。<br>
键位映射名：<code>agent::ToggleThinkingMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agent: undo last reject</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销最近一次拒绝操作，恢复被拒绝的改动。<br>
键位映射名：<code>agent::UndoLastReject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agents sidebar: focus sidebar filter</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到侧栏的搜索/过滤编辑器。<br>
键位映射名：<code>agents_sidebar::FocusSidebarFilter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agents sidebar: new thread in group</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前选中或活动的项目组中新建会话。<br>
键位映射名：<code>agents_sidebar::NewThreadInGroup</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agents sidebar: toggle thread history</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在会话列表和会话历史之间切换。<br>
键位映射名：<code>agents_sidebar::ToggleThreadHistory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>agents sidebar: toggle thread switcher</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在侧栏获得焦点时切换会话切换器弹窗。<br>
键位映射名：<code>agents_sidebar::ToggleThreadSwitcher</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>app menu: activate menu left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活客户端应用菜单中左侧的菜单。

不适用于平台菜单栏（例如 macOS 上的菜单栏）。<br>
键位映射名：<code>app_menu::ActivateMenuLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>app menu: activate menu right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活客户端应用菜单中右侧的菜单。

不适用于平台菜单栏（例如 macOS 上的菜单栏）。<br>
键位映射名：<code>app_menu::ActivateMenuRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>app menu: open application menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在客户端应用菜单中打开指定名称的菜单。

不适用于平台菜单栏（例如 macOS 上的菜单栏）。<br>
键位映射名：<code>app_menu::OpenApplicationMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>assistant: inline assist</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以指定的配置展开助手界面。<br>
键位映射名：<code>assistant::InlineAssist</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>auto update: check</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
检查可用更新。<br>
键位映射名：<code>auto_update::Check</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>auto update: dismiss message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
忽略更新错误消息。<br>
键位映射名：<code>auto_update::DismissMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>auto update: view release notes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在浏览器中打开当前版本的发布说明。<br>
键位映射名：<code>auto_update::ViewReleaseNotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>auto update: view release notes locally</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在新标签页中打开当前版本的发布说明。<br>
键位映射名：<code>auto_update::ViewReleaseNotesLocally</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>bedrock: tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>bedrock::Tab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>bedrock: tab prev</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>bedrock::TabPrev</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: cycle branch filter</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
循环切换分支过滤器。<br>
键位映射名：<code>branch_picker::CycleBranchFilter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: delete branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除选中的 git 分支。对于远程跟踪分支，这只会移除本地跟踪引用。<br>
键位映射名：<code>branch_picker::DeleteBranch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: force delete branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
强制删除选中的 git 分支。对于远程跟踪分支，这只会移除本地跟踪引用。<br>
键位映射名：<code>branch_picker::ForceDeleteBranch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: show all branches</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示所有分支。<br>
键位映射名：<code>branch_picker::ShowAllBranches</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: show local branches</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
只显示本地分支。<br>
键位映射名：<code>branch_picker::ShowLocalBranches</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: show remote branches</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
只显示远程分支。<br>
键位映射名：<code>branch_picker::ShowRemoteBranches</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>branch picker: toggle filter menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换分支过滤菜单。<br>
键位映射名：<code>branch_picker::ToggleFilterMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>buffer search: deploy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以指定的配置打开缓冲区搜索界面。<br>
键位映射名：<code>buffer_search::Deploy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>buffer search: deploy replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开搜索与替换界面。<br>
键位映射名：<code>buffer_search::DeployReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>buffer search: dismiss</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
收起搜索栏。<br>
键位映射名：<code>buffer_search::Dismiss</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>buffer search: focus editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移回编辑器。<br>
键位映射名：<code>buffer_search::FocusEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>buffer search: use selection for find</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用选区或光标下的单词设置搜索查询。<br>
键位映射名：<code>buffer_search::UseSelectionForFind</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>call hierarchy: show incoming calls</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>call_hierarchy::ShowIncomingCalls</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>call hierarchy: show outgoing calls</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>call_hierarchy::ShowOutgoingCalls</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>call hierarchy: toggle direction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>call_hierarchy::ToggleDirection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>channel modal: toggle mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在邀请成员和管理成员模式之间切换。<br>
键位映射名：<code>channel_modal::ToggleMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>cli: install cli binary</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把 Zed CLI 工具安装到系统 PATH。<br>
键位映射名：<code>cli::InstallCliBinary</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>cli: register zed scheme</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
注册 zed:// URL scheme 处理器。<br>
键位映射名：<code>cli::RegisterZedScheme</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>client: reconnect</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新连接到协作服务器。<br>
键位映射名：<code>client::Reconnect</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>client: sign in</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
登录 Zed 账户。<br>
键位映射名：<code>client::SignIn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>client: sign out</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
退出 Zed 账户。<br>
键位映射名：<code>client::SignOut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: copy link</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制指向频道缓冲区中当前位置的链接。<br>
键位映射名：<code>collab::CopyLink</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: copy room id</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为调试目的复制当前房间名和会话 id。<br>
键位映射名：<code>collab::CopyRoomId</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: deafen</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让自己静音（同时静音麦克风和扬声器）。<br>
键位映射名：<code>collab::Deafen</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: leave call</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
离开当前通话。<br>
键位映射名：<code>collab::LeaveCall</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: mute</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
静音你的麦克风。<br>
键位映射名：<code>collab::Mute</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: open channel notes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开当前通话的频道笔记。

使用 `collab_panel::OpenSelectedChannelNotes` 可以为协作面板中选中的
频道打开频道笔记。

如果你想打开指定频道，请使用 `zed::OpenZedUrl` 配合频道笔记 URL ——
该 URL 可通过频道笔记缓冲区上下文菜单中的 "Copy link to section"
复制得到。这类 URL 形如 `https://zed.dev/channel/channel-name-CHANNEL_ID/notes`。<br>
键位映射名：<code>collab::OpenChannelNotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: open channel notes by id</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按 ID 打开指定频道的频道笔记。<br>
键位映射名：<code>collab::OpenChannelNotesById</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: screen share</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
与协作者共享你的屏幕。<br>
键位映射名：<code>collab::ScreenShare</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: share project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
与协作者共享当前项目。<br>
键位映射名：<code>collab::ShareProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: show call stats</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示通话诊断和连接质量统计信息。<br>
键位映射名：<code>collab::ShowCallStats</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab: simulate update available</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
一个调试用操作，模拟有可用更新，以测试更新横幅 UI。<br>
键位映射名：<code>collab::SimulateUpdateAvailable</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: collapse selected channel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在树视图中折叠选中的频道。<br>
键位映射名：<code>collab_panel::CollapseSelectedChannel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: expand selected channel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在树视图中展开选中的频道。<br>
键位映射名：<code>collab_panel::ExpandSelectedChannel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: insert space</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在过滤输入框中插入一个空格字符。<br>
键位映射名：<code>collab_panel::InsertSpace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: move channel down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的频道在列表中下移。<br>
键位映射名：<code>collab_panel::MoveChannelDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: move channel up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的频道在列表中上移。<br>
键位映射名：<code>collab_panel::MoveChannelUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: open selected channel notes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在面板中打开所选频道的会议笔记。

使用 `collab::OpenChannelNotes` 打开当前通话的频道笔记。<br>
键位映射名：<code>collab_panel::OpenSelectedChannelNotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: remove</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除选中的频道或联系人。<br>
键位映射名：<code>collab_panel::Remove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: secondary</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开选中项的上下文菜单。<br>
键位映射名：<code>collab_panel::Secondary</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: start move channel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始把频道移动到新位置。<br>
键位映射名：<code>collab_panel::StartMoveChannel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换协作面板。<br>
键位映射名：<code>collab_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换协作面板的焦点。<br>
键位映射名：<code>collab_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>collab panel: toggle selected channel favorite</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中频道是否位于收藏区。<br>
键位映射名：<code>collab_panel::ToggleSelectedChannelFavorite</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>command palette: remove selected</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>command_palette::RemoveSelected</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>command palette: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换命令面板。<br>
键位映射名：<code>command_palette::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>console: watch expression</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向监视列表添加一个表达式。<br>
键位映射名：<code>console::WatchExpression</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>context server: restart</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重启上下文服务器。<br>
键位映射名：<code>context_server::Restart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>copilot edit predictions: reinstall</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新安装 Copilot 编辑预测语言服务器。<br>
键位映射名：<code>copilot_edit_predictions::Reinstall</code><br>
弃用别名：<code>copilot::Reinstall</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debug panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换调试面板。<br>
键位映射名：<code>debug_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debug panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换调试面板的焦点。<br>
键位映射名：<code>debug_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: clear all breakpoints</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除项目中的所有断点。<br>
键位映射名：<code>debugger::ClearAllBreakpoints</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: continue</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让所有线程继续运行直到下一个断点。<br>
键位映射名：<code>debugger::Continue</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: continue thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让选中的线程继续运行直到下一个断点。<br>
键位映射名：<code>debugger::ContinueThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: detach</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让调试器从正在运行的进程上分离。<br>
键位映射名：<code>debugger::Detach</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: evaluate selected text</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在调试器上下文中求值选中的文本。<br>
键位映射名：<code>debugger::EvaluateSelectedText</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus breakpoint list</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到断点列表面板。<br>
键位映射名：<code>debugger::FocusBreakpointList</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus console</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到调试器控制台面板。<br>
键位映射名：<code>debugger::FocusConsole</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus frames</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到调用栈帧面板。<br>
键位映射名：<code>debugger::FocusFrames</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus loaded sources</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到已加载源面板。<br>
键位映射名：<code>debugger::FocusLoadedSources</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus modules</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到已加载模块面板。<br>
键位映射名：<code>debugger::FocusModules</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到终端面板。<br>
键位映射名：<code>debugger::FocusTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: focus variables</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到变量面板。<br>
键位映射名：<code>debugger::FocusVariables</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: go to selected address</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>debugger::GoToSelectedAddress</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: next breakpoint property</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到列表中下一个断点属性。<br>
键位映射名：<code>debugger::NextBreakpointProperty</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: open project debug tasks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目调试任务配置。<br>
键位映射名：<code>debugger::OpenProjectDebugTasks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: pause</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂停当前正在运行的程序。<br>
键位映射名：<code>debugger::Pause</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: previous breakpoint property</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到列表中上一个断点属性。<br>
键位映射名：<code>debugger::PreviousBreakpointProperty</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: rerun</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新运行上一次调试会话。<br>
键位映射名：<code>debugger::Rerun</code><br>
弃用别名：<code>debugger::RerunLastSession</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: rerun session</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以相同配置重新运行当前调试会话。<br>
键位映射名：<code>debugger::RerunSession</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: restart</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重启当前调试会话。<br>
键位映射名：<code>debugger::Restart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: run to cursor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让程序运行到当前光标位置。<br>
键位映射名：<code>debugger::RunToCursor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
启动新的调试会话。<br>
键位映射名：<code>debugger::Start</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: step back</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
回退到上一条语句。<br>
键位映射名：<code>debugger::StepBack</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: step into</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
单步进入下一个函数调用。<br>
键位映射名：<code>debugger::StepInto</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: step out</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
单步跳出当前函数。<br>
键位映射名：<code>debugger::StepOut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: step over</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
单步跳过当前行。<br>
键位映射名：<code>debugger::StepOver</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: stop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
停止调试会话。<br>
键位映射名：<code>debugger::Stop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle data breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在选中的变量或内存区域上设置数据断点。<br>
键位映射名：<code>debugger::ToggleDataBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle enable breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换某个断点的启用状态。<br>
键位映射名：<code>debugger::ToggleEnableBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle expand item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在调试器 UI 中展开或折叠选中的条目。<br>
键位映射名：<code>debugger::ToggleExpandItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle ignore breakpoints</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换是否忽略所有断点。<br>
键位映射名：<code>debugger::ToggleIgnoreBreakpoints</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle session picker</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换会话选择器下拉框。<br>
键位映射名：<code>debugger::ToggleSessionPicker</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle thread picker</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换线程选择器下拉框。<br>
键位映射名：<code>debugger::ToggleThreadPicker</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: toggle user frames</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换栈帧列表中的用户帧过滤器
开启时只显示来自用户代码的帧
关闭时显示所有帧<br>
键位映射名：<code>debugger::ToggleUserFrames</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>debugger: unset breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除一个断点。<br>
键位映射名：<code>debugger::UnsetBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: copy accessibility tree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前无障碍树以 JSON 形式复制到剪贴板，
不打开缓冲区。见 [`DumpAccessibilityTree`]。<br>
键位映射名：<code>dev::CopyAccessibilityTree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: copy debug adapter arguments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把调试适配器启动参数复制到剪贴板。<br>
键位映射名：<code>dev::CopyDebugAdapterArguments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: debug filesystem watching</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开应用范围内对本地文件系统监视原始事件的记录。<br>
键位映射名：<code>dev::DebugFilesystemWatching</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: dump accessibility tree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前无障碍树（最后一次发送给
平台适配器的更新）以 JSON 形式转储到新缓冲区，用于调试
暴露给辅助技术的内容。<br>
键位映射名：<code>dev::DumpAccessibilityTree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: dump input latency histogram</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个缓冲区，显示当前窗口的输入到帧延迟直方图。<br>
键位映射名：<code>dev::DumpInputLatencyHistogram</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: dump workspace info</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把多工作区状态（项目、工作树、活动会话）转储到新缓冲区。<br>
键位映射名：<code>dev::DumpWorkspaceInfo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: edit prediction context go back</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到上一次上下文检索运行<br>
键位映射名：<code>dev::EditPredictionContextGoBack</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: edit prediction context go forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到下一次上下文检索运行<br>
键位映射名：<code>dev::EditPredictionContextGoForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: hang action</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
造成性能挂起，以测试性能监控<br>
键位映射名：<code>dev::HangAction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: hang background</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
造成性能挂起，以测试性能监控<br>
键位映射名：<code>dev::HangBackground</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: hang foreground</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
造成性能挂起，以测试性能监控<br>
键位映射名：<code>dev::HangForeground</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open acp logs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>dev::OpenAcpLogs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open debug adapter logs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开调试适配器协议日志查看器。<br>
键位映射名：<code>dev::OpenDebugAdapterLogs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open edit prediction context view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开编辑预测上下文视图。<br>
键位映射名：<code>dev::OpenEditPredictionContextView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open highlights tree view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开当前文件的高亮树视图。<br>
键位映射名：<code>dev::OpenHighlightsTreeView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open key context view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开键上下文视图，用于调试快捷键。<br>
键位映射名：<code>dev::OpenKeyContextView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open language server logs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开语言服务器协议日志查看器。<br>
键位映射名：<code>dev::OpenLanguageServerLogs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open syntax tree view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开当前文件的语法树视图。<br>
键位映射名：<code>dev::OpenSyntaxTreeView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open theme preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开主题预览窗口。<br>
键位映射名：<code>dev::OpenThemePreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: open url prompt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个提示框，用于输入要打开的 URL。<br>
键位映射名：<code>dev::OpenUrlPrompt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: reset frame overlay stats</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置调试帧耗时浮层的统计数据，但保留
总帧数。<br>
键位映射名：<code>dev::ResetFrameOverlayStats</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: show all sidebar thread metadata</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示侧栏中所有线程的元数据。<br>
键位映射名：<code>dev::ShowAllSidebarThreadMetadata</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: show git job queue</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示活动仓库当前的 git 作业队列调试状态。<br>
键位映射名：<code>dev::ShowGitJobQueue</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: show thread metadata</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前活动线程的元数据。<br>
键位映射名：<code>dev::ShowThreadMetadata</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: show workspace error</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在工作区层级显示一个错误。<br>
键位映射名：<code>dev::ShowWorkspaceError</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: toggle fps overlay</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在隐藏、当前帧耗时和详细帧耗时统计之间
循环切换调试帧耗时浮层。<br>
键位映射名：<code>dev::ToggleFpsOverlay</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>dev: toggle inspector</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换用于调试 UI 元素的开发者检查器。<br>
键位映射名：<code>dev::ToggleInspector</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>diagnostics: deploy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目诊断视图。<br>
键位映射名：<code>diagnostics::Deploy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>diagnostics: deploy current file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前获得焦点的文件打开项目诊断视图。<br>
键位映射名：<code>diagnostics::DeployCurrentFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>diagnostics: toggle diagnostics refresh</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换诊断的自动刷新。<br>
键位映射名：<code>diagnostics::ToggleDiagnosticsRefresh</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>diagnostics: toggle warnings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换警告级别诊断的显示。<br>
键位映射名：<code>diagnostics::ToggleWarnings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>edit prediction: clear history</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除编辑预测历史。<br>
键位映射名：<code>edit_prediction::ClearHistory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>edit prediction: rate predictions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开补全评分模态窗口。<br>
键位映射名：<code>edit_prediction::RatePredictions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>edit prediction: reset onboarding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重置编辑预测的新手引导状态。<br>
键位映射名：<code>edit_prediction::ResetOnboarding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>edit prediction: toggle menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换编辑预测菜单。<br>
键位映射名：<code>edit_prediction::ToggleMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: accept edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
接受完整的编辑预测。<br>
键位映射名：<code>editor::AcceptEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: accept inlay hint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用提示的编辑内容修正编辑器文本（如果已发送）。<br>
键位映射名：<code>editor::AcceptInlayHint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: accept next line edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>editor::AcceptNextLineEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: accept next word edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
接受部分编辑预测。<br>
键位映射名：<code>editor::AcceptNextWordEditPrediction</code><br>
弃用别名：<code>editor::AcceptPartialCopilotSuggestion</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: add selection above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前选区上方添加一个光标。<br>
键位映射名：<code>editor::AddSelectionAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: add selection below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前选区下方添加一个光标。<br>
键位映射名：<code>editor::AddSelectionBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: align selections</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把来自不同行的选区对齐到同一列<br>
键位映射名：<code>editor::AlignSelections</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: apply all diff hunks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中应用所有 diff 块。<br>
键位映射名：<code>editor::ApplyAllDiffHunks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: apply diff hunk</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
应用当前位置的 diff 块。<br>
键位映射名：<code>editor::ApplyDiffHunk</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: auto indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
根据上下文自动调整缩进。<br>
键位映射名：<code>editor::AutoIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: backspace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除光标前的字符。<br>
键位映射名：<code>editor::Backspace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: backtab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除一个制表字符或减少缩进。<br>
键位映射名：<code>editor::Backtab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: blame hover</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前行的 git blame 信息。<br>
键位映射名：<code>editor::BlameHover</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: blame previous revision</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开文件在光标处 blame 条目之前那个修订版本的 blame。<br>
键位映射名：<code>editor::BlamePreviousRevision</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: blame revision</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开文件在光标处 blame 条目所在修订版本的 blame。<br>
键位映射名：<code>editor::BlameRevision</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cancel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消当前操作。<br>
键位映射名：<code>editor::Cancel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cancel edit review comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消对审查评论的行内编辑。<br>
键位映射名：<code>editor::CancelEditReviewComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cancel flycheck</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消正在运行的 flycheck 操作。<br>
键位映射名：<code>editor::CancelFlycheck</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cancel language server work</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消待处理的语言服务器工作。<br>
键位映射名：<code>editor::CancelLanguageServerWork</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: clear flycheck</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除 flycheck 结果。<br>
键位映射名：<code>editor::ClearFlycheck</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: collapse all diff hunks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠编辑器中的所有差异块。<br>
键位映射名：<code>editor::CollapseAllDiffHunks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: compose completion</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把多个补全建议组合成单个补全。<br>
键位映射名：<code>editor::ComposeCompletion</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm code action</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
确认并应用当前选中的代码操作。<br>
键位映射名：<code>editor::ConfirmCodeAction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm completion</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
确认并接受当前选中的补全建议。<br>
键位映射名：<code>editor::ConfirmCompletion</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm completion insert</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
通过在光标处插入来确认补全。<br>
键位映射名：<code>editor::ConfirmCompletionInsert</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm completion replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
通过替换现有文本来确认补全。<br>
键位映射名：<code>editor::ConfirmCompletionReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm edit review comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
确认对评审评论的行内编辑。<br>
键位映射名：<code>editor::ConfirmEditReviewComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: confirm rename</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
确认重命名操作。<br>
键位映射名：<code>editor::ConfirmRename</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: context menu first</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到上下文菜单中的第一项。<br>
键位映射名：<code>editor::ContextMenuFirst</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: context menu last</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到上下文菜单中的最后一项。<br>
键位映射名：<code>editor::ContextMenuLast</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: context menu next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到上下文菜单中的下一项。<br>
键位映射名：<code>editor::ContextMenuNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: context menu previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到上下文菜单中的上一项。<br>
键位映射名：<code>editor::ContextMenuPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert from base64</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中的文本或光标下的单词进行 Base64 解码。<br>
键位映射名：<code>editor::ConvertFromBase64</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert indentation to spaces</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把缩进从制表符转换为空格。<br>
键位映射名：<code>editor::ConvertIndentationToSpaces</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert indentation to tabs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把缩进从空格转换为制表符。<br>
键位映射名：<code>editor::ConvertIndentationToTabs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to base64</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中的文本或光标下的单词进行 Base64 编码。<br>
键位映射名：<code>editor::ConvertToBase64</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to kebab case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为 kebab-case。<br>
键位映射名：<code>editor::ConvertToKebabCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to lower camel case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为 lowerCamelCase。<br>
键位映射名：<code>editor::ConvertToLowerCamelCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to lower case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为小写。<br>
键位映射名：<code>editor::ConvertToLowerCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to opposite case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中文本的大小写。<br>
键位映射名：<code>editor::ConvertToOppositeCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to rot13</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中的文本应用 ROT13 加密。<br>
键位映射名：<code>editor::ConvertToRot13</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to rot47</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中的文本应用 ROT47 加密。<br>
键位映射名：<code>editor::ConvertToRot47</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to sentence case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为句首大写。<br>
键位映射名：<code>editor::ConvertToSentenceCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to snake case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为 snake_case。<br>
键位映射名：<code>editor::ConvertToSnakeCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to title case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为标题式大写。<br>
键位映射名：<code>editor::ConvertToTitleCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to upper camel case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为 UpperCamelCase。<br>
键位映射名：<code>editor::ConvertToUpperCamelCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: convert to upper case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为大写。<br>
键位映射名：<code>editor::ConvertToUpperCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本复制到剪贴板。<br>
键位映射名：<code>editor::Copy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy and trim</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本去掉首尾空白后复制到剪贴板。<br>
键位映射名：<code>editor::CopyAndTrim</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy file location</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前文件位置复制到剪贴板。<br>
键位映射名：<code>editor::CopyFileLocation</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy file name</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前文件名复制到剪贴板。<br>
键位映射名：<code>editor::CopyFileName</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy file name without extension</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把不带扩展名的文件名复制到剪贴板。<br>
键位映射名：<code>editor::CopyFileNameWithoutExtension</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy highlight json</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把高亮的文本以 JSON 形式复制。<br>
键位映射名：<code>editor::CopyHighlightJson</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: copy permalink to line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制指向当前行或选中内容的永久链接。<br>
键位映射名：<code>editor::CopyPermalinkToLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cut</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本剪切到剪贴板。<br>
键位映射名：<code>editor::Cut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: cut to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处剪切到行尾。<br>
键位映射名：<code>editor::CutToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: debugger hover collapse selected</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的调试器悬停条目。<br>
键位映射名：<code>editor::DebuggerHoverCollapseSelected</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: debugger hover expand selected</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开选中的调试器悬停条目。<br>
键位映射名：<code>editor::DebuggerHoverExpandSelected</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: debugger hover select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个调试器悬停条目。<br>
键位映射名：<code>editor::DebuggerHoverSelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: debugger hover select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中上一个调试器悬停条目。<br>
键位映射名：<code>editor::DebuggerHoverSelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除光标后的字符。<br>
键位映射名：<code>editor::Delete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除当前行。<br>
键位映射名：<code>editor::DeleteLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete review comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除已存储的评审评论。<br>
键位映射名：<code>editor::DeleteReviewComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to beginning of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到当前行的开头。<br>
键位映射名：<code>editor::DeleteToBeginningOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到行尾。<br>
键位映射名：<code>editor::DeleteToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to next subword end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到下一个子词的末尾。
如果遇到长度 &gt;= 2 的空白序列，则在下一个子词末尾之前停下。<br>
键位映射名：<code>editor::DeleteToNextSubwordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to next word end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到下一个单词的末尾。
如果遇到长度 &gt;= 2 的空白序列，则在下一个单词末尾之前停下。<br>
键位映射名：<code>editor::DeleteToNextWordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to previous subword start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到上一个子词的开头。
如果遇到长度 &gt;= 2 的空白序列，则在上一个子词开头之前停下。<br>
键位映射名：<code>editor::DeleteToPreviousSubwordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: delete to previous word start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处删除到上一个单词的开头。
如果遇到长度 &gt;= 2 的空白序列，则在上一个单词开头之前停下。<br>
键位映射名：<code>editor::DeleteToPreviousWordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: diff clipboard with selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把剪贴板中保存的文本与当前选中内容进行对比。<br>
键位映射名：<code>editor::DiffClipboardWithSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: disable breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
禁用当前行上的断点。<br>
键位映射名：<code>editor::DisableBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: display cursor names</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示所有活动光标的名称。<br>
键位映射名：<code>editor::DisplayCursorNames</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: duplicate line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行下方复制当前行。<br>
键位映射名：<code>editor::DuplicateLineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: duplicate line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行上方复制当前行。<br>
键位映射名：<code>editor::DuplicateLineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: duplicate selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制当前选中内容。<br>
键位映射名：<code>editor::DuplicateSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: edit bookmark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
编辑当前行书签的标签。<br>
键位映射名：<code>editor::EditBookmark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: edit log breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
编辑断点的日志消息。<br>
键位映射名：<code>editor::EditLogBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: edit review comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
行内编辑已存储的评审评论。<br>
键位映射名：<code>editor::EditReviewComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: enable breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
启用当前行上的断点。<br>
键位映射名：<code>editor::EnableBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: expand all diff hunks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开编辑器中的所有差异块。<br>
键位映射名：<code>editor::ExpandAllDiffHunks</code><br>
弃用别名：<code>editor::ExpandAllHunkDiffs</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: expand excerpts</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开所有带选中内容的摘录。<br>
键位映射名：<code>editor::ExpandExcerpts</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: expand excerpts down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开当前位置下方的摘录。<br>
键位映射名：<code>editor::ExpandExcerptsDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: expand excerpts up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开当前位置上方的摘录。<br>
键位映射名：<code>editor::ExpandExcerptsUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: expand macro recursively</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标位置递归展开宏。<br>
键位映射名：<code>editor::ExpandMacroRecursively</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: find all references</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查找光标处符号的所有引用。<br>
键位映射名：<code>editor::FindAllReferences</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: find next match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查找搜索中的下一个匹配项。<br>
键位映射名：<code>editor::FindNextMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: find previous match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查找搜索中的上一个匹配项。<br>
键位映射名：<code>editor::FindPreviousMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠当前代码块。<br>
键位映射名：<code>editor::Fold</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠编辑器中所有可折叠区域。<br>
键位映射名：<code>editor::FoldAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at current indentation level</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠与当前行处于同一缩进层级的所有代码块，即
当前行所在的层级。<br>
键位映射名：<code>editor::FoldAtCurrentIndentationLevel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠指定缩进层级的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 1</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 1 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_1</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 2</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 2 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_2</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 3</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 3 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_3</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 4</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 4 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_4</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 5</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 5 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_5</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 6</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 6 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_6</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 7</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 7 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_7</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 8</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 8 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_8</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold at level 9</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠缩进层级为 9 的所有代码块。<br>
键位映射名：<code>editor::FoldAtLevel_9</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold function bodies</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠编辑器中所有函数体。<br>
键位映射名：<code>editor::FoldFunctionBodies</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold recursive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠当前代码块及其所有子块。<br>
键位映射名：<code>editor::FoldRecursive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: fold selected ranges</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的范围。<br>
键位映射名：<code>editor::FoldSelectedRanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: format</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
格式化整个文档。<br>
键位映射名：<code>editor::Format</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: format selections</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
只格式化选中的文本。

该操作仅在当前活动的格式化器能格式化范围时可用。
使用语言服务器时，会为每个选中内容发送一次 LSP 范围格式化请求，
而当所选缓冲区配置的语言服务器未声明支持范围格式化时，该操作会被隐藏。
使用 Prettier 时，会用 Prettier 自身的范围格式化来格式化涵盖所有选中内容的范围，
落在选中范围之外的编辑结果会被丢弃。外部命令形式的格式化器
不支持范围格式化，
因此会被跳过。<br>
键位映射名：<code>editor::FormatSelections</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to declaration</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标处符号的声明。<br>
键位映射名：<code>editor::GoToDeclaration</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to declaration split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中跳转到声明。<br>
键位映射名：<code>editor::GoToDeclarationSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to definition</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标处符号的定义。<br>
键位映射名：<code>editor::GoToDefinition</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to definition split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中跳转到定义。<br>
键位映射名：<code>editor::GoToDefinitionSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to diagnostic</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
如果诊断尚未激活，则展开光标下的诊断（如果有）。
否则，跳转到文件中的下一个诊断。<br>
键位映射名：<code>editor::GoToDiagnostic</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to hunk</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到下一个差异块。<br>
键位映射名：<code>editor::GoToHunk</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to implementation</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标处符号的实现。<br>
键位映射名：<code>editor::GoToImplementation</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to implementation split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中跳转到实现。<br>
键位映射名：<code>editor::GoToImplementationSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to next bookmark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到文件中的下一个书签。<br>
键位映射名：<code>editor::GoToNextBookmark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to next change</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到文件中的下一处改动。<br>
键位映射名：<code>editor::GoToNextChange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to next document highlight</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到下一个文档高亮。<br>
键位映射名：<code>editor::GoToNextDocumentHighlight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to next reference</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标下符号的下一个引用。<br>
键位映射名：<code>editor::GoToNextReference</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to next symbol</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到下一个符号。<br>
键位映射名：<code>editor::GoToNextSymbol</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to parent module</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到当前文件的父模块。<br>
键位映射名：<code>editor::GoToParentModule</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous bookmark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到文件中的上一个书签。<br>
键位映射名：<code>editor::GoToPreviousBookmark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous change</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到文件中的上一处改动。<br>
键位映射名：<code>editor::GoToPreviousChange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous diagnostic</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
如果诊断尚未激活，则展开光标下的诊断（如果有）。
否则，跳转到文件中的上一个诊断。<br>
键位映射名：<code>editor::GoToPreviousDiagnostic</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous document highlight</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到上一个文档高亮。<br>
键位映射名：<code>editor::GoToPreviousDocumentHighlight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous hunk</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到上一个差异块。<br>
键位映射名：<code>editor::GoToPreviousHunk</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous reference</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标下符号的上一个引用。<br>
键位映射名：<code>editor::GoToPreviousReference</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to previous symbol</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到上一个符号。<br>
键位映射名：<code>editor::GoToPreviousSymbol</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to type definition</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到光标处符号的类型定义。<br>
键位映射名：<code>editor::GoToTypeDefinition</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: go to type definition split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中跳转到类型定义。<br>
键位映射名：<code>editor::GoToTypeDefinitionSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: half page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动半页。<br>
键位映射名：<code>editor::HalfPageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: half page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动半页。<br>
键位映射名：<code>editor::HalfPageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: handle input</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
处理编辑器中的文本输入。<br>
键位映射名：<code>editor::HandleInput</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: hover</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示光标处符号的悬停信息。<br>
键位映射名：<code>editor::Hover</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
增加选中行的缩进。<br>
键位映射名：<code>editor::Indent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: insert snippet</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标处插入代码片段。<br>
键位映射名：<code>editor::InsertSnippet</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: insert uuid v4</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标位置插入 UUID v4。<br>
键位映射名：<code>editor::InsertUuidV4</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: insert uuid v7</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标位置插入 UUID v7。<br>
键位映射名：<code>editor::InsertUuidV7</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: join lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前行与下一行合并。<br>
键位映射名：<code>editor::JoinLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: kill ring cut</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
剪切到 kill ring（Emacs 风格）。<br>
键位映射名：<code>editor::KillRingCut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: kill ring yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从 kill ring 粘贴（Emacs 风格）。<br>
键位映射名：<code>editor::KillRingYank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向下移动一行。<br>
键位映射名：<code>editor::LineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向上移动一行。<br>
键位映射名：<code>editor::LineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向下移动。<br>
键位映射名：<code>editor::MoveDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move down by lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向下移动指定的行数。<br>
键位映射名：<code>editor::MoveDownByLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向左移动。<br>
键位映射名：<code>editor::MoveLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前行向下移动。<br>
键位映射名：<code>editor::MoveLineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前行向上移动。<br>
键位映射名：<code>editor::MoveLineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向下移动一页。<br>
键位映射名：<code>editor::MovePageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向上移动一页。<br>
键位映射名：<code>editor::MovePageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向右移动。<br>
键位映射名：<code>editor::MoveRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to beginning</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到文档开头。<br>
键位映射名：<code>editor::MoveToBeginning</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to beginning of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到当前行开头。<br>
键位映射名：<code>editor::MoveToBeginningOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to enclosing bracket</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到所在配对的括号处。<br>
键位映射名：<code>editor::MoveToEnclosingBracket</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到文档末尾。<br>
键位映射名：<code>editor::MoveToEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end of excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到当前摘录的末尾。<br>
键位映射名：<code>editor::MoveToEndOfExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end of larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个更大的语法节点的末尾。<br>
键位映射名：<code>editor::MoveToEndOfLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到当前行末尾。<br>
键位映射名：<code>editor::MoveToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到段落末尾。<br>
键位映射名：<code>editor::MoveToEndOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to end of previous excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到上一个摘录的末尾。<br>
键位映射名：<code>editor::MoveToEndOfPreviousExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to next comment paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个注释段落的开头。<br>
键位映射名：<code>editor::MoveToNextCommentParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to next subword end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个子词的末尾。<br>
键位映射名：<code>editor::MoveToNextSubwordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to next word end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个单词的末尾。<br>
键位映射名：<code>editor::MoveToNextWordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to previous comment paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到上一个注释段落的开头。<br>
键位映射名：<code>editor::MoveToPreviousCommentParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to previous subword start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到上一个子词的开头。<br>
键位映射名：<code>editor::MoveToPreviousSubwordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to previous word start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到上一个单词的开头。<br>
键位映射名：<code>editor::MoveToPreviousWordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to start of excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到当前摘录的开头。<br>
键位映射名：<code>editor::MoveToStartOfExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to start of larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个更大的语法节点的开头。<br>
键位映射名：<code>editor::MoveToStartOfLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to start of next excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到下一个摘录的开头。<br>
键位映射名：<code>editor::MoveToStartOfNextExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move to start of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移动到段落开头。<br>
键位映射名：<code>editor::MoveToStartOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向上移动。<br>
键位映射名：<code>editor::MoveUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: move up by lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标向上移动指定的行数。<br>
键位映射名：<code>editor::MoveUpByLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: newline</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
插入新的一行并把光标移到该行。<br>
键位映射名：<code>editor::Newline</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: newline above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行上方插入新的一行。<br>
键位映射名：<code>editor::NewlineAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: newline below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行下方插入新的一行。<br>
键位映射名：<code>editor::NewlineBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: next edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到下一个编辑预测。<br>
键位映射名：<code>editor::NextEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: next screen</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动到下一屏。<br>
键位映射名：<code>editor::NextScreen</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: next snippet tabstop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到下一个代码片段制表位（如果存在）。<br>
键位映射名：<code>editor::NextSnippetTabstop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open context menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标位置打开上下文菜单。<br>
键位映射名：<code>editor::OpenContextMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open docs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开光标处符号的文档。<br>
键位映射名：<code>editor::OpenDocs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open excerpts</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开当前文件的摘录。<br>
键位映射名：<code>editor::OpenExcerpts</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open excerpts split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中打开摘录。<br>
键位映射名：<code>editor::OpenExcerptsSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open git blame commit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开光标处 blame 对应的 git 提交。<br>
键位映射名：<code>editor::OpenGitBlameCommit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open permalink to line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开指向当前行或选中内容的永久链接。<br>
键位映射名：<code>editor::OpenPermalinkToLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open proposed changes editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开建议改动编辑器。<br>
键位映射名：<code>editor::OpenProposedChangesEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open selected filename</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开在编辑器中选中其名称的文件。<br>
键位映射名：<code>editor::OpenSelectedFilename</code><br>
弃用别名：<code>editor::OpenFile</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open selections in multibuffer</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在多重缓冲区中打开所有选中内容。<br>
键位映射名：<code>editor::OpenSelectionsInMultibuffer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: open url</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开光标位置的 URL。<br>
键位映射名：<code>editor::OpenUrl</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: organize imports</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
整理 import 语句。<br>
键位映射名：<code>editor::OrganizeImports</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: outdent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
减少选中行的缩进。<br>
键位映射名：<code>editor::Outdent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动一页。<br>
键位映射名：<code>editor::PageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动一页。<br>
键位映射名：<code>editor::PageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: paste</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从剪贴板粘贴。<br>
键位映射名：<code>editor::Paste</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: previous edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到上一个编辑预测。<br>
键位映射名：<code>editor::PreviousEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: previous snippet tabstop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到上一个代码片段制表位（如果存在）。<br>
键位映射名：<code>editor::PreviousSnippetTabstop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: redo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重做上一次撤销的编辑。<br>
键位映射名：<code>editor::Redo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: redo selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重做上一次选中内容变更。<br>
键位映射名：<code>editor::RedoSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: reload file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从磁盘重新加载文件。<br>
键位映射名：<code>editor::ReloadFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: rename</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重命名光标处的符号。<br>
键位映射名：<code>editor::Rename</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: restart language server</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重启当前文件的语言服务器。<br>
键位映射名：<code>editor::RestartLanguageServer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: reveal in file manager</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在系统文件管理器中显示当前文件。<br>
键位映射名：<code>editor::RevealInFileManager</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: reverse lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
反转选中行的顺序。<br>
键位映射名：<code>editor::ReverseLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: rewrap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新换行以适配首选行宽。<br>
键位映射名：<code>editor::Rewrap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: rotate selections backward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向后轮换选中内容或行。<br>
键位映射名：<code>editor::RotateSelectionsBackward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: rotate selections forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向前轮换选中内容或行。<br>
键位映射名：<code>editor::RotateSelectionsForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: run flycheck</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行 flycheck 诊断。<br>
键位映射名：<code>editor::RunFlycheck</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: save location</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前位置保存到导航历史。<br>
键位映射名：<code>editor::SaveLocation</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: scroll cursor bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标滚动到视口底部。<br>
键位映射名：<code>editor::ScrollCursorBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: scroll cursor center</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标滚动到视口中央。<br>
键位映射名：<code>editor::ScrollCursorCenter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: scroll cursor center top bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在中央、顶部和底部之间循环光标位置。<br>
键位映射名：<code>editor::ScrollCursorCenterTopBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: scroll cursor top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标滚动到视口顶部。<br>
键位映射名：<code>editor::ScrollCursorTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中编辑器中的所有文本。<br>
键位映射名：<code>editor::SelectAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select all matches</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选中内容的所有匹配项。<br>
键位映射名：<code>editor::SelectAllMatches</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select around delimiters</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中最近的成对定界符（圆括号、花括号、
方括号或引号）以及它们之间的内容。
重复该操作会把选中内容扩展到下一个外层
定界符对。<br>
键位映射名：<code>editor::SelectAroundDelimiters</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下扩展选中内容。<br>
键位映射名：<code>editor::SelectDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select down by lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下扩展选中内容指定的行数。<br>
键位映射名：<code>editor::SelectDownByLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select enclosing symbol</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中所在的符号。<br>
键位映射名：<code>editor::SelectEnclosingSymbol</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select inside delimiters</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中最近成对定界符内的内容
（圆括号、花括号、方括号或引号），不包括
这些定界符本身。
重复该操作会把选中内容扩展到下一个外层
定界符对。<br>
键位映射名：<code>editor::SelectInsideDelimiters</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个更大的语法节点。<br>
键位映射名：<code>editor::SelectLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左扩展选中内容。<br>
键位映射名：<code>editor::SelectLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前行。<br>
键位映射名：<code>editor::SelectLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选中内容的下一次出现。<br>
键位映射名：<code>editor::SelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select next syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个同级语法节点。<br>
键位映射名：<code>editor::SelectNextSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下扩展选中内容一页。<br>
键位映射名：<code>editor::SelectPageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上扩展选中内容一页。<br>
键位映射名：<code>editor::SelectPageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选中内容的上一次出现。<br>
键位映射名：<code>editor::SelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select previous syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中上一个同级语法节点。<br>
键位映射名：<code>editor::SelectPreviousSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右扩展选中内容。<br>
键位映射名：<code>editor::SelectRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select smaller syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个更小的语法节点。<br>
键位映射名：<code>editor::SelectSmallerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to beginning</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到文档开头。<br>
键位映射名：<code>editor::SelectToBeginning</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to beginning of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处选中到当前行开头。<br>
键位映射名：<code>editor::SelectToBeginningOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到文档末尾。<br>
键位映射名：<code>editor::SelectToEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end of excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到当前摘录的末尾。<br>
键位映射名：<code>editor::SelectToEndOfExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end of larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到下一个更大的语法节点的末尾。<br>
键位映射名：<code>editor::SelectToEndOfLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标处选中到当前行末尾。<br>
键位映射名：<code>editor::SelectToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到段落末尾。<br>
键位映射名：<code>editor::SelectToEndOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to end of previous excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到上一个摘录的末尾。<br>
键位映射名：<code>editor::SelectToEndOfPreviousExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to next subword end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到下一个子词的末尾。<br>
键位映射名：<code>editor::SelectToNextSubwordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to next word end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到下一个单词的末尾。<br>
键位映射名：<code>editor::SelectToNextWordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to previous subword start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到上一个子词的开头。<br>
键位映射名：<code>editor::SelectToPreviousSubwordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to previous word start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到上一个单词的开头。<br>
键位映射名：<code>editor::SelectToPreviousWordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to start of excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到当前摘录的开头。<br>
键位映射名：<code>editor::SelectToStartOfExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to start of larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到下一个更大的语法节点的开头。<br>
键位映射名：<code>editor::SelectToStartOfLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to start of next excerpt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到下一个摘录的开头。<br>
键位映射名：<code>editor::SelectToStartOfNextExcerpt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select to start of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中到段落开头。<br>
键位映射名：<code>editor::SelectToStartOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上扩展选中内容。<br>
键位映射名：<code>editor::SelectUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: select up by lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上扩展选中内容指定的行数。<br>
键位映射名：<code>editor::SelectUpByLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: send review to agent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有已存储的评审评论发送到 Agent 面板。<br>
键位映射名：<code>editor::SendReviewToAgent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: set mark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前位置设置标记。<br>
键位映射名：<code>editor::SetMark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: show character palette</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示系统字符面板。<br>
键位映射名：<code>editor::ShowCharacterPalette</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: show completions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标位置显示代码补全建议。<br>
键位映射名：<code>editor::ShowCompletions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: show edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标处显示编辑预测。<br>
键位映射名：<code>editor::ShowEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: show signature help</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前函数的签名帮助。<br>
键位映射名：<code>editor::ShowSignatureHelp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: show word completions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示单词补全。<br>
键位映射名：<code>editor::ShowWordCompletions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: shuffle lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
随机打乱选中行的顺序。<br>
键位映射名：<code>editor::ShuffleLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: signature help next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到签名帮助弹窗中的下一个签名。<br>
键位映射名：<code>editor::SignatureHelpNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: signature help previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到签名帮助弹窗中的上一个签名。<br>
键位映射名：<code>editor::SignatureHelpPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: sort lines by length</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按长度排序选中行。<br>
键位映射名：<code>editor::SortLinesByLength</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: sort lines case insensitive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
不区分大小写排序选中行。<br>
键位映射名：<code>editor::SortLinesCaseInsensitive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: sort lines case sensitive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
区分大小写排序选中行。<br>
键位映射名：<code>editor::SortLinesCaseSensitive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: spawn nearest task</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从当前光标位置派生最近可用的任务。<br>
键位映射名：<code>editor::SpawnNearestTask</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: split selection into lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中内容拆分为单独的行。<br>
键位映射名：<code>editor::SplitSelectionIntoLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: stop language server</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
停止当前文件的语言服务器。<br>
键位映射名：<code>editor::StopLanguageServer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: submit diff review comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在本地保存差异评审评论（供稍后批量提交）。<br>
键位映射名：<code>editor::SubmitDiffReviewComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: swap selection ends</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
交换当前选中内容的起点和终点。<br>
键位映射名：<code>editor::SwapSelectionEnds</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: switch source header</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在源文件和头文件之间切换。<br>
键位映射名：<code>editor::SwitchSourceHeader</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
插入制表符或缩进。<br>
键位映射名：<code>editor::Tab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle all diff hunks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换编辑器中的所有差异块。如果已有差异块展开，则
全部折叠，否则全部展开。<br>
键位映射名：<code>editor::ToggleAllDiffHunks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle auto signature help</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换自动签名帮助。<br>
键位映射名：<code>editor::ToggleAutoSignatureHelp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle block comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中文本的块注释标记。<br>
键位映射名：<code>editor::ToggleBlockComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle bookmark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前行上的书签。<br>
键位映射名：<code>editor::ToggleBookmark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle bookmark with label</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前行上的书签，添加时会提示输入标签。<br>
键位映射名：<code>editor::ToggleBookmarkWithLabel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle breadcrumb</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换面包屑显示。<br>
键位映射名：<code>editor::ToggleBreadcrumb</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle breakpoint</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前行上的断点。<br>
键位映射名：<code>editor::ToggleBreakpoint</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中文本的大小写。<br>
键位映射名：<code>editor::ToggleCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle code actions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换在光标位置显示可用的代码操作。<br>
键位映射名：<code>editor::ToggleCodeActions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle code lens</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换 code lens 显示。<br>
键位映射名：<code>editor::ToggleCodeLens</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中行的注释标记。<br>
键位映射名：<code>editor::ToggleComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle diagnostics</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换诊断面板。<br>
键位映射名：<code>editor::ToggleDiagnostics</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换编辑预测功能。<br>
键位映射名：<code>editor::ToggleEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点切回上一个活动缓冲区。<br>
键位映射名：<code>editor::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle fold</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前位置的折叠状态。<br>
键位映射名：<code>editor::ToggleFold</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle fold all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换缓冲区中所有折叠，或在多重缓冲区中切换所有摘录。<br>
键位映射名：<code>editor::ToggleFoldAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle fold recursive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前位置的递归折叠。<br>
键位映射名：<code>editor::ToggleFoldRecursive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle git blame inline</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换行内 git blame 显示。<br>
键位映射名：<code>editor::ToggleGitBlameInline</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle indent guides</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换缩进参考线显示。<br>
键位映射名：<code>editor::ToggleIndentGuides</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle inlay hints</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换内联提示显示。<br>
键位映射名：<code>editor::ToggleInlayHints</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle inline diagnostics</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换行内诊断显示。<br>
键位映射名：<code>editor::ToggleInlineDiagnostics</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle inline values</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换行内值显示。<br>
键位映射名：<code>editor::ToggleInlineValues</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle line numbers</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换行号显示。<br>
键位映射名：<code>editor::ToggleLineNumbers</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle minimap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换缩略图显示。<br>
键位映射名：<code>editor::ToggleMinimap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle relative line numbers</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换相对行号显示。<br>
键位映射名：<code>editor::ToggleRelativeLineNumbers</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle review comments expanded</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换浮层中评论区的展开状态。<br>
键位映射名：<code>editor::ToggleReviewCommentsExpanded</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle selected diff hunks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中差异块的差异显示。<br>
键位映射名：<code>editor::ToggleSelectedDiffHunks</code><br>
弃用别名：<code>editor::ToggleHunkDiff</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle selection menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选择菜单。<br>
键位映射名：<code>editor::ToggleSelectionMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle semantic highlights</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语义高亮显示。<br>
键位映射名：<code>editor::ToggleSemanticHighlights</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle soft wrap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换软换行模式。<br>
键位映射名：<code>editor::ToggleSoftWrap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle split diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>editor::ToggleSplitDiff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: toggle tab bar</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换标签栏显示。<br>
键位映射名：<code>editor::ToggleTabBar</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: transpose</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
交换光标两侧的字符。<br>
键位映射名：<code>editor::Transpose</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: undo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次编辑。<br>
键位映射名：<code>editor::Undo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: undo selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次选中内容变更。<br>
键位映射名：<code>editor::UndoSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unfold all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开所有折叠的区域。<br>
键位映射名：<code>editor::UnfoldAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unfold lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开光标处的行。<br>
键位映射名：<code>editor::UnfoldLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unfold recursive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
递归展开光标处的内容。<br>
键位映射名：<code>editor::UnfoldRecursive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unique lines case insensitive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除重复行（不区分大小写）。<br>
键位映射名：<code>editor::UniqueLinesCaseInsensitive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unique lines case sensitive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移除重复行（区分大小写）。<br>
键位映射名：<code>editor::UniqueLinesCaseSensitive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: unwrap syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从当前选中内容中去掉外层语法节点（例如括号或闭包），
只保留其内部内容。<br>
键位映射名：<code>editor::UnwrapSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: view bookmarks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目中所有书签的视图。<br>
键位映射名：<code>editor::ViewBookmarks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: wrap selections in tag</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用语言指定的标签包裹选中内容。<br>
键位映射名：<code>editor::WrapSelectionsInTag</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>editor: wrap with abbreviation</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用展开后的 Emmet 缩写包裹选中内容。<br>
键位映射名：<code>editor::WrapWithAbbreviation</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>encoding selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换编码选择器模态框。<br>
键位映射名：<code>encoding_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>feedback: email zed</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开邮件客户端向 Zed 支持团队发送反馈。<br>
键位映射名：<code>feedback::EmailZed</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>feedback: file bug report</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 bug 报告表单。<br>
键位映射名：<code>feedback::FileBugReport</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>feedback: request feature</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开功能请求表单。<br>
键位映射名：<code>feedback::RequestFeature</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>file finder: open without dismiss</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中打开选中的文件而不关闭文件查找器，
以便依次打开更多文件。<br>
键位映射名：<code>file_finder::OpenWithoutDismiss</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>file finder: select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中文件查找器中的上一项。<br>
键位映射名：<code>file_finder::SelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>file finder: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换文件查找器界面。<br>
键位映射名：<code>file_finder::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: add</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把文件添加到 git 暂存区。<br>
键位映射名：<code>git::Add</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: add to git info exclude</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把文件添加到仓库的 .git/info/exclude。<br>
键位映射名：<code>git::AddToGitInfoExclude</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: add to gitignore</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把文件添加到 .gitignore。<br>
键位映射名：<code>git::AddToGitignore</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: amend</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用已暂存的改动修改上一次提交。<br>
键位映射名：<code>git::Amend</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: apply current stash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git::ApplyCurrentStash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: blame</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前文件的 git blame 信息。<br>
键位映射名：<code>git::Blame</code><br>
弃用别名：<code>editor::ToggleGitBlame</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 git 分支选择器。<br>
键位映射名：<code>git::Branch</code><br>
弃用别名：<code>branches::OpenRecent</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: cancel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消当前 git 操作。<br>
键位映射名：<code>git::Cancel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: checkout branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
检出另一个 git 分支。<br>
键位映射名：<code>git::CheckoutBranch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: clone</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
克隆仓库。<br>
键位映射名：<code>git::Clone</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: commit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用已暂存的改动创建新提交。<br>
键位映射名：<code>git::Commit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: compare with branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
与指定分支比较<br>
键位映射名：<code>git::CompareWithBranch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: copy branch name</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前分支名复制到剪贴板。<br>
键位映射名：<code>git::CopyBranchName</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: copy file permalink</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制选中文件在其 Git 托管提供方上的永久链接。<br>
键位映射名：<code>git::CopyFilePermalink</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: create pull request</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前分支创建 pull request。<br>
键位映射名：<code>git::CreatePullRequest</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: create remote</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
创建 git 远程仓库。<br>
键位映射名：<code>git::CreateRemote</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: create tag at head</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 HEAD 处创建标签。<br>
键位映射名：<code>git::CreateTagAtHead</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: create worktree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
创建新的 git 工作树并把工作区切换过去。
当用户选择 "Create new worktree" 条目时由统一工作树选择器分派。<br>
键位映射名：<code>git::CreateWorktree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示相对于配置的差异基准的差异：相对 HEAD 的工作区改动，
或相对默认分支的全部分支改动，
遵循 `git.diff_base` 设置。<br>
键位映射名：<code>git::Diff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: diff branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示工作目录与你默认分支
（通常是 main 或 master）之间的差异。<br>
键位映射名：<code>git::DiffBranch</code><br>
弃用别名：<code>git::BranchDiff</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: diff head</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示相对 HEAD 的工作区改动。<br>
键位映射名：<code>git::DiffHead</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: drop current stash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git::DropCurrentStash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: expand commit editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开提交消息编辑器。<br>
键位映射名：<code>git::ExpandCommitEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: fetch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从远程仓库获取改动。<br>
键位映射名：<code>git::Fetch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: fetch from</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从指定的远程仓库获取改动。<br>
键位映射名：<code>git::FetchFrom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: file history</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示选中文件、文件夹或项目的 git 历史。<br>
键位映射名：<code>git::FileHistory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: force push</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
强制把提交推送到远程仓库。<br>
键位映射名：<code>git::ForcePush</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: generate commit message</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
使用 AI 生成提交消息。<br>
键位映射名：<code>git::GenerateCommitMessage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: init</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
初始化新的 git 仓库。<br>
键位映射名：<code>git::Init</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: open file at head</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git::OpenFileAtHead</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: open file diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在单独差异视图中打开当前文件。<br>
键位映射名：<code>git::OpenFileDiff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: open file permalink</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开选中文件在其 Git 托管提供方上的永久链接。<br>
键位映射名：<code>git::OpenFilePermalink</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: open modified files</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中打开所有已修改的文件。<br>
键位映射名：<code>git::OpenModifiedFiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: open worktree in new window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在新窗口中打开已有的工作树。
由工作树选择器的 "Open in New Window" 按钮分派。<br>
键位映射名：<code>git::OpenWorktreeInNewWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: pop current stash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git::PopCurrentStash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: pull</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从远程仓库拉取改动。<br>
键位映射名：<code>git::Pull</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: pull rebase</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以变基方式从远程仓库拉取改动。<br>
键位映射名：<code>git::PullRebase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: push</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把提交推送到远程仓库。<br>
键位映射名：<code>git::Push</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: push to</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把提交推送到指定的远程分支。<br>
键位映射名：<code>git::PushTo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: rename branch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重命名 git 分支。<br>
键位映射名：<code>git::RenameBranch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: restore</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的差异块恢复到原始状态。<br>
键位映射名：<code>git::Restore</code><br>
弃用别名：<code>editor::RevertSelectedHunks</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: restore and next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的差异块恢复到原始状态并移到
下一个。<br>
键位映射名：<code>git::RestoreAndNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: restore file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把文件恢复到上次提交的状态，丢弃本地改动。<br>
键位映射名：<code>git::RestoreFile</code><br>
弃用别名：<code>editor::RevertFile</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: restore tracked files</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有已跟踪文件恢复到上次提交的状态。<br>
键位映射名：<code>git::RestoreTrackedFiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: review diff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开带分支差异的新智能体会话以供评审。<br>
键位映射名：<code>git::ReviewDiff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: select repo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择另一个仓库。<br>
键位映射名：<code>git::SelectRepo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: signoff</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
启用 --signoff 选项。<br>
键位映射名：<code>git::Signoff</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: skip hooks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用 `git commit --no-verify` 运行下一次提交。<br>
键位映射名：<code>git::SkipHooks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stage all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂存仓库中的所有改动。<br>
键位映射名：<code>git::StageAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stage and next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂存当前差异块并移到下一个。<br>
键位映射名：<code>git::StageAndNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stage file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂存当前文件。<br>
键位映射名：<code>git::StageFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stage range</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂存锚点条目与光标之间的状态条目。<br>
键位映射名：<code>git::StageRange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stage section</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
暂存包含选中条目的整个分区。<br>
键位映射名：<code>git::StageSection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stash all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
贮藏仓库中的所有改动，包括未跟踪文件。<br>
键位映射名：<code>git::StashAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stash apply</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
应用最近的贮藏。<br>
键位映射名：<code>git::StashApply</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stash pop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
弹出最近的贮藏。<br>
键位映射名：<code>git::StashPop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stash staged</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
贮藏仓库中已暂存的改动，未暂存的改动保持原样。<br>
键位映射名：<code>git::StashStaged</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: stash tracked</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
贮藏仓库中已跟踪的改动，未跟踪文件保持原样。<br>
键位映射名：<code>git::StashTracked</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: switch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到另一个 git 分支。<br>
键位映射名：<code>git::Switch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: switch worktree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把工作区切换到已有的链式工作树。
当用户选择已有工作树时由统一工作树选择器分派。<br>
键位映射名：<code>git::SwitchWorktree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: toggle commit editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换 git 面板中是否显示提交消息编辑器。<br>
键位映射名：<code>git::ToggleCommitEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: toggle diff base</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 HEAD 和默认分支之间切换 git 差异基准。<br>
键位映射名：<code>git::ToggleDiffBase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: toggle fill commit editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换提交消息编辑器是否占满 git 面板中所有可用的
垂直空间。<br>
键位映射名：<code>git::ToggleFillCommitEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: toggle staged</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换光标处差异块或状态条目的暂存状态。<br>
键位映射名：<code>git::ToggleStaged</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: trash untracked files</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有未跟踪文件移到废纸篓。<br>
键位映射名：<code>git::TrashUntrackedFiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: uncommit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次提交，并把改动保留在工作目录中。<br>
键位映射名：<code>git::Uncommit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: unstage all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消暂存仓库中的所有改动。<br>
键位映射名：<code>git::UnstageAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: unstage and next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消暂存当前差异块并移到下一个。<br>
键位映射名：<code>git::UnstageAndNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: unstage file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消暂存当前文件。<br>
键位映射名：<code>git::UnstageFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: unstage section</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消暂存包含选中条目的整个分区。<br>
键位映射名：<code>git::UnstageSection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view commit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git::ViewCommit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中打开选中的文件，不使用差异视图。<br>
键位映射名：<code>git::ViewFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view staged changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示整个项目中已暂存的改动。<br>
键位映射名：<code>git::ViewStagedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view stash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 git 贮藏选择器。<br>
键位映射名：<code>git::ViewStash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view uncommitted changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示整个项目中未提交的改动。<br>
键位映射名：<code>git::ViewUncommittedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: view unstaged changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示整个项目中未暂存的改动。<br>
键位映射名：<code>git::ViewUnstagedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git: worktree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 git 工作树选择器。<br>
键位映射名：<code>git::Worktree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: copy commit sha</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中提交的 SHA 复制到剪贴板。<br>
键位映射名：<code>git_graph::CopyCommitSha</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: copy commit tag</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中提交的标签复制到剪贴板。<br>
键位映射名：<code>git_graph::CopyCommitTag</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: focus next tab stop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦下一个 Git Graph 制表位。<br>
键位映射名：<code>git_graph::FocusNextTabStop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: focus previous tab stop</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦上一个 Git Graph 制表位。<br>
键位映射名：<code>git_graph::FocusPreviousTabStop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: focus search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦搜索字段。<br>
键位映射名：<code>git_graph::FocusSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: open</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Git Graph 标签页。<br>
键位映射名：<code>git_graph::Open</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: open at commit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在指定提交处打开 Git Graph 标签页。<br>
键位映射名：<code>git_graph::OpenAtCommit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: open commit view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开选中提交的提交视图。<br>
键位映射名：<code>git_graph::OpenCommitView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: scroll down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选中内容下方半页处的提交。<br>
键位映射名：<code>git_graph::ScrollDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: scroll up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选中内容上方半页处的提交。<br>
键位映射名：<code>git_graph::ScrollUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git graph: toggle changed files view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在平铺视图和树状视图之间切换选中提交的已更改文件。<br>
键位映射名：<code>git_graph::ToggleChangedFilesView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: activate changes tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活 Changes 标签页。<br>
键位映射名：<code>git_panel::ActivateChangesTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: activate history tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活 History 标签页。<br>
键位映射名：<code>git_panel::ActivateHistoryTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: close</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭 git 面板。<br>
键位映射名：<code>git_panel::Close</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: collapse selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的条目以隐藏其子项。<br>
键位映射名：<code>git_panel::CollapseSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: compare against base</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择基准分支并显示自该分支以来的文件改动。<br>
键位映射名：<code>git_panel::CompareAgainstBase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: expand selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开选中的条目以显示其子项。<br>
键位映射名：<code>git_panel::ExpandSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: first entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中 git 面板菜单的第一项，并在差异视图中显示它<br>
键位映射名：<code>git_panel::FirstEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: focus changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦改动列表。<br>
键位映射名：<code>git_panel::FocusChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: focus editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦提交消息编辑器。<br>
键位映射名：<code>git_panel::FocusEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: last entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中 git 面板菜单的最后一项，并在差异视图中显示它<br>
键位映射名：<code>git_panel::LastEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: next entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中 git 面板菜单的下一项，并在差异视图中显示它<br>
键位映射名：<code>git_panel::NextEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: previous entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中 git 面板菜单的上一项，并在差异视图中显示它<br>
键位映射名：<code>git_panel::PreviousEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: set group by none</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
禁用按状态对条目分组。<br>
键位映射名：<code>git_panel::SetGroupByNone</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: set group by staging</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按暂存状态对条目分组。<br>
键位映射名：<code>git_panel::SetGroupByStaging</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: set group by status</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按状态对条目分组。<br>
键位映射名：<code>git_panel::SetGroupByStatus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: set sort by name</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按名称排序条目。<br>
键位映射名：<code>git_panel::SetSortByName</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: set sort by path</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按路径排序条目。<br>
键位映射名：<code>git_panel::SetSortByPath</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: show branch changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前分支自其基准分支以来改动的文件。<br>
键位映射名：<code>git_panel::ShowBranchChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: show uncommitted changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示未提交的改动。<br>
键位映射名：<code>git_panel::ShowUncommittedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换 git 面板。<br>
键位映射名：<code>git_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: toggle fill co authors</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换自动建议共同作者。<br>
键位映射名：<code>git_panel::ToggleFillCoAuthors</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换对 git 面板的聚焦。<br>
键位映射名：<code>git_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: toggle tree view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换条目以树状视图还是平铺视图显示。<br>
键位映射名：<code>git_panel::ToggleTreeView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: view staged changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查看已暂存的改动<br>
键位映射名：<code>git_panel::ViewStagedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git panel: view unstaged changes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查看未暂存的改动<br>
键位映射名：<code>git_panel::ViewUnstagedChanges</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git picker: activate branches tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git_picker::ActivateBranchesTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>git picker: activate stash tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>git_picker::ActivateStashTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>go to line: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换跳转到行对话框。<br>
键位映射名：<code>go_to_line::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>highlights tree view: toggle semantic tokens</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语义标记高亮显示。<br>
键位映射名：<code>highlights_tree_view::ToggleSemanticTokens</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>highlights tree view: toggle syntax tokens</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语法标记高亮显示。<br>
键位映射名：<code>highlights_tree_view::ToggleSyntaxTokens</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>highlights tree view: toggle text highlights</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换文本高亮显示。<br>
键位映射名：<code>highlights_tree_view::ToggleTextHighlights</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>icon theme selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换图标主题选择器界面。<br>
键位映射名：<code>icon_theme_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>image viewer: fit to view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
让图片适配视图。<br>
键位映射名：<code>image_viewer::FitToView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>image viewer: reset zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把缩放重置为 100%。<br>
键位映射名：<code>image_viewer::ResetZoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>image viewer: zoom in</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
放大图片。<br>
键位映射名：<code>image_viewer::ZoomIn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>image viewer: zoom out</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
缩小图片。<br>
键位映射名：<code>image_viewer::ZoomOut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>image viewer: zoom to actual size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
缩放到实际大小（100%）。<br>
键位映射名：<code>image_viewer::ZoomToActualSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>inline assistant: thumbs down result</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>inline_assistant::ThumbsDownResult</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>inline assistant: thumbs up result</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>inline_assistant::ThumbsUpResult</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>journal: new journal entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为今天创建新的手记条目。<br>
键位映射名：<code>journal::NewJournalEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: copy action</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把操作名称复制到剪贴板。<br>
键位映射名：<code>keymap_editor::CopyAction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: copy context</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把上下文谓词复制到剪贴板。<br>
键位映射名：<code>keymap_editor::CopyContext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: create binding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为选中的操作创建新的快捷键。<br>
键位映射名：<code>keymap_editor::CreateBinding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: delete binding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除选中的快捷键。<br>
键位映射名：<code>keymap_editor::DeleteBinding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: edit binding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
编辑选中的快捷键。<br>
键位映射名：<code>keymap_editor::EditBinding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: open create keybinding modal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从头创建新的快捷键，并提示输入操作。<br>
键位映射名：<code>keymap_editor::OpenCreateKeybindingModal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: show matching keybinds</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前选中绑定匹配的按键<br>
键位映射名：<code>keymap_editor::ShowMatchingKeybinds</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: toggle conflict filter</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换冲突过滤<br>
键位映射名：<code>keymap_editor::ToggleConflictFilter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: toggle exact keystroke matching</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换按键搜索的精确匹配<br>
键位映射名：<code>keymap_editor::ToggleExactKeystrokeMatching</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: toggle keystroke search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换按键搜索<br>
键位映射名：<code>keymap_editor::ToggleKeystrokeSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keymap editor: toggle no action bindings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换是否显示 NoAction 绑定<br>
键位映射名：<code>keymap_editor::ToggleNoActionBindings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keystroke input: clear keystrokes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除已记录的按键<br>
键位映射名：<code>keystroke_input::ClearKeystrokes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keystroke input: start recording</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始记录按键<br>
键位映射名：<code>keystroke_input::StartRecording</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>keystroke input: stop recording</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
停止记录按键<br>
键位映射名：<code>keystroke_input::StopRecording</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>language selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语言选择器模态框。<br>
键位映射名：<code>language_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>line ending selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换行尾符选择器模态框。<br>
键位映射名：<code>line_ending_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>lsp command selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>lsp_command_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>lsp command selector: toggle arguments focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>lsp_command_selector::ToggleArgumentsFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>lsp tool: toggle menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换语言服务器工具菜单。<br>
键位映射名：<code>lsp_tool::ToggleMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: close and return to editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭 Markdown 预览并把焦点返回源代码编辑器。<br>
键位映射名：<code>markdown::CloseAndReturnToEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: copy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本复制到剪贴板。<br>
键位映射名：<code>markdown::Copy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: copy as markdown</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本以 Markdown 形式复制到剪贴板。<br>
键位映射名：<code>markdown::CopyAsMarkdown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: open following preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开与编辑器同步的跟随式 Markdown 预览。<br>
键位映射名：<code>markdown::OpenFollowingPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: open preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前文件打开 Markdown 预览。<br>
键位映射名：<code>markdown::OpenPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: open preview to the side</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中打开 Markdown 预览。<br>
键位映射名：<code>markdown::OpenPreviewToTheSide</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
大约向下滚动一个视觉行。<br>
键位映射名：<code>markdown::ScrollDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll down by item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Markdown 预览中向下滚动一个 Markdown 元素<br>
键位映射名：<code>markdown::ScrollDownByItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Markdown 预览中向下滚动一页。<br>
键位映射名：<code>markdown::ScrollPageDown</code><br>
弃用别名：<code>markdown::MovePageDown</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Markdown 预览中向上滚动一页。<br>
键位映射名：<code>markdown::ScrollPageUp</code><br>
弃用别名：<code>markdown::MovePageUp</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll to bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动到 Markdown 预览的底部。<br>
键位映射名：<code>markdown::ScrollToBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll to top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动到 Markdown 预览的顶部。<br>
键位映射名：<code>markdown::ScrollToTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
大约向上滚动一个视觉行。<br>
键位映射名：<code>markdown::ScrollUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: scroll up by item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Markdown 预览中向上滚动一个 Markdown 元素<br>
键位映射名：<code>markdown::ScrollUpByItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>markdown: toggle block quote</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Markdown 文件中，切换选中行（或
当前行）上的块引用（`&gt; `）前缀。<br>
键位映射名：<code>markdown::ToggleBlockQuote</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: cancel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消当前菜单操作。<br>
键位映射名：<code>menu::Cancel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: confirm</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
确认选中的菜单项。<br>
键位映射名：<code>menu::Confirm</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: restart</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从头重新开始菜单。<br>
键位映射名：<code>menu::Restart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: secondary confirm</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
执行次级确认操作。<br>
键位映射名：<code>menu::SecondaryConfirm</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select child</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
进入子菜单（导航到子菜单）。<br>
键位映射名：<code>menu::SelectChild</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select first</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中菜单中的第一项。<br>
键位映射名：<code>menu::SelectFirst</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select last</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中菜单中的最后一项。<br>
键位映射名：<code>menu::SelectLast</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中菜单中的下一项。<br>
键位映射名：<code>menu::SelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select parent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
退出子菜单（导航到父菜单）。<br>
键位映射名：<code>menu::SelectParent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>menu: select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中菜单中的上一项。<br>
键位映射名：<code>menu::SelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: close workspace sidebar</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭工作区侧栏。<br>
键位映射名：<code>multi_workspace::CloseWorkspaceSidebar</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: focus workspace sidebar</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在不关闭的情况下把焦点移入或移出工作区侧栏。<br>
键位映射名：<code>multi_workspace::FocusWorkspaceSidebar</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: move project down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在侧栏中把活动项目下移。<br>
键位映射名：<code>multi_workspace::MoveProjectDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: move project to new window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把活动项目移到新窗口。<br>
键位映射名：<code>multi_workspace::MoveProjectToNewWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: move project up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在侧栏中把活动项目上移。<br>
键位映射名：<code>multi_workspace::MoveProjectUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: new thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前工作区中创建新会话。<br>
键位映射名：<code>multi_workspace::NewThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: next project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活侧栏中的下一个项目。<br>
键位映射名：<code>multi_workspace::NextProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: next thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按侧栏顺序激活下一个会话。<br>
键位映射名：<code>multi_workspace::NextThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: previous project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活侧栏中的上一个项目。<br>
键位映射名：<code>multi_workspace::PreviousProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: previous thread</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按侧栏顺序激活上一个会话。<br>
键位映射名：<code>multi_workspace::PreviousThread</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>multi workspace: toggle workspace sidebar</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换工作区切换器侧栏。<br>
键位映射名：<code>multi_workspace::ToggleWorkspaceSidebar</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>new process modal: activate attach tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>new_process_modal::ActivateAttachTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>new process modal: activate debug tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>new_process_modal::ActivateDebugTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>new process modal: activate launch tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>new_process_modal::ActivateLaunchTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>new process modal: activate task tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>new_process_modal::ActivateTaskTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: add code block</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
添加新的代码单元。<br>
键位映射名：<code>notebook::AddCodeBlock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: add markdown block</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
添加新的 Markdown 单元。<br>
键位映射名：<code>notebook::AddMarkdownBlock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: clear outputs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除所有单元输出。<br>
键位映射名：<code>notebook::ClearOutputs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: delete cell</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除当前单元。<br>
键位映射名：<code>notebook::DeleteCell</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: enter command mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
退出单元编辑器并回到单元命令模式。<br>
键位映射名：<code>notebook::EnterCommandMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: enter edit mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
进入当前单元的编辑器（编辑模式）。<br>
键位映射名：<code>notebook::EnterEditMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: interrupt kernel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
中断当前执行。<br>
键位映射名：<code>notebook::InterruptKernel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: move cell down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前单元下移。<br>
键位映射名：<code>notebook::MoveCellDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: move cell up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前单元上移。<br>
键位映射名：<code>notebook::MoveCellUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: notebook move down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在单元中下移。<br>
键位映射名：<code>notebook::NotebookMoveDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: notebook move up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在单元中上移。<br>
键位映射名：<code>notebook::NotebookMoveUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: open notebook</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Jupyter notebook 文件。<br>
键位映射名：<code>notebook::OpenNotebook</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: restart kernel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重启内核。<br>
键位映射名：<code>notebook::RestartKernel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: run</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行当前单元并停留在该单元上。<br>
键位映射名：<code>notebook::Run</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: run all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行 notebook 中的所有单元。<br>
键位映射名：<code>notebook::RunAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>notebook: run and advance</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行当前单元格并前进到下一个单元格。<br>
键位映射名： <code>notebook::RunAndAdvance</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>onboarding: finish</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
完成引导流程。<br>
键位映射名： <code>onboarding::Finish</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>onboarding: open account</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在引导流程中打开 zed.dev 的用户账户。<br>
键位映射名： <code>onboarding::OpenAccount</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>onboarding: reset hints</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把欢迎屏幕的提示重置为初始状态。<br>
键位映射名： <code>onboarding::ResetHints</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>onboarding: sign in</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在引导流程中登录。<br>
键位映射名： <code>onboarding::SignIn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>outline::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: collapse all entries</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠大纲树中的所有条目。<br>
键位映射名： <code>outline_panel::CollapseAllEntries</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: collapse selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠当前选中的条目。<br>
键位映射名： <code>outline_panel::CollapseSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: expand all entries</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开大纲树中的所有条目。<br>
键位映射名： <code>outline_panel::ExpandAllEntries</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: expand selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开当前选中的条目。<br>
键位映射名： <code>outline_panel::ExpandSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: fold directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的目录。<br>
键位映射名： <code>outline_panel::FoldDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: open selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中打开选中的条目。<br>
键位映射名： <code>outline_panel::OpenSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: reveal in file manager</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在系统文件管理器中显示选中的项目。<br>
键位映射名： <code>outline_panel::RevealInFileManager</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: scroll cursor bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在底部<br>
键位映射名： <code>outline_panel::ScrollCursorBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: scroll cursor center</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在中央<br>
键位映射名： <code>outline_panel::ScrollCursorCenter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: scroll cursor top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在顶部<br>
键位映射名： <code>outline_panel::ScrollCursorTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: scroll down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动半页<br>
键位映射名： <code>outline_panel::ScrollDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: scroll up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动半页<br>
键位映射名： <code>outline_panel::ScrollUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: select parent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择当前条目的父级。<br>
键位映射名： <code>outline_panel::SelectParent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换大纲面板。<br>
键位映射名： <code>outline_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: toggle active editor pin</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换活动编辑器的固定状态。<br>
键位映射名： <code>outline_panel::ToggleActiveEditorPin</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换大纲面板的焦点。<br>
键位映射名： <code>outline_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: toggle symbols</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换多重缓冲区视图中符号、摘录和搜索匹配的显示。<br>
键位映射名： <code>outline_panel::ToggleSymbols</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>outline panel: unfold directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开选中的目录。<br>
键位映射名： <code>outline_panel::UnfoldDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: activate item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按索引激活窗格中的特定项目。<br>
键位映射名： <code>pane::ActivateItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: activate last item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活窗格中的最后一个项目。<br>
键位映射名： <code>pane::ActivateLastItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: activate next item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活窗格中的下一个项目。<br>
键位映射名： <code>pane::ActivateNextItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: activate previous item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活窗格中的上一个项目。<br>
键位映射名： <code>pane::ActivatePreviousItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: alternate file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到备用文件。<br>
键位映射名： <code>pane::AlternateFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close active item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭窗格中当前活动的项目。<br>
键位映射名： <code>pane::CloseActiveItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close all items</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭窗格中的所有项目。<br>
键位映射名： <code>pane::CloseAllItems</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close clean items</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭所有没有未保存更改的项目。<br>
键位映射名： <code>pane::CloseCleanItems</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close items to the left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭当前项目左侧的所有项目。<br>
键位映射名： <code>pane::CloseItemsToTheLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close items to the right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭当前项目右侧的所有项目。<br>
键位映射名： <code>pane::CloseItemsToTheRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close multibuffer items</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭窗格中的所有多重缓冲区。<br>
键位映射名： <code>pane::CloseMultibufferItems</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: close other items</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭窗格中所有非活动的项目。<br>
键位映射名： <code>pane::CloseOtherItems</code><br>
弃用别名： <code>pane::CloseInactiveItems</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: deploy search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用指定的配置打开搜索界面。<br>
键位映射名： <code>pane::DeploySearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: go back</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在历史记录中后退。<br>
键位映射名： <code>pane::GoBack</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: go forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在历史记录中前进。<br>
键位映射名： <code>pane::GoForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: go to newer tag</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在标签栈中前进。<br>
键位映射名： <code>pane::GoToNewerTag</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: go to older tag</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在标签栈中后退。<br>
键位映射名： <code>pane::GoToOlderTag</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: join all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有窗格合并为一个。<br>
键位映射名： <code>pane::JoinAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: join into next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把这个窗格合并到下一个窗格。<br>
键位映射名： <code>pane::JoinIntoNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: reopen closed item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新打开最近关闭的项目。<br>
键位映射名： <code>pane::ReopenClosedItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: reveal in project panel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在项目面板中显示当前项目。<br>
键位映射名： <code>pane::RevealInProjectPanel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split and move down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下拆分窗格，并移动当前项目。<br>
键位映射名： <code>pane::SplitAndMoveDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split and move left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左拆分窗格，并移动当前项目。<br>
键位映射名： <code>pane::SplitAndMoveLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split and move right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右拆分窗格，并移动当前项目。<br>
键位映射名： <code>pane::SplitAndMoveRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split and move up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上拆分窗格，并移动当前项目。<br>
键位映射名： <code>pane::SplitAndMoveUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下拆分窗格。<br>
键位映射名： <code>pane::SplitDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split horizontal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
水平拆分窗格。<br>
键位映射名： <code>pane::SplitHorizontal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左拆分窗格。<br>
键位映射名： <code>pane::SplitLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右拆分窗格。<br>
键位映射名： <code>pane::SplitRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上拆分窗格。<br>
键位映射名： <code>pane::SplitUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: split vertical</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
垂直拆分窗格。<br>
键位映射名： <code>pane::SplitVertical</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: swap item left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前项目与左侧的项目交换。<br>
键位映射名： <code>pane::SwapItemLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: swap item right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前项目与右侧的项目交换。<br>
键位映射名： <code>pane::SwapItemRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: toggle pin tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前标签页的固定状态。<br>
键位映射名： <code>pane::TogglePinTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: toggle preview tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换当前标签页的预览模式。<br>
键位映射名： <code>pane::TogglePreviewTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>pane: unpin all tabs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
取消固定窗格中的所有标签页。<br>
键位映射名： <code>pane::UnpinAllTabs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: confirm completion</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在选择器中确认选中的补全项。<br>
键位映射名： <code>picker::ConfirmCompletion</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: confirm input</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
ConfirmInput 是一个替代的编辑器操作，它不选择活动的选择器条目，而是把选择器的编辑器输入按字面处理，
对它执行某种操作。<br>
键位映射名： <code>picker::ConfirmInput</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: multi select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换多选中的当前项目，并前进到
下一个项目；如果多选模式尚未处于活动状态，
则启动它<br>
键位映射名： <code>picker::MultiSelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: set preview below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在结果下方显示预览。<br>
键位映射名： <code>picker::SetPreviewBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: set preview hidden</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
隐藏预览。<br>
键位映射名： <code>picker::SetPreviewHidden</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: set preview right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在结果的右侧显示预览。<br>
键位映射名： <code>picker::SetPreviewRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: toggle actions menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开页脚的操作菜单。<br>
键位映射名： <code>picker::ToggleActionsMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: toggle multi select</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换多选模式，在该模式下点击项目会把它添加到
选区，而不是打开它们<br>
键位映射名： <code>picker::ToggleMultiSelect</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>picker: toggle preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在隐藏和可见之间切换预览。<br>
键位映射名： <code>picker::TogglePreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project bookmarks: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换项目书签搜索。<br>
键位映射名： <code>project_bookmarks::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: collapse all entries</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠项目树中的所有条目。<br>
键位映射名： <code>project_panel::CollapseAllEntries</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: collapse selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠项目树中选中的条目。<br>
键位映射名： <code>project_panel::CollapseSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: collapse selected entry and children</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠项目树中选中的条目及其子级。<br>
键位映射名： <code>project_panel::CollapseSelectedEntryAndChildren</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: compare marked files</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开差异视图以比较两个已标记的文件。<br>
键位映射名： <code>project_panel::CompareMarkedFiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: copy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制选中的文件或目录。<br>
键位映射名： <code>project_panel::Copy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: cut</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
剪切选中的文件或目录。<br>
键位映射名： <code>project_panel::Cut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
永久删除选中的文件或目录。<br>
键位映射名： <code>project_panel::Delete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: download from remote</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
下载选中的远程文件<br>
键位映射名： <code>project_panel::DownloadFromRemote</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: duplicate</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为选中的文件或目录创建副本。<br>
键位映射名： <code>project_panel::Duplicate</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: expand all entries</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开项目树中的所有条目。<br>
键位映射名： <code>project_panel::ExpandAllEntries</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: expand selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开项目树中选中的条目。<br>
键位映射名： <code>project_panel::ExpandSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: expand selected entry and children</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开项目树中选中的条目及其子级。<br>
键位映射名： <code>project_panel::ExpandSelectedEntryAndChildren</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: fold directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的目录。<br>
键位映射名： <code>project_panel::FoldDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: new directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
创建新目录。<br>
键位映射名： <code>project_panel::NewDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: new file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
创建新文件。<br>
键位映射名： <code>project_panel::NewFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: new search in directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在选中的目录中开始新的搜索。<br>
键位映射名： <code>project_panel::NewSearchInDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在编辑器中打开选中的文件。<br>
键位映射名： <code>project_panel::Open</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open context menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开选中条目的上下文菜单。<br>
键位映射名： <code>project_panel::OpenContextMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open markdown preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为选中的文件打开 Markdown 预览。<br>
键位映射名： <code>project_panel::OpenMarkdownPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open permanent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在永久标签页中打开选中的文件。<br>
键位映射名： <code>project_panel::OpenPermanent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open split horizontal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在水平拆分中打开选中的文件。<br>
键位映射名： <code>project_panel::OpenSplitHorizontal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open split vertical</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在垂直拆分中打开选中的文件。<br>
键位映射名： <code>project_panel::OpenSplitVertical</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: open svg preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为选中的文件打开 SVG 预览。<br>
键位映射名： <code>project_panel::OpenSvgPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: paste</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
粘贴之前剪切或复制的项目。<br>
键位映射名： <code>project_panel::Paste</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: redo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重做上一次被撤销的文件操作。<br>
键位映射名： <code>project_panel::Redo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: remove from project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从项目中移除选中的文件夹。<br>
键位映射名： <code>project_panel::RemoveFromProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: rename</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重命名选中的文件或目录。<br>
键位映射名： <code>project_panel::Rename</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: reveal in file manager</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在系统文件管理器中显示选中的项目。<br>
键位映射名： <code>project_panel::RevealInFileManager</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: scroll cursor bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在底部<br>
键位映射名： <code>project_panel::ScrollCursorBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: scroll cursor center</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在中央<br>
键位映射名： <code>project_panel::ScrollCursorCenter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: scroll cursor top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动直到光标显示在顶部<br>
键位映射名： <code>project_panel::ScrollCursorTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: scroll down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动半页<br>
键位映射名： <code>project_panel::ScrollDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: scroll up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动半页<br>
键位映射名： <code>project_panel::ScrollUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select next diagnostic</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择下一个带诊断的条目。<br>
键位映射名： <code>project_panel::SelectNextDiagnostic</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select next directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择下一个目录。<br>
键位映射名： <code>project_panel::SelectNextDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select next git entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择下一个带 git 更改的条目。<br>
键位映射名： <code>project_panel::SelectNextGitEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select parent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择父目录。<br>
键位映射名： <code>project_panel::SelectParent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select prev diagnostic</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择上一个带诊断的条目。<br>
键位映射名： <code>project_panel::SelectPrevDiagnostic</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select prev directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择上一个目录。<br>
键位映射名： <code>project_panel::SelectPrevDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: select prev git entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择上一个带 git 更改的条目。<br>
键位映射名： <code>project_panel::SelectPrevGitEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换项目面板。<br>
键位映射名： <code>project_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换项目面板的焦点。<br>
键位映射名： <code>project_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: toggle hide git ignore</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换被 git 忽略文件的可见性。<br>
键位映射名： <code>project_panel::ToggleHideGitIgnore</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: toggle hide hidden</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换隐藏文件的可见性。<br>
键位映射名： <code>project_panel::ToggleHideHidden</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: trash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文件或目录移到系统回收站。<br>
键位映射名： <code>project_panel::Trash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: undo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次文件操作。<br>
键位映射名： <code>project_panel::Undo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project panel: unfold directory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开选中的目录。<br>
键位映射名： <code>project_panel::UnfoldDirectory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project search: open text finder</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个文本选择器，以模态方式显示当前结果。<br>
键位映射名： <code>project_search::OpenTextFinder</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project search: search in new</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在新的项目搜索标签页中搜索。<br>
键位映射名： <code>project_search::SearchInNew</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project search: toggle all search results</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换所有搜索结果摘录的折叠/展开状态。<br>
键位映射名： <code>project_search::ToggleAllSearchResults</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project search: toggle filters</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换搜索过滤器面板。<br>
键位映射名： <code>project_search::ToggleFilters</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project search: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在搜索栏和搜索结果之间切换焦点。<br>
键位映射名： <code>project_search::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>project symbols: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换项目符号搜索。<br>
键位映射名： <code>project_symbols::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: initialize dev container</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>projects::InitializeDevContainer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: open dev container</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开开发容器连接模态框。<br>
键位映射名： <code>projects::OpenDevContainer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: open folder in wsl</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 WSL 中打开文件夹。<br>
键位映射名： <code>projects::OpenFolderInWsl</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: open recent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开最近项目界面。<br>
键位映射名： <code>projects::OpenRecent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: open remote</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从选中的模板创建项目。<br>
键位映射名： <code>projects::OpenRemote</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>projects: open wsl</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开一个 WSL 发行版。<br>
键位映射名： <code>projects::OpenWsl</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>recent projects: add to workspace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>recent_projects::AddToWorkspace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>recent projects: remove selected</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>recent_projects::RemoveSelected</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>recent projects: toggle actions menu</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>recent_projects::ToggleActionsMenu</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>remote debug: simulate disconnect</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
出于测试目的模拟与远程服务器断开连接。
这会触发重连逻辑。<br>
键位映射名： <code>remote_debug::SimulateDisconnect</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>remote debug: simulate timeout</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
出于测试目的模拟与远程服务器的超时或慢速连接。
这会导致心跳失败并触发重连。<br>
键位映射名： <code>remote_debug::SimulateTimeout</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>remote debug: simulate timeout exhausted</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
出于测试目的模拟与远程服务器的超时或慢速连接。
这会导致心跳失败，并在所有尝试都已耗尽的情况下尝试重连。<br>
键位映射名： <code>remote_debug::SimulateTimeoutExhausted</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: clear current output</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除光标当前位置所在单元格的输出。<br>
键位映射名： <code>repl::ClearCurrentOutput</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: clear outputs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除 REPL 中的所有输出。<br>
键位映射名： <code>repl::ClearOutputs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: interrupt</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
中断当前正在运行的内核。<br>
键位映射名： <code>repl::Interrupt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: refresh kernelspecs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
刷新可用的内核规格列表。<br>
键位映射名： <code>repl::RefreshKernelspecs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: restart</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重启当前内核。<br>
键位映射名： <code>repl::Restart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: run</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行当前单元格并前进到下一个单元格。<br>
键位映射名： <code>repl::Run</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: run in place</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行当前单元格但不前进。<br>
键位映射名： <code>repl::RunInPlace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: sessions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 REPL 会话面板。<br>
键位映射名： <code>repl::Sessions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>repl: shutdown</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭当前内核。<br>
键位映射名： <code>repl::Shutdown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: focus search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到搜索输入框。<br>
键位映射名： <code>search::FocusSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: next history query</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到搜索历史中的下一个查询。<br>
键位映射名： <code>search::NextHistoryQuery</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: previous history query</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到搜索历史中的上一个查询。<br>
键位映射名： <code>search::PreviousHistoryQuery</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: replace all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
替换所有匹配项。<br>
键位映射名： <code>search::ReplaceAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: replace next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
替换下一个匹配项。<br>
键位映射名： <code>search::ReplaceNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: select all matches</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中所有搜索匹配项。<br>
键位映射名： <code>search::SelectAllMatches</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: select next match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个搜索匹配项。<br>
键位映射名： <code>search::SelectNextMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: select previous match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中上一个搜索匹配项。<br>
键位映射名： <code>search::SelectPreviousMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle case sensitive</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换区分大小写的搜索。<br>
键位映射名： <code>search::ToggleCaseSensitive</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle include ignored</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换是否在被忽略的文件中搜索。<br>
键位映射名： <code>search::ToggleIncludeIgnored</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle regex</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换正则表达式模式。<br>
键位映射名： <code>search::ToggleRegex</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换替换界面。<br>
键位映射名： <code>search::ToggleReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换是否仅在选区内搜索。<br>
键位映射名： <code>search::ToggleSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>search: toggle whole word</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换全词匹配。<br>
键位映射名： <code>search::ToggleWholeWord</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: collapse nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠导航条目。<br>
键位映射名： <code>settings_editor::CollapseNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: expand nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开导航条目。<br>
键位映射名： <code>settings_editor::ExpandNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>settings_editor::FocusFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus first nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到第一个导航条目。<br>
键位映射名： <code>settings_editor::FocusFirstNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus last nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到最后一个导航条目。<br>
键位映射名： <code>settings_editor::FocusLastNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus next file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到文件列表中的下一个文件。<br>
键位映射名： <code>settings_editor::FocusNextFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus next nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦并打开下一个导航条目，但不把焦点移到内容区。<br>
键位映射名： <code>settings_editor::FocusNextNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus next root nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到下一个根导航条目。<br>
键位映射名： <code>settings_editor::FocusNextRootNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus previous file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到文件列表中的上一个文件。<br>
键位映射名： <code>settings_editor::FocusPreviousFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus previous nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦并打开上一个导航条目，但不把焦点移到内容区。<br>
键位映射名： <code>settings_editor::FocusPreviousNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: focus previous root nav entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到上一个根导航条目。<br>
键位映射名： <code>settings_editor::FocusPreviousRootNavEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: minimize</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
最小化设置界面窗口。<br>
键位映射名： <code>settings_editor::Minimize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: open current file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前文件打开一个编辑器<br>
键位映射名： <code>settings_editor::OpenCurrentFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings editor: toggle focus nav</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在导航栏和主内容之间切换焦点。<br>
键位映射名： <code>settings_editor::ToggleFocusNav</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>settings profile selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>settings_profile_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>skill creator: cancel</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>skill_creator::Cancel</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>skill creator: focus next field</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>skill_creator::FocusNextField</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>skill creator: focus previous field</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>skill_creator::FocusPreviousField</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>skill creator: save skill</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>skill_creator::SaveSkill</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>snippets: configure snippets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开代码片段配置文件。<br>
键位映射名： <code>snippets::ConfigureSnippets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>snippets: open folder</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在文件管理器中打开代码片段文件夹。<br>
键位映射名： <code>snippets::OpenFolder</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>stash picker: drop stash item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
丢弃选中的暂储条目。<br>
键位映射名： <code>stash_picker::DropStashItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>stash picker: show stash item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示选中暂储条目的差异视图。<br>
键位映射名： <code>stash_picker::ShowStashItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>svg: open following preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开与编辑器同步的跟随式 SVG 预览。<br>
键位映射名： <code>svg::OpenFollowingPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>svg: open preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前文件打开 SVG 预览。<br>
键位映射名： <code>svg::OpenPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>svg: open preview to the side</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在拆分窗格中打开 SVG 预览。<br>
键位映射名： <code>svg::OpenPreviewToTheSide</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>syntax tree view: use active editor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
更新语法树视图以显示最后获得焦点的文件。<br>
键位映射名： <code>syntax_tree_view::UseActiveEditor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tab switcher: close selected item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭标签页切换器中选中的项目。<br>
键位映射名： <code>tab_switcher::CloseSelectedItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tab switcher: open in active pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换显示所有窗格中全部标签页（按路径去重）的标签页切换器。
在活动窗格中打开选中的项目。<br>
键位映射名： <code>tab_switcher::OpenInActivePane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tab switcher: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换标签页切换器界面。<br>
键位映射名： <code>tab_switcher::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tab switcher: toggle all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在显示所有标签页和只显示当前窗格的标签页之间切换。<br>
键位映射名： <code>tab_switcher::ToggleAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tabular data: clear selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>tabular_data::ClearSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tabular data: extend selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>tabular_data::ExtendSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tabular data: move focused cell</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>tabular_data::MoveFocusedCell</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tabular data: open preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>tabular_data::OpenPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>tabular data: open preview to the side</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>tabular_data::OpenPreviewToTheSide</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>task: rerun</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新运行上一个任务。<br>
键位映射名： <code>task::Rerun</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>task: spawn</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按名称派生任务，或打开任务模态框。<br>
键位映射名： <code>task::Spawn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: clear</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除终端屏幕。<br>
键位映射名： <code>terminal::Clear</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: copy</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本复制到剪贴板。<br>
键位映射名： <code>terminal::Copy</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: paste</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从剪贴板粘贴。<br>
键位映射名： <code>terminal::Paste</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: paste text</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
粘贴剪贴板中的文本。<br>
键位映射名： <code>terminal::PasteText</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: rename terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重命名终端标签页。<br>
键位映射名： <code>terminal::RenameTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: rerun task</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在终端中重新运行上一次执行的任务。<br>
键位映射名： <code>terminal::RerunTask</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动一行。<br>
键位映射名： <code>terminal::ScrollLineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动一行。<br>
键位映射名： <code>terminal::ScrollLineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动一页。<br>
键位映射名： <code>terminal::ScrollPageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动一页。<br>
键位映射名： <code>terminal::ScrollPageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll to bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动到终端缓冲区的底部。<br>
键位映射名： <code>terminal::ScrollToBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: scroll to top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
滚动到终端缓冲区的顶部。<br>
键位映射名： <code>terminal::ScrollToTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: select all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中终端中的所有文本。<br>
键位映射名： <code>terminal::SelectAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: send keystroke</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向终端发送按键序列。<br>
键位映射名： <code>terminal::SendKeystroke</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: send text</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把指定的文本直接发送到终端。<br>
键位映射名： <code>terminal::SendText</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: show character palette</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示特殊字符的字符面板。<br>
键位映射名： <code>terminal::ShowCharacterPalette</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal: toggle vi mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换终端中的 vi 模式。<br>
键位映射名： <code>terminal::ToggleViMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal panel: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换终端面板。<br>
键位映射名： <code>terminal_panel::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>terminal panel: toggle focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换终端面板的焦点。<br>
键位映射名： <code>terminal_panel::ToggleFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>text finder: fold</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>text_finder::Fold</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>text finder: to project search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>text_finder::ToProjectSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>text finder: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目搜索选择器。<br>
键位映射名： <code>text_finder::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>text finder: toggle fold all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>text_finder::ToggleFoldAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>text finder: unfold</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>text_finder::Unfold</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>theme: toggle mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名： <code>theme::ToggleMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>theme selector: reload</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从磁盘重新加载所有主题。<br>
键位映射名： <code>theme_selector::Reload</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>theme selector: toggle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换主题选择器界面。<br>
键位映射名： <code>theme_selector::Toggle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>toast: run action</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
运行与提示通知关联的操作。<br>
键位映射名： <code>toast::RunAction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>toolchain: add toolchain</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前项目添加新的工具链。<br>
键位映射名： <code>toolchain::AddToolchain</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>toolchain: select</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为当前项目选择工具链。<br>
键位映射名： <code>toolchain::Select</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: add watch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的变量添加到监视列表。<br>
键位映射名： <code>variable_list::AddWatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: collapse selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠选中的变量条目以隐藏其子级。<br>
键位映射名： <code>variable_list::CollapseSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: copy variable name</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把变量名复制到剪贴板。<br>
键位映射名： <code>variable_list::CopyVariableName</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: copy variable value</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把变量值复制到剪贴板。<br>
键位映射名： <code>variable_list::CopyVariableValue</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: edit variable</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
编辑选中变量的值。<br>
键位映射名： <code>variable_list::EditVariable</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: expand selected entry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
展开选中的变量条目以显示其子级。<br>
键位映射名： <code>variable_list::ExpandSelectedEntry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: go to memory</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳转到变量的内存位置。<br>
键位映射名： <code>variable_list::GoToMemory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>variable list: remove watch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从监视列表中移除选中的变量。<br>
键位映射名： <code>variable_list::RemoveWatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: angle brackets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对尖括号 `&lt;&gt;` 之内或周围的文本执行操作。<br>
键位映射名： <code>vim::AngleBrackets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: any brackets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中任意类型括号内的文本。<br>
键位映射名： <code>vim::AnyBrackets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: any pair</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中最近的一对任意类型
（括号、引号、反引号或竖线）包围符号内的文本，基于该语言的
括号查询，类似 Helix 的 `m` 文本对象。<br>
键位映射名： <code>vim::AnyPair</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: any quotes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中任意类型引号内的文本。<br>
键位映射名： <code>vim::AnyQuotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: argument</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个函数参数。<br>
键位映射名： <code>vim::Argument</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: argument required</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
表示该命令需要一个参数。<br>
键位映射名： <code>vim::ArgumentRequired</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: auto indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
根据语法自动调整缩进。<br>
键位映射名： <code>vim::AutoIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: back quotes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中反引号内的文本。<br>
键位映射名： <code>vim::BackQuotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: change case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中文本的大小写。<br>
键位映射名： <code>vim::ChangeCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: change list newer</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到更改列表中较新的位置。<br>
键位映射名： <code>vim::ChangeListNewer</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: change list older</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到更改列表中较旧的位置。<br>
键位映射名： <code>vim::ChangeListOlder</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: change to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标更改到行尾。<br>
键位映射名： <code>vim::ChangeToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: class</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个类定义。<br>
键位映射名： <code>vim::Class</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: clear exchange</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除交换寄存器。<br>
键位映射名： <code>vim::ClearExchange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: clear operators</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除任何待处理的操作符。<br>
键位映射名： <code>vim::ClearOperators</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: column left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左滚动一列。<br>
键位映射名： <code>vim::ColumnLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: column right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右滚动一列。<br>
键位映射名： <code>vim::ColumnRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个注释块。<br>
键位映射名： <code>vim::Comment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: convert to lower case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中文本转换为小写。<br>
键位映射名： <code>vim::ConvertToLowerCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: convert to rot13</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中文本应用 ROT13 密码。<br>
键位映射名： <code>vim::ConvertToRot13</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: convert to rot47</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对选中文本应用 ROT47 密码。<br>
键位映射名： <code>vim::ConvertToRot47</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: convert to upper case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把选中的文本转换为大写。<br>
键位映射名：<code>vim::ConvertToUpperCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: count command</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
执行带计数前缀的命令。<br>
键位映射名：<code>vim::CountCommand</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: curly brackets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对花括号 `{}` 内部或周围的文本进行操作。<br>
键位映射名：<code>vim::CurlyBrackets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: current line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前行。<br>
键位映射名：<code>vim::CurrentLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: decrement</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
减少光标下的数字，或切换布尔值。<br>
键位映射名：<code>vim::Decrement</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: delete left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除左侧的字符。<br>
键位映射名：<code>vim::DeleteLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: delete right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除右侧的字符。<br>
键位映射名：<code>vim::DeleteRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: delete to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从光标删除到行尾。<br>
键位映射名：<code>vim::DeleteToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: double quotes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中双引号内的文本。<br>
键位映射名：<code>vim::DoubleQuotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标下移指定行数。<br>
键位映射名：<code>vim::Down</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: end of document</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到文档末尾。<br>
键位映射名：<code>vim::EndOfDocument</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到当前行末尾。<br>
键位映射名：<code>vim::EndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: end of line downward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下移到某行的行尾。<br>
键位映射名：<code>vim::EndOfLineDownward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: end of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到段落末尾。<br>
键位映射名：<code>vim::EndOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: end repeat</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
结束重复录制。<br>
键位映射名：<code>vim::EndRepeat</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: enter</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
插入一个换行。<br>
键位映射名：<code>vim::Enter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: entire file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中整个文件。<br>
键位映射名：<code>vim::EntireFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: exchange</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
交换文本区域。<br>
键位映射名：<code>vim::Exchange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: find command</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
执行查找命令，在缓冲区中搜索模式。<br>
键位映射名：<code>vim::FindCommand</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: first non whitespace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到当前行第一个非空白字符。<br>
键位映射名：<code>vim::FirstNonWhitespace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to column</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到指定的列号。<br>
键位映射名：<code>vim::GoToColumn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to next reference</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到光标下符号的下一个引用。<br>
键位映射名：<code>vim::GoToNextReference</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to percentage</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到文件中某个百分比位置。<br>
键位映射名：<code>vim::GoToPercentage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to previous reference</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到光标下符号的上一个引用。<br>
键位映射名：<code>vim::GoToPreviousReference</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to previous tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到上一个标签页（支持计数）。<br>
键位映射名：<code>vim::GoToPreviousTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: go to tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到某个标签页（支持计数）。<br>
键位映射名：<code>vim::GoToTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: half page left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左滚动半页宽度。<br>
键位映射名：<code>vim::HalfPageLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: half page right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右滚动半页宽度。<br>
键位映射名：<code>vim::HalfPageRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix append</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在选区末尾追加。<br>
键位映射名：<code>vim::HelixAppend</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix collapse selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
折叠当前选区<br>
键位映射名：<code>vim::HelixCollapseSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按 Helix 风格的行为删除。<br>
键位映射名：<code>vim::HelixDelete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix duplicate above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制上方的所有选区。<br>
键位映射名：<code>vim::HelixDuplicateAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix duplicate below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制下方的所有选区。<br>
键位映射名：<code>vim::HelixDuplicateBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix goto last modification</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到最近一次修改的位置。<br>
键位映射名：<code>vim::HelixGotoLastModification</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix goto line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跳到计数指定的行。<br>
键位映射名：<code>vim::HelixGotoLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix insert</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在选区开头插入。<br>
键位映射名：<code>vim::HelixInsert</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix insert end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前 Helix 光标所在行的行尾插入。<br>
键位映射名：<code>vim::HelixInsertEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix jump to word</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活 Helix 风格的单词跳转标签。<br>
键位映射名：<code>vim::HelixJumpToWord</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix keep newest selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
只保留最后创建的那一个选区，移除其余所有选区。
`Newest` 最终可能变成 `Primary`。<br>
键位映射名：<code>vim::HelixKeepNewestSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix paste</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从指定寄存器把文本粘贴到光标位置。<br>
键位映射名：<code>vim::HelixPaste</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix replace with yanked</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用默认寄存器（`R`）的内容替换选区。<br>
键位映射名：<code>vim::HelixReplaceWithYanked</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix select line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中整行或多行，向下扩展。<br>
键位映射名：<code>vim::HelixSelectLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前搜索查询的下一个匹配。<br>
键位映射名：<code>vim::HelixSelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前搜索查询的上一个匹配。<br>
键位映射名：<code>vim::HelixSelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix select regex</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前选区内选中给定模式的所有匹配。<br>
键位映射名：<code>vim::HelixSelectRegex</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix substitute</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除选区并进入编辑模式。<br>
键位映射名：<code>vim::HelixSubstitute</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix substitute no yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除选区并进入编辑模式，且不把选区存入寄存器。<br>
键位映射名：<code>vim::HelixSubstituteNoYank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix trim selections</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
去掉每个选区开头和结尾的空白。
原本为空的选区（光标）会在去除空白之前被丢弃。<br>
键位映射名：<code>vim::HelixTrimSelections</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: helix yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制当前选区；如果没有选区则复制字符。<br>
键位映射名：<code>vim::HelixYank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: increment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
增加光标下的数字，或切换布尔值。<br>
键位映射名：<code>vim::Increment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
增加选中行的缩进。<br>
键位映射名：<code>vim::Indent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: indent obj</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中同一缩进层级的文本。<br>
键位映射名：<code>vim::IndentObj</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert after</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标之后插入文本。<br>
键位映射名：<code>vim::InsertAfter</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert at previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在上一个插入位置插入。<br>
键位映射名：<code>vim::InsertAtPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert before</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在光标之前插入文本。<br>
键位映射名：<code>vim::InsertBefore</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert empty line above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在上方插入一个空行，且不进入插入模式。<br>
键位映射名：<code>vim::InsertEmptyLineAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert empty line below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在下方插入一个空行，且不进入插入模式。<br>
键位映射名：<code>vim::InsertEmptyLineBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在行尾插入。<br>
键位映射名：<code>vim::InsertEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert first non whitespace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在第一个非空白字符处插入。<br>
键位映射名：<code>vim::InsertFirstNonWhitespace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert from above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把上一行的下一个字符插入当前行。<br>
键位映射名：<code>vim::InsertFromAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert from below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把下一行的下一个字符插入当前行。<br>
键位映射名：<code>vim::InsertFromBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert line above</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行上方插入一个新行。<br>
键位映射名：<code>vim::InsertLineAbove</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: insert line below</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前行下方插入一个新行。<br>
键位映射名：<code>vim::InsertLineBelow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: join lines</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前行与下一行合并。<br>
键位映射名：<code>vim::JoinLines</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: join lines no whitespace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
合并行时不添加空白。<br>
键位映射名：<code>vim::JoinLinesNoWhitespace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标左移一个字符。<br>
键位映射名：<code>vim::Left</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: line down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动一行。<br>
键位映射名：<code>vim::LineDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: line up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动一行。<br>
键位映射名：<code>vim::LineUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: literal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::Literal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: matching</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到匹配的括号或分隔符。<br>
键位映射名：<code>vim::Matching</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: maximize pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
最大化当前窗格。<br>
键位映射名：<code>vim::MaximizePane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: menu select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中（count）下一个菜单项<br>
键位映射名：<code>vim::MenuSelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: menu select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中（count）上一个菜单项<br>
键位映射名：<code>vim::MenuSelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: method</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个方法或函数。<br>
键位映射名：<code>vim::Method</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: middle of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到当前行的中间。<br>
键位映射名：<code>vim::MiddleOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: mini brackets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中最近的括号内的文本。<br>
键位映射名：<code>vim::MiniBrackets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: mini quotes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中最近的引号（单引号或双引号）内的文本。<br>
键位映射名：<code>vim::MiniQuotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: move to next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个搜索匹配。<br>
键位映射名：<code>vim::MoveToNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: move to next match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个搜索匹配。<br>
键位映射名：<code>vim::MoveToNextMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: move to previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个搜索匹配。<br>
键位映射名：<code>vim::MoveToPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: move to previous match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个搜索匹配。<br>
键位映射名：<code>vim::MoveToPreviousMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个注释。<br>
键位映射名：<code>vim::NextComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next greater indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一条缩进更深的行。<br>
键位映射名：<code>vim::NextGreaterIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next lesser indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一条缩进更浅的行。<br>
键位映射名：<code>vim::NextLesserIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next line start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一行行首。<br>
键位映射名：<code>vim::NextLineStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next method end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个方法的末尾。<br>
键位映射名：<code>vim::NextMethodEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next method start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个方法的开头。<br>
键位映射名：<code>vim::NextMethodStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next same indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一条缩进相同的行。<br>
键位映射名：<code>vim::NextSameIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next section end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个分节的末尾。<br>
键位映射名：<code>vim::NextSectionEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next section start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个分节的开头。<br>
键位映射名：<code>vim::NextSectionStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next subword end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个子词的末尾。<br>
键位映射名：<code>vim::NextSubwordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next subword start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个子词的开头。<br>
键位映射名：<code>vim::NextSubwordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next word end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个单词的末尾。<br>
键位映射名：<code>vim::NextWordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: next word start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个单词的开头。<br>
键位映射名：<code>vim::NextWordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: normal before</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到普通模式，并把光标置于当前字符之前。<br>
键位映射名：<code>vim::NormalBefore</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: number</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
该数字用于管理 vim 的计数。输入一个数字
会把当前值乘以 10 再加上该数字。<br>
键位映射名：<code>vim::Number</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: open default keymap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开默认键位映射文件。<br>
键位映射名：<code>vim::OpenDefaultKeymap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: other end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移到选区的另一端。<br>
键位映射名：<code>vim::OtherEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: other end row aware</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标移到选区的另一端（按行感知）。<br>
键位映射名：<code>vim::OtherEndRowAware</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: outdent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
减少选中行的缩进。<br>
键位映射名：<code>vim::Outdent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: page down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动一页。<br>
键位映射名：<code>vim::PageDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: page up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动一页。<br>
键位映射名：<code>vim::PageUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个段落文本对象。<br>
键位映射名：<code>vim::Paragraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: parentheses</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对圆括号 `()` 内部或周围的文本进行操作。<br>
键位映射名：<code>vim::Parentheses</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: paste</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从指定寄存器把文本粘贴到光标位置。<br>
键位映射名：<code>vim::Paste</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous comment</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个注释。<br>
键位映射名：<code>vim::PreviousComment</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous greater indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一条缩进更深的行。<br>
键位映射名：<code>vim::PreviousGreaterIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous lesser indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一条缩进更浅的行。<br>
键位映射名：<code>vim::PreviousLesserIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous line start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一行行首。<br>
键位映射名：<code>vim::PreviousLineStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous method end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个方法的末尾。<br>
键位映射名：<code>vim::PreviousMethodEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous method start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个方法的开头。<br>
键位映射名：<code>vim::PreviousMethodStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous same indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一条缩进相同的行。<br>
键位映射名：<code>vim::PreviousSameIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous section end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个分节的末尾。<br>
键位映射名：<code>vim::PreviousSectionEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous section start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个分节的开头。<br>
键位映射名：<code>vim::PreviousSectionStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous subword end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个子词的末尾。<br>
键位映射名：<code>vim::PreviousSubwordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous subword start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个子词的开头。<br>
键位映射名：<code>vim::PreviousSubwordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous word end</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个单词的末尾。<br>
键位映射名：<code>vim::PreviousWordEnd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: previous word start</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个单词的开头。<br>
键位映射名：<code>vim::PreviousWordStart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push add surrounds</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushAddSurrounds</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push auto indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始自动缩进操作。<br>
键位映射名：<code>vim::PushAutoIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push change</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始更改操作。<br>
键位映射名：<code>vim::PushChange</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push change surrounds</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushChangeSurrounds</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始删除操作。<br>
键位映射名：<code>vim::PushDelete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push delete surrounds</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除外围字符。<br>
键位映射名：<code>vim::PushDeleteSurrounds</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push digraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushDigraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push find backward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushFindBackward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push find forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushFindForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push forced motion</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始强制移动。<br>
键位映射名：<code>vim::PushForcedMotion</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始匹配操作。<br>
键位映射名：<code>vim::PushHelixMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个对象。<br>
键位映射名：<code>vim::PushHelixNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中上一个对象。<br>
键位映射名：<code>vim::PushHelixPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix surround add</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Helix 模式下添加外围字符。<br>
键位映射名：<code>vim::PushHelixSurroundAdd</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix surround delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Helix 模式下删除外围字符。<br>
键位映射名：<code>vim::PushHelixSurroundDelete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push helix surround replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 Helix 模式下替换外围字符。<br>
键位映射名：<code>vim::PushHelixSurroundReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push indent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始缩进操作。<br>
键位映射名：<code>vim::PushIndent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push jump</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushJump</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push literal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushLiteral</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push lowercase</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
转换为小写。<br>
键位映射名：<code>vim::PushLowercase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push mark</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在当前位置设置标记。<br>
键位映射名：<code>vim::PushMark</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push object</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushObject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push opposite case</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换大小写。<br>
键位映射名：<code>vim::PushOppositeCase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push outdent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始减少缩进操作。<br>
键位映射名：<code>vim::PushOutdent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push record register</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始录制到寄存器。<br>
键位映射名：<code>vim::PushRecordRegister</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push register</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选择一个寄存器。<br>
键位映射名：<code>vim::PushRegister</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始替换操作。<br>
键位映射名：<code>vim::PushReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push replace with register</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用寄存器内容替换。<br>
键位映射名：<code>vim::PushReplaceWithRegister</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push replay register</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
回放寄存器。<br>
键位映射名：<code>vim::PushReplayRegister</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push rewrap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始重新折行操作。<br>
键位映射名：<code>vim::PushRewrap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push rot13</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
应用 ROT13 编码。<br>
键位映射名：<code>vim::PushRot13</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push rot47</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
应用 ROT47 编码。<br>
键位映射名：<code>vim::PushRot47</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push shell command</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始 shell 命令操作。<br>
键位映射名：<code>vim::PushShellCommand</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push sneak</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushSneak</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push sneak backward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>vim::PushSneakBackward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push toggle block comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换块注释。<br>
键位映射名：<code>vim::PushToggleBlockComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push toggle comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换注释。<br>
键位映射名：<code>vim::PushToggleComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push uppercase</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
转换为大写。<br>
键位映射名：<code>vim::PushUppercase</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: push yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开始复制（yank）操作。<br>
键位映射名：<code>vim::PushYank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: quotes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中单引号内的文本。<br>
键位映射名：<code>vim::Quotes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: redo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重做上一次被撤销的改动。<br>
键位映射名：<code>vim::Redo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: repeat</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重复上一次改动。<br>
键位映射名：<code>vim::Repeat</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: repeat find</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重复上一次字符查找。<br>
键位映射名：<code>vim::RepeatFind</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: repeat find reversed</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
反向重复上一次字符查找。<br>
键位映射名：<code>vim::RepeatFindReversed</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: replay last recording</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
回放上一次录制的宏。<br>
键位映射名：<code>vim::ReplayLastRecording</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: reset pane sizes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有窗格大小重置为默认值。<br>
键位映射名：<code>vim::ResetPaneSizes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: resize pane down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下调整窗格大小。<br>
键位映射名：<code>vim::ResizePaneDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: resize pane left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向左调整窗格大小。<br>
键位映射名：<code>vim::ResizePaneLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: resize pane right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向右调整窗格大小。<br>
键位映射名：<code>vim::ResizePaneRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: resize pane up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上调整窗格大小。<br>
键位映射名：<code>vim::ResizePaneUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: restore visual selection</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
恢复上一个可视选区。<br>
键位映射名：<code>vim::RestoreVisualSelection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: rewrap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新折行选中的文本以适配行宽。<br>
键位映射名：<code>vim::Rewrap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标右移一个字符。<br>
键位映射名：<code>vim::Right</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: scroll down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下滚动半页。<br>
键位映射名：<code>vim::ScrollDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: scroll up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向上滚动半页。<br>
键位映射名：<code>vim::ScrollUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以指定的参数发起搜索操作。<br>
键位映射名：<code>vim::Search</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: search submit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
提交当前搜索查询。<br>
键位映射名：<code>vim::SearchSubmit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: search under cursor</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
搜索光标下的单词且不移动光标。<br>
键位映射名：<code>vim::SearchUnderCursor</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: search under cursor previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
搜索光标下的单词且不移动光标（向后）。<br>
键位映射名：<code>vim::SearchUnderCursorPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select larger syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个更大的语法节点。<br>
键位映射名：<code>vim::SelectLargerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select next</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选区的下一个出现位置。<br>
键位映射名：<code>vim::SelectNext</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select next match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选区的下一个匹配。<br>
键位映射名：<code>vim::SelectNextMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select next syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个同级语法节点。<br>
键位映射名：<code>vim::SelectNextSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select previous</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选区的上一个出现位置。<br>
键位映射名：<code>vim::SelectPrevious</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select previous match</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中当前选区的上一个匹配。<br>
键位映射名：<code>vim::SelectPreviousMatch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select previous syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中上一个同级语法节点。<br>
键位映射名：<code>vim::SelectPreviousSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: select smaller syntax node</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中下一个更小的语法节点。<br>
键位映射名：<code>vim::SelectSmallerSyntaxNode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: sentence</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个句子文本对象。<br>
键位映射名：<code>vim::Sentence</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: sentence backward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到上一个句子的开头。<br>
键位映射名：<code>vim::SentenceBackward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: sentence forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到下一个句子的开头。<br>
键位映射名：<code>vim::SentenceForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: shell command</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
执行 shell 命令。<br>
键位映射名：<code>vim::ShellCommand</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: show location</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示当前在文件中的位置。<br>
键位映射名：<code>vim::ShowLocation</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: square brackets</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对方括号 `[]` 内部或周围的文本进行操作。<br>
键位映射名：<code>vim::SquareBrackets</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: start of document</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到文档开头。<br>
键位映射名：<code>vim::StartOfDocument</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: start of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到当前行行首。<br>
键位映射名：<code>vim::StartOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: start of line downward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向下移到某行的行首。<br>
键位映射名：<code>vim::StartOfLineDownward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: start of paragraph</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到段落开头。<br>
键位映射名：<code>vim::StartOfParagraph</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: substitute</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
替换当前选区中的字符。<br>
键位映射名：<code>vim::Substitute</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: substitute line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
替换整行。<br>
键位映射名：<code>vim::SubstituteLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: subword</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个子词文本对象。<br>
键位映射名：<code>vim::Subword</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to helix normal mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到 Helix 风格的普通模式。<br>
键位映射名：<code>vim::SwitchToHelixNormalMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to insert mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到插入模式。<br>
键位映射名：<code>vim::SwitchToInsertMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to normal mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到普通模式。<br>
键位映射名：<code>vim::SwitchToNormalMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to replace mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到替换模式。<br>
键位映射名：<code>vim::SwitchToReplaceMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to visual block mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到可视块模式。<br>
键位映射名：<code>vim::SwitchToVisualBlockMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to visual line mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到可视行模式。<br>
键位映射名：<code>vim::SwitchToVisualLineMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: switch to visual mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到可视模式。<br>
键位映射名：<code>vim::SwitchToVisualMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
插入一个制表字符。<br>
键位映射名：<code>vim::Tab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: tag</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个 HTML/XML 标签。<br>
键位映射名：<code>vim::Tag</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: temporary normal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
临时切换到普通模式执行一条命令。<br>
键位映射名：<code>vim::TemporaryNormal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle block comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中行的块注释。<br>
键位映射名：<code>vim::ToggleBlockComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle comments</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中行的注释。<br>
键位映射名：<code>vim::ToggleComments</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle marks view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换标记视图。<br>
键位映射名：<code>vim::ToggleMarksView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle project panel focus</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除计数或切换项目面板焦点<br>
键位映射名：<code>vim::ToggleProjectPanelFocus</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle record</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换宏录制。<br>
键位映射名：<code>vim::ToggleRecord</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle registers view</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换寄存器视图。<br>
键位映射名：<code>vim::ToggleRegistersView</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换替换模式。<br>
键位映射名：<code>vim::ToggleReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle visual</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换可视模式。<br>
键位映射名：<code>vim::ToggleVisual</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle visual block</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换可视块模式。<br>
键位映射名：<code>vim::ToggleVisualBlock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: toggle visual line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换可视行模式。<br>
键位映射名：<code>vim::ToggleVisualLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: undo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次改动。<br>
键位映射名：<code>vim::Undo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: undo last line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销最近修改过的那一行的所有改动。<br>
键位映射名：<code>vim::UndoLastLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: undo replace</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
撤销上一次替换。<br>
键位映射名：<code>vim::UndoReplace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: unmatched backward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查找上一个未匹配的括号或分隔符。<br>
键位映射名：<code>vim::UnmatchedBackward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: unmatched forward</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查找下一个未匹配的括号或分隔符。<br>
键位映射名：<code>vim::UnmatchedForward</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标上移指定行数。<br>
键位映射名：<code>vim::Up</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: vertical bars</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中竖线（管道符）内的文本。<br>
键位映射名：<code>vim::VerticalBars</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual command</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在可视模式下执行命令。<br>
键位映射名：<code>vim::VisualCommand</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual delete</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除可视选区。<br>
键位映射名：<code>vim::VisualDelete</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual delete line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除可视选区中的整行。<br>
键位映射名：<code>vim::VisualDeleteLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual insert end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在可视选区的每一行行尾插入。<br>
键位映射名：<code>vim::VisualInsertEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual insert first non white space</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在每一行的第一个非空白字符处插入。<br>
键位映射名：<code>vim::VisualInsertFirstNonWhiteSpace</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制（yank）可视选区。<br>
键位映射名：<code>vim::VisualYank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: visual yank line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制可视选区中的整行。<br>
键位映射名：<code>vim::VisualYankLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: window bottom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到窗口底部。<br>
键位映射名：<code>vim::WindowBottom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: window middle</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到窗口中间。<br>
键位映射名：<code>vim::WindowMiddle</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: window top</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
移到窗口顶部。<br>
键位映射名：<code>vim::WindowTop</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: word</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
选中一个单词文本对象。<br>
键位映射名：<code>vim::Word</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: wrapping left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标左移一个字符，并折返到上一行。<br>
键位映射名：<code>vim::WrappingLeft</code><br>
弃用别名：<code>vim::Backspace</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: wrapping right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把光标右移一个字符，并折返到下一行。<br>
键位映射名：<code>vim::WrappingRight</code><br>
弃用别名：<code>vim::Space</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: yank</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制（yank）选中的文本。<br>
键位映射名：<code>vim::Yank</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: yank line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制整行。<br>
键位映射名：<code>vim::YankLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>vim: yank to end of line</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
复制从光标到行尾的内容。<br>
键位映射名：<code>vim::YankToEndOfLine</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>welcome: open recent project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>welcome::OpenRecentProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>which key: show pending bindings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示可以完成待定按键序列的绑定。必须绑定到
单个按键。<br>
键位映射名：<code>which_key::ShowPendingBindings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>window: merge all windows</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>window::MergeAllWindows</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>window: move tab to new window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>window::MoveTabToNewWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>window: show next window tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>window::ShowNextWindowTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>window: show previous window tab</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>window::ShowPreviousWindowTab</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate last pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活工作区中的最后一个窗格。<br>
键位映射名：<code>workspace::ActivateLastPane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate next pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活工作区中的下一个窗格。<br>
键位映射名：<code>workspace::ActivateNextPane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate next window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到下一个窗口。<br>
键位映射名：<code>workspace::ActivateNextWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按索引激活指定的窗格。<br>
键位映射名：<code>workspace::ActivatePane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate pane down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活下方的窗格。<br>
键位映射名：<code>workspace::ActivatePaneDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate pane left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活左侧的窗格。<br>
键位映射名：<code>workspace::ActivatePaneLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate pane right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活右侧的窗格。<br>
键位映射名：<code>workspace::ActivatePaneRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate pane up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活上方的窗格。<br>
键位映射名：<code>workspace::ActivatePaneUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate previous pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
激活工作区中的上一个窗格。<br>
键位映射名：<code>workspace::ActivatePreviousPane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: activate previous window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到上一个窗口。<br>
键位映射名：<code>workspace::ActivatePreviousWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: add folder to project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向当前项目添加文件夹。<br>
键位映射名：<code>workspace::AddFolderToProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: clear all notifications</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除所有通知。<br>
键位映射名：<code>workspace::ClearAllNotifications</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: clear bookmarks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除项目中的所有书签。<br>
键位映射名：<code>workspace::ClearBookmarks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: clear navigation history</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除所有导航历史，包括前进/后退导航、最近打开的文件和最近关闭的标签页。**此操作不可撤销**。<br>
键位映射名：<code>workspace::ClearNavigationHistory</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: clear trusted worktrees</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
清除所有受信任的工作树，下次打开时把它们置为受限模式。
对已经打开的项目需要重启才能生效。
同时会忘记哪些工作树曾被选择保持在受限模式。<br>
键位映射名：<code>workspace::ClearTrustedWorktrees</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close active dock</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭活动停靠区。<br>
键位映射名：<code>workspace::CloseActiveDock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close all docks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭所有停靠区。<br>
键位映射名：<code>workspace::CloseAllDocks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close all items and panes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭工作区中的所有条目和窗格。<br>
键位映射名：<code>workspace::CloseAllItemsAndPanes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close inactive tabs and panes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭工作区中所有未活动的标签页和窗格。<br>
键位映射名：<code>workspace::CloseInactiveTabsAndPanes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close item in all panes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭所有窗格中的活动条目。<br>
键位映射名：<code>workspace::CloseItemInAllPanes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close project</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭当前项目。<br>
键位映射名：<code>workspace::CloseProject</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: close window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭当前窗口。<br>
键位映射名：<code>workspace::CloseWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: copy path</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>workspace::CopyPath</code><br>
弃用别名：<code>editor::CopyPath</code>, <code>outline_panel::CopyPath</code>, <code>project_panel::CopyPath</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: copy relative path</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>workspace::CopyRelativePath</code><br>
弃用别名：<code>editor::CopyRelativePath</code>, <code>outline_panel::CopyRelativePath</code>, <code>project_panel::CopyRelativePath</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: decrease active dock size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按指定像素数缩小当前聚焦的停靠区。<br>
键位映射名：<code>workspace::DecreaseActiveDockSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: decrease open docks size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按指定像素数统一缩小所有当前可见的停靠区。<br>
键位映射名：<code>workspace::DecreaseOpenDocksSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: feedback</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开反馈对话框。<br>
键位映射名：<code>workspace::Feedback</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: focus center pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到工作区的中央窗格。<br>
键位映射名：<code>workspace::FocusCenterPane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: focus next part</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到窗口的下一个主要区域（编辑器、打开的
面板、状态栏），循环并回绕。旨在作为一种
便于发现、对屏幕阅读器友好的窗口导航方式。<br>
键位映射名：<code>workspace::FocusNextPart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: focus previous part</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把焦点移到窗口的上一个主要区域。参见
[`FocusNextPart`]。<br>
键位映射名：<code>workspace::FocusPreviousPart</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: follow next collaborator</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
跟随会话中的下一位协作者。<br>
键位映射名：<code>workspace::FollowNextCollaborator</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: format and save</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
格式化并保存当前文件，无论 format_on_save 设置如何。<br>
键位映射名：<code>workspace::FormatAndSave</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: increase active dock size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按指定像素数增大当前聚焦的停靠区。<br>
键位映射名：<code>workspace::IncreaseActiveDockSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: increase open docks size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按指定像素数统一增大所有当前可见的停靠区。<br>
键位映射名：<code>workspace::IncreaseOpenDocksSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move focused panel to next position</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把聚焦的面板移到下一个位置。<br>
键位映射名：<code>workspace::MoveFocusedPanelToNextPosition</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move item to pane</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
按索引把条目移动到指定窗格。<br>
键位映射名：<code>workspace::MoveItemToPane</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move item to pane in direction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把条目移动到指定方向的窗格。<br>
键位映射名：<code>workspace::MoveItemToPaneInDirection</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move pane down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格移动到最底部。<br>
键位映射名：<code>workspace::MovePaneDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move pane left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格移动到最左侧。<br>
键位映射名：<code>workspace::MovePaneLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move pane right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格移动到最右侧。<br>
键位映射名：<code>workspace::MovePaneRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: move pane up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格移动到最顶部。<br>
键位映射名：<code>workspace::MovePaneUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new center terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在中央打开一个新终端。<br>
键位映射名：<code>workspace::NewCenterTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
新建文件。<br>
键位映射名：<code>workspace::NewFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new file split</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在所需方向的拆分中新建文件。<br>
键位映射名：<code>workspace::NewFileSplit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new file split horizontal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在水平拆分中新建文件。<br>
键位映射名：<code>workspace::NewFileSplitHorizontal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new file split vertical</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在垂直拆分中新建文件。<br>
键位映射名：<code>workspace::NewFileSplitVertical</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new search</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开新的搜索。<br>
键位映射名：<code>workspace::NewSearch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开新终端。<br>
键位映射名：<code>workspace::NewTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: new window</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开新窗口。<br>
键位映射名：<code>workspace::NewWindow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开文件或目录。<br>
键位映射名：<code>workspace::Open</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open component preview</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开组件预览。<br>
键位映射名：<code>workspace::OpenComponentPreview</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open files</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开多个文件。<br>
键位映射名：<code>workspace::OpenFiles</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open in terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在终端中打开当前位置。<br>
键位映射名：<code>workspace::OpenInTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open terminal</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在指定的工作目录中打开新终端。<br>
键位映射名：<code>workspace::OpenTerminal</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: open with system</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用系统默认应用打开选中的文件。<br>
键位映射名：<code>workspace::OpenWithSystem</code><br>
弃用别名：<code>project_panel::OpenWithSystem</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: reload</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新加载应用<br>
键位映射名：<code>workspace::Reload</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: reopen last picker</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新打开当前窗口中最近被关闭的选择器。<br>
键位映射名：<code>workspace::ReopenLastPicker</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: reset active dock size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把活动停靠区重置为默认大小。<br>
键位映射名：<code>workspace::ResetActiveDockSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: reset open docks size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有打开的停靠区重置为默认大小。<br>
键位映射名：<code>workspace::ResetOpenDocksSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: reset pane sizes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把中央组中的所有窗格重置为相同大小，保持拆分布局。<br>
键位映射名：<code>workspace::ResetPaneSizes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: restore banner</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
恢复横幅。<br>
键位映射名：<code>workspace::RestoreBanner</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: save</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用指定选项保存当前文件。<br>
键位映射名：<code>workspace::Save</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: save all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
保存工作区中所有打开的文件。<br>
键位映射名：<code>workspace::SaveAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: save as</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
以新名称保存当前文件。<br>
键位映射名：<code>workspace::SaveAs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: save without format</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
不格式化直接保存。<br>
键位映射名：<code>workspace::SaveWithoutFormat</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: send keystrokes</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
向活动元素发送一串按键。<br>
键位映射名：<code>workspace::SendKeystrokes</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: shutdown debug adapters</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
关闭所有调试适配器。<br>
键位映射名：<code>workspace::ShutdownDebugAdapters</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: suppress notification</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
抑制当前通知。<br>
键位映射名：<code>workspace::SuppressNotification</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: swap pane adjacent</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>workspace::SwapPaneAdjacent</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: swap pane down</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格与其下方的窗格交换。<br>
键位映射名：<code>workspace::SwapPaneDown</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: swap pane left</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格与其左侧的窗格交换。<br>
键位映射名：<code>workspace::SwapPaneLeft</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: swap pane right</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格与其右侧的窗格交换。<br>
键位映射名：<code>workspace::SwapPaneRight</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: swap pane up</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把当前窗格与其上方的窗格交换。<br>
键位映射名：<code>workspace::SwapPaneUp</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle all docks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换所有停靠区。<br>
键位映射名：<code>workspace::ToggleAllDocks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle bottom dock</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换底部停靠区。<br>
键位映射名：<code>workspace::ToggleBottomDock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle centered layout</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换居中布局模式。<br>
键位映射名：<code>workspace::ToggleCenteredLayout</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle edit prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
为所有文件全局切换编辑预测功能。<br>
键位映射名：<code>workspace::ToggleEditPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle editor zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换在中央区域内最大化活动编辑器窗格，
隐藏其他拆分窗格但不影响停靠区/面板。<br>
键位映射名：<code>workspace::ToggleEditorZoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle expand item</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换选中条目的展开状态。<br>
键位映射名：<code>workspace::ToggleExpandItem</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle helix mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开启或关闭 Helix 模式。<br>
键位映射名：<code>workspace::ToggleHelixMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle left dock</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换左侧停靠区。<br>
键位映射名：<code>workspace::ToggleLeftDock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle read only file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换活动条目的只读模式（如果该条目支持）。<br>
键位映射名：<code>workspace::ToggleReadOnlyFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle right dock</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换右侧停靠区。<br>
键位映射名：<code>workspace::ToggleRightDock</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle vim mode</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
开启或关闭 Vim 模式。<br>
键位映射名：<code>workspace::ToggleVimMode</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle worktree security</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
如果有任何工作树处于受限模式，显示一个带可选操作的模态框。
如果该模态框已经显示，则在不信任任何工作树的情况下关闭它。<br>
键位映射名：<code>workspace::ToggleWorktreeSecurity</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: toggle zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换活动窗格的缩放。<br>
键位映射名：<code>workspace::ToggleZoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: unfollow</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
停止跟随协作者。<br>
键位映射名：<code>workspace::Unfollow</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: use agentic layout</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到智能体式面板布局。<br>
键位映射名：<code>workspace::UseAgenticLayout</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: use classic layout</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换到经典的、以编辑器为中心的面板布局。<br>
键位映射名：<code>workspace::UseClassicLayout</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: zoom in</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
放大活动窗格。<br>
键位映射名：<code>workspace::ZoomIn</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>workspace: zoom out</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
缩小活动窗格。<br>
键位映射名：<code>workspace::ZoomOut</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>worktree picker: delete worktree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
删除选中的 git 工作树。<br>
键位映射名：<code>worktree_picker::DeleteWorktree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>worktree picker: force delete worktree</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
强制删除选中的 git 工作树。<br>
键位映射名：<code>worktree_picker::ForceDeleteWorktree</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: about</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示关于 Zed 的信息。<br>
键位映射名：<code>zed::About</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: acp registry</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 ACP 注册表。<br>
键位映射名：<code>zed::AcpRegistry</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: copy installed extensions into clipboard</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把已安装的扩展复制到剪贴板，用于提交 bug 报告。<br>
键位映射名：<code>zed::CopyInstalledExtensionsIntoClipboard</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: copy system specs into clipboard</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把系统规格复制到剪贴板，用于提交 bug 报告。<br>
键位映射名：<code>zed::CopySystemSpecsIntoClipboard</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: decrease buffer font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
减小编辑器缓冲区的字号。<br>
键位映射名：<code>zed::DecreaseBufferFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: decrease ui font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
减小界面的字号。<br>
键位映射名：<code>zed::DecreaseUiFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: extensions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开扩展管理界面。<br>
键位映射名：<code>zed::Extensions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: get merch</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Zed 周边商店。<br>
键位映射名：<code>zed::GetMerch</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: hide</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
隐藏应用窗口。<br>
键位映射名：<code>zed::Hide</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: hide others</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
隐藏所有其他应用窗口。<br>
键位映射名：<code>zed::HideOthers</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: import cursor settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从 Cursor 编辑器导入设置。<br>
键位映射名：<code>zed::ImportCursorSettings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: import vs code settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从 Visual Studio Code 导入设置。<br>
键位映射名：<code>zed::ImportVsCodeSettings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: increase buffer font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
增大编辑器缓冲区的字号。<br>
键位映射名：<code>zed::IncreaseBufferFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: increase ui font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
增大界面的字号。<br>
键位映射名：<code>zed::IncreaseUiFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: install dev extension</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
从本地目录安装扩展以便开发。<br>
键位映射名：<code>zed::InstallDevExtension</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: minimize</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
最小化当前窗口。<br>
键位映射名：<code>zed::Minimize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: no action</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
具有特殊处理方式的操作：如果它是优先级最高的匹配项，
就解绑与之关联的快捷键。<br>
键位映射名：<code>zed::NoAction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open account settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开账户设置。<br>
键位映射名：<code>zed::OpenAccountSettings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open browser</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
用系统默认浏览器打开 URL。<br>
键位映射名：<code>zed::OpenBrowser</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open debug tasks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开调试任务配置。<br>
键位映射名：<code>zed::OpenDebugTasks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open default keymap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开默认键位映射文件。<br>
键位映射名：<code>zed::OpenDefaultKeymap</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open default settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开默认设置文件。<br>
键位映射名：<code>zed::OpenDefaultSettings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open docs</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开文档网站。<br>
键位映射名：<code>zed::OpenDocs</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open keymap</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开键位映射编辑器。<br>
键位映射名：<code>zed::OpenKeymap</code><br>
弃用别名：<code>zed_actions::OpenKeymapEditor</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open keymap file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开用户键位映射文件。<br>
键位映射名：<code>zed::OpenKeymapFile</code><br>
弃用别名：<code>zed_actions::OpenKeymap</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open licenses</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
查看开源许可证。<br>
键位映射名：<code>zed::OpenLicenses</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open log</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Zed 日志文件。<br>
键位映射名：<code>zed::OpenLog</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open onboarding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开上手引导视图。<br>
键位映射名：<code>zed::OpenOnboarding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open performance profiler</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开性能分析器。<br>
键位映射名：<code>zed::OpenPerformanceProfiler</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open project settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目专用设置。<br>
键位映射名：<code>zed::OpenProjectSettings</code><br>
弃用别名：<code>zed_actions::OpenProjectSettings</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open project settings file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目专用设置文件。<br>
键位映射名：<code>zed::OpenProjectSettingsFile</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open project tasks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开项目任务配置。<br>
键位映射名：<code>zed::OpenProjectTasks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open server settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开服务器设置。<br>
键位映射名：<code>zed::OpenServerSettings</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open settings</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开设置编辑器。<br>
键位映射名：<code>zed::OpenSettings</code><br>
弃用别名：<code>zed_actions::OpenSettingsEditor</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open settings at</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在指定路径打开设置编辑器。<br>
键位映射名：<code>zed::OpenSettingsAt</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open settings file</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开设置 JSON 文件。<br>
键位映射名：<code>zed::OpenSettingsFile</code><br>
弃用别名：<code>zed_actions::OpenSettings</code>, 
</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open settings page</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
键位映射名：<code>zed::OpenSettingsPage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open status page</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Zed 状态页。<br>
键位映射名：<code>zed::OpenStatusPage</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open tasks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开任务面板。<br>
键位映射名：<code>zed::OpenTasks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open telemetry log</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开遥测日志。<br>
键位映射名：<code>zed::OpenTelemetryLog</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open worktree setup tasks</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开带工作树设置指导的项目任务配置。<br>
键位映射名：<code>zed::OpenWorktreeSetupTasks</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open zed repo</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在 GitHub 上打开 Zed 仓库。<br>
键位映射名：<code>zed::OpenZedRepo</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: open zed url</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在应用内打开 zed:// URL。<br>
键位映射名：<code>zed::OpenZedUrl</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: quit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
退出应用。<br>
键位映射名：<code>zed::Quit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: rebuild dev extension</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新构建已安装的开发扩展。<br>
键位映射名：<code>zed::RebuildDevExtension</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: reload extensions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
重新加载所有已安装的扩展。<br>
键位映射名：<code>zed::ReloadExtensions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: reset all zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把所有缩放级别（界面字号和缓冲区字号，包括智能体面板中的）重置为默认值。<br>
键位映射名：<code>zed::ResetAllZoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: reset buffer font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把缓冲区字号重置为默认值。<br>
键位映射名：<code>zed::ResetBufferFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: reset ui font size</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
把界面字号重置为默认值。<br>
键位映射名：<code>zed::ResetUiFontSize</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: reveal log in file manager</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
在系统文件管理器中显示 Zed 日志文件。<br>
键位映射名：<code>zed::RevealLogInFileManager</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: show all</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示所有隐藏的窗口。<br>
键位映射名：<code>zed::ShowAll</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: show default semantic token rules</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示默认的语义标记规则（只读）。<br>
键位映射名：<code>zed::ShowDefaultSemanticTokenRules</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: show update notification</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示用于测试的自动更新通知。<br>
键位映射名：<code>zed::ShowUpdateNotification</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: show welcome</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
显示 Zed 欢迎屏幕<br>
键位映射名：<code>zed::ShowWelcome</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: test crash</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
触发一次硬崩溃以进行调试。<br>
键位映射名：<code>zed::TestCrash</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: test panic</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
触发一次测试用 panic 以进行调试。<br>
键位映射名：<code>zed::TestPanic</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: toggle base keymap selector</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换基础键位映射选择器模态框。<br>
键位映射名：<code>zed::ToggleBaseKeymapSelector</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: toggle full screen</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
切换全屏模式。<br>
键位映射名：<code>zed::ToggleFullScreen</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: unbind</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
具有特殊处理方式的操作：当后面的绑定分派该命名操作时，
不论该操作属于什么上下文，都解绑这些相同按键的后续绑定。

在键位映射 JSON 中写作：

`["zed::Unbind", "editor::NewLine"]`<br>
键位映射名：<code>zed::Unbind</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed: zoom</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
缩放窗口。<br>
键位映射名：<code>zed::Zoom</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zed predict onboarding: open zed predict onboarding</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
打开 Zed Predict 上手引导模态框。<br>
键位映射名：<code>zed_predict_onboarding::OpenZedPredictOnboarding</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: focus predictions</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
聚焦补全列表。<br>
键位映射名：<code>zeta::FocusPredictions</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: next edit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到补全历史中的下一处编辑。<br>
键位映射名：<code>zeta::NextEdit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: preview prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
预览选中的补全。<br>
键位映射名：<code>zeta::PreviewPrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: previous edit</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
导航到补全历史中的上一处编辑。<br>
键位映射名：<code>zeta::PreviousEdit</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: thumbs down active prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对活动补全给出差评。<br>
键位映射名：<code>zeta::ThumbsDownActivePrediction</code><br>

</dd>
<dt style="margin-top: 1.5em; margin-bottom: 0.5em; font-weight: bold;"><code>zeta: thumbs up active prediction</code></dt>
<dd style="margin-left: 2em; margin-bottom: 1em;">
对活动补全给出好评。<br>
键位映射名：<code>zeta::ThumbsUpActivePrediction</code><br>

</dd>
</dl>
