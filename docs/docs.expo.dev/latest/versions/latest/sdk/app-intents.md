---
source_url: https://docs.expo.dev/versions/latest/sdk/app-intents
source_hash: sha256:32e4fe8893015b733f94fd5fc39cc01fbe57d7c04030273a7c92afe23db2fc98
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo AppIntents

一个用于从 Expo 应用暴露 Apple App Intents、Siri、快捷指令、Spotlight 和 Apple Intelligence 入口的库。

iOS、macOS、tvOS

推荐版本：~0.5.20

> **该库目前处于 [alpha](https://docs.expo.dev/more/release-statuses.md#alpha) 阶段，会频繁出现破坏性变更。**

`expo-app-intents` 从你的应用中暴露 Apple App Intents。它把 intent 声明放在 Swift [inline modules](https://docs.expo.dev/modules/inline-modules-reference.md) 中，以便 Apple 在构建时提取元数据时能找到它们。该包提供 JavaScript API、原生调用队列、实体存储、config plugin，以及一个用于存放原生 inline module 代码的起始 **app-intents** 目录。

你无法在运行时从 JavaScript 动态创建 App Intent 类型。请在 Swift 中声明你需要的 `AppIntent` 类型。带参数的 intent 还需要 `AppEntity` 和 `EntityQuery` 类型。如果你的应用暴露快捷指令短语，通常要声明一个 `AppShortcutsProvider`。当应用不使用快捷指令短语时可以省略它，例如只暴露 schema intent 的情况。用这个包把调用投递到 JavaScript，并让动态实体值保持同步。

## Apple Intelligence 支持

借助 `expo-app-intents`，你可以实现 Apple Intelligence 特性，包括[屏幕智能](https://developer.apple.com/documentation/appintents/providing-contextual-cues-to-apple-intelligence-and-siri)。在 iOS 18.4 及更高版本上，你可以标记某个视图所代表的实体，以便 Siri 能对可见内容执行操作。给 [`@expo/ui`](./ui.md) 视图应用 [`appEntityIdentifier()`](./app-intents.md#appintentsappentityidentifierentity-id) 修饰符，或用 [`AppEntityView`](./app-intents.md#appentityview) 包裹 React Native 视图。两者都要求项目使用 Xcode 27 或更高版本编译。在使用更早的 Xcode 构建的项目中，视图仍会正常渲染，但系统无法把它们与该实体关联起来。

## 安装

```sh
# npm
npx expo install expo-app-intents

# yarn
yarn expo install expo-app-intents

# pnpm
pnpm expo install expo-app-intents

# bun
bun expo install expo-app-intents
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

### Agent skill

`expo-app-intents` 包含一个 agent skill，可帮助 AI 编码代理使用这个库。请在你的项目中安装该库及其 skill。如果库已经安装，你也可以运行这条命令：

```sh
# npm
npx --yes @expo/agent-cli@latest install expo-app-intents

# yarn
yarn dlx @expo/agent-cli@latest install expo-app-intents

# pnpm
pnpm dlx @expo/agent-cli@latest install expo-app-intents

# bun
bunx @expo/agent-cli@latest install expo-app-intents
```

关于覆盖 Expo 和 Expo Services 通用内容的 skill，请参阅 [Expo Skills](https://docs.expo.dev/skills.md)。

## 在应用配置中配置

初始化器会为你写入所需的配置：

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": ["expo-app-intents"],
    "experiments": {
      "inlineModules": {
        "watchedDirectories": ["app-intents"]
      }
    }
  }
}
```

如果你使用 **app-intents** 以外的目录，请把同一个目录名传给 config plugin：

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [["expo-app-intents", { "directory": "siri" }]],
    "experiments": {
      "inlineModules": {
        "watchedDirectories": ["siri"]
      }
    }
  }
}
```

## 工作原理

App Intents 与大多数 Expo API 不同，因为 Apple 是在构建时发现它们的。请把描述你的 intent、实体、查询和快捷指令短语的 Swift 类型编译进 app target。Xcode 的 App Intents 元数据处理器随后就能提取它们。`expo-app-intents` 用 Expo inline modules 承载这部分 app-target Swift，并为 JavaScript API、原生存储和事件投递提供一个 Expo 包。

Expo inline modules 会监视生成的 **app-intents** 目录，其中包含归你的应用所有的 Swift 代码：

-   **AppShortcuts.swift** 在所选的示例使用快捷指令短语时定义你具体的 `AppShortcutsProvider`。快捷指令短语是静态元数据。构建会把它们编译进应用，JavaScript 无法动态添加。
-   **AppIntentsSetup.swift** 包含所选特性所需的 app-target 设置。当应用有 `AppShortcutsProvider` 时，该文件会把 `AppShortcuts.updateAppShortcutParameters()` 连接到 `expo-app-intents` 运行时。
-   其余的 Swift 文件定义具体的 `AppIntent`、`AppEntity` 和 `EntityQuery` 类型。它们会被编译进 app target。只有当文件包含 Expo 模块定义时，Expo 才会把该文件注册为模块。

当 intent 运行时，请在它的 `perform()` 方法中完成 Siri 或快捷指令期望的原生工作。然后把该 intent 分发到 JavaScript：

```swift
await AppIntentDispatcher.shared.dispatch(
  name: "orderFood",
  params: ["dishId": .string(dish.id), "dishName": .string(dish.name)]
)
```

`AppIntentDispatcher` 是一个 Swift actor。它先把这次调用记录到原生存储中。如果 JavaScript 运行时已经在观察，它随后会发出一个 `onIntent` 事件。这个过程提供至少一次投递。请按 `id` 处理每次调用，并在应用操作后调用 `removePendingInvocationAsync(id)`。

如果 Siri 或快捷指令在 JavaScript 未运行时运行，该调用会留在待处理队列中。当应用启动时，`useAppIntents()` 会以当前的待处理调用调用你的处理器，并把 `newIntent` 设为 `null`。每个实时调用都会再次以新的调用调用处理器。你也可以用 `getPendingInvocationsAsync()` 读取队列。

带参数的 intent 使用原生实体。例如，restaurant 模板在 Swift 中定义了 `DishEntity` 和 `DishQuery`。JavaScript 通过 `setEntityCatalogAsync('dish', dishes)` 提供当前的菜品列表。原生查询通过 `AppIntentEntityStore.shared` 读取该目录，因此 Siri 和快捷指令可以按标识符、标题或同义词解析口述的值。调用 `setEntityCatalogAsync()` 会替换目录并请求刷新快捷指令参数。只要这些值发生变化，就再次调用它。

schema intent（例如 mail 示例）同样在 app-target Swift 中定义。Apple 把[应用 schema 域](https://developer.apple.com/documentation/appintents/app-schema-domains)分成两组。Apple Intelligence 和 Siri 可以发现遵循 _primary_ 域的类型，例如 `mail`、`photos` 或 `files`。_Shortcuts-specific_ 域（例如 `journal`、`books` 或 `reader`）只出现在快捷指令应用中。

schema intent 不需要快捷指令短语。它对 schema 的遵循本身就使它可被发现。Xcode 在构建时提取 App Intents 元数据，因此 Siri 和快捷指令应用无需在你的 `AppShortcutsProvider` 中有条目就能使用该操作。因此 mail 示例不贡献任何 `AppShortcut`。如果你选择的示例都没有贡献，初始化器就不会写入 **AppShortcuts.swift**。

Xcode 会拒绝 `appShortcuts` 主体中不含任何 `AppShortcut` 的 `AppShortcutsProvider`，报错为 `'AppShortcutsProvider' property 'appShortcuts' requires builder syntax`。当你有短语要声明时，请添加 **AppShortcuts.swift**。

只有当你想要一个编译进应用的启动短语（例如 "Order food in MyApp"）时才添加 `AppShortcut`。你无法有条件地添加短语，因此引用了受可用性限制的 intent 的 provider 必须使用相同的可用性。在这种情况下，可以考虑写一个普通的包装 intent。

系统还必须能够解析 schema 实体。它的默认查询必须是 `EntityStringQuery`，否则该实体必须已被索引。Xcode 在提取 App Intents 元数据时会拒绝普通的 `EntityQuery`。

## 原生 Swift 概念

初始化器提供了可直接使用的 Swift 示例，但 intent 声明归你的应用所有。以下小节介绍用于改造这些示例或编写自己的 intent 的主要原生组成部分。

### 把调用分发到 JavaScript

intent 的 `perform()` 方法在 Swift 中产生 Siri 或快捷指令期望的结果。调用 `AppIntentDispatcher.shared.dispatch()` 还可以为 JavaScript 记录一次调用：

```swift
import AppIntents
internal import ExpoAppIntents

struct SaveNoteIntent: AppIntent {
  static let title: LocalizedStringResource = "Save Note"
  static let openAppWhenRun = true

  @Parameter(title: "Text")
  var text: String

  @MainActor
  func perform() async throws -> some IntentResult & ProvidesDialog {
    await AppIntentDispatcher.shared.dispatch(
      name: "saveNote",
      params: ["text": .string(text)]
    )

    return .result(dialog: "Your note was saved.")
  }
}
```

分发是单向的。它会保存这次调用并立即返回，不会等待 JavaScript，因为 intent 可能在你的应用已关闭时运行。对话框、值或其他面向系统的结果请从 Swift 返回。在 JavaScript 处理器运行时，用它更新应用状态。

`params` 接受兼容 JSON 的 `AppIntentValue` 值：

| Swift value | JavaScript value |
| --- | --- |
| `.string(String)` | `string` |
| `.int(Int)` and `.double(Double)` | `number` |
| `.bool(Bool)` | `boolean` |
| `.array([AppIntentValue])` | array |
| `.object([String: AppIntentValue])` | object |
| `.null` | `null` |

该值类型也支持 Swift 字面量，因此你可以直接使用 `"note"`、`1`、`true`、数组和字典这样的值。

### 在 Swift 中读取动态实体

从 JavaScript 用 `setEntityCatalogAsync()` 发布当前的实体值。你的 Swift `EntityQuery` 通过 `AppIntentEntityStore.shared` 读取同一个目录：

```swift
struct NoteQuery: EntityStringQuery {
  func entities(for identifiers: [String]) async throws -> [NoteEntity] {
    return try await AppIntentEntityStore.shared
      .entities(ofKind: "note", matching: identifiers)
      .map(NoteEntity.init(record:))
  }

  func suggestedEntities() async throws -> [NoteEntity] {
    return try await AppIntentEntityStore.shared
      .entities(ofKind: "note")
      .map(NoteEntity.init(record:))
  }
}
```

kind 字符串必须与传给 `setEntityCatalogAsync()` 的值一致。每个 `AppIntentEntityRecord` 包含一个 `id` 和一个用于展示的 `title`。它还可以包含 `subtitle` 和 `synonyms`。请在诸如 `init(record:)` 的初始化器中把该记录转换为你具体的 `AppEntity`。设备会存储目录，因此请让它们保持紧凑，只发布 Siri 和快捷指令需要的值。

### 捐赠 intent

捐赠（donation）告诉系统用户在你的应用内执行了某个 intent 的操作。系统会从捐赠中学习，之后可以在锁屏、Siri 建议和 Spotlight 中建议该操作。只有 Swift 能创建 intent，因此请让 intent 遵循 `DonatableAppIntent`，并基于 JavaScript 传入的参数构建它。请把这些参数声明为带 `@Field` 属性的 `DonationParams` 记录：

```swift
extension SaveNoteIntent: DonatableAppIntent {
  struct DonationParams: Record {
    @Field(.required) var text: String = ""
  }

  init(donationParams: DonationParams) {
    self.init()
    self.text = donationParams.text
  }
}
```

在你的 `AppIntentsSetup` 模块的 `OnCreate` 中注册该 intent。JavaScript 按注册名进行捐赠。并不要求它与 intent 传给 `dispatch()` 的名称一致，但复用该名称可以让每个 intent 在 JavaScript 中只有一个名字：

```swift
AppIntentDonationRegistry.shared.register("saveNote", as: SaveNoteIntent.self)
```

然后在用户在你的应用中保存笔记后调用 `donateIntentAsync()`。当捐赠不再适用时（例如用户退出登录后）调用 `deleteDonationsAsync()`：

```ts
await AppIntents.donateIntentAsync('saveNote', { text: 'Buy milk' });

await AppIntents.deleteDonationsAsync({ intent: 'saveNote' });
```

当 `DonationParams` 的某个必需字段缺失，或某个字段类型错误时，捐赠会被拒绝。不带参数的 intent 只需遵循 `DonatableAppIntent`。

`donateIntentAsync()` 还会返回一个用于该捐赠的 ID。把它传给 `deleteDonationsAsync({ ids })` 可以只删除该次捐赠。

### 需要时添加快捷指令短语

当你想要编译进应用的启动短语（例如 "Save a note in MyApp"）时，请使用 `AppShortcutsProvider`。

## 用法

安装该包后，在项目根目录运行初始化器：

```sh
npx expo-app-intents init
```

该命令会添加 config plugin，为顶层的 **app-intents** 目录启用 inline modules，并写入起始 Swift 文件。

该命令还会询问要包含哪些示例，并只预选 `minimal`。这个选项写入的 setup 模块不含 intent、快捷指令短语和下面任何示例。传 `--examples` 可以在没有提示的情况下选择示例。该标志也是在非交互运行中选择示例的唯一方式：

```sh
npx expo-app-intents init --examples counter restaurant mail
```

`--examples` 接受 `minimal`、`counter`、`restaurant`、`mail` 或 `all`。`all` 选项会选中本页描述的三个示例。当 `CI` 为 `1` 或 `true`、`EXPO_NONINTERACTIVE` 有值，或标准输入没有连接到交互式终端时，该命令以非交互方式运行。在这些情况下，命令会在不提示的情况下脚手架出 `minimal`。

`init` 会保留所选目录中已有的 Swift 文件。如果你再次运行它以添加另一个示例，请在重新构建前查看命令的警告。某些已有文件可能需要少量手动更新。

传 `--dir` 可以在 **app-intents** 以外的目录生成模块。初始化器会把同一个目录名写入 config plugin 和被监视的目录：

```sh
npx expo-app-intents init --dir siri
```

请像默认的 **app-intents** 目录那样，把 App Intents 目录放在项目根目录。这个位置既便于找到原生声明，也能把它们与应用的其余部分分开。

配合 mail 示例传 `--visual-intelligence` 可以脚手架出它的 Spotlight 集成。这会添加原生代码，使草稿可被搜索，并让系统能够传输和打开草稿。它还会注册 `mailDraft` 实体类型，以便 [`appEntityIdentifier()`](./app-intents.md#appintentsappentityidentifierentity-id) 能够识别视图所代表的草稿。生成的代码扩展了基础 mail 类型，因此无论是否使用该标志，示例的行为都相同。

```sh
npx expo-app-intents init --examples mail --visual-intelligence
```

传 `--donations` 可以脚手架出让 JavaScript 为所选示例的 intent 进行[捐赠](./app-intents.md#donate-an-intent)的原生代码。这会为每个示例 intent 添加一个 `DonatableAppIntent` 扩展，并在 **AppIntentsSetup.swift** 中以它们分发的名称（例如 `orderFood`）注册这些 intent。交互式提示会在你选完示例后询问此事。与 `--visual-intelligence` 一样，生成的代码扩展了基础类型，因此每个示例无论是否使用该标志，行为都相同。

```sh
npx expo-app-intents init --examples restaurant --donations
```

然后重新构建原生项目：

```sh
npx expo prebuild -p ios
npx expo run:ios
```

你的应用现在已配置好可以使用 App Intents。取决于所选的示例，你可以添加处理器，或从 JavaScript 填充 App Intents：

#### 把屏幕上的视图连接到实体

在 iOS 18.4 及更高版本上，`appEntityIdentifier()` 告诉 Siri 某个 [`@expo/ui`](./ui.md) SwiftUI 视图代表哪个实体，`AppEntityView` 对 React Native 视图起到相同作用。两者都要求项目使用 Xcode 27 或更高版本编译，因为它们使用的 Apple API 在更早的 SDK 中不可用。请在原生注册、JavaScript 目录和视图中使用相同的实体类型和标识符。

`--visual-intelligence` 的 mail 示例在 **AppIntentsSetup.swift** 中注册 `mailDraft`：

```swift
OnCreate {
  if #available(iOS 18.0, *) {
    AppEntityIdentifierRegistry.shared.registerIndexed(
      "mailDraft",
      as: MailDraftEntity.self
    )
  }
}
```

`registerIndexed()` 让标识符对屏幕智能可用，并让 Spotlight 与实体目录保持同步。自定义的已索引实体必须遵循 `IndexedEntity` 和 `AppIntentEntityRecordConvertible`。要在不做 Spotlight 索引的情况下支持屏幕智能，请改用 `AppEntityIdentifierRegistry.shared.register()` 注册该实体。

从 JavaScript 用相同的 `mailDraft` 类型发布该实体：

```ts
await AppIntents.setEntityCatalogAsync('mailDraft', [
  {
    id: 'release-notes',
    title: 'Release notes for review',
    subtitle: 'The release notes are ready for a final pass.',
  },
]);
```

然后把匹配的类型和标识符附加到 `@expo/ui` 视图上：

```tsx
import { Column, Host, Text } from '@expo/ui';
import * as AppIntents from 'expo-app-intents';

