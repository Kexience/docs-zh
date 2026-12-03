---
source_url: https://docs.pi.dev/latest/rpc-extension-ui
source_hash: sha256:3c6f2c6edfc8b1ace6642343727aef97a7e9234c85509850921b52d6ff09a48e
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# RPC 扩展 UI [#rpc-extension-ui]

扩展可以通过 `ctx.ui` 请求用户交互。在 RPC 模式中，受支持的调用会在普通 [RPC 命令](rpc-commands.md)和[会话事件](json.md)之外形成请求/响应子协议。

扩展 UI 方法有两类：

- **对话框方法**（`select`、`confirm`、`input`、`editor`）：在 stdout 上发出 `extension_ui_request`，并阻塞直到客户端在 stdin 上发送带有匹配 `id` 的 `extension_ui_response`。
- **即发即忘方法**（`notify`、`setStatus`、`setWidget`、`setTitle`、`set_editor_text`）：在 stdout 上发出 `extension_ui_request`，但不期待响应。客户端可以显示信息或忽略它。

如果对话框方法包含 `timeout` 字段，超时后智能体侧会自动以默认值解析。客户端无需跟踪超时。

## 限制 [#limitations]

由于需要直接的终端 UI 访问，一些 `ExtensionUIContext` 方法在 RPC 模式中不受支持或降级：

- `custom()` 返回 `undefined`。
- `onTerminalInput()` 返回一个空操作的取消订阅函数。
- `setWorkingMessage()`、`setWorkingVisible()`、`setWorkingIndicator()`、`setHiddenThinkingLabel()`、`setFooter()`、`setHeader()`、`addAutocompleteProvider()`、`setEditorComponent()` 和 `setToolsExpanded()` 为空操作。
- `getEditorText()` 返回 `""`，`getEditorComponent()` 返回 `undefined`。
- `getToolsExpanded()` 返回 `false`。
- `pasteToEditor()` 委托给 `setEditorText()`，不做终端粘贴处理。
- `getAllThemes()` 返回 `[]`，`getTheme()` 返回 `undefined`。
- `setTheme()` 返回 `{ success: false, error: "Theme switching not supported in RPC mode" }`。

注意：在 RPC 模式中 `ctx.mode` 为 `"rpc"`，`ctx.hasUI` 为 `true`，因为对话框方法和即发即忘方法可通过扩展 UI 子协议工作。请用 `ctx.mode === "tui"` 来保护 `custom()` 等需要真实终端的 TUI 专用功能。

## 来自 Pi 的请求 [#requests-from-pi]

所有请求都有 `type: "extension_ui_request"`、唯一的 `id` 和 `method` 字段。

### select [#select]

提示用户从列表中选择。带 `timeout` 字段的对话框方法会包含超时毫秒数；如果客户端未及时响应，智能体以 `undefined` 自动解析。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-1",
  "method": "select",
  "title": "Allow dangerous command?",
  "options": ["Allow", "Block"],
  "timeout": 10000
}
```

预期响应：带 `value`（所选选项字符串）或 `cancelled: true` 的 `extension_ui_response`。

### confirm [#confirm]

请用户进行是/否确认。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-2",
  "method": "confirm",
  "title": "Clear session?",
  "message": "All messages will be lost.",
  "timeout": 5000
}
```

预期响应：带 `confirmed: true/false` 或 `cancelled: true` 的 `extension_ui_response`。

### input [#input]

请用户输入自由文本。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-3",
  "method": "input",
  "title": "Enter a value",
  "placeholder": "type something..."
}
```

预期响应：带 `value`（输入的文本）或 `cancelled: true` 的 `extension_ui_response`。

### editor [#editor]

打开带可选预填内容的多行文本编辑器。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-4",
  "method": "editor",
  "title": "Edit some text",
  "prefill": "Line 1\nLine 2\nLine 3"
}
```

预期响应：带 `value`（编辑后的文本）或 `cancelled: true` 的 `extension_ui_response`。

### notify [#notify]

显示通知。即发即忘，不期待响应。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-5",
  "method": "notify",
  "message": "Command blocked by user",
  "notifyType": "warning"
}
```

`notifyType` 字段为 `"info"`、`"warning"` 或 `"error"`。省略时默认为 `"info"`。

### setStatus [#setstatus]

设置或清除页脚/状态栏中的状态条目。即发即忘。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-6",
  "method": "setStatus",
  "statusKey": "my-ext",
  "statusText": "Turn 3 running..."
}
```

发送 `statusText: undefined`（或省略它）可清除该键的状态条目。

### setWidget [#setwidget]

设置或清除显示在编辑器上方或下方的组件（文本行块）。即发即忘。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-7",
  "method": "setWidget",
  "widgetKey": "my-ext",
  "widgetLines": ["--- My Widget ---", "Line 1", "Line 2"],
  "widgetPlacement": "aboveEditor"
}
```

发送 `widgetLines: undefined`（或省略它）可清除组件。`widgetPlacement` 字段为 `"aboveEditor"`（默认）或 `"belowEditor"`。RPC 模式只支持字符串数组；组件工厂会被忽略。

### setTitle [#settitle]

设置终端窗口/标签页标题。即发即忘。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-8",
  "method": "setTitle",
  "title": "pi - my project"
}
```

### set_editor_text [#set_editor_text]

设置输入编辑器中的文本。即发即忘。

```json
{
  "type": "extension_ui_request",
  "id": "uuid-9",
  "method": "set_editor_text",
  "text": "prefilled text for the user"
}
```

## 发给 Pi 的响应 [#responses-to-pi]

只有对话框方法（`select`、`confirm`、`input`、`editor`）需要响应。`id` 必须与请求匹配。

### 值响应（select、input、editor） [#value-response-select-input-editor]

```json
{"type": "extension_ui_response", "id": "uuid-1", "value": "Allow"}
```

### 确认响应（confirm） [#confirmation-response-confirm]

```json
{"type": "extension_ui_response", "id": "uuid-2", "confirmed": true}
```

### 取消响应（任意对话框） [#cancellation-response-any-dialog]

用于关闭任意对话框方法。扩展会收到 `undefined`（对 select/input/editor）或 `false`（对 confirm）。

```json
{"type": "extension_ui_response", "id": "uuid-3", "cancelled": true}
```

## 示例 [#example]

见仓库中经过检查的 [RPC 扩展 UI 客户端](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/rpc-extension-ui.ts)及其[演示扩展](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/rpc-demo.ts)。

导出的请求和响应联合类型定义在 [`rpc-types.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/modes/rpc/rpc-types.ts)。与模式无关的扩展指南见[扩展](extensions.md#ui-and-modes)。
