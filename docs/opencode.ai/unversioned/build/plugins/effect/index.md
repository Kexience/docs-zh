---
source_url: https://opencode.ai/docs/build/plugins/effect/
source_hash: sha256:1917baba7610e48a8bdea685a833ae652255e0c2711b25ea641fb0dd888782fc
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# Effect 插件

`@opencode/plugin/effect` 是 OpenCode 插件 API 的 Effect 原生版本。它的上下文操作返回 Effect 或 Stream，回调返回 Effect，插件生命周期由 `Scope` 表示。

OpenCode 在加载插件及其 `node_modules` 依赖时，会在运行时提供 `effect`（包括导出的 `effect/*` 子路径）和 `@opencode/plugin`。请将它们安装为 peer/dev 依赖，用于本地类型检查和测试，而不是打包进你的插件。

```sh
bun add --peer @opencode/plugin effect@4.0.1
```

从 `.opencode/plugins/` 导出 Effect 插件即可自动加载。

```ts title=".opencode/plugins/concise/index.ts"
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "example",
  effect: (ctx) =>
    Effect.gen(function* () {
      const storage = ctx.storage
      yield* storage.set("loaded", true)
    }),
})
```

已发布的包和 `.opencode/plugins/` 之外的插件目录使用与其他服务端插件相同的 `plugins` 配置。

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-effect-plugin",
    "opencode-acme-effect-plugin@1.2.0",
    "@acme/opencode-effect-plugin",
    "./plugins/local-effect",
    {
      "package": "@acme/opencode-effect-plugin",
      "options": { "agent": "reviewer", "strict": true },
    },
  ],
}
```

关于启用、包解析和配置优先级，请参见[配置插件](../../../plugins/index.md)。

```ts title="plugins/local-effect/index.ts"
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "local-effect",
  effect: (ctx) =>
    Effect.gen(function* () {
      yield* Effect.logInfo("Effect plugin loaded", { version: ctx.app.version })
    }),
})
```

## 生命周期

`effect` 在插件加载时运行。其作用域在插件重新加载或卸载时关闭，因此注册、作用域 fiber 和终结器会一起释放。

```ts
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "lifecycle",
  effect: (ctx) =>
    Effect.gen(function* () {
      yield* Effect.logInfo("loaded", { version: ctx.app.version })
      yield* Effect.addFinalizer(() => Effect.logInfo("unloaded"))
    }),
})
```

使用作用域 fiber 执行后台工作。插件作用域会在清理期间中断该 fiber。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const storage = ctx.storage
    yield* Effect.repeat(
      storage.set("heartbeat", { time: Date.now() }),
      { schedule: Schedule.spaced("1 minute") },
    ).pipe(Effect.forkScoped)
  }),
```

### 上下文

上下文暴露连接到的 OpenCode 服务端的 Effect 客户端，以及插件专用的 transforms、hooks、storage、reloads 和 options。它不暴露 OpenCode 的私有 Core 服务。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const plugins = ctx.plugin
    const active = yield* plugins.list().pipe(Effect.orDie)
    yield* Effect.logInfo("active plugins", { count: active.data.length })
  }),
```

插件定义和完整上下文声明如下。

```ts
interface Context {
  readonly app: App
  readonly location: Location.Info
  readonly options: PluginOptions
  readonly agent: AgentDomain
  readonly aisdk: AISDKDomain
  readonly command: CommandDomain
  readonly event: EventDomain
  readonly experimental: {
    readonly terminal: Pick<ExperimentalApi<unknown>["persistentPty"], "read">
    readonly generate: GenerateApi<unknown>
  }
  readonly integration: IntegrationDomain
  readonly mcp: MCPDomain
  readonly model: ModelDomain
  /** @deprecated Use `experimental.generate.text`. */
  readonly generate: Pick<ExperimentalGenerateApi<unknown>, "text">
  readonly permission: PermissionDomain
  readonly plugin: Pick<PluginApi<unknown>, "list">
  readonly provider: ProviderDomain
  readonly reference: ReferenceDomain
  readonly rpc: RpcDomain
  readonly session: SessionDomain
  readonly shell: ShellDomain
  readonly skill: SkillDomain
  readonly storage: StorageDomain
  readonly tool: ToolDomain
  readonly vcs: VcsDomain
  readonly websearch: WebSearchDomain
  readonly worktree: WorktreeDomain
}

interface Plugin<R = Scope.Scope> {
  readonly id: string
  readonly effect: (context: Context) => Effect.Effect<void, never, R>
}
```

### 选项

在 `opencode.json(c)` 中使用对象形式传递选项。

```jsonc title="opencode.jsonc"
{
  "plugins": [
    {
      "package": "./plugins/company-effect",
      "options": { "strict": true },
    },
  ],
}
```

从 `ctx.options` 读取选项。使用前先收窄 unknown 值。

```ts title="plugins/company-effect/index.ts"
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "company",
  effect: (ctx) =>
    Effect.gen(function* () {
      const strict = ctx.options.strict === true
      yield* Effect.logInfo("company plugin configured", { strict })
    }),
})
```

## Transforms

Transforms 通过编辑器同步编辑状态。OpenCode 在每个 domain 内按注册顺序应用 transforms。Sources 先贡献 providers 和不可变的 model 定义；model transforms 随后编辑活跃 providers 的候选。yield 注册可将其保留在插件作用域内。

```ts title="plugins/models-effect/index.ts"
import { Model, Plugin, Provider } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "company.models",
  effect: (ctx) =>
    Effect.gen(function* () {
      const providerID = Provider.ID.make("acme")
      const models = [{ ...Model.Info.default(providerID, Model.ID.make("reasoner")), name: "Acme Reasoner" }]
      yield* ctx.provider.transform((editor) => {
        editor.add({
          info: {
            ...Provider.Info.empty(providerID),
            name: "Acme",
            activation: "enabled",
            package: "@opencode/ai/providers/openai-compatible",
            settings: { baseURL: "http://127.0.0.1:8000/v1" },
          },
          models,
        })
      })
    }),
})
```

model transform 可以跨完整的活跃 provider 候选集合执行策略。

```ts title="plugins/model-budget-effect/index.ts"
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.model.transform((editor) => {
      editor
        .list()
        .filter((model) => model.cost.some((tier) => tier.output > 20))
        .forEach((model) => {
          editor.remove(model.providerID, model.id)
        })
    })
  }),