export function MailDraftCard({ draft }: { draft: { id: string; subject: string } }) {
  return (
    <Host matchContents={{ vertical: true }}>
      <Column modifiers={[AppIntents.appEntityIdentifier('mailDraft', draft.id)]}>
        <Text>{draft.subject}</Text>
      </Column>
    </Host>
  );
}
```

若要改为标记 React Native 视图，请用相同的类型和标识符把它们包裹在 `AppEntityView` 中：

```tsx
import { Text } from 'react-native';
import * as AppIntents from 'expo-app-intents';

export function MailDraftCard({ draft }: { draft: { id: string; subject: string } }) {
  return (
    <AppIntents.AppEntityView entity="mailDraft" entityId={draft.id}>
      <Text>{draft.subject}</Text>
    </AppIntents.AppEntityView>
  );
}
```

在更早的 iOS 版本上、在使用早于 27 的 Xcode 版本编译的项目中，或在该类型未注册时，这两种视图仍会正常渲染。在这些情况下，系统无法把视图与该实体关联起来，`expo-app-intents` 会记录一次警告。

#### 处理 counter 示例

counter 示例分发一个 `increaseCounter` 调用。在应用根部附近挂载一次该 hook。它随后就能处理 JavaScript 未运行时捕获的待处理调用，以及应用运行期间收到的实时调用。

投递是至少一次的，因此同一个调用可能多次到达你的处理器。一个调用会留在待处理队列中，直到 `removePendingInvocationAsync(id)` 成功完成。每次实时投递都会给出该队列的一份新快照。

请把你已经应用过的调用标识符保存在一个 ref 中并跳过它们。restaurant 和 mail 示例使用相同的防护。ref 只在单个会话内对调用去重。如果 `removePendingInvocationAsync()` 失败，该调用会在下次启动时仍处于待处理状态，你的处理器会再次应用它。当你无法安全地重复应用某个操作时，请持久化已处理的标识符。队列最多保存 100 个调用，满了会丢弃最旧的以腾出空间。从不移除调用的应用最终会丢失它们。

```tsx
import { useRef, useState } from 'react';
import { Text, View } from 'react-native';
import * as AppIntents from 'expo-app-intents';

