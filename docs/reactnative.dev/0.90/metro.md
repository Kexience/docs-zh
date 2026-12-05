---
source_url: https://reactnative.dev/docs/metro
source_hash: sha256:b4360abae75c5c1f4213b053f7fa1e0385704d15bb12b2944d78cd89b06fde21
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Metro

React Native 使用 [Metro](https://metrobundler.dev/) 来构建你的 JavaScript 代码和资源。

## 配置 Metro

Metro 的配置选项可以在项目的 `metro.config.js` 文件中定制。该文件可以导出：

- **一个对象（推荐）**，它会被合并到 Metro 的内部默认配置之上。
- [**一个函数**](#advanced-using-a-config-function)，它会以 Metro 的内部默认配置作为参数被调用，并且应返回最终的配置对象。

:::tip
所有可用的配置选项，请参阅 Metro 网站上的 [**Configuring Metro**](https://metrobundler.dev/docs/configuration)。
:::

在 React Native 中，你的 Metro 配置应继承 [`@react-native/metro-config`](https://www.npmjs.com/package/@react-native/metro-config) 或 [`@expo/metro-config`](https://www.npmjs.com/package/@expo/metro-config)。这些包包含了构建和运行 React Native 应用所必需的关键默认配置。

下面是 React Native 模板项目中的默认 `metro.config.js` 文件：

```js
const {
  getDefaultConfig,
  mergeConfig,
} = require('@react-native/metro-config');

/**
 * Metro configuration
 * https://metrobundler.dev/docs/configuration
 *
 * @type {import('metro-config').MetroConfig}
 */
const config = {};

module.exports = mergeConfig(getDefaultConfig(__dirname), config);
```

你想定制的 Metro 选项都可以在 `config` 对象中设置。

### 进阶：使用配置函数

导出配置函数意味着你选择自行管理最终配置——**Metro 不会应用任何内部默认值**。当你需要读取 Metro 的基础默认配置对象，或需要动态设置选项时，这种模式很有用。

:::info
**从 `@react-native/metro-config` 0.72.1 起**，不再需要用配置函数来获取完整的默认配置。见下面的 **提示** 部分。
:::

```js
const {
  getDefaultConfig,
  mergeConfig,
} = require('@react-native/metro-config');

module.exports = function (baseConfig) {
  const defaultConfig = mergeConfig(
    baseConfig,
    getDefaultConfig(__dirname),
  );
  const {
    resolver: {assetExts, sourceExts},
  } = defaultConfig;

  return mergeConfig(defaultConfig, {
    resolver: {
      assetExts: assetExts.filter(ext => ext !== 'svg'),
      sourceExts: [...sourceExts, 'svg'],
    },
  });
};
```

:::tip
使用配置函数面向的是高级用例。比上面更简单的做法（例如定制 `sourceExts`），是从 `@react-native/metro-config` 读取这些默认值。

**替代写法**

```js
const defaultConfig = getDefaultConfig(__dirname);

const config = {
  resolver: {
    sourceExts: [...defaultConfig.resolver.sourceExts, 'svg'],
  },
};

module.exports = mergeConfig(defaultConfig, config);
```

**不过！** 在覆盖这些配置值时，我们建议复制过来再修改——把真实来源放在你的配置文件里。

✅ **推荐做法**

```js
const config = {
  resolver: {
    sourceExts: ['js', 'ts', 'tsx', 'svg'],
  },
};
```

:::

## 进一步了解 Metro

- [Metro 网站](https://metrobundler.dev/)
- [视频：App.js 2023 上的 "Metro & React Native DevX" 演讲](https://www.youtube.com/watch?v=c9D4pg0y9cI)