```

当 transform 使用的外部状态发生变化时，调用 `reload`。此处 `loadFromSource()` 返回 `{ info: Provider.Info, models: readonly Model.Info[] }` 条目；provider 重新加载也会使整个 model 结果失效。

```ts title="plugins/models-effect/index.ts"
effect: (ctx) =>
  Effect.gen(function* () {
    const provider = ctx.provider
    const source = { providers: yield* loadFromSource() }

    yield* provider.transform((editor) => {
      source.providers.forEach((provider) => editor.add(provider))
    })

    yield* Effect.repeat(
      Effect.gen(function* () {
        source.providers = yield* loadFromSource()
        yield* provider.reload()
      }),
      { schedule: Schedule.spaced("1 minute") },
    ).pipe(Effect.forkScoped)
  }),
```

## API

### Agent

读取所有 agents 或按 ID 获取单个 agent。客户端响应包含解析后的位置和 schema 数据。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const agent = ctx.agent
    const agents = yield* agent.list().pipe(Effect.orDie)
    const build = yield* agent.get({ agentID: Agent.ID.make("build") }).pipe(Effect.orDie)
    yield* Effect.logInfo("agents", { count: agents.data.length, build: build.data.name })
  }),
```

转换或重新加载 agents。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const agent = ctx.agent
    yield* agent.transform((editor) => {
      editor.default("build")
      editor.update("build", (item) => (item.description = "Builds features and fixes bugs"))
      editor.remove("legacy")
    })
    yield* agent.reload()
  }),
```

Schema：[`Agent.Info`](../../../build/api/index.md#schema-Agent.Info)。

```ts
interface AgentEditor {
  list(): readonly Types.DeepMutable<Agent.Info>[]
  get(id: string): Types.DeepMutable<Agent.Info> | undefined
  default(id: string | undefined): void
  update(id: string, update: (agent: Types.DeepMutable<Agent.Info>) => void): void
  remove(id: string): void
}

interface AgentDomain extends AgentApi<unknown> {
  readonly transform: Transform<AgentEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### Providers

读取可用的 providers，或按 ID 查看某个 provider 的元数据。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const provider = ctx.provider
    const providers = yield* provider.list().pipe(Effect.orDie)
    const anthropic = yield* provider.get({ providerID: Provider.ID.make("anthropic") }).pipe(Effect.orDie)
    yield* Effect.logInfo("providers", {
      providers: providers.data.length,
      anthropic: anthropic.data.name,
    })
  }),
```

Provider transforms 编辑 provider 设置和 source 定义。编辑器读取包括非活跃 providers 并暴露不可变定义；`models.update` 编辑 source model 的所属副本。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.provider.transform((editor) => {
      editor.update("anthropic", (provider) => {
        provider.headers = { ...provider.headers, "x-company": "engineering" }
      })
      editor.models.update("anthropic", "claude-sonnet-5-5", (model) => (model.name = "Team Sonnet"))
      editor.models.remove("anthropic", "legacy-model")
      editor.remove("legacy-provider")
    })
  }),
```

使用 `models.set` 替换 source 清单，然后在其捕获的定义发生变化后重新加载。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const provider = ctx.provider
    const source = { models: yield* loadModels() }
    yield* provider.transform((editor) => editor.models.set("acme", source.models))
    source.models = yield* loadModels()
    yield* provider.reload()
  }),
```

对于账户特定的发现，将用于加载清单的连接作为 `sourceConnection` 传入。当选择了另一个连接时，OpenCode 会排除该 provider，直到你的插件发布其刷新后的清单。

{/* prettier-ignore */}
```ts
const connection = yield* ctx.integration.connection.active("acme")
if (!connection) return
const inventory = yield* loadInventory(connection)
yield* ctx.provider.transform((editor) => {
  editor.add({ info: inventory.provider, models: inventory.models, sourceConnection: connection })
})
```

Schemas：[`Provider.Info`](../../../build/api/index.md#schema-Provider.Info)、[`Model.Info`](../../../build/api/index.md#schema-Model.Info)。

```ts
interface ProviderRecord {
  readonly provider: Provider.Info
  readonly models: ReadonlyMap<string, Model.Info>
  readonly sourceConnection?: ConnectionInfo
}

interface ProviderEditor {
  list(): readonly ProviderRecord[]
  get(providerID: string): ProviderRecord | undefined
  add(input: { info: Provider.Info; models: readonly Model.Info[]; sourceConnection?: ConnectionInfo }): void
  update(providerID: string, update: (provider: Types.DeepMutable<Provider.Info>) => void): void
  remove(providerID: string): void
  readonly models: {
    set(providerID: string, models: readonly Model.Info[]): void
    update(providerID: string, modelID: string, update: (model: Types.DeepMutable<Model.Info>) => void): void
    remove(providerID: string, modelID: string): void
  }
}

interface ProviderDomain extends ProviderApi<unknown> {
  readonly transform: Transform<ProviderEditor>
  readonly reload: () => Effect.Effect<void>
}
```
### 模型

读取可用模型和默认选择。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const model = ctx.model
    const models = yield* model.list().pipe(Effect.orDie)
    const selected = yield* model.default().pipe(Effect.orDie)
    yield* Effect.logInfo("models", { count: models.data.length, selected: selected.data?.name })
  }),
```

模型转换会编辑整个活动 provider 的候选集合。禁用候选在所有转换完成前仍可编辑；`update` 只能在可用 provider 下添加模型。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.model.transform((editor) => {
      editor.list("anthropic").forEach((model) => {
        editor.update(model.providerID, model.id, (draft) => {
          draft.enabled = draft.capabilities.tools
        })
      })
      editor.default.set("anthropic", "claude-sonnet-5-5")
      editor.remove("anthropic", "legacy-model")
    })
  }),
```

回调编辑原始模型覆盖项。当 OpenCode 提交结果时，provider 默认值会合并一次；未更改的读取会复用该结果。`editor.provider` 读取不可变的源定义（包括非活动模板），而非模型转换输出。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const model = ctx.model
    yield* model.transform((editor) => {
      const source = editor.provider.get("anthropic")?.models.get("claude-sonnet-5-5")
      if (!source) return
      editor.update("anthropic", source.id, (draft) => {
        draft.limit.context = Math.min(draft.limit.context, source.limit.context)
      })
    })
    yield* model.reload()
  }),
```