export function CounterIntentHandler() {
  const [count, setCount] = useState(0);
  const [lastIntentId, setLastIntentId] = useState<string | null>(null);
  const handledIds = useRef(new Set<string>());

  AppIntents.useAppIntents(async pendingIntents => {
    for (const invocation of pendingIntents) {
      if (invocation.name !== 'increaseCounter' || handledIds.current.has(invocation.id)) {
        continue;
      }
      handledIds.current.add(invocation.id);

      setCount(value => value + 1);
      setLastIntentId(invocation.id);
      await AppIntents.removePendingInvocationAsync(invocation.id);
    }
  });

  return (
    <View>
      <Text>Counter: {count}</Text>
      {lastIntentId ? <Text>Last opened by Siri: {lastIntentId}</Text> : null}
    </View>
  );
}
```

#### 处理 restaurant 示例

restaurant 示例使用动态的 `dish` 实体目录。在应用启动后从 JavaScript 播种该目录，然后处理 `orderFood` 调用。调用 `setEntityCatalogAsync()` 会替换原生目录并刷新快捷指令参数。Siri 和快捷指令随后就能按标识符、标题或同义词解析菜品。请处理被拒绝的 promise，这样目录更新失败会出现在你的日志中，而不是变成未处理的拒绝。

```tsx
import { useEffect, useRef, useState } from 'react';
import { Text, View } from 'react-native';
import * as AppIntents from 'expo-app-intents';

