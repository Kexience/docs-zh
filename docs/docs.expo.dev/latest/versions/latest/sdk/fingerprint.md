---
source_url: https://docs.expo.dev/versions/latest/sdk/fingerprint
source_hash: sha256:ed0f832cbad9aac699973161e21a4532522e58e44cde8a70b1ff184cdac12b07
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Fingerprint

一个用于为 React Native 项目生成 fingerprint 的库。

Node

推荐版本：~0.22.0

`@expo/fingerprint` 提供了一套 API，用于生成项目的 fingerprint（哈希），以便判断应用的 native 层与 JavaScript 层是否兼容。哈希计算是可配置的，但默认情况下由应用依赖、自定义 native 代码、native 工程文件和配置的哈希推导而来。

## 安装

默认情况下，`@expo/fingerprint` 会随 [`expo`](./expo.md) 和 [`expo-updates`](./updates.md) 一起安装。

如果你希望把 `@expo/fingerprint` 作为独立包使用，可以通过运行以下命令安装：

```sh
# npm
npx expo install @expo/fingerprint

# yarn
yarn expo install @expo/fingerprint

# pnpm
pnpm expo install @expo/fingerprint

# bun
bun expo install @expo/fingerprint
```

## CLI 用法

```sh
# npm
npx @expo/fingerprint --help

# yarn
yarn dlx @expo/fingerprint --help

# pnpm
pnpm dlx @expo/fingerprint --help

# bun
bunx @expo/fingerprint --help
```

## 配置

`@expo/fingerprint` 提供了对大多数项目都适用的默认值，同时也提供了几种配置 fingerprint 生成过程的方式，以便更好地贴合你的应用结构与工作流。

### .fingerprintignore