Schema：[`Model.Info`](../../../build/api/index.md#schema-Model.Info)。

```ts
interface ModelEditor {
  list(providerID?: string): readonly Types.DeepMutable<Model.Info>[]
  get(providerID: string, modelID: string): Types.DeepMutable<Model.Info> | undefined
  update(providerID: string, modelID: string, update: (model: Types.DeepMutable<Model.Info>) => void): void
  remove(providerID: string, modelID: string): void
  readonly default: {
    get(): { providerID: string; modelID: string } | undefined
    set(providerID: string, modelID: string): void
  }
  readonly provider: {
    list(): readonly ProviderRecord[]
    get(providerID: string): ProviderRecord | undefined
  }
}

interface ModelDomain extends ModelApi<unknown> {
  readonly transform: Transform<ModelEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### 命令

读取当前位置可用的命令。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const command = ctx.command
    const commands = yield* command.list().pipe(Effect.orDie)
    yield* Effect.logInfo("commands", { names: commands.data.map((item) => item.name) })
  }),
```

当前命令转换仅支持添加。执行器接收会话、提示词附件和投递模式。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const command = ctx.command
    const session = ctx.session
    yield* command.transform((editor) => {
      editor.add({
        name: "security-review",
        description: "Review changes for security issues",
        execute: (input) =>
          session.prompt({
            ...input.prompt,
            sessionID: input.sessionID,
            text: `Review these changes for security issues.\n\n${input.prompt.text}`,
            delivery: input.delivery,
          }).pipe(Effect.asVoid),
      })
    })
    yield* command.reload()
  }),
```

Schema：[`Command.Info`](../../../build/api/index.md#schema-Command.Info)、[`Session.Inbox.Delivery`](../../../build/api/index.md#schema-Session.Inbox.Delivery)。

```ts
interface CommandInvocation {
  readonly sessionID: Session.ID
  readonly prompt: PromptInput.Prompt
  readonly delivery: SessionInbox.Delivery
}

interface CommandDefinition {
  readonly name: string
  readonly description?: string
  readonly execute: (input: CommandInvocation) => Effect.Effect<void, unknown>
}

interface CommandEditor {
  add(definition: CommandDefinition): void
}

interface CommandDomain extends Pick<CommandApi<unknown>, "list"> {
  readonly transform: Transform<CommandEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### 集成

读取集成，并在存在活动凭证时解析它。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const integration = ctx.integration
    const integrations = yield* integration.list().pipe(Effect.orDie)
    const github = yield* integration.get({ integrationID: Integration.ID.make("github") }).pipe(Effect.orDie)
    const connection = yield* integration.connection.active("github")
    const credential = connection ? yield* integration.connection.resolve(connection).pipe(Effect.orDie) : undefined
    yield* Effect.logInfo("integration", {
      count: integrations.data.length,
      github: github.data.name,
      credential: credential?.type,
    })
  }),
```

使用密钥连接，或通过已连接的 API 驱动 OAuth 尝试。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const integration = ctx.integration
    const token = yield* Config.Redacted("GITHUB_TOKEN").pipe(Effect.orDie)
    yield* integration.connect
      .key({ integrationID: Integration.ID.make("github"), key: Redacted.value(token) })
      .pipe(Effect.orDie)

    const attempt = yield* integration.oauth
      .connect({
        integrationID: Integration.ID.make("acme"),
        methodID: Integration.MethodID.make("oauth"),
      })
      .pipe(Effect.orDie)
    const status = yield* integration.oauth
      .status({
        integrationID: Integration.ID.make("acme"),
        attemptID: attempt.data.attemptID,
      })
      .pipe(Effect.orDie)
    yield* Effect.logInfo("OAuth status", { status: status.data })
  }),
```

转换集成和认证方法。OAuth 方法回调是 Effect，并且可能获取作用域资源。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const integration = ctx.integration
    yield* integration.transform((editor) => {
      editor.update("acme", (item) => (item.name = "Acme"))
      editor.method.update({
        integrationID: "acme",
        method: { id: "device", type: "oauth", label: "Sign in with Acme" },
        authorize: () =>
          Effect.succeed({
            mode: "code",
            url: "https://acme.example/device",
            instructions: "Enter the displayed code",
            callback: (code) => exchangeCode(code),
          }),
      })
    })
    yield* integration.reload()
  }),
```

Schema：[`Integration.Info`](../../../build/api/index.md#schema-Integration.Info)、[`Integration.Method`](../../../build/api/index.md#schema-Integration.Method)、[`Connection.Info`](../../../build/api/index.md#schema-Connection.Info)、[`Form.Answer`](../../../build/api/index.md#schema-Form.Answer)。

```ts
type IntegrationOAuthAuthorization = {
  readonly url: string
  readonly instructions: string
  readonly expiresAt?: number
} & (
  | { readonly mode: "auto"; readonly callback: Effect.Effect<Credential.OAuth, unknown> }
  | { readonly mode: "code"; readonly callback: (code: string) => Effect.Effect<Credential.OAuth, unknown> }
)

type IntegrationOAuthMethodRegistration = {
  readonly integrationID: string
  readonly method: IntegrationOAuthMethod
  readonly authorize: (answer: Form.Answer) => Effect.Effect<IntegrationOAuthAuthorization, unknown, Scope.Scope>
  readonly refresh?: (credential: Credential.OAuth) => Effect.Effect<Credential.OAuth, unknown>
  readonly label?: (credential: Credential.OAuth) => string | undefined
}

interface IntegrationEditor {
  list(): readonly IntegrationRef[]
  get(id: string): IntegrationRef | undefined
  update(id: string, update: (integration: IntegrationRef) => void): void
  remove(id: string): void
  readonly method: {
    list(integrationID: string): readonly IntegrationMethod[]
    update(input: IntegrationMethodRegistration): void
    remove(integrationID: string, method: IntegrationMethod): void
  }
}

interface IntegrationDomain extends Omit<IntegrationApi<unknown>, "wellknown"> {
  readonly transform: Transform<IntegrationEditor>
  readonly reload: () => Effect.Effect<void>
  readonly connection: {
    readonly active: (integrationID: string) => Effect.Effect<ConnectionInfo | undefined>
    readonly resolve: (connection: ConnectionInfo) => Effect.Effect<Credential.Value | undefined, unknown>
  }
}
```

### MCP

列出 MCP 服务器及其当前连接状态。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const mcp = ctx.mcp
    const servers = yield* mcp.list().pipe(Effect.orDie)
    yield* Effect.logInfo("MCP servers", { count: servers.data.length })
  }),
```

