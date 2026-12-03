---
source_url: https://docs.pi.dev/latest/codemode
source_hash: sha256:c3db14d1943ad5ccbf8a0c43951f3468ad03ed3e2dec49ece9e5a9224ccc1717
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# Codemode [#codemode]

`codemode` 工具让模型编写一段 JavaScript 脚本，调用 pi 的其他工具并运行非 LLM 模型（如决策模型和图像模型）。只有脚本的输出会到达模型，因此脚本可以并行执行调用，并在模型看到之前过滤大结果。启用方法见[启用 codemode](cli.md#enable-codemode)。

## 脚本 [#scripts]

工具输入是原始 JavaScript 源码，不是 JSON，也不是 markdown 代码围栏。它在 QuickJS 沙箱中作为异步函数体运行，因此顶层 `await` 和 `return` 可用。沙箱没有 Node API、文件系统、网络或定时器；脚本只能通过工具和 `models` 接触外部世界。

脚本可以以一行选项开头。它必须是第一行；出现在其他位置的选项行会让调用在脚本运行前失败：

```js
// @options: {"max_output_tokens": 2000, "timeout_ms": 60000}
```

- `max_output_tokens`（默认 10000）限制输出。较长的输出保留开头和结尾，完整文本写入临时文件，结果中包含其路径。当脚本输出超过 16777216 个字符的文本与 base64 图像数据，或超过 100000 次 `text()`、`image()` 和 `console` 调用时，脚本失败；请改用工具把大数据写入文件。
- `timeout_ms` 是整个脚本的硬性截止时间，包括等待空闲工作线程。默认不设置。图像生成可能需要数分钟，因此生成图像的脚本不要设置过短的截止时间。

结果以 `Script completed` 或 `Script failed`、实际耗时和输出开头。文本项和图像项按顺序出现，各占一行。当输出包含多个文本项（来自 `text()` 或 `return`）时，每项以 `==> text N/M <==` 行开头。`console` 调用随后出现在一个 `<console_output>` 块中，每次调用一行。失败的脚本保留其部分输出，随后是 `Script error:` 和错误信息。工具调用是真实的：失败之前的调用不会被撤销。脚本结束时仍在运行的调用会被取消，未 await 的 promise 被丢弃。

## 全局对象 [#globals]

| 全局对象 | 用途 |
|---|---|
| `tools.<name>(args)` | 调用工具。见[调用工具](#call-tools)。 |
| `text(value)` | 向输出添加一个文本项。字符串原样添加，其他值以 JSON 添加。 |
| `image(value)` | 向输出添加一张图片：base64 `data:` URL、`{ image_url }` 对象，或图像块 `{ type: "image", data, mimeType }`（如 MCP 工具和 `models.generateImages()` 返回的那些）。不支持远程 URL。接受 PNG、JPEG、GIF 和 WebP。每张图片也会保存到临时文件，结果在图片之前给出该路径。 |
| `console.log(...)` | 在其他输出之后向 `<console_output>` 块添加一行。参数以空格连接；`info`、`warn`、`error` 和 `debug` 行为相同。 |
| `return value` | 顶层 `return` 会像 `text()` 一样添加该值。 |
| `exit()` | 成功结束脚本。 |
| `store(key, value)` / `load(key)` | 在多次 `codemode` 调用之间保存小型 JSON 值。见[存储值](#store-values)。 |
| `ALL_TOOLS` | 每个可调用工具，形式为 `{ name, description }`，包括描述中未列出的工具。 |
| `searchTools(query, { limit?, namespace? })` | 按相关性（BM25，默认上限 8）对可调用工具排序。解析为 `{ name, description }[]`。 |
| `describeTool(name)` | 解析为工具的描述和 TypeScript 声明，或 `undefined`。 |
| `describeNamespace(name)` | 解析为某个命名空间（如 MCP 服务器）的 `{ name, description?, instructions?, tools }`，或 `undefined`。 |
| `models` | 列出并运行非 LLM 模型。见[模型](#models)。 |

## 调用工具 [#call-tools]

会话可调用的每个工具都是 `tools` 的一个方法，以工具标识符命名：JavaScript 标识符中无效的字符变成 `_`，因此 MCP 工具 `mcp__dev-radius__search` 写作 `tools.mcp__dev_radius__search`。每个方法接收一个包含该工具参数的对象。

调用的结果取决于工具：

- 带输出 schema 的工具解析为结构化值。`bash` 解析为 `{ output, truncated, full_output_path?, full_output_error?, exit_code, wall_time_seconds }`，非零退出码也是如此。其 `output` 不受模型所见 2000 行或 50KB 的限制：最多保留 1 MiB，更长的输出保留首尾各 512 KiB 并在中间加省略标记，同时设置 `truncated`，完整输出位于 `full_output_path`。若完整输出无法保存（例如临时目录已满），`full_output_error` 说明原因，`output` 只保留所保留的尾部。
- MCP 工具解析为其 `CallToolResult`，包括 `isError` 和 `structuredContent`。
- `read` 解析为文件文本；对于图片，则解析为图像块 `{ type: "image", data, mimeType, note }`，由 `image()` 显示。`data` 是模型将看到的 base64 图像，`note` 是随附文本，例如缩放提示。
- 其他工具（如 `edit` 和 `write`）解析为其文本输出。

失败、被阻止或参数无效的调用会以一个携带工具错误文本的 `Error` 拒绝。使用 `Promise.allSettled()` 保留成功调用的结果。

`codemode` 描述会按命名空间（例如某个 MCP 服务器）分组列出带 TypeScript 声明的工具。带 `deferred` 暴露方式的工具不会列出，其中包括使用默认 `codemode` 暴露方式的 MCP 工具，因此 MCP 服务器连接时该描述保持不变。列出的声明共享 3000 个估算令牌的预算（[设置](settings.md#tools)中的 `codemode.inlineBudget`）。脚本可通过 `searchTools()`、`describeTool()`、`describeNamespace()` 或过滤 `ALL_TOOLS` 找到其他工具。

`codemode` 激活时，[设置](settings.md#tools)中的 `codemode.mode` 决定其他工具的呈现方式。为 `on`（默认）时，已声明的工具保持声明，其描述说明如何从脚本调用它们。为 `only` 时，它们对模型隐藏并改为列在 `codemode` 描述中，因此模型通过脚本调用它们。`codemode` 描述、`describeTool()` 和 `ALL_TOOLS` 中的工具声明会携带工具的提示词指南，因为系统提示词规则只涵盖已声明的工具。

## 存储值 [#store-values]

`store(key, value)` 把 JSON 值以字符串键保存供后续 `codemode` 调用使用；存储 `undefined` 会删除该键。`load(key)` 返回该值或 `undefined`。只有脚本成功时写入才会保留：每个存储了值的成功脚本都会向会话追加一个 `codemode-store` 自定义条目，因此恢复的会话保留这些值，且每个分支只能看到其路径上写入的值。

存储适合小型状态，如 ID、游标或摘要。单个值最多 262144 个字符的 JSON，所有值合计最多 1048576。不要存储图像数据；用 `image()` 显示图片，它也会把图片保存到临时文件。

## 模型 [#models]

`models` 使用会话凭据访问模型目录并运行非 LLM 模型：决策模型（类型 `"classifier"`）针对 JSON 状态（对某些模型还包括图像）回答带类型的问题；图像模型生成图片。聊天模型会列出，但无法从脚本运行。决策模型和图像模型的存在情况见[使用决策模型](models.md#use-decision-models)和[使用图像模型](models.md#use-image-models)。

```ts
type ModelType = "chat" | "image" | "classifier";

/** A catalog entry. `provider` and `id` identify it; other fields depend on the type. */
interface ModelInfo {
  type?: ModelType;
  provider: string;
  id: string;
  name: string;
  api: string;
  input: ("text" | "image")[];
  contextWindow?: number;
  [key: string]: unknown;
}

declare const models: {
  /** Every known model of a type, optionally for one provider. */
  getModelsOfType(type: ModelType, provider?: string): Promise<ModelInfo[]>;
  /** Models of a type whose provider has working credentials. */
  getAvailableOfType(type: ModelType, provider?: string): Promise<ModelInfo[]>;
  /** One catalog entry, or undefined. */
  getModelOfType(type: ModelType, provider: string, id: string): Promise<ModelInfo | undefined>;
  /** Answer `context.questions` about `context.state`; answers are in `result.answers` by question ID. */
  classify(model: ModelInfo, context: ClassifierContext): Promise<ClassifierResult>;
  /** Generate images from `context.input` text and image blocks; show `result.output` blocks with image(). Can take minutes. */
  generateImages(model: ModelInfo, context: ImagesContext, options?: ImagesOptions): Promise<ImagesResult>;
};
```

`classify()` 和 `generateImages()` 只使用 `model` 的 `provider` 和 `id`，因此 `{ provider, id }` 同样可用。它们不会因提供商错误而抛出：请检查 `stopReason` 和 `errorMessage`。每个脚本最多同时运行四个此类调用，更多调用会等待空闲槽位，因此对大量项使用 `Promise.all()` 没问题。它们的用量会加到 `codemode` 工具结果中，并计入会话费用。

模型 ID 因提供商而异，例如 `typesafe/jev-latest` 和 `openrouter/typesafe/jev-1.13`。用 `models.getAvailableOfType(type)` 查找与当前凭据兼容的 ID。

### 分类 [#classify]

```ts
interface ClassifierContext {
  /** The data to classify. */
  state: Record<string, unknown>;
  /** Images judged together with `state`. Only models whose `input` includes "image" accept them. */
  images?: { type: "image"; data: string; mimeType: string }[];
  /** Questions by ID. One call answers all of them. */
  questions: Record<string, ClassifierQuestion>;
}

type ClassifierQuestion =
  /** Pick one label. `criteria` maps each label to what it means. */
  | { type: "choice"; instructions: string; criteria: Record<string, string> }
  /** Score on an ordered scale. `criteria` describes each level, lowest first. */
  | { type: "score"; instructions: string; criteria: string[] }
  /** Yes or no. */
  | { type: "bool"; instructions: string; criteria: { true: string; false: string } };

interface ClassifierResult {
  provider: string;
  model: string;
  /** Answers by question ID. */
  answers: Record<string, ClassifierAnswer>;
  usage?: ModelUsage;
  /** Provider-specific response ID when reported, such as OpenRouter's generation ID. */
  responseId?: string;
  stopReason: "stop" | "error" | "aborted";
  errorMessage?: string;
}

type ClassifierAnswer =
  | { type: "choice"; choice: string; probabilities: Record<string, number>; confidence: number }
  /** `score` is the expected level index, from 0 to `criteria.length - 1`. */
  | { type: "score"; score: number; confidence: number }
  /** Probability of `true`. */
  | { type: "bool"; probability: number };

/** Token counts and cost in USD, when the service reports them. */
type ModelUsage = { input: number; output: number; totalTokens: number; cost: { total: number } };
```

对每个条目调用一次 `classify()` 即可分类多个条目。下面的脚本对反馈消息排序，例如脚本中较早时工具返回的消息：

```js
const jev = await models.getModelOfType("classifier", "typesafe", "jev-latest");
const results = await Promise.all(
  messages.map((message) =>
    models.classify(jev, {
      state: { message },
      questions: {
        sentiment: {
          type: "choice",
          instructions: "How does the user feel about the product?",
          criteria: { positive: "Satisfied or happy", negative: "Unhappy or frustrated", neutral: "Neither" },
        },
        urgency: {
          type: "score",
          instructions: "How urgently does this need a reply?",
          criteria: ["no reply needed", "reply this week", "reply today"],
        },
      },
    }),
  ),
);
return results.map((result, i) =>
  result.stopReason === "stop"
    ? { message: messages[i], sentiment: result.answers.sentiment.choice, urgency: result.answers.urgency.score }
    : { message: messages[i], error: result.errorMessage },
);
```

`input` 包含 `"image"` 的决策模型也能判断图像。`tools.read()` 把图片文件返回为 `images` 可接受的图像块。其他决策模型在 `images` 非空时返回错误结果。

```js
const luna = await models.getModelOfType("classifier", "openai", "gpt-6-luna");
const photo = await tools.read({ path: "screenshot.png" });
const result = await models.classify(luna, {
  state: { task: "Settings page redesign" },
  images: [photo],
  questions: {
    broken: {
      type: "bool",
      instructions: "Does the screenshot show a broken layout?",
      criteria: { true: "Overlapping, cut-off, or misaligned elements", false: "Clean layout" },
    },
  },
});
```

### 生成图像 [#generate-images]

```ts
interface ImagesContext {
  /** The prompt as text blocks, plus image blocks to edit or use as references. */
  input: (TextBlock | ImageBlock)[];
}

interface ImagesOptions {
  /** Desired aspect ratio, e.g. `"1:1"`, `"16:9"`, `"4:3"`, `"9:16"`. */
  aspectRatio?: string;
  /** Desired resolution: `"1K"`, `"2K"` or `"4K"`. Pixel dimensions such as `"1024x1536"` are not supported. */
  size?: string;
}

interface ImagesResult {
  provider: string;
  model: string;
  /** Generated images, and text blocks for models that also return text. */
  output: (TextBlock | ImageBlock)[];
  usage?: ModelUsage;
  stopReason: "stop" | "error" | "aborted";
  errorMessage?: string;
}

type TextBlock = { type: "text"; text: string };
/** `data` is base64. */
type ImageBlock = { type: "image"; data: string; mimeType: string };
```

选项会原样传给提供商。哪些值有效取决于模型；提供商可能对不支持的值返回错误结果。其他选项键会抛出。

用 `image(block)` 显示生成的图片。不要用 `text()`、`console` 或 `return` 打印 `data`：它很大，模型无法将其作为文本读取。`image()` 还会把每张图片保存到临时文件并把路径放入结果，以便后续轮次复制或移动该文件。

```js
// @options: {"timeout_ms": 300000}
const painter = await models.getModelOfType("image", "openrouter", "google/gemini-2.5-flash-image");
const result = await models.generateImages(painter, {
  input: [{ type: "text", text: "A red fox in the snow, watercolor" }],
});
if (result.stopReason !== "stop") return result.errorMessage;
for (const block of result.output) {
  if (block.type === "image") image(block);
  else text(block.text);
}
```

## 限制 [#limits]

- 脚本的 VM 有 256 MB 内存。耗尽会抛出 `InternalError: out of memory`；请过滤或聚合大数据，而不是不断累积。
- 在 Bun 上，停止脚本或到达截止时间会立即结束调用，但若某个内置操作不轮询 QuickJS 的中断处理器，它可能在其工作线程中继续计算直到返回。
- 在一个 pi 进程的所有会话中，最多同时存在两个 codemode 工作线程；`PI_CODEMODE_MAX_WORKERS` 可更改该限制。被取消的工作线程会占用其槽位直到退出。达到上限时，新脚本按到达顺序等待空闲工作线程。脚本在 60 秒内（或在其 `timeout_ms` 之前）未获得工作线程，会在未运行的情况下失败。
- 等待一个永远不会 settle 的 promise（没有待处理的工具调用）的脚本会立即失败，因为没有定时器。
- 脚本不能启动其他 `codemode` 脚本。