const dishes = [
  { id: 'margherita-pizza', title: 'Margherita Pizza', synonyms: ['margherita', 'pizza'] },
  { id: 'spaghetti-carbonara', title: 'Spaghetti Carbonara', synonyms: ['carbonara'] },
  { id: 'tiramisu', title: 'Tiramisu', synonyms: ['dessert'] },
];

export function RestaurantIntentHandler() {
  const [latestOrder, setLatestOrder] = useState<string | null>(null);
  const handledIds = useRef(new Set<string>());

  useEffect(() => {
    AppIntents.setEntityCatalogAsync('dish', dishes).catch(error =>
      console.warn('Could not publish the dish catalog.', error)
    );
  }, []);

  AppIntents.useAppIntents(async pendingIntents => {
    for (const invocation of pendingIntents) {
      if (invocation.name !== 'orderFood' || handledIds.current.has(invocation.id)) {
        continue;
      }
      handledIds.current.add(invocation.id);

      setLatestOrder(String(invocation.params.dishName || invocation.params.dishId));
      await AppIntents.removePendingInvocationAsync(invocation.id);
    }
  });

  return (
    <View>
      <Text>{latestOrder ? `Latest order: ${latestOrder}` : 'No orders yet.'}</Text>
    </View>
  );
}
```

#### 处理 mail 示例

mail 示例采用 Apple 的 `mail` schema 域，且没有快捷指令短语。你可以通过 Siri、Apple Intelligence 或快捷指令应用触达这两个 intent。`createMailDraft` 发送 `id`、`subject`、`body`、`recipients` 和 `attachmentCount`。`deleteMailDrafts` 发送 `ids` 数组。由于删除是破坏性操作，该 schema 要求本地设备认证，并在 intent 运行前显示确认。

`DeleteDraftIntent` 接受 `MailDraftEntity` 值组成的数组，因此一次调用可以删除多个草稿。`MailDraftEntityQuery` 从 `mailDraft` 目录解析这些实体。只要你的草稿发生变化就发布目录。否则 Siri 和快捷指令应用无法提供草稿，删除 intent 也无法运行。每条记录把 `title` 映射到主题、`subtitle` 映射到正文。原生存储会在重启后保留目录，因此不要在草稿加载完成前发布空目录。

请给每条记录一个非空的 `title`。当任何实体的 `id` 或 `title` 为空时，`setEntityCatalogAsync()` 会拒绝该目录，因为 Siri 无法解析该实体。拒绝会丢弃整个更新，并保留先前的目录。没有主题创建的草稿会提供空的 `subject` 字符串，而不是 `undefined`。回退请使用 `||` 而不是 `??`，因为 `??` 会保留空字符串。

```tsx
import { useEffect, useRef, useState } from 'react';
import { FlatList, Text } from 'react-native';
import * as AppIntents from 'expo-app-intents';

