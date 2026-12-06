---
source_url: https://nextjs.org/docs/app/api-reference/adapters/immutable-static-assets
source_hash: sha256:a37cbc4fd8daa97964f8062473cd69320bbec3e7612c4738528b5344b6946896
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 支持不可变静态资源

有关此功能面向最终用户的信息，请参阅 [`config.supportsImmutableAssets`](../config/next-config-js/supportsImmutableAssets.md)。

启用 `config.supportsImmutableAssets` 后，Next.js 会在公共路径 `/_next/static/immutable/*` 下输出不可变的、内容寻址的静态资源。可以在 CDN 层面使用该前缀来区分不可变静态资源与可变静态资源。

在运行时，请求这些不可变静态资源时不带 `?dpl` 查询参数，因此它们位于跨部署共享的命名空间中。你必须确保这些资源不可变、不会被更改（即使是在新的部署之后），也不会被删除（只要仍有使用它们的活跃部署）。Next.js 可能会使用截断后的较短内容哈希作为文件名，因此 `outputs.staticFiles[].immutableHash` 包含完整的内容哈希，可用于验证是否发生了哈希冲突。

如果出于任何原因（例如检测到哈希冲突之后）想要轮换内容哈希，可以使用 `config.outputHashSalt` 为内容哈希设置盐值。

请注意，你仍需继续支持可变静态资源（它们可能在部署之间发生变化，并且仍会带 `?dpl` 查询参数被请求），例如 `public` 目录或旧版 Next.js 的资源。

> **Good to know：**
>
> 使用 `output: 'standalone'` 时，只有在配置了适配器的情况下才会启用不可变静态资源。构建过程仍会在写入 standalone 目录之前调用适配器的 `onBuildComplete`，因此适配器可以部署这些不可变文件。如果没有适配器，standalone 构建会忽略 `config.supportsImmutableAssets`。

## 适配器实现

你需要：

1. 在 `modifyConfig` 中，将 `config.supportsImmutableAssets` 属性设为 `true`（如果用户尚未将其设为 `false`），以表明你支持部署不可变静态资源；
2. 在 `onBuildComplete` 中，读取 `outputs.staticFiles[].immutableHash` 属性，以确定哪些静态资源是不可变的、必须在请求时不带 `?dpl` 查询参数。

```js title="my-adapter.js"
/** @type {import('next').NextAdapter} */
const adapter = {
  name: 'my-custom-adapter',

  async modifyConfig(config, { phase }) {
    if (phase === 'phase-production-build') {
      config.supportsImmutableAssets =
        // Default to true, but allow users to opt-out
        config.supportsImmutableAssets ?? true

      // Optionally, pass a salt for the content hashes
      // config.outputHashSalt = getSaltForCurrentProject()
    }
    return config
  },

  async onBuildComplete({ outputs }) {
    for (const output of outputs.staticFiles) {
      if (output.immutableHash != null) {
        // This has to be requestable at `output.pathname`
        // even without the `?dpl` query parameter.
        uploadOrVerifyImmutableStaticAsset(
          output.filePath,
          output.pathname,
          output.immutableHash
        )
      } else {
        // This is a non-immutable static asset and will be requested with
        // the `?dpl` query parameter, scoped to the deployment.
        uploadStaticAsset(output.filePath, output.pathname)
      }
    }

    // Process other outputs....
  },
}
```