**\.fingerprintignore** 放在项目根目录，是一种类似 [**.gitignore**](https://git-scm.com/docs/gitignore#_pattern_format) 的忽略机制，用于把文件排除在哈希计算之外。所有模式路径都相对于项目根目录。它的行为类似，但改用 `minimatch` 做模式匹配，因此存在一些[限制](./fingerprint.md#limitations)（参见 [Options](./fingerprint.md#options) 下 `ignorePaths` 的文档）。

下面是一个 **\.fingerprintignore** 配置示例：

```ignore .fingerprintignore
# Ignore the entire android directory
android/**/*

# Ignore the entire ios directory but still keep ios/Podfile and ios/Podfile.lock
ios/**/*
!ios/Podfile
!ios/Podfile.lock

# Ignore specific package in node_modules
node_modules/some-package/**/*

# Same as above but having broader scope because packages may be nested
**/node_modules/some-package/**/*
```

### fingerprint.config.js

**fingerprint.config.js** 放在项目根目录，允许你指定超出 **\.fingerprintignore** 可配置范围的哈希计算配置。支持的配置项见 [Config](./fingerprint.md#config)、[`FingerprintPreset`](./fingerprint.md#fingerprintpreset) 和 [`SourceSkips`](./fingerprint.md#sourceskips)。

下面是一个 **fingerprint.config.js** 配置示例，假设你已把 `@expo/fingerprint` 安装为直接依赖：

```js fingerprint.config.js
/** @type {import('@expo/fingerprint').Config} */
const config = {
  // Uncomment to switch presets (the default is 'balanced'). See FingerprintPreset for the options.
  // preset: 'strict',
  sourceSkips: [
    'ExpoConfigRuntimeVersionIfString',
    'ExpoConfigVersions',
    'PackageJsonAndroidAndIosScriptsIfNotContainRun',
  ],
};
module.exports = config;
```

如果你通过 `expo` 间接使用 `@expo/fingerprint`（此时 `@expo/fingerprint` 是作为传递依赖安装的），可以从 `expo/fingerprint` 导入 fingerprint：

```js
/** @type {import('expo/fingerprint').Config} */
```

#### 进阶：在 fingerprint 哈希前自定义 sources

某些情况下，你可能希望在生成 fingerprint 之前对 sources 做定制。例如：

-   你想从应用配置中移除敏感数据。
-   你想稳定应用配置中的动态值。
-   你想把文件哈希转换为稳定的值。

为此，可以在 **fingerprint.config.js** 文件中使用 `fileHookTransform` 选项，在哈希之前转换 sources。更多细节参见 [`fileHookTransform` 选项](./fingerprint.md#filehooktransformfunctionsource-chunk-isendoffile-encoding)。

```js fingerprint.config.js
const assert = require('node:assert');

const fileChunkMap = {};

/** @type {import('@expo/fingerprint').Config} */
const config = {
  fileHookTransform: (source, chunk, isEndOfFile, encoding) => {
    // Remove the "updates" section from the app config
    if (source.type === 'contents' && source.id === 'expoConfig') {
      assert(isEndOfFile, 'contents source is expected to have single chunk.');
      const config = JSON.parse(chunk);
      delete config.updates;
      return JSON.stringify(config);
    }

    // Transform content sources to an empty string
    if (source.type === 'contents' && source.id === 'packageJson:scripts') {
      return '';
    }

    // Transform a file source by replacing dynamic values
    if (source.type === 'file' && source.filePath === 'eas.json') {
      return chunk.toString().replace(/MyApp-Dev/g, 'MyApp');
    }

    // Transform a large file that is processed in multiple chunks
    // To get the full file, buffer all chunks and return them all at once
    if (source.type === 'file' && source.filePath === 'assets/large-image.jpg') {
      let receivedBuffer = fileChunkMap[source.filePath] ?? Buffer.alloc(0);
      if (chunk != null) {
        const buffer = typeof chunk === 'string' ? Buffer.from(chunk, encoding) : chunk;
        receivedBuffer = Buffer.concat([receivedBuffer, buffer]);
        fileChunkMap[source.filePath] = receivedBuffer;
      }
      if (!isEndOfFile) {
        return null;
      }
      fileChunkMap[source.filePath] = null;
      // The full payload is available here and you can transform it as needed.
      receivedBuffer = receivedBuffer.toString().replace(/SensitiveData/g, 'StableData');
      return receivedBuffer;
    }

    // For other sources, just return the chunk
    return chunk;
  },
};

module.exports = config;
```

## 限制

#### 对 @expo/config-plugins 原始函数（raw function）的支持有限

在使用带原始函数的 config plugin 时，有必要了解一些限制，尤其是在 fingerprint 的场景下。该库会尽力为通过 config plugin 所做的更改生成 fingerprint；但原始函数带来了特定挑战。原始函数无法被序列化为 fingerprint，这意味着它们不能直接用于生成唯一哈希。

为绕过这一限制，该库采用以下策略之一，为原始函数创建可序列化的 fingerprint：

1.  使用 `Function.name`：对于具名原始函数，如果 `Function.name` 可用，该库会使用它。该属性为函数提供一个可识别的名称，可用作 fingerprint 属性。
    
2.  使用 `withAnonymous`：对于没有 `Function.name` 的匿名原始函数，该库退而使用 `withAnonymous` 作为 fingerprint 属性。这是匿名函数的通用标识符。
    

下面这个例子展示了该库会把 [`withMyPlugin`, `withAnonymous`] 作为插件属性用于 fingerprint 哈希的情形：

```js app.config.js
const { withInfoPlist } = require('expo/config-plugins');

const withMyPlugin = (config) => {
  return withInfoPlist(config, (config) => {
    config.modResults.NSLocationWhenInUseUsageDescription = 'Allow $(PRODUCT_NAME) to use your location';
    return config;
  });
};

export default ({ config }) => {
  config.plugins ||= [];
  config.plugins.push(withMyPlugin);
  config.plugins.push((config) => config);
  return config;
};
```

需要注意的是，由于这种设计，如果你修改了原始 config plugin 函数的实现，例如改动 `withMyPlugin` 内的 **Info.plist** 值，fingerprint 仍会生成相同的哈希值。为确保在修改 config plugin 实现时得到唯一的 fingerprint，可考虑以下方案：

-   避免匿名函数：避免使用匿名原始 config plugin 函数。只要可能，就使用具名函数，并确保在实现变化时其名称保持一致。
    
-   使用本地 config plugin：另一种做法是把 config plugin 创建为独立模块，每个模块各自导出。这样在修改 config plugin 实现时，可以指定不同的函数名。
    

下面是使用本地 config plugin 的示例：

```js ./plugins/withMyPlugin.js
const { withInfoPlist } = require('expo/config-plugins');

const withMyPlugin = config => {
  return withInfoPlist(config, config => {
    config.modResults.NSLocationWhenInUseUsageDescription =
      'Allow $(PRODUCT_NAME) to use your location';
    return config;
  });
};

module.exports = withMyPlugin;
```

```json app.json
{
  "expo": {
    ... 
    "plugins": "./plugins/withMyPlugin"
  }
}
```

遵循这些准则，你就能有效地管理 config plugin 的变更，并确保 fingerprint 始终一致可靠。

## API

```ts
import * as Fingerprint from '@expo/fingerprint';
```

## 常量

### `Fingerprint.DEFAULT_IGNORE_PATHS`

支持的平台：Node。

类型：`string[]`

### `Fingerprint.DEFAULT_SOURCE_SKIPS`

支持的平台：Node。

类型：[SourceSkips](./fingerprint.md#sourceskips)

## 方法

### `Fingerprint.createFingerprintAsync(projectRoot, options)`

支持的平台：Node。

| 参数 | 类型 |
| --- | --- |
| `projectRoot` | `string` |
| `options`（可选） | `Options` |

  

为项目创建 fingerprint。

返回：`Promise<Fingerprint>`

示例

```js
const fingerprint = await createFingerprintAsync('/app');
console.log(fingerprint);
```

### `Fingerprint.createProjectHashAsync(projectRoot, options)`

支持的平台：Node。

| 参数 | 类型 |
| --- | --- |
| `projectRoot` | `string` |
| `options`（可选） | `Options` |

  

为项目创建 native 哈希值。

返回：`Promise<string>`

示例

```ts
const hash = await createProjectHashAsync('/app');
console.log(hash);
```

### `Fingerprint.diffFingerprintChangesAsync(fingerprint, projectRoot, options)`

支持的平台：Node。

| 参数 | 类型 |
| --- | --- |
| `fingerprint` | [Fingerprint](./fingerprint.md#fingerprint) |
| `projectRoot` | `string` |
| `options`（可选） | `Options` |

  

将 fingerprint 与指定项目的 fingerprint 做差异对比。

返回：`Promise<FingerprintDiffItem[]>`

示例

```ts
// Create a fingerprint for the project
const fingerprint = await createFingerprintAsync('/app');

// Make some changes to the project

// Calculate the diff
const diff = await diffFingerprintChangesAsync(fingerprint, '/app');
console.log(diff);
```

### `Fingerprint.diffFingerprints(fingerprint1, fingerprint2)`

支持的平台：Node。

| 参数 | 类型 |
| --- | --- |
| `fingerprint1` | [Fingerprint](./fingerprint.md#fingerprint) |
| `fingerprint2` | [Fingerprint](./fingerprint.md#fingerprint) |

  

对比两个 fingerprint。其实现假定 sources 已排序。

返回：`FingerprintDiffItem[]`

示例

```ts
// Create a fingerprint for the project
const fingerprint = await createFingerprintAsync('/app');

// Make some changes to the project

// Create a fingerprint again
const fingerprint2 = await createFingerprintAsync('/app');
const diff = await diffFingerprints(fingerprint, fingerprint2);
console.log(diff);
```

## 接口

### `DebugInfoContents`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hash | `string` | - |
| isTransformed（可选） | `boolean` | 表示该 source 是否被 `fileHookTransform` 转换过。 |

### `DebugInfoDir`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| children | ([DebugInfoFile](./fingerprint.md#debuginfofile) \| [DebugInfoDir](./fingerprint.md#debuginfodir) \| undefined)[] | - |
| hash | `string` | - |
| path | `string` | - |

### `DebugInfoFile`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hash | `string` | - |
| isTransformed（可选） | `boolean` | 表示该 source 是否被 `fileHookTransform` 转换过。 |
| path | `string` | - |

### `DebugInfoPackage`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hash | `string` | - |
| name | `string` | - |
| path | `string` | - |
| version | `string` | - |

### `Fingerprint`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| hash | `string` | 整个项目 fingerprint 的最终哈希值。 |
| sources | [FingerprintSource[]](https://docs.expo.dev/versions/latest/sdk/fingerprint.md#fingerprintsource) | 用于生成该项目 fingerprint 的各个 source 及其哈希值。 |

### `HashResultContents`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debugInfo（可选） | [DebugInfoContents](./fingerprint.md#debuginfocontents) | - |
| hex | `string` | - |
| id | `string` | - |
| type | `'contents'` | - |

### `HashResultDir`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debugInfo（可选） | [DebugInfoDir](./fingerprint.md#debuginfodir) | - |
| hex | `string` | - |
| id | `string` | - |
| type | `'dir'` | - |

### `HashResultFile`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debugInfo（可选） | [DebugInfoFile](./fingerprint.md#debuginfofile) | - |
| hex | `string` | - |
| id | `string` | - |
| type | `'file'` | - |

### `HashResultPackage`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debugInfo（可选） | [DebugInfoPackage](./fingerprint.md#debuginfopackage) | - |
| hex | `string` | - |
| id | `string` | - |
| type | `'package'` | - |

### `HashSourceContents`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| contents | `string \| Buffer<ArrayBufferLike>` | - |
| id | `string` | - |
| reasons | `string[]` | 该 source 的来源原因。 |
| type | `'contents'` | - |

### `HashSourceDir`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| filePath | `string` | - |
| overrideHashKey（可选） | `string` | 覆盖哈希键。不指定该键时，使用 `filePath` 作为哈希键。 |
| reasons | `string[]` | 该 source 的来源原因。 |
| type | `'dir'` | - |

### `HashSourceFile`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| filePath | `string` | - |
| overrideHashKey（可选） | `string` | 覆盖哈希键。不指定该键时，使用 `filePath` 作为哈希键。 |
| reasons | `string[]` | 该 source 的来源原因。 |
| type | `'file'` | - |

### `HashSourcePackage`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| filePath | `string` | 该包 `package.json` 的路径。仅用于忽略路径匹配和调试——它有意不参与哈希，因此 fingerprint 不依赖包在磁盘上的解析位置（例如提升（hoisted）安装与隔离安装）。 |
| name | `string` | 来自包 `package.json` 的包名。与 `version` 一起，这是唯一参与哈希的内容，因此包内部无关的变动（或跨机器差异）会被忽略。 |
| overrideHashKey（可选） | `string` | 覆盖哈希键。不指定该键时，使用包的 `name@version` 作为哈希键。 |
| reasons | `string[]` | 该 source 的来源原因。 |
| type | `'package'` | - |
| version | `string` | 来自包 `package.json` 的包版本。 |

### `Options`

支持的平台：Node。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| concurrentIoLimit（可选） | `number` | I/O 并发上限。默认：`The number of CPU cores.` |
| configPluginSourceType（可选） | [ConfigPluginSourceType](./fingerprint.md#configpluginsourcetype) | 评估 Expo 配置时加载的 config-plugin 模块如何参与哈希。默认取自已解析的 `preset` 的值；设置此项可覆盖它。 |
| debug（可选） | `boolean` | 是否在 source 输出中包含详细的调试信息。便于调试。 |
| dirExcludes（可选） | `string[]` | 已弃用：请改用 ignorePaths。把指定目录排除在哈希之外。支持的写法与 `glob()` 相同。默认为 `['android/build', 'android/app/build', 'android/app/.cxx', 'ios/Pods']`。 |
| enableReactImportsPatcher（可选） | `boolean` | 启用 ReactImportsPatcher，把形如 `#import "RCTBridge.h"` 的 React 导入转换为 `#import <React/RCTBridge.h>`。当你希望 Expo 项目的 fingerprint 保持稳定时这很有用，因为 expo-modules-autolinking 会在 iOS 上改变导入风格。默认：`true for Expo SDK 51 and lower.` |
| extraSources（可选） | [HashSource[]](https://docs.expo.dev/versions/latest/sdk/fingerprint.md#hashsource) | 参与哈希的额外 sources。 |
| fileHookTransform（可选） | [FileHookTransformFunction](./fingerprint.md#filehooktransformfunctionsource-chunk-isendoffile-encoding) | 用于在哈希之前转换文件内容 source 的自定义 hook 函数。 |
| hashAlgorithm（可选） | `string` | 供 `crypto.createHash()` 使用的算法。默认：`'sha1'` |
| ignorePaths（可选） | `string[]` | 把文件和目录排除在哈希之外。支持的写法与 `glob()` 相同。其模式匹配与 gitignore 略有差异，不支持部分匹配。例如 `build` 不会匹配 `android/build`；应改用 `'**' + '/build'`。更多参考见 minimatch 的实现。Fingerprint 带有在 Options.DEFAULT_IGNORE_PATHS 中定义的隐式默认 ignorePaths。如果你想覆盖默认的 ignorePaths，可在 ignorePaths 中使用 ! 前缀。 |
| nativeModuleSourceType（可选） | [NativeModuleSourceType](./fingerprint.md#nativemodulesourcetype) | 自动链接的 native 模块如何参与哈希。默认取自已解析的 `preset` 的值；设置此项可覆盖它。 |
| platforms（可选） | [Platform[]](https://reactnative.dev/docs/platform) | 将 native 文件限定为指定平台的文件。默认：`['android', 'ios']` |
| preset（可选） | [FingerprintPreset](./fingerprint.md#fingerprintpreset) | 用于推导默认设置的预设。预设会设定 `sourceSkips` 及相关默认值；任何显式提供的选项（如 `sourceSkips`）都优先于预设。默认：`'balanced'` |
| silent（可选） | `boolean` | 运行这些函数时是否静音所有控制台输出。当 fingerprint 作为某个 CLI 的一部分执行，而其他输出会污染结果时，这很有用。 |
| sourceSkips（可选） | [SourceSkips](./fingerprint.md#sourceskips) | 跳过 fingerprint 中的某些 source。取值是所需 SourceSkips 值按位或的结果。默认：`DEFAULT_SOURCE_SKIPS` |
| useRNCoreAutolinkingFromExpo（可选） | `boolean` | 使用来自 `expo-modules-autolinking` 的 react-native 核心自动链接 sources，而不是 `@react-native-community/cli`。默认：`true for Expo SDK 52 and higher.` |

## 类型

### `Config`

支持的平台：Node。

fingerprint.config.js 中支持使用的选项

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<Options, 'preset' | 'concurrentIoLimit' | 'hashAlgorithm' | 'ignorePaths' | 'extraSources' | 'enableReactImportsPatcher' | 'useRNCoreAutolinkingFromExpo' | 'nativeModuleSourceType' | 'configPluginSourceType' | 'debug' | 'fileHookTransform'\> 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| sourceSkips（可选） | [SourceSkips](./fingerprint.md#sourceskips) \| SourceSkipsKeys[] | - |

### `ConfigPluginSourceType`

支持的平台：Node。

字面量类型：`string`

评估 Expo 配置时加载的 config-plugin 模块如何参与哈希。

-   `files`：按文件对每个已加载的模块（仓库内与 node_modules 内的）做哈希。
-   `package`：把 node_modules 中的模块折叠为其包的 `name@version`，同时仍按文件对仓库内模块做哈希，以牺牲 node_modules 中插件的精确度为代价换取误报大幅减少。

可接受的值：`'files'` | `'package'`

### `DebugInfo`

支持的平台：Node。

字面量类型：`union`

可接受的值：[DebugInfoFile](./fingerprint.md#debuginfofile) | [DebugInfoDir](./fingerprint.md#debuginfodir) | [DebugInfoContents](./fingerprint.md#debuginfocontents) | [DebugInfoPackage](./fingerprint.md#debuginfopackage)

### `FileHookTransformFunction(source, chunk, isEndOfFile, encoding)`

支持的平台：Node。

用于在哈希之前转换文件内容 source 的 hook 函数。

| 参数 | 类型 |
| --- | --- |
| `source` | [FileHookTransformSource](./fingerprint.md#filehooktransformsource) |
| `chunk` | `Buffer \| string \| null` |
| `isEndOfFile` | `boolean` |
| `encoding` | `BufferEncoding` |

返回：

`Buffer | string | null`

### `FileHookTransformSource`

支持的平台：Node。

`FileHookTransformFunction` 的 `source` 参数。

类型：如下所示形状的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| filePath | `string` | - |
| type | `'file'` | - |

或如下所示形状的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | - |
| type | `'contents'` | - |

### `FingerprintDiffItem`

支持的平台：Node。

类型：如下所示形状的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addedSource | [FingerprintSource](./fingerprint.md#fingerprintsource) | 新增的 source。 |
| op | `'added'` | 该差异项的操作类型。 |

或如下所示形状的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| op | `'removed'` | 该差异项的操作类型。 |
| removedSource | [FingerprintSource](./fingerprint.md#fingerprintsource) | 被移除的 source。 |

或如下所示形状的 `object`：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| afterSource | [FingerprintSource](./fingerprint.md#fingerprintsource) | 变更后的 source。 |
| beforeSource | [FingerprintSource](./fingerprint.md#fingerprintsource) | 变更前的 source。 |
| op | `'changed'` | 该差异项的操作类型。 |

### `FingerprintPreset`

支持的平台：Node。

字面量类型：`string`

一组具名的 fingerprint 设置预设，从 strict（对任何潜在 native 变化都作出反应）到 relaxed（忽略通常不影响 native 构建的变更）。

-   `strict`：最高保真度——即使版本号变化也会改变 fingerprint。历史上的默认值。
-   `balanced`：默认值，经过调优以获得良好的初次体验。
-   `relaxed`：用于从一个 native 工程构建多个变体。除 `balanced` 的行为外，它还会忽略应用身份信息，例如应用图标和 Android 的 `package` / iOS 的 `bundleIdentifier`。

可接受的值：`'strict'` | `'balanced'` | `'relaxed'`

### `FingerprintSource`

支持的平台：Node。

类型：[HashSource](./fingerprint.md#hashsource) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| debugInfo（可选） | [DebugInfo](./fingerprint.md#debuginfo) | 来自哈希过程的调试信息。随 source 类型而不同。设计上供人阅读，而非程序化使用。 |
| hash | `string \| null` | `source` 的哈希值。如果该 source 被排除，此值为 null。 |

### `HashResult`

支持的平台：Node。

字面量类型：`union`

可接受的值：[HashResultFile](./fingerprint.md#hashresultfile) | [HashResultDir](./fingerprint.md#hashresultdir) | [HashResultContents](./fingerprint.md#hashresultcontents) | [HashResultPackage](./fingerprint.md#hashresultpackage)

### `HashSource`

支持的平台：Node。

字面量类型：`union`

可接受的值：[HashSourceFile](./fingerprint.md#hashsourcefile) | [HashSourceDir](./fingerprint.md#hashsourcedir) | [HashSourceContents](./fingerprint.md#hashsourcecontents) | [HashSourcePackage](./fingerprint.md#hashsourcepackage)

### `NativeModuleSourceType`

支持的平台：Node。

字面量类型：`string`

自动链接的 native 模块如何参与哈希。

-   `files`：对该模块的 native 目录做哈希。
-   `package`：对其 `package.json` 的 `name@version` 做哈希，从而忽略模块内部的补丁级变动或跨机器差异。

可接受的值：`'files'` | `'package'`

### `Platform`

支持的平台：Node。

字面量类型：`string`

可接受的值：`'android'` | `'ios'`

### `ProjectWorkflow`

支持的平台：Node。

字面量类型：`string`

可接受的值：`'generic'` | `'managed'` | `'unknown'`

## 枚举

### `SourceSkips`

支持的平台：Node。

一组值的位掩码，用于在生成 fingerprint 时跳过 sources 的某些部分。

#### `None`

`SourceSkips.None = 0`

不跳过任何内容。

#### `ExpoConfigVersions`

`SourceSkips.ExpoConfigVersions = 1`

app.json 中的版本信息，包括 `version`、`android.versionCode`、`ios.buildNumber`，以及平台专属的覆盖项 `ios.version` 和 `android.version`（它们优先于顶层的 `version`）。

#### `ExpoConfigRuntimeVersionIfString`

`SourceSkips.ExpoConfigRuntimeVersionIfString = 2`

app.json 中的 `runtimeVersion`（若其为字符串）。

#### `ExpoConfigNames`

`SourceSkips.ExpoConfigNames = 4`

app.json 中的应用名称，包括 `name`、`description`、`web.name`、`web.shortName` 和 `web.description`。

#### `ExpoConfigAndroidPackage`

`SourceSkips.ExpoConfigAndroidPackage = 8`

app.json 中的 Android 包名。

#### `ExpoConfigIosBundleIdentifier`

`SourceSkips.ExpoConfigIosBundleIdentifier = 16`

app.json 中的 iOS bundle identifier。

#### `ExpoConfigSchemes`

`SourceSkips.ExpoConfigSchemes = 32`

app.json 中的 schemes。

#### `ExpoConfigEASProject`

`SourceSkips.ExpoConfigEASProject = 64`

app.json 中的 Expo Services 项目信息。

#### `ExpoConfigAssets`

`SourceSkips.ExpoConfigAssets = 128`

app.json 中的资源，包括图标和启动屏（splash）资源。

#### `ExpoConfigAll`

`SourceSkips.ExpoConfigAll = 256`

跳过整个 ExpoConfig。只要可能，优先使用其他 ExpoConfig 相关跳过项，并谨慎使用此标志。它可能会忽略一些本应包含在多数 fingerprint 中的 native 变更，例如新增 config plugin、更换应用图标或更改应用名称。

#### `PackageJsonAndroidAndIosScriptsIfNotContainRun`

`SourceSkips.PackageJsonAndroidAndIosScriptsIfNotContainRun = 512`

当 android 和 ios 两项脚本不包含 "run" 时，跳过 package.json 中的 scripts。因为 prebuild 会修改 package.json 中的脚本，所以这有助于在 prebuild 前后生成一致的 fingerprint。

#### `PackageJsonScriptsAll`

`SourceSkips.PackageJsonScriptsAll = 1024`

跳过项目 package.json 中整个 `scripts` 部分。

#### `GitIgnore`

`SourceSkips.GitIgnore = 2048`

跳过 .gitignore 文件。

#### `ExpoConfigExtraSection`

`SourceSkips.ExpoConfigExtraSection = 4096`

app.json 中的 [extra](../config/app.md#extra) 部分

#### `EasJson`

`SourceSkips.EasJson = 8192`

跳过 eas.json。其大部分内容（例如构建配置和提交设置）不影响 native 工程。但注意某些字段会影响，例如 `ios.buildConfiguration` 或 `android.gradleCommand`。

#### `Easignore`

`SourceSkips.Easignore = 16384`

跳过 .easignore。该文件只控制哪些文件会被上传到 Expo Build。注意，排除一个确实会影响 native 构建的文件并不会改变 fingerprint。

#### `AutolinkingConfigPaths`

`SourceSkips.AutolinkingConfigPaths = 32768`

来自 `expo-modules-autolinking` 和 `react-native-config` 的、已解析自动链接配置中的路径字段。配置本身仍参与哈希。文件系统路径以及位于项目根目录之下的值都会被省略，包括 `scriptPhases[].path` 和来自项目 **react-native.config.js** 的 `sourceDir` / `podspecPath` 覆盖项。这些覆盖项不会改变 fingerprint。被链接的模块名和 `scriptPhases` 名称仍会保留。
