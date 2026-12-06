---
source_url: https://nextjs.org/docs/app/api-reference/adapters/configuration
source_hash: sha256:9ac5e738235ebdb52e4566584bfbed2967e6ba0eba00edcea0324c44e7198591
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 配置

要使用适配器，请在 `adapterPath` 中指定适配器模块的路径：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  adapterPath: require.resolve('./my-adapter.js'),
}

module.exports = nextConfig
```

或者，可以设置 `NEXT_ADAPTER_PATH`，以便在部署平台上实现零配置使用。