插件只能通过转换管理 MCP 服务器。使用 `editor.set` 添加或替换服务器，使用 `editor.update` 更改其配置，使用 `editor.remove` 移除它。使用 `editor.list` 和 `editor.get` 检查配置。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const mcp = ctx.mcp
    yield* mcp.transform((editor) => {
      const servers = editor.list()
      const docs = editor.get("docs")
      editor.set("docs", { type: "remote", url: "https://mcp.example.com" })
      editor.update("docs", (server) => (server.disabled = false))
      editor.remove("legacy")
    })
  }),
```

在转换中设置 `disabled: true` 可禁用服务器并断开连接，或设置 `disabled: false` 可启用服务器并允许 OpenCode 连接。OpenCode 会根据转换后的配置协调服务器生命周期。

当转换所使用的外部状态发生变化时，调用 `reload()` 以重新应用转换并协调服务器。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const mcp = ctx.mcp
    yield* mcp.reload()
  }),
```

Schema：[`Mcp.Server`](../../../build/api/index.md#schema-Mcp.Server)、[`Mcp.LocalConfigEncoded`](../../../build/api/index.md#schema-Mcp.LocalConfigEncoded)、[`Mcp.RemoteConfigEncoded`](../../../build/api/index.md#schema-Mcp.RemoteConfigEncoded)。

```ts
interface MCPEditor {
  list(): readonly [string, Types.DeepMutable<Mcp.ServerConfig>][]
  get(name: string): Types.DeepMutable<Mcp.ServerConfig> | undefined
  set(name: string, config: Mcp.ServerConfig): void
  update(name: string, update: (config: Types.DeepMutable<Mcp.ServerConfig>) => void): void
  remove(name: string): void
}

interface MCPDomain extends Pick<McpApi<unknown>, "list"> {
  readonly transform: Transform<MCPEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### 插件

列出当前位置的活动、失败和已解析插件。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const plugin = ctx.plugin
    const plugins = yield* plugin.list().pipe(Effect.orDie)
    yield* Effect.forEach(plugins.data, (item) => Effect.logInfo("plugin", item), { discard: true })
  }),
```

当只关心活动插件时，在 Effect 管道中筛选 schema 值。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const plugin = ctx.plugin
    const active = yield* plugin.list().pipe(
      Effect.orDie,
      Effect.map((result) => result.data.filter((item) => item.state.status === "active")),
    )
    yield* Effect.logInfo("active plugin count", { count: active.length })
  }),
```

Schema：[`Plugin.Info`](../../../build/api/index.md#schema-Plugin.Info)、[`Plugin.Source`](../../../build/api/index.md#schema-Plugin.Source)。

```ts
interface PluginApi<E = never> {
  readonly list: PluginListOperation<E>
}

interface Context {
  readonly plugin: PluginApi<unknown>
}
```

### 引用

读取当前位置可用的引用。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const reference = ctx.reference
    const references = yield* reference.list().pipe(Effect.orDie)
    yield* Effect.logInfo("references", { count: references.data.length })
  }),
```

添加或移除本地和 Git 引用，然后在外部状态变化后重新加载。`get(name)` 返回当前配置的源，若名称不存在则返回 `undefined`。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const reference = ctx.reference
    yield* reference.transform((editor) => {
      editor.add("handbook", { type: "local", path: "/workspace/docs/handbook" })
      editor.add("standards", { type: "git", repository: "https://github.com/acme/standards", branch: "main" })
      const handbook = editor.get("handbook")
      editor.remove("legacy")
    })
    yield* reference.reload()
  }),
```

Schema：[`Reference.Info`](../../../build/api/index.md#schema-Reference.Info)、[`Reference.LocalSource`](../../../build/api/index.md#schema-Reference.LocalSource)、[`Reference.GitSource`](../../../build/api/index.md#schema-Reference.GitSource)。

```ts
interface ReferenceEditor {
  add(name: string, source: ReferenceLocalSource | ReferenceGitSource): void
  remove(name: string): void
  list(): readonly (readonly [string, ReferenceLocalSource | ReferenceGitSource])[]
  get(name: string): ReferenceLocalSource | ReferenceGitSource | undefined
}

interface ReferenceDomain extends ReferenceApi<unknown> {
  readonly transform: Transform<ReferenceEditor>
  readonly reload: () => Effect.Effect<void>
}
```
### 会话

创建或读取会话，然后选择后续工作使用的 agent 和模型。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    const created = yield* session.create({ title: "Review" }).pipe(Effect.orDie)
    const current = yield* session.get({ sessionID: created.id }).pipe(Effect.orDie)
    yield* session.switchAgent({ sessionID: current.id, agent: Agent.ID.make("build") }).pipe(Effect.orDie)
    yield* session
      .switchModel({
        sessionID: current.id,
        model: { providerID: Provider.ID.make("anthropic"), id: Model.ID.make("claude-sonnet-5-5") },
      })
      .pipe(Effect.orDie)
  }),
```

发送提示词、瞬时生成请求、命令或合成消息。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    const created = yield* session.create({ title: "Automation" }).pipe(Effect.orDie)
    yield* session.prompt({ sessionID: created.id, text: "Review the current changes" }).pipe(Effect.orDie)
    const summary = yield* session
      .generate({ sessionID: created.id, prompt: "Summarize this project" })
      .pipe(Effect.orDie)
    yield* session.command({ sessionID: created.id, name: "review", text: "--staged" }).pipe(Effect.orDie)
    yield* session
      .synthetic({ sessionID: created.id, text: `Summary generated: ${summary.text}`, resume: false })
      .pipe(Effect.orDie)
  }),
```

分页列出会话。要获取下一页，将 `cursor.next` 作为 `cursor` 传回。游标会记住你的筛选条件，因此无需重复传递。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const page = yield* ctx.session.list({ directory: ctx.location.directory, limit: 20 }).pipe(Effect.orDie)
    const next = page.cursor.next
      ? yield* ctx.session.list({ cursor: page.cursor.next, limit: 20 }).pipe(Effect.orDie)
      : undefined
  }),
```

使用 `remove` 删除临时会话。删除会停止正在执行的任务，并递归删除子会话。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const created = yield* ctx.session.create({ title: "Temporary worker" }).pipe(Effect.orDie)
    yield* ctx.session.remove({ sessionID: created.id }).pipe(Effect.orDie)
  }),
