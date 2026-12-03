---
source_url: https://omp.sh/docs/extension-authoring
source_hash: sha256:46535b5d6f36a3dd089d63774e7d73db1b94fa57bc679304779d85bf07b84dd6
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# 编写扩展

> 写一个 TypeScript 扩展，挂进会话、添加工具与命令、绘制自己的 UI，并作为插件分发。

扩展是在 omp 内部运行的 TypeScript 或 JavaScript 模块。一个模块可以对会话事件作出反应（钩子）、添加模型可调用的工具、添加斜杠命令，并绘制自定义 UI。

配置不够用时才写扩展。可复用的指令请写[技能](skills.md)。要暴露现有服务，接一个 [MCP 服务器](mcp.md)。扩展用于行为：阻止某条命令、添加需要你代码的工具，或在某个时刻改变会话的行为。

## 写第一个扩展

把下面内容存为 `~/.omp/agent/extensions/hello.ts`：

```ts
import type { ExtensionAPI } from "@oh-my-pi/pi-coding-agent";

export default function (pi: ExtensionAPI) {
	const z = pi.zod;

	// Hook: block a dangerous shell command before it runs.
	pi.on("tool_call", async event => {
		const command = event.input.command;
		if (event.toolName === "bash" && typeof command === "string" && command.includes("rm -rf")) {
			return { block: true, reason: "Blocked by extension policy" };
		}
	});

	// Tool: the model can call this.
	pi.registerTool({
		name: "word_count",
		label: "Word Count",
		description: "Count the words in a string",
		parameters: z.object({ text: z.string().describe("Text to count") }),
		async execute(_toolCallId, params) {
			const count = params.text.split(/\s+/).filter(Boolean).length;
			return { content: [{ type: "text", text: String(count) }], details: { count } };
		},
	});

	// Command: you can type /hello.
	pi.registerCommand("hello", {
		description: "Show a greeting",
		handler: async (args, ctx) => {
			ctx.ui.notify(`Hello, ${args.trim() || "world"}!`, "info");
		},
	});
}
```

重启 omp。输入 `/hello`，然后让 omp 数一句话里的单词数。

模块的默认导出是一个工厂。omp 用扩展 API 调用它一次，这里命名为 `pi`。工厂可以是 `async`。在工厂里注册一切，把实际工作留到处理器里做。

`@oh-my-pi/pi-coding-agent` 解析到正在运行的那份 omp。你不需要安装它。

## omp 从哪里加载扩展

| 来源 | 位置 |
|---|---|
| 你的用户文件夹 | `~/.omp/agent/extensions/` |
| 项目 | 你启动 omp 所在目录的 `.omp/extensions/` |
| 设置 | `config.yml` 里的 `extensions` 列表：文件或包文件夹 |
| 命令行 | `omp --extension ./my-ext.ts` 或 `-e ./my-ext.ts`，可重复 |
| 已安装插件 | 插件在其 `package.json` 里声明的条目 |

在扩展文件夹里，omp 加载每个 `.ts` 或 `.js` 文件，以及每个含 `index.ts`、`index.js` 或 `package.json` 清单的子文件夹。

开发期间，只加载一个文件而不加载其他：

```sh
omp --no-extensions -e ./my-ext.ts
```

`--no-extensions` 跳过所有已发现的扩展，但仍加载你传入的路径。想关闭一个扩展而不删除它，把它加到 `disabledExtensions`，或在 `/extensions` 里关闭：

```yaml
disabledExtensions:
  - extension-module:hello
```

冒号后的名字是去掉扩展名的文件名，或 `index.ts` 所在的文件夹名。

改动扩展代码后要重启 omp。

## 对事件作出反应

`pi.on(event, handler)` 注册一个钩子。处理器收到事件和一个上下文对象 `ctx`。有些事件允许处理器通过返回值改变发生的事。

