---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/typescript
source_hash: sha256:baba42d6825ba74a2cd65cc580c4d017a3c77243438b64b00d127a5894b49f23
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# typescript

在 `next.config.js` 中使用 `typescript` 选项配置 TypeScript 行为：

```js title="next.config.js"
module.exports = {
  typescript: {
    ignoreBuildErrors: false,
    tsconfigPath: 'tsconfig.json',
  },
}
```

## 选项

| 选项                | 类型      | 默认值            | 说明                                                       |
| ------------------- | --------- | ----------------- | ---------------------------------------------------------- |
| `ignoreBuildErrors` | `boolean` | `false`           | 即使存在 TypeScript 错误，也允许生产构建完成。             |
| `tsconfigPath`      | `string`  | `'tsconfig.json'` | 自定义 `tsconfig.json` 文件的路径。                        |

## `ignoreBuildErrors`

当项目中存在 TypeScript 错误时，Next.js 会让**生产构建**（`next build`）失败。

如果你希望即使应用存在错误，Next.js 也仍会（危险地）产出生产代码，可以禁用内置的类型检查步骤。

请注意，这会完全跳过 TypeScript 类型检查步骤。它不是运行 TypeScript 并抑制错误，而是完全绕过检查。

如果禁用了它，请务必在构建或部署流程中运行类型检查，否则可能非常危险。

```js title="next.config.js"
module.exports = {
  typescript: {
    // !! WARN !!
    // Dangerously allow production builds to successfully complete even if
    // your project has type errors.
    // !! WARN !!
    ignoreBuildErrors: true,
  },
}
```

## `tsconfigPath`

为构建或工具使用不同的 TypeScript 配置文件：

```js title="next.config.js"
module.exports = {
  typescript: {
    tsconfigPath: 'tsconfig.build.json',
  },
}
```

更多细节请参阅 [TypeScript 配置](../typescript.md#custom-tsconfig-path)页面。