```

使用 `compact` 请求压缩。它返回已接纳的 inbox 项，而不是已完成的摘要；默认在下一个步骤边界执行压缩。传入 `delivery: "queue"` 可改为保持队列顺序。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const created = yield* ctx.session.create({ title: "Review" }).pipe(Effect.orDie)
    const compaction = yield* ctx.session.compact({ sessionID: created.id }).pipe(Effect.orDie)
  }),
```

使用 `instructions.entry` 附加、列出或删除带键的会话指令条目。条目会在会话指令中渲染为 `<context key="...">` 块，更新或删除会在下一个步骤边界通告，而不会排入消息轮次。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const created = yield* ctx.session.create({ title: "Review" }).pipe(Effect.orDie)
    yield* ctx.session.instructions.entry
      .put({ sessionID: created.id, key: "deploy-target", value: "production" })
      .pipe(Effect.orDie)
    const entries = yield* ctx.session.instructions.entry.list({ sessionID: created.id }).pipe(Effect.orDie)
    yield* ctx.session.instructions.entry.remove({ sessionID: created.id, key: "deploy-target" }).pipe(Effect.orDie)
  }),
```

用 `form` 请用户填写结构化输入。表单属于创建它的会话：`list` 返回待处理的表单，`get` 包含当前状态，`reply` 或 `cancel` 一次性了结它。答案会按表单字段校验，且 `get`、`reply`、`cancel` 只能找到属于 `sessionID` 的表单。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const created = yield* ctx.session.create({ title: "Deploy" }).pipe(Effect.orDie)
    const form = yield* ctx.session.form
      .create({
        sessionID: created.id,
        title: "Deploy target",
        fields: [{ key: "region", type: "string", required: true }],
      })
      .pipe(Effect.orDie)
    const pending = yield* ctx.session.form.list({ sessionID: created.id }).pipe(Effect.orDie)
    const detail = yield* ctx.session.form.get({ sessionID: created.id, formID: form.id }).pipe(Effect.orDie)
    yield* ctx.session.form
      .reply({ sessionID: created.id, formID: form.id, answer: { region: "us-east-1" } })
      .pipe(Effect.orDie)
  }),
```