| 事件 | 何时运行 | 处理器可以返回 |
|---|---|---|
| `session_start` | 会话打开。 | 无。 |
| `input` | 你提交提示词，在命令和模板展开之前。 | `{ text }` 或 `{ images }` 改写它，`{ handled: true }` 消费它。 |
| `before_agent_start` | 模型看到提示词之前。 | `{ systemPrompt }` 替换系统提示词，`{ message }` 添加一条消息。 |
| `context` | 每次请求之前。 | `{ messages }` 改变模型看到的内容。已保存的历史不受影响。 |
| `tool_call` | 工具运行之前。 | `{ block: true, reason }`、修订后的 `{ input }`，或 `{ additionalContext }`。 |
| `tool_result` | 工具运行之后。 | 替换的 `content`、`details` 或 `isError`，或 `{ additionalContext }`。 |
| `assistant_message` | 助手消息定稿。 | `{ content }`，含编辑过的文本块。 |
| `turn_start`、`turn_end` | 每个模型轮次前后。 | 无。 |
| `agent_start`、`agent_end` | 整次运行前后。 | 无。 |
| `session_stop` | 主会话即将结束其运行。 | `{ continue: true, additionalContext }` 或 `{ decision: "block", reason }` 让它继续工作。 |
| `session_before_compact` | 压缩之前。 | `{ cancel: true }` 或你自己的 `compaction` 结果。 |
| `session_before_switch`、`session_before_branch`、`session_before_tree` | 会话变更之前。 | `{ cancel: true }`。 |
| `session_before_shutdown` | 你尝试退出。 | `{ cancel: true }` 保持打开。 |
| `before_subagent_spawn` | 子代理启动之前。 | `{ model }` 改路由，`{ block: true, reason }` 拒绝。 |
| `session_shutdown` | 会话关闭。 | 无。在这里清理。 |

还有更多事件用于重试、压缩、计划审查、模式切换、MCP 通知和用户的 `!` 命令。`ExtensionEvent` 类型列出了全部。

### 重写工具结果

`tool_result` 处理器按加载顺序运行，每个都能看到前一个所做的修改：

```ts
pi.on("tool_result", async event => {
	if (event.toolName !== "bash" || event.isError) return;
	const content = event.content.map(part =>
		part.type === "text" ? { ...part, text: part.text.replaceAll(process.env.HOME ?? "", "~") } : part,
	);
	return { content };
});
```

### 添加固定指令

```ts
pi.on("before_agent_start", async event => {
	if (event.reason !== "prompt") return;
	return { systemPrompt: [...event.systemPrompt, "Always run the linter before you finish."] };
});
```

### 处理器规则

- 抛错或超时的 `tool_call` 处理器会阻止该工具。上限是 `extensionHandlers.toolCallTimeoutMs`，默认 30 秒。
- 其他处理器有 30 秒。`session_shutdown` 处理器有 2 秒。
- 你在我打开的对话框里花的时间不计入。
- 处理器可能对同一个提示词运行不止一次。不要假设副作用恰好发生一次。
- 扩展在子代理里也会加载。用 `ctx.agent.kind === "sub"` 只在子代理里生效，或用 `"main"` 跳过它们。

## 添加工具

`pi.registerTool` 添加一个模型可调用的工具。

```ts
pi.registerTool({
	name: "repo_stats",
	label: "Repo Stats",
	description: "Count tracked files that match a glob",
	approval: "read",
	parameters: pi.zod.object({
		glob: pi.zod.string().optional().describe("Glob, default **/*.ts"),
	}),
	async execute(_toolCallId, params, signal, onUpdate, ctx) {
		onUpdate?.({ content: [{ type: "text", text: "Scanning..." }], details: { count: 0 } });
		const result = await pi.exec("git", ["ls-files", params.glob ?? "**/*.ts"], { signal, cwd: ctx.cwd });
		if (result.code !== 0) throw new Error(result.stderr || "git ls-files failed");
		const count = result.stdout.split("\n").filter(Boolean).length;
		return { content: [{ type: "text", text: `Found ${count} files` }], details: { count } };
	},
});
```