type MailDraft = {
  id: string;
  subject: string;
  body: string;
};

export function MailIntentHandler() {
  const [drafts, setDrafts] = useState<MailDraft[]>([]);
  const handledIds = useRef(new Set<string>());
  const hasPublished = useRef(false);

  useEffect(() => {
    // The native catalog outlives the app, but `drafts` starts empty, so publishing on the
    // first render would clear a catalog written by an earlier launch. Wait for a draft.
    if (drafts.length === 0 && !hasPublished.current) {
      return;
    }
    hasPublished.current = true;

    AppIntents.setEntityCatalogAsync(
      'mailDraft',
      drafts.map(draft => ({ id: draft.id, title: draft.subject, subtitle: draft.body }))
    ).catch(error => console.warn('Could not publish the mail draft catalog.', error));
  }, [drafts]);

  AppIntents.useAppIntents(async pendingIntents => {
    for (const invocation of pendingIntents) {
      const isMailIntent =
        invocation.name === 'createMailDraft' || invocation.name === 'deleteMailDrafts';

      if (!isMailIntent || handledIds.current.has(invocation.id)) {
        continue;
      }
      handledIds.current.add(invocation.id);

      if (invocation.name === 'createMailDraft') {
        const body = String(invocation.params.body ?? '');
        const draft = {
          id: String(invocation.params.id || invocation.id),
          // Use `||`, not `??`: a draft with no subject arrives as an empty string.
          subject: String(invocation.params.subject || body.slice(0, 40) || 'No subject'),
          body,
        };

        setDrafts(current => [draft, ...current]);
      } else {
        const ids = new Set((invocation.params.ids as string[] | undefined) ?? []);

        setDrafts(current => current.filter(draft => !ids.has(draft.id)));
      }

      await AppIntents.removePendingInvocationAsync(invocation.id);
    }
  });

  return (
    <FlatList
      data={drafts}
      keyExtractor={draft => draft.id}
      renderItem={({ item }) => (
        <Text>
          {item.subject}: {item.body}
        </Text>
      )}
    />
  );
}
```

```tsx Basic example
import * as AppIntents from 'expo-app-intents';