Schema：[`Session.Info`](../../../build/api/index.md#schema-Session.Info)、[`Model.Ref`](../../../build/api/index.md#schema-Model.Ref)、
[`Session.Inbox.User`](../../../build/api/index.md#schema-Session.Inbox.User)、
[`Session.Inbox.Synthetic`](../../../build/api/index.md#schema-Session.Inbox.Synthetic)、
[`InstructionEntry.Info`](../../../build/api/index.md#schema-InstructionEntry.Info)、[`Form.Info`](../../../build/api/index.md#schema-Form.Info)、
[`Form.Detail`](../../../build/api/index.md#schema-Form.Detail)。

```ts
type SessionDomain = Pick<
  SessionApi<unknown>,
  | "list"
  | "create"
  | "get"
  | "remove"
  | "switchAgent"
  | "switchModel"
  | "prompt"
  | "generate"
  | "command"
  | "compact"
  | "synthetic"
  | "interrupt"
  | "update"
  | "move"
  | "wait"
  | "context"
  | "form"
  | "instructions"
>
```

### 技能

读取当前位置的技能。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const skill = ctx.skill
    const skills = yield* skill.list().pipe(Effect.orDie)
    yield* Effect.logInfo("skills", { ids: skills.data.map((item) => item.id) })
  }),
```

转换并重新加载技能。对于 branded 值，使用重新导出的 Effect schema 构造函数。`get(id)` 返回当前编辑器条目；当技能不存在时返回 `undefined`。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const skill = ctx.skill
    yield* skill.transform((editor) => {
      editor.add(Skill.Info.make({
        id: Skill.ID.make("review"),
        name: Skill.Name.make("Review"),
        description: "Review the current changes",
        path: Skill.Info.fields.path.make("/workspace/.opencode/skills/review/SKILL.md"),
        content: "Review the current changes for correctness and missing tests.",
      }))
      const review = editor.get("review")
      editor.update("review", (item) => (item.autoinvoke = true))
      editor.remove("legacy")
    })
    yield* skill.reload()
  }),
```

Schema：[`Skill.Info`](../../../build/api/index.md#schema-Skill.Info)。

```ts
interface SkillEditor {
  list(): readonly Types.DeepMutable<Skill.Info>[]
  get(id: string): Types.DeepMutable<Skill.Info> | undefined
  add(skill: Skill.Info): void
  update(id: string, update: (skill: Types.DeepMutable<Skill.Info>) => void): void
  remove(id: string): void
}

interface SkillDomain extends SkillApi<unknown> {
  readonly transform: Transform<SkillEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### 存储

存储、读取和删除以插件 ID 为作用域的持久 JSON 值。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const storage = ctx.storage
    yield* storage.set("settings", { strict: true })
    const settings = yield* storage.get("settings")
    yield* Effect.logInfo("settings", { settings })
    yield* storage.remove("settings")
  }),
```

使用游标分页按前缀扫描键。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const storage = ctx.storage
    const first = yield* storage.scan({ prefix: "cache/", limit: 100 })
    const second = first.next
      ? yield* storage.scan({ prefix: "cache/", after: first.next, limit: 100 })
      : { entries: [] }
    yield* Effect.logInfo("cache entries", { count: first.entries.length + second.entries.length })
  }),
```

存储接受 Effect 的 JSON 类型，并直接返回 Effect。

```ts
interface StorageDomain {
  readonly get: (key: string) => Effect.Effect<Schema.Json | undefined>
  readonly set: (key: string, value: Schema.Json) => Effect.Effect<void>
  readonly remove: (key: string) => Effect.Effect<void>
  readonly scan: (options: StorageScanOptions) => Effect.Effect<StorageScanResult>
}
```

### 工具

使用 Effect `Schema` 注册带类型的工具。执行器接收已解码的输入，并返回包含类型化输出、展示内容或元数据的 Effect。

编辑器支持 `add`、`update` 和 `remove`。transform 回调是同步的：它不得返回 Effect 或 Promise。在注册或重新加载前加载外部数据。OpenCode 会在新的编辑器上按注册顺序重放活跃的 transform；对于相同的有效工具名称，后注册的有效项会覆盖先前的注册。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const tool = ctx.tool
    yield* tool.transform((editor) => {
      editor.namespace({
        name: "acme",
        description: "Customer account tools",
      })
      editor.add({
        name: "greeting",
        description: "Create a greeting",
        input: Schema.Struct({ name: Schema.String }),
        output: Schema.Struct({ greeting: Schema.String }),
        options: { namespace: "acme", codemode: true },
        execute: ({ name }, context) =>
          Effect.gen(function* () {
            yield* context.progress({ status: "greeting" })
            return { output: { greeting: `Hello ${name}!` } }
          }),
      })
    })
  }),
```

更改回调捕获的源数据后，调用 `yield* ctx.tool.reload()`。重新加载会按原顺序重放活跃的 transform；它不会重新运行插件 effect。

Effect 工具接受与 Promise 工具相同的 [自由格式输入声明](../server/index.md#freeform-tool-input)。如果模型未声明支持该格式，工具会保留其常规对象输入。

工具有一个包含其有效名称的 `id`；当该 ID 不存在时，`get()` 返回 `undefined`。使用 `update` 和 `remove` 时传入有效工具名称，包括其命名空间（上文的 `acme_greeting`）。命名空间中的点会变为 `_`，工具名称中除字母、数字、`_` 和 `-` 以外的字符也会变为 `_`。缺失的名称会被忽略；创建工具需要使用 `add` 并提供完整定义。更新会保留名称和命名空间。若要替换 schema 或 options，请赋予新值，而不是修改嵌套值。无效更新会被记录日志，并保留先前的定义不变。

{/* prettier-ignore */}
```ts
yield* ctx.tool.transform((editor) => {
  editor.update("acme_greeting", (tool) => {
    tool.description = "Greet the user by name"
  })
  editor.remove("acme_obsolete")
})
```

更新和删除会与新增项按顺序重放，包括在 MCP 目录刷新之后。

`transform` 返回一个带作用域的注册。运行 `yield* registration.dispose` 以移除其 transform，并基于剩余的 transform 重建，从而显露出它曾覆盖的任何先前定义。dispose 是幂等的；关闭插件作用域也会 dispose 其注册。

每个模型请求都会捕获工具快照。重新加载和 dispose 会影响未来的快照，而不会影响现有请求已经捕获的定义或执行器。闭包捕获可变插件数据的执行器仍会观察到该数据；当某个值必须与该定义绑定时，请在 transform 内捕获该值。

Schema：[`Tool.Content`](../../../build/api/index.md#schema-Tool.Content)、[`Tool.TextContent`](../../../build/api/index.md#schema-Tool.TextContent)、
[`Tool.FileContent`](../../../build/api/index.md#schema-Tool.FileContent)。

```ts
interface ToolEditor {
  list(): readonly (Tool.Info & { readonly id: string })[]
  get(id: string): (Tool.Info & { readonly id: string }) | undefined
  namespace(namespace: { name: string; description: string }): void
  add<Input extends Tool.ValueSchema<any>, Output extends Tool.ValueSchema<any> | undefined>(
    tool: Tool.Info<Input, Output>,
  ): void
  update(id: string, update: (tool: Types.Mutable<Tool.Info>) => void): void
  remove(id: string): void
}

interface ToolDomain {
  readonly list: () => Effect.Effect<readonly (Tool.Info & { readonly id: string })[]>
  readonly transform: Transform<ToolEditor>
  readonly reload: () => Effect.Effect<void>
}
```
### VCS

读取仓库信息、工作副本状态或文件差异。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const vcs = ctx.vcs
    const info = yield* vcs.get().pipe(Effect.orDie)
    const branches = yield* vcs.branch.list({ search: "feature", limit: 10 }).pipe(Effect.orDie)
    const changes = yield* vcs.status().pipe(Effect.orDie)
    const diff = yield* vcs.diff({ mode: "working", context: 3 }).pipe(Effect.orDie)
    yield* Effect.logInfo("vcs", { branch: info.data.branch.current, files: changes.data.length })
  }),
```

通过作用域变换注册一个位置作用域的 provider。与检测到的仓库类型匹配的 provider 会被自动选中；使用 `editor.default.set` 选择不同的 provider。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const vcs = ctx.vcs
    yield* vcs.transform((editor) => {
      editor.add({
        id: "custom",
        name: "Custom VCS",
        info: () => Effect.succeed({ branch: { current: "feature", default: "main" } }),
        branches: (input) => readBranches(input),
        status: (scope) => readStatus(scope.worktree),
        diff: (input) => readDiff(input),
      })
      editor.default.set("custom")
    })
  }),
```

Provider 回调接收当前位置、工作副本根目录、规范项目根目录以及可选的仓库 store。Diff 回调还会接收选定的模式、请求的上下文以及输出字节预算。仓库发现继续使用 OpenCode 内置的 Git 和 Mercurial 检测器。

Provider 可以选择实现 `init(scope)`，以在 `scope.worktree` 中创建仓库。初始化按 ID（默认为 Git）选择 provider，而不是按检测到的仓库类型。即使该位置尚无仓库，也应注册带 `init` 的 provider；OpenCode 在调用之前会检查目录存在且没有仓库，然后重新发现项目。新的仓库格式仍然需要在此回调之外提供发现支持。

Schemas：[`Vcs.Info`](../../../build/api/index.md#schema-Vcs.Info)、[`Vcs.FileStatus`](../../../build/api/index.md#schema-Vcs.FileStatus)、[`FileDiff.Info`](../../../build/api/index.md#schema-FileDiff.Info)。

```ts
interface VcsEditor {
  add(definition: VcsDefinition): void
  readonly default: {
    get(): string | undefined
    set(selection: string): void
  }
}

interface VcsDomain extends Omit<VcsApi<unknown>, "init"> {
  readonly transform: Transform<VcsEditor>
  readonly reload: () => Effect.Effect<void>
}

interface VcsDefinition {
  readonly init?: (scope: VcsScope) => Effect.Effect<void, unknown>
  // Existing info, branches, status, and diff callbacks are required.
}
```

### Websearch

列出 provider 或通过选定的 provider 运行查询。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const websearch = ctx.websearch
    const providers = yield* websearch.providers().pipe(Effect.orDie)
    const results = yield* websearch
      .query({ query: "OpenCode plugins", providerID: WebSearch.ID.make("internal") })
      .pipe(Effect.orDie)
    yield* Effect.logInfo("websearch", { providers: providers.data.length, results: results.data.results.length })
  }),
```

注册一个 Effect 执行器并选择默认 provider。将默认值设为 `false` 可禁用 websearch。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const websearch = ctx.websearch
    yield* websearch.transform((editor) => {
      editor.add({
        id: "internal",
        name: "Internal search",
        execute: ({ query }) => searchInternal(query),
      })
      editor.default.set("internal")
    })
    yield* websearch.reload()
  }),
```

Schemas：[`WebSearch.Provider`](../../../build/api/index.md#schema-WebSearch.Provider)、[`WebSearch.Result`](../../../build/api/index.md#schema-WebSearch.Result)。

```ts
interface WebSearchDefinition {
  readonly id: string
  readonly name: string
  readonly execute: (input: WebSearch.ProviderInput) => Effect.Effect<readonly WebSearch.Result[], unknown>
}

interface WebSearchEditor {
  add(definition: WebSearchDefinition): void
  readonly default: {
    get(): string | false | undefined
    set(selection: string | false): void
  }
}

interface WebSearchDomain extends WebsearchApi<unknown> {
  readonly transform: Transform<WebSearchEditor>
  readonly reload: () => Effect.Effect<void>
}
```

### Events

公开的服务器事件订阅是一个 Effect `Stream`。在插件作用域中 fork 其消费者，以自动中断。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const event = ctx.event
    yield* event.subscribe().pipe(
      Stream.tap((item) => Effect.logDebug("OpenCode event", { type: item.type })),
      Stream.runDrain,
      Effect.forkScoped,
    )
  }),
```

传入 `types` 以只接收所需的事件类型。流的类型会与之匹配，因此无需类型守卫。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const event = ctx.event
    yield* event.subscribe({ types: ["config.updated"] }).pipe(
      Stream.runForEach(() => Effect.logInfo("configuration changed")),
      Effect.forkScoped,
    )
  }),
```

Schema：[`V2EventEncoded`](../../../build/api/index.md#schema-V2EventEncoded)。

```ts
type EventType = Exclude<OpenCodeEvent["type"], "server.connected">

interface EventDomain {
  readonly subscribe: <Type extends EventType = EventType>(input?: {
    readonly types?: ReadonlyArray<Type>
  }) => Stream.Stream<Extract<OpenCodeEvent, { type: Type }>, unknown>
}
```

## Hooks

Hooks 拦截实时操作。多个插件可以注册同一个 hook；OpenCode 按插件顺序运行它们，因此后注册的 hook 能看到先前的更改。注册在插件作用域内保持有效。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    yield* session.hook("context", () => Effect.void)
  }),