| 字段 | 默认值 | 作用 |
|---|---|---|
| `name` | 必需 | 模型调用的名字。用 `snake_case`，必须唯一。 |
| `label` | 必需 | UI 里显示的名字。 |
| `description` | 必需 | 告诉模型何时使用该工具。 |
| `parameters` | 必需 | 输入 schema。用 `pi.zod` 构建。 |
| `execute` | 必需 | 运行该工具。参数：`toolCallId`、`params`、`signal`、`onUpdate`、`ctx`。 |
| `approval` | `exec` | [审批](approvals.md)层级：`read`、`write` 或 `exec`。 |
| `loadMode` | `discoverable` | `essential` 让该工具留在模型的顶层工具列表里。 |
| `hidden` | `false` | 除非在 `--tools` 或子代理的 `tools` 里点名，否则不提供该工具。 |
| `defaultInactive` | `false` | 注册工具但保持关闭，直到你调用 `pi.setActiveTools()`。 |
| `renderCall`、`renderResult` | 无 | 绘制调用和结果。见[绘制自定义 UI](#绘制自定义-ui)。 |

`execute` 的规则：

- 返回 `{ content, details }`。`content` 进入模型。`details` 是给你的渲染器和重建状态用的结构化数据。
- 抛错来报告失败。omp 会把错误变成失败的工具结果。
- 调用 `onUpdate` 流式发送部分结果。
- 把 `signal` 传给任何长时运行的东西，好让 `Esc` 取消它。
- 调用 `ctx.addAdditionalContext?.("...")` 在结果旁给模型一条指令。

要包装内置工具，注册同名工具并通过 `ctx.invokeTool` 调用原实现。

## 添加命令

```ts
pi.registerCommand("checkpoint", {
	description: "Start a fresh session after the current run",
	handler: async (args, ctx) => {
		await ctx.waitForIdle();
		if (await ctx.ui.confirm("New session?", "The current one stays in history.")) {
			await ctx.newSession();
		}
	},
});
```

`args` 是命令名之后输入的一切。命令处理器在 `ctx` 上还有额外的会话控制：`waitForIdle()`、`newSession()`、`switchSession()`、`branch()`、`navigateTree()` 和 `reload()`。

与内置命令同名的命令会被跳过。

你也可以注册键盘快捷键和命令行参数：

```ts
pi.registerShortcut("ctrl+alt+h", {
	description: "Say hello",
	handler: ctx => ctx.ui.notify("Hello", "info"),
});

pi.registerFlag("strict", { description: "Enable strict policy", type: "boolean", default: false });
// later, in a handler: pi.getFlag("strict")
```

omp 为自己保留了一些组合键，例如 `ctrl+c`、`escape` 和 `enter`。保留组合键上的快捷键永远不会被绑定。在处理器里调用 `pi.getShortcutConflict(chord)` 检查。

## 与用户对话

`ctx.ui` 在每个处理器里都可用：

| 方法 | 作用 |
|---|---|
| `notify(message, type)` | 显示一条通知。`type` 是 `info`、`warning` 或 `error`。 |
| `confirm(title, message)` | 询问是/否。解析为布尔值。 |
| `select(title, options)` | 挑一个选项。解析为其标签，或 `undefined`。 |
| `input(title, placeholder)` | 要求一行文本。 |
| `editor(...)` | 要求更长的文本。 |
| `setStatus(key, text)` | 在状态栏显示一条短状态。传 `undefined` 清除。 |
| `setWidget(key, content, options)` | 在提示词上方或下方显示几行。 |
| `setEditorText(text)` | 把文本放进提示词。 |
| `custom(factory, options)` | 显示你自己的视图并持有键盘焦点，直到它调用 `done`。 |

并非每种模式都有屏幕。`ctx.mode` 是 `tui`、`rpc`、`json` 或 `print`。`ctx.hasUI` 为 `false` 时，对话框返回默认值，其余什么也不做。在 RPC 模式里，对话框被转发给客户端，`custom` 不可用。对任何需要终端的东西加保护：

```ts
if (ctx.mode !== "tui") return;
```

## 发送消息与保持状态

从处理器里调用这些，而不是从工厂里。扩展仍在加载时它们会抛错。

| 调用 | 作用 |
|---|---|
| `pi.sendUserMessage(text, { deliverAs })` | 像用户输入那样提交一条提示词。 |
| `pi.sendMessage(message, options)` | 添加一条自定义消息。`{ triggerTurn: true }` 在 omp 闲置时开始一轮。 |
| `pi.appendEntry(customType, data)` | 把模型永远看不到的数据保存在会话里。 |
| `pi.exec(command, args, options)` | 运行一个程序。解析为 `stdout`、`stderr`、`code` 和 `killed`。 |
| `pi.setActiveTools(names)` | 改变哪些工具开着。 |
| `pi.setModel(...)`、`pi.setThinkingLevel(...)` | 改变模型或思考级别。 |

`deliverAs` 控制轮次运行时的时机：`steer` 投递进当前运行，`followUp` 等它结束，`nextTurn` 等下一轮。

要跨重启保持状态，用 `appendEntry` 保存，并在会话开始或切换分支时重建：

```ts
const KEY = "com.example.hello.state";

pi.on("session_start", async (_event, ctx) => {
	let latest: unknown;
	for (const entry of ctx.sessionManager.getBranch()) {
		if (entry.type === "custom" && entry.customType === KEY) latest = entry.data;
	}
	// restore from `latest`
});
```

`customType` 请用带包名限定的名称。模块级变量与子代理会话共享，所以把每会话状态放在工厂内部。

后台工作用 `ctx.setInterval` 和 `ctx.setTimeout`。它们捕获错误并在会话关闭时停止。普通 `setInterval` 回调里抛出的错误会让会话崩溃。

## 绘制自定义 UI

渲染器决定你的工具调用、工具结果和自定义消息长什么样。渲染器返回三种东西之一：

| 返回值 | omp 绘制什么 |
|---|---|
| 节点 | 来自 `@oh-my-pi/pi-tui` 的 UI 元素，用 JSX 编写。它们在任何终端里绘制，在 [Tern](tern.md) 里以原生方式绘制。 |
| 行对象 `{ render(width): string[] }` | 你返回的字符串，每行一个。宽于 `width` 的行被裁掉。 |
| `undefined` | 什么都不画，或有默认时用 omp 的默认。 |

抛错的渲染器会被报告，omp 回退到它的通用卡片。

行对象不需要导入：

```ts
pi.registerTool({
	// name, label, description, parameters, execute as above
	renderResult: (result, { expanded }, theme) => ({
		render: width => {
			const lines = result.content.map(part => (part.type === "text" ? part.text : ""));
			return expanded ? lines : [theme.fg("muted", `${lines.length} lines`)];
		},
	}),
});
```

要用节点，把渲染器放进以 JSX pragma 开头的 `.tsx` 文件，并从扩展里导入它：

```tsx
/** @jsxImportSource @oh-my-pi/pi-tui */
import type { ExtensionAPI } from "@oh-my-pi/pi-coding-agent";

export function registerSearch(pi: ExtensionAPI) {
	pi.registerTool({
		name: "search_notes",
		label: "Search Notes",
		description: "Search project notes",
		parameters: pi.zod.object({ query: pi.zod.string() }),
		async execute(_id, params) {
			return { content: [{ type: "text", text: `No notes match ${params.query}` }], details: {} };
		},
		renderCall: args => <text spans={[{ t: "search ", s: "toolTitle strong" }, { t: args.query }]} />,
		renderResult: (result, { expanded }) => (
			<md text={expanded ? result.content.map(part => ("text" in part ? part.text : "")).join("\n") : "done"} />
		),
	});
}
```

小写标签是节点种类，例如 `col`、`row`、`text`、`md`、`code`、`card` 和 `spinner`。`text` 节点接受 `spans`：带主题样式 token 的文本片段。节点在其读取的 `signal` 变化时重绘。

每个渲染器都收到当前主题：`theme.fg(color, text)`、`theme.bg(color, text)`、`theme.style(tokens, text)`、`theme.symbols`，以及 `bold`、`italic`、`underline`、`strikethrough` 和 `inverse`。请用主题颜色而不是固定颜色，让你的 UI 跟随用户的[主题](themes.md)。

其他可绘制的地方：

| API | 绘制 |
|---|---|
| `pi.registerMessageRenderer(customType, renderer)` | 你用 `pi.sendMessage` 发送的消息。 |
| `ctx.ui.setWidget(key, factory)` | 提示词上方或下方的部件。 |
| `ctx.ui.custom(factory, options)` | 一个聚焦视图。`{ overlay: true }` 覆盖在对话记录上，`{ fullscreen: true }` 占据整屏。 |
| `ctx.ui.composer` | 提示词上的钩子：`addKeyHandler`、`addDecorator`、`setSubmitTransform`、`setShape`。 |
| `pi.registerComposerShape(shape)` | `/settings` 的 **Composer Shape** 下一个新布局。 |
| `pi.registerAssistantThinkingRenderer(renderer)` | 每个思考块下方的额外 UI。 |
| `pi.registerAssistantTextRenderer(renderer)` | 对助手文本的仅显示改写。用户必须开启 `extensionRenderers.assistantText`。 |
| `pi.registerTranscriptPresenter(presenter)` | 把对话记录块显示为 `full`、`compact` 或 `hidden`。用户必须开启 `extensionRenderers.transcriptPresenters`。 |

### 迁移旧扩展

omp 用基于节点的 `@oh-my-pi/pi-tui` 替换了它基于组件的 UI 库。导入 `@mariozechner/pi-tui`、`@earendil-works/pi-tui` 或旧 API 中被移除部分的扩展无法加载。错误会点名该导入。

| 之前 | 现在 |
|---|---|
| `Text`、`Container`、`Box`、`Spacer`、`Markdown` 组件 | `<text>`、`<col>`、`<row>`、`<md>` 这类 JSX 节点，或一个行对象。 |
| 带 `render(width)` 和 `handleInput(data)` 的 `Component` 类 | 保留为行对象。移除 `implements Component` 和该导入。 |
| `tui.requestRender()` | 行对象用 `ui.requestRender()`。节点靠 signal 重绘。 |
| `tui.terminal.columns` 和 `rows` | `ui.size()` |
| 外部程序周围的 `tui.stop()` 和 `tui.start()` | `await ui.suspend(() => run())` |
| `ctx.ui.custom(..., { overlayOptions })` | `{ overlay: true }` 和 `{ fullscreen: true }`。定位选项没有了。 |
| `ctx.ui.setEditorComponent(factory)` | `ctx.ui.composer` 钩子。 |
| 工具上的 `describeCall`、`describeResult` | 从 `renderCall` 和 `renderResult` 返回节点。 |
| `matchesKey(data, "ctrl+c")` | 比较键 ID：`key.id === "ctrl+c"`。 |
| `truncateToWidth`、`wrapTextWithAnsi` | 来自 `@oh-my-pi/pi-tui/text/width` 的 `truncate` 和 `wrap`。 |
| 全局 `theme` 导入 | `theme` 参数，或 `ctx.ui.theme`。 |

## 独立的钩子与工具文件

两种较旧的布局仍然加载。用它们放单个小文件，稍大的一律用扩展。

**钩子文件。** 把模块放进项目的 `.omp/hooks/pre/` 或 `.omp/hooks/post/`，或所有项目共用的 `~/.omp/agent/hooks/pre/`、`post/`。它作为扩展加载并收到同样的 API。直接放在 `hooks/` 里的文件不会被找到。文件夹名不注册任何东西，所以模块仍需调用 `pi.on(...)`。

**工具文件。** 把模块放进 `.omp/tools/` 或 `~/.omp/agent/tools/`。它导出一个工厂，返回一个工具或工具数组：

```ts
import type { CustomToolFactory } from "@oh-my-pi/pi-coding-agent";

const factory: CustomToolFactory = pi => ({
	name: "today",
	label: "Today",
	description: "Return today's date",
	parameters: pi.zod.object({}),
	async execute(_toolCallId, _params, _onUpdate, _ctx, _signal) {
		return { content: [{ type: "text", text: new Date().toDateString() }], details: {} };
	},
});

export default factory;
```

> **警告：** 参数顺序不同。工具文件的 `execute` 接受 `(toolCallId, params, onUpdate, ctx, signal)`。用 `pi.registerTool` 注册的工具接受 `(toolCallId, params, signal, onUpdate, ctx)`。

## 把扩展打包成插件

插件是一个带 `package.json` 的文件夹，其中指名其扩展入口：

```json
{
  "name": "my-omp-plugin",
  "version": "1.0.0",
  "omp": {
    "extensions": ["./src/main.ts"]
  }
}
```

同一个文件夹可以在代码旁带上其他内容。omp 会拾取 `skills/`、`commands/`、`agents/`、`rules/`、`prompts/`、`tools/`、`hooks/pre/` 和 `hooks/post/`，以及含 MCP 服务器的 `.mcp.json`。

按用户安装的方式测试该包：

```sh
omp plugin link ./my-omp-plugin
omp plugin list
```

`link` 把文件夹作为符号链接安装，所以你的修改在下次重启后生效。

## 发布

| 渠道 | 用户运行 |
|---|---|
| npm | `omp plugin install my-omp-plugin` |
| Git 仓库 | `omp plugin install github:you/my-omp-plugin` |
| 市场 | `/marketplace add you/my-marketplace`，然后 `/marketplace install my-omp-plugin@my-marketplace` |

市场是一个带目录文件的 Git 仓库，通常还带插件本体：

```text
my-marketplace/
  .omp-plugin/
    marketplace.json
  plugins/
    my-omp-plugin/
      package.json
      src/main.ts
```

```json
{
  "name": "my-marketplace",
  "owner": { "name": "Your Name" },
  "plugins": [
    {
      "name": "my-omp-plugin",
      "description": "What this plugin adds",
      "version": "1.0.0",
      "source": "./plugins/my-omp-plugin"
    }
  ]
}
```

- `name`、`owner.name` 和 `plugins` 必需。每个插件需要 `name` 和 `source`。
- 名字使用字母、数字、`-` 和 `.`，以字母或数字开头和结尾，最多 64 个字符。
- `source` 字符串以 `./` 开头并留在仓库内部。
- 指向另一个仓库时用对象：`{ "source": "github", "repo": "org/repo", "ref": "v1.0.0", "sha": "..." }`。`url` 和 `git-subdir` 来源同理。钉住 `sha` 使安装可复现。
- 设置 `version`。`/marketplace upgrade` 用它比较来决定插件是否过期。
- 想用同一仓库服务 Claude Code 用户，把目录放在 `.claude-plugin/marketplace.json`。`.omp-plugin/marketplace.json` 不存在时 omp 会读它。

推送之前先在本地测试目录：

```text
/marketplace add ./my-marketplace
/marketplace discover my-marketplace
/marketplace install --scope project my-omp-plugin@my-marketplace
```

然后推送仓库并分享它的 `owner/repo` 名字。

## 限制

- 扩展以你的权限在 omp 进程里运行。没有沙箱。
- `omp --no-tools` 完全不加载扩展，且不能与 `-e` 组合。
- `ctx.ui.setHeader` 和 `ctx.ui.setFooter` 在终端 UI 里不起作用。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 扩展没有加载 | 看 `~/.omp/logs/` 里的日志。加载失败会记下路径和错误。 |
| 错误说某个 `pi-tui` 导入不再提供 | 移植 UI 代码。见[迁移旧扩展](#迁移旧扩展)。 |
| **ExtensionRuntimeNotInitializedError** | 你在工厂里调用了 `pi.sendMessage()` 这类动作。把它移到处理器里。 |
| 命令没有出现 | 它的名字与内置命令相同。重命名它。 |
| 快捷键没有作用 | 该组合键被保留或已被占用。用 `pi.getShortcutConflict(chord)` 检查。 |
| 每次工具调用都被阻止 | 某个 `tool_call` 处理器抛错或超时。查日志。 |
| 在终端里正常，但 `omp -p` 或 RPC 里不正常 | 使用对话框或自定义视图之前检查 `ctx.hasUI` 和 `ctx.mode`。 |
| 放在 `hooks/` 里的钩子文件从不运行 | 把文件移到 `hooks/pre/` 或 `hooks/post/`。 |

## 相关

- [扩展 omp 的方式](extend.md)：确认扩展是合适的工具。
- [插件与市场](plugins.md)：用户如何安装你发布的东西。
- [SDK](sdk.md)：把 omp 嵌入你自己的程序，而不是扩展它。
- [工具审批](approvals.md)：你工具的 `approval` 层级如何被强制执行。