export function AppIntentHandler() {
  AppIntents.useAppIntents(async (pendingIntents, newIntent) => {
    for (const invocation of pendingIntents) {
      switch (invocation.name) {
        case 'increaseCounter':
          console.log('Increase counter:', invocation.id === newIntent?.id);
          break;
        case 'orderFood':
          console.log('Dish:', invocation.params.dishName, invocation.id === newIntent?.id);
          break;
      }

      await AppIntents.removePendingInvocationAsync(invocation.id);
    }
  });

  return null;
}
```

从 JavaScript 为带参数的 intent 提供动态值：

```ts
await AppIntents.setEntityCatalogAsync('dish', [
  { id: 'margherita-pizza', title: 'Margherita Pizza', synonyms: ['margherita', 'pizza'] },
  { id: 'spaghetti-carbonara', title: 'Spaghetti Carbonara', synonyms: ['carbonara'] },
]);
```

生成的实体查询通过 `await AppIntentEntityStore.shared.entities(ofKind:)` 读取这些值。Siri 和快捷指令随后就能把它们作为 intent 参数提供和解析。

在实体上设置 `hideInSpotlight` 可以让它不出现在 Spotlight 索引中，同时仍可被解析。Siri 仍能把它作为参数提供，并按标识符打开它：

```ts
await AppIntents.setEntityCatalogAsync('mailDraft', [
  { id: 'release-notes', title: 'Release notes for review' },
  { id: 'salary-review', title: 'Salary review', hideInSpotlight: true },
]);
```

该标志只对用 `registerIndexed` 原生注册的实体生效。切换它会在下次发布目录时生效，已经建立索引的实体会被移除。若要让实体完全远离 Siri，请改为把它排除在目录之外。未发布的实体无法被提供、匹配或解析。

经典 App Shortcut 短语最多只能插入一个非数组参数。生成的 restaurant 下单示例声明了四个短语：

```swift
"Place an order in \(.applicationName)",
"Order food in \(.applicationName)",
"Order \(\.$dish) in \(.applicationName)",
"Place an order for \(\.$dish) in \(.applicationName)"
```

前两个短语不插入参数，因此 Siri 会询问你想要哪道菜。后两个短语插入 `dish` 参数。该参数让 Siri 可以执行一次性命令，例如 "Order Tiramisu in MyApp"。带参数的短语可以在快捷指令中创建预填好的磁贴。如果旧版本的构建创建了使用过期参数值的磁贴，请删除它，以便 iOS 能依据当前的应用元数据重新创建。

## 平台限制

-   原生运行时支持 iOS 16.4 及更高版本、tvOS 16.4 及更高版本，以及 macOS 13.4 及更高版本。`expo-app-intents` 在 Expo Go 中不可用。
-   本页的初始化器、内置示例和构建命令都以 iOS 为重点。个别 App Intents API 和 schema 域可能需要更高版本的操作系统，或在其他 Apple 平台上不可用。
-   App Shortcut 短语会被编译进应用，无法从 JavaScript 动态添加。
-   每个 App Shortcut 短语都必须包含 `\(.applicationName)`。
-   单个 App Shortcut 短语最多只能插入一个非数组参数。
-   应用最多可以定义 10 个 App Shortcut。
-   schema 示例要求 iOS 18 或更高版本，并且必须匹配 Apple [支持的 App Intent 域](https://developer.apple.com/documentation/appintents/app-schema-domains)之一。只有 primary 域能被 Apple Intelligence 和 Siri 发现。
-   某些 schema 要求的 iOS 版本高于其所属域。例如 `.mail.openDraft` 和 `.system.open` 要求 iOS 27 或更高版本。

## 其他资源

先看 `npx expo-app-intents init` 生成的 counter 示例。它演示了 JavaScript 与 Swift 运行时之间的基本连接。然后用 restaurant 和 mail 示例了解动态实体和 schema intent。

可以使用以下 Apple 资源进一步了解 App Intent 开发：

-   [加速应用与 App Intents 的交互](https://developer.apple.com/documentation/appintents/acceleratingappinteractionswithappintents)
-   [代码随讲：让你的应用可供 Siri 使用](https://developer.apple.com/videos/play/wwdc2026/344/)
-   [让操作和内容可被 Apple Intelligence 发现](https://developer.apple.com/documentation/AppIntents/making-actions-and-content-discoverable-by-apple-intelligence)

## API

```ts
import * as AppIntents from 'expo-app-intents';
```

## 组件

### `AppEntityView`

支持平台：iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[AppEntityViewProps](./app-intents.md#appentityviewprops)\>

一个包装器，把它的内容与某个 App Entity 关联起来，使 Apple Intelligence 和 Siri 能够理解屏幕上可见的是哪个实体。请把它用在 React Native 视图外面；对于 `@expo/ui` 视图，请改用 [`appEntityIdentifier()`](./app-intents.md#appintentsappentityidentifierentity-id) 修饰符。

> **注意：** 实体关联要求 iOS 18.4 或更高版本，以及使用 Xcode 27 或更高版本编译的项目。当这些要求不满足、在其他平台上或原生模块不可用时，子节点仍会正常渲染。

一个 UIKit 包装器的 props，用于把屏幕上显示的内容与一个 App Entity 关联起来。

AppEntityViewProps

### `entity`

支持平台：iOS。

类型：`string`

原生注册的应用特定实体类型，例如 `person` 或 `dish`。

### `entityId`

支持平台：iOS。

类型：`string`

来自匹配的 App Intents 实体目录的稳定实体 id。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## Hooks

### `useAppIntents(handler)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `handler` | [AppIntentsHandler](./app-intents.md#appintentshandler) |

  

先用 JavaScript 未运行时记录的待处理调用调用一次 `handler`，然后对组件挂载期间收到的每个新调用各调用一次。

对于初始的待处理快照，`newIntent` 为 `null`。后续调用会包含当前的待处理快照，以及触发该调用的新调用。初始调用总是最先投递，新调用按到达顺序逐个投递。待处理调用不会被自动移除。处理器必须在处理完每个调用后调用 [`removePendingInvocationAsync(id)`](./app-intents.md#appintentsremovependinginvocationasyncid)。队列最多保存 100 个调用，一旦满了就会丢弃最旧的以腾出空间，因此从不移除调用的处理器最终确实会丢失调用。

当 App Intents 不可用时，该 hook 会以一个空快照调用处理器，并且不再调用它。

返回：`void`

## 方法

### `AppIntents.appEntityIdentifier(entity, id)`

支持平台：iOS。

| Parameter | Type |
| --- | --- |
| `entity` | `string` |
| `id` | `string` |

  

返回一个 ExpoUI SwiftUI 修饰符配置，它把一个视图与某个 AppEntity 标识符绑定。

`entity` 值必须从 app-target Swift 通过 `AppEntityIdentifierRegistry.shared.register(_:as:)` 或 `AppEntityIdentifierRegistry.shared.registerIndexed(_:as:)` 注册。

> **注意：** 实体关联要求 iOS 18.4 或更高版本，以及使用 Xcode 27 或更高版本编译的项目。否则视图会正常渲染，但不带该关联。

返回：`AppEntityIdentifierModifier`

### `AppIntents.clearPendingInvocationsAsync()`

支持平台：iOS、macOS、tvOS。

移除所有待处理调用。当 App Intents 不可用时不执行任何操作。

返回：`Promise<void>`

### `AppIntents.deleteDonationsAsync(filter)`

支持平台：iOS。

| Parameter | Type |
| --- | --- |
| `filter` | [AppIntentDonationFilter](./app-intents.md#appintentdonationfilter) |

  

删除通过 [`donateIntentAsync()`](./app-intents.md#appintentsdonateintentasyncname-params) 做出的捐赠，使系统不再建议它们。当捐赠所指的内容已不存在时（例如用户删除了订单，或用户退出登录），请删除这些捐赠。

返回的 promise 会以被删除捐赠的 ID 兑现；当 App Intents 不可用时以空数组兑现。当 `filter` 指定了未注册的 intent 或实体、包含无法读取的 ID，或包含无法转换为该实体 ID 类型的实体 `id` 时，promise 会被拒绝。在这些情况下不会删除任何内容。使用 `ids` 时，会尝试每个 ID。当系统删除其中一个或多个失败时，promise 会以列出已删除 ID 和未删除 ID 的错误被拒绝。使用 `intent` 或 `entity` 时，若系统删除失败，promise 会以系统错误被拒绝。

返回：`Promise<string[]>`

### `AppIntents.donateIntentAsync(name, params)`

支持平台：iOS。

| Parameter | Type |
| --- | --- |
| `name` | `string` |
| `params`(optional) | Record<string, [AppIntentJSONValue](./app-intents.md#appintentjsonvalue)\> |

  

告诉系统用户刚刚在你的应用中执行了某个 App Intent 的操作，例如在某个界面上点餐，而不是通过 Siri。系统会从捐赠中学习，之后可以在锁屏、Siri 建议和 Spotlight 中建议该操作。

`name` 必须从 app-target Swift 通过 `AppIntentDonationRegistry.shared.register(_:as:)` 注册，且注册在一个遵循 `DonatableAppIntent` 的 intent 上。原生代码会把 `params` 转换为该 intent 的 `DonationParams` 记录，intent 会在它的 `init(donationParams:)` 中依据该记录构建自身。

返回的 promise 会以一个用于该捐赠的 ID 兑现（[`deleteDonationsAsync()`](./app-intents.md#appintentsdeletedonationsasyncfilter) 接受它）；当 App Intents 不可用时以 `null` 兑现。当没有 intent 以 `name` 注册、`params` 缺少记录的必需字段或某个字段类型错误、无法从记录构建 intent，或系统记录捐赠失败时，它会被拒绝。

> **注意：** 该 ID 是系统捐赠标识符的编码形式。只在需要时保存它。iOS 更新可能改变系统编码标识符的方式，在此类更新之前保存的 ID 之后可能被拒绝。要在没有保存 ID 的情况下删除捐赠，请按 `intent` 或按 `entity` 删除。

返回：`Promise<string | null>`

### `AppIntents.getEntityCatalogAsync(kind)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `kind` | `string` |

  

返回给定类型的当前实体目录。当该类型从未发布过或 App Intents 不可用时，返回的 promise 会以空数组兑现。

当存储的目录无法读取时，返回的 promise 会被拒绝。

返回：`Promise<AppIntentEntity[]>`

### `AppIntents.getPendingInvocationsAsync()`

支持平台：iOS、macOS、tvOS。

返回尚未从待处理队列中移除的调用，最旧的在前。当 App Intents 不可用时，返回的 promise 会以空数组兑现。

队列最多保存 100 个调用。从不移除它们的应用只保留最新的 100 个。

当存储的队列无法读取时，返回的 promise 会被拒绝。在这种情况下，队列中等待的调用不会被投递。之后队列会从空开始，因此后续调用会成功。

返回：`Promise<AppIntentInvocation[]>`

### `AppIntents.isAvailable()`

支持平台：iOS、macOS、tvOS。

返回此设备上 App Intents 是否可用。在 Android 和 web 上返回 `false`。

返回：`boolean`

### `AppIntents.refreshShortcutsAsync()`

支持平台：iOS、macOS、tvOS。

请求系统重新评估 App Shortcut 短语和参数值。

当 App Intents 不可用时，返回的 promise 会以 `UnavailabilityError` 被拒绝。当应用没有可刷新的 `AppShortcutsProvider` 时，它也会被拒绝。用 [`setEntityCatalogAsync()`](./app-intents.md#appintentssetentitycatalogasynckind-entities) 发布目录同样会刷新快捷指令。

返回：`Promise<void>`

### `AppIntents.reindexEntitiesAsync(kind)`

支持平台：iOS。

| Parameter | Type |
| --- | --- |
| `kind`(optional) | `string` |

  

根据存储的实体目录重建 Spotlight 索引，无论目录是否发生变化。`setEntityCatalogAsync` 已经会让索引保持同步，因此只有当一个索引不再与目录匹配时才需要它：被系统逐出的索引，或因应用更新改变了实体自我描述方式而变得陈旧的索引。

传入 `kind` 可重建一个目录，省略它则重建所有用 `registerIndexed` 原生注册的类型。没有已索引注册的类型会被忽略。

当目录无法读取或索引无法写入时会被拒绝，因为这是重试路径，而要求重建的调用方没有其他途径得知重建未发生。在报告第一个失败之前会尝试所有类型，因此一个无法读取的目录不会跳过其余部分。重建失败的类型会在下一次 `setEntityCatalogAsync` 时重试，即使它发布的目录未发生变化。

返回：`Promise<void>`

### `AppIntents.removePendingInvocationAsync(id)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

移除一个已处理的调用，使它不再被投递或作为待处理返回。当 App Intents 不可用时不执行任何操作。

当存储的队列无法读取或写入时，返回的 promise 会被拒绝。由无法读取队列导致的拒绝会留下空的待处理状态。原生层会把无法读取的数据放到一边，因此它会移除队列中等待的所有调用，而不只是这一个。

返回：`Promise<void>`

### `AppIntents.setEntityCatalogAsync(kind, entities)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `kind` | `string` |
| `entities` | [AppIntentEntity[]](https://docs.expo.dev/versions/latest/sdk/app-intents.md#appintententity) |

  

替换给定类型的实体目录，并请求系统依据新值重新训练带参数的快捷指令短语。用 `registerIndexed` 原生注册的实体，其 Spotlight 索引也会依据新目录重建。

发布与已存储目录相同的目录不会做任何事，因此应用可以安全地在每次启动时调用该函数。

原生存储使用 `UserDefaults`，它最适合紧凑的目录。对于大型数据集（例如成千上万个联系人或歌曲），应用应在本地存储完整数据，只发布 Siri 和快捷指令需要的那一部分。

当 `kind` 或某个实体无效时，返回的 promise 会被拒绝，先前的目录仍然可用。当 `kind` 为空或只包含空白字符时，它无效。当实体的 `id` 或 `title` 为空或只包含空白字符时，该实体无效。当目录中另一个实体具有相同 `id` 时，该实体同样无效。

返回：`Promise<void>`

### `AppIntents.withAppIntents(config, props)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `config` | [ExpoConfig](https://github.com/expo/expo/blob/main/packages/%40expo/config-types/src/ExpoConfig.ts) |
| `props` | `void \| Props` |

  

返回：`ExpoConfig`

## 事件订阅

### `AppIntents.addAppIntentListener(listener)`

支持平台：iOS、macOS、tvOS。

| Parameter | Type |
| --- | --- |
| `listener` | (invocation: [AppIntentInvocation](./app-intents.md#appintentinvocation)) => void |

  

添加一个监听器，用于接收 JavaScript 在观察期间分发的实时 App Intent 调用。

> JavaScript 未运行时记录的待处理调用可以通过 [`getPendingInvocationsAsync()`](./app-intents.md#appintentsgetpendinginvocationsasync) 或 [`useAppIntents()`](./app-intents.md#useappintentshandler) 获取。

返回：`EventSubscription`

## 接口

### `AppIntentsHandler`

支持平台：iOS、macOS、tvOS。

处理待处理调用的一份快照。在初始调用之后，它还会收到触发该处理器的新调用。

## 类型

### `AppEntityIdentifierModifier`

支持平台：iOS、macOS、tvOS。

一个 ExpoUI 修饰符配置，把 SwiftUI 视图与某个 AppEntity 标识符关联起来。

它基于 `@expo/ui` 自己的 `ModifierConfig` 构建，而不是重述它的形状，这样 `modifiers` 属性所接受内容的变更在这里会成为类型错误，而不是被 ExpoUI 在运行时拒绝的值。

类型：`ModifierConfig`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| $type | `'appEntityIdentifier'` | - |
| entity | `string` | 原生注册的应用特定实体类型，例如 `person` 或 `dish`。 |
| id | `string` | 来自匹配的 App Intents 实体目录的稳定实体 id。 |

### `AppIntentDonationFilter`

支持平台：iOS、macOS、tvOS。

选择 `deleteDonationsAsync()` 要删除的捐赠。传入以下形式之一：

-   `{ ids }` 删除具有给定 ID 的捐赠，这些 ID 由 `donateIntentAsync()` 返回。
-   `{ intent }` 删除以该名称注册的 intent 类型的所有捐赠。当一个 intent 类型注册了多个名称时，这也会删除以其他名称做出的捐赠。
-   `{ entity, id }` 删除所有引用给定实体的捐赠。`entity` 值必须通过 `AppEntityIdentifierRegistry.shared.register(_:as:)` 或 `AppEntityIdentifierRegistry.shared.registerIndexed(_:as:)` 注册。

类型：如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| ids | `string[]` | - |

或如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| intent | `string` | - |

或如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| entity | `string` | - |
| id | `string` | - |

### `AppIntentEntity`

支持平台：iOS、macOS、tvOS。

表示一个暴露给 App Intents 参数查询的实体。

| Property | Type | Description |
| --- | --- | --- |
| hideInSpotlight(optional) | `boolean` | 支持平台：iOS。是否让该实体不出现在 Spotlight 索引中。它仍可被解析，因此 Siri 仍能把它作为参数提供并按标识符打开它——只是无法被搜索到。仅对用 `registerIndexed` 原生注册的实体生效。默认为 `false`。 |
| id | `string` | 用稳定值标识该实体。 |
| metadata(optional) | `Record<string, string>` | 由原生 AppEntity 实现消费的应用特定字符串元数据。 |
| subtitle(optional) | `string` | 为消歧界面指定可选的次级文本。 |
| synonyms(optional) | `string[]` | 提供可解析到该实体的其他口述名称。 |
| title | `string` | 指定 Siri 和快捷指令应用展示并与语音匹配的显示名称。 |

### `AppIntentInvocation`

支持平台：iOS、macOS、tvOS。

一次记录下来的 App Intent 调用。

原生层会持久化每次调用，直到 `removePendingInvocationAsync` 将其移除。投递是至少一次的，因此处理器必须对每个 `id` 保持幂等。

| Property | Type | Description |
| --- | --- | --- |
| createdAt | `number` | 以 Unix 毫秒时间戳表示该 intent 运行的时间。 |
| id | `string` | 标识这次调用。调用方在处理完该调用后用它来移除该调用。 |
| name | `string` | 包含在 Swift 中传给 `await AppIntentDispatcher.shared.dispatch(name:params:)` 的调用名称。 |
| params | `Record<string, unknown>` | 包含从原生 intent 传入的参数。 |

### `AppIntentJSONValue`

支持平台：iOS、macOS、tvOS。

可以作为 App Intent 参数传入的值：JSON 能表示的任何内容。

类型：`string` 或 `number` 或 `boolean` 或 `null` 或如下形式的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| key[(index signature)](https://www.typescriptlang.org/docs/handbook/2/objects.html#index-signatures) | [AppIntentJSONValue](./app-intents.md#appintentjsonvalue) | - |

### `ExpoAppIntentsModuleEvents`

支持平台：iOS、macOS、tvOS。

| Property | Type | Description |
| --- | --- | --- |
| onIntent | (invocation: [AppIntentInvocation](./app-intents.md#appintentinvocation)) => void | - |