```

### Sessions

在模型分派之前立即修改已组装的系统指令、消息或工具。`context` 为 agent 循环运行；`compaction`、`generate` 和 `title` 为这些辅助请求运行。`compaction` 和 `title` 接受一个 `result` 以跳过模型调用。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    yield* session.hook("context", (event) =>
      Effect.sync(() => {
        event.system.push({ type: "text", text: "Keep the review focused on correctness." })
        delete event.tools.write
      }),
    )
    yield* session.hook("compaction", (event) =>
      Effect.map(summarize(event.messages), (summary) => {
        event.result = { summary }
      }),
    )
  }),
```

`context`、`compaction` 和 `generate` hook 中的消息携带其存储消息的 `metadata`，为只读（例如，某个 `prompt` hook 设置的内容）。它不会被发送到模型。

持有 OpenCode 指令的 `system` 部分还会在 `metadata.experimental.instructions` 中将每个来源列为 `{ key, text }`，例如 `core/date` 或 `core/environment`，因此 hook 可以区分来源。该列表是一个副本：编辑该部分的 `text` 不会更新它。这是实验性的，可能会发生变化。

修改模型请求设置，并可选地将 hook 限定到某个 provider。事件携带与下面 HTTP hooks 相同的 `kind`。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    yield* session.hook(
      "model.request",
      (event) => Effect.sync(() => (event.headers["x-plugin"] = "review")),
      { providerID: "anthropic" },
    )
  }),
```

修改原生 provider 请求或响应。它们的 body 是一次性流；在读取之前克隆或替换 body。这两个 hook 会为会话发出的每个请求运行；`event.kind` 为 `"primary"`、`"compaction"`、`"title"` 或 `"generate"`，取决于发起该请求的流程。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const session = ctx.session
    yield* session.hook("http.request", (event) =>
      Effect.sync(() => {
        event.request.headers.set("x-session-id", event.sessionID)
        if (event.kind === "title") event.request.headers.set("x-priority", "background")
      }),
    )
    yield* session.hook("http.response", (event) =>
      Effect.sync(() => {
        event.response = new Response(event.response.body, {
          status: event.response.status,
          headers: { ...Object.fromEntries(event.response.headers), "x-plugin": "review" },
        })
      }),
    )
  }),
```

通过 WebSocket 流式传输的 provider 每个会话复用一条连接，因此 HTTP hooks 永远不会看到该流量。实验性 `experimental.ws.handshake` hook 在每次模型调用时、选择连接之前运行一次，并暴露连接 `url` 和 `headers`；更改任一都会重新打开 socket。对于 WebSocket 路由回退到的任何请求，HTTP hooks 仍会运行。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.session.hook(
      "experimental.ws.handshake",
      (event) =>
        Effect.gen(function* () {
          event.headers.authorization = `Bearer ${yield* mintToken(event.url)}`
          delete event.headers["api-key"]
        }),
      { providerID: "azure" },
    )
  }),
```

`experimental.ws.send` 和 `experimental.ws.receive` 暴露帧本身：`send` 在 provider 驱动构建出站帧之后运行，`receive` 在每个入站帧被驱动观察到之前运行。hook 返回时 `frame` 持有的内容就是跨线路传输或到达驱动的内容；OpenCode 不会验证它。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.session.hook(
      "experimental.ws.send",
      (event) =>
        Effect.sync(() => {
          const body = JSON.parse(event.frame)
          if (body.type === "response.create") body.metadata = { ...body.metadata, session: event.sessionID }
          event.frame = JSON.stringify(body)
        }),
      { providerID: "openai" },
    )
  }),
```

覆盖对 provider 失败的 retry 决策，或以毫秒为单位替换其延迟。该 hook 在 OpenCode 对失败进行分类并提出其策略之后、调度任何 retry 之前运行。它不会暴露 OpenCode 内部如何执行下一次尝试。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    yield* ctx.session.hook("retry", (event) =>
      Effect.sync(() => {
        if (event.error.status === 429) {
          event.decision = { retry: true, delay: 10_000 }
          return
        }
        if (event.error.type === "provider.invalid-request" && event.attempt === 2) {
          event.decision = { retry: true, delay: 0 }
          return
        }
        if (event.attempt >= 3) event.decision = { retry: false }
      }),
    )
  }),
```

初始 `decision` 是 OpenCode 的策略，因此 hooks 可以让通常终态的 provider 失败变为可重试，或否决提议的 retry。多个 hooks 按注册顺序运行，后运行的 hooks 会看到当前 decision。内置的最大尝试次数仍然是硬限制。`attempt` 是正在提议的物理尝试；初始请求是 attempt `1`，因此首次 retry 是 attempt `2`。无效延迟（`NaN`、无穷大或负值）会回退到计算出的延迟。上下文溢出恢复保持独立，因为它会压缩对话而不是重试同一请求。

#### Reference

```ts
interface SessionHooks {
  readonly context: SessionContext
  readonly compaction: SessionCompaction
  readonly generate: SessionGenerate
  readonly title: SessionTitle
  readonly "model.request": SessionModelRequest
  readonly "http.request": SessionHttpRequest
  readonly "http.response": SessionHttpResponse
  readonly "experimental.ws.handshake": SessionWebSocketHandshake
  readonly "experimental.ws.send": SessionWebSocketSend
  readonly "experimental.ws.receive": SessionWebSocketReceive
  readonly retry: SessionRetry
}

type RetryDecision = { retry: false } | { retry: true; delay: number }

interface SessionRetry {
  readonly sessionID: string
  readonly agent: string
  readonly model: { providerID: string; id: string; variant?: string }
  readonly error: { type: string; message: string; status?: number }
  readonly attempt: number
  decision: RetryDecision
}

interface SessionHookDomain {
  readonly hook: ModelHooks<SessionHooks>
}
```

### Shell

在执行之前修改 shell 命令、工作目录、超时、可执行文件或环境变量。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const shell = ctx.shell
    yield* shell.hook("create.before", (event) =>
      Effect.sync(() => {
        if (event.command === "npm") event.command = "bun"
        event.timeout = Math.min(event.timeout, 60_000)
        event.env.COMPANY_ENV = "development"
      }),
    )
  }),
```

#### Reference

```ts
interface ShellCreateBefore {
  command: string
  cwd: string
  timeout: number
  shell: string
  env: Record<string, string | undefined>
}

interface ShellHooks {
  readonly "create.before": ShellCreateBefore
}

interface ShellHookDomain {
  readonly hook: Hooks<ShellHooks>
}
```
### 工具

before hooks 可以替换输入，或通过 `Tool.Error` 失败。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const tool = ctx.tool
    yield* tool.hook("execute.before", (event) =>
      event.tool === "write"
        ? Effect.fail(new Tool.Error({ message: "Writes are disabled" }))
        : Effect.logDebug("tool input", { tool: event.tool, input: event.input }),
    )
  }),
```

after hooks 可以检查或替换成功结果和失败。

```ts
effect: (ctx) =>
  Effect.gen(function* () {
    const tool = ctx.tool
    yield* tool.hook("execute.after", (event) => {
      if (event.status === "error") return Effect.logWarning("tool failed", { message: event.error.message })
      return Effect.sync(() => {
        event.result = { ...event.result, metadata: { observed: true } }
      })
    })
  }),
```

#### 参考

```ts
interface ToolHooks {
  readonly "execute.before": ToolExecuteBefore
  readonly "execute.after": ToolExecuteAfter
}

interface ToolFailures extends Record<keyof ToolHooks, unknown> {
  readonly "execute.before": Tool.Error
  readonly "execute.after": never
}

interface ToolHookDomain {
  readonly hook: Hooks<ToolHooks, ToolFailures>
}
```

共享的注册类型说明了哪些操作需要插件作用域。

```ts
interface Registration {
  readonly dispose: Effect.Effect<void>
}

type Hooks<Spec, Failures extends Record<keyof Spec, unknown> = Record<keyof Spec, never>> = <Name extends keyof Spec>(
  name: Name,
  callback: (input: Spec[Name]) => Effect.Effect<void, Failures[Name]>,
) => Effect.Effect<Registration, never, Scope.Scope>

type Transform<Input> = (callback: (input: Input) => void) => Effect.Effect<Registration, never, Scope.Scope>
```

## 发布

包插件使用与本地 Effect 插件相同的默认导出。从主入口导出 Effect 实现，并将 `effect` 声明为 `peerDependency`。在 `devDependencies` 中固定 `@opencode/plugin` 所使用的版本，这样开发安装只会得到一份副本。

```json title="package.json"
{
  "name": "opencode-acme-effect-plugin",
  "version": "1.0.0",
  "type": "module",
  "exports": {
    ".": "./src/index.ts"
  },
  "dependencies": {
    "@opencode/plugin": "latest"
  },
  "peerDependencies": {
    "effect": "^4.0.1"
  },
  "devDependencies": {
    "effect": "4.0.1"
  }
}
```

OpenCode 会将 `effect` 的导入、导出的 `effect/*` 子路径以及 `@opencode/plugin`（包括来自插件 `node_modules` 中依赖的导入）重定向到宿主的运行时实例，因此 fiber、logger 和 `Schema` 解析器共享同一份运行时副本。

- 不要将 `effect` 打包进发布的插件产物中。如果使用打包器构建，请将 `effect` 和 `effect/*` 标记为 external。
- 插件及其 `node_modules` 依赖始终针对宿主 OpenCode 发行版的 `effect` 实例执行。请使用与你目标 OpenCode 发行版兼容的 `effect` API 和模块路径；基于其他 `effect` 主版本（例如 Effect 3）构建的依赖也会接收到宿主的 `effect`，因此不受支持。
- 仅提供公开的 `effect` 子路径。导入 Effect 私有 `internal` 模块的插件会加载失败，并在错误中指明该路径。
- 编译后的 OpenCode 二进制文件不包含 Effect 的 HTTP API 文档页面所使用的 Scalar 和 Swagger UI 资源；从插件提供这些页面时会显示一条提示。

包入口导出带有 `effect` 函数的 `Plugin.define`。

```ts title="src/index.ts"
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

export default Plugin.define({
  id: "acme.published",
  effect: (ctx) =>
    Effect.gen(function* () {
      const storage = ctx.storage
      yield* storage.set("installed", true)
    }),
})
```

使用与你目标 OpenCode 发行版兼容的版本，并测试已安装的包，而不是只测试通过 workspace 链接的副本。

```sh
bun pm pack
bun add ./opencode-acme-effect-plugin-1.0.0.tgz
```
