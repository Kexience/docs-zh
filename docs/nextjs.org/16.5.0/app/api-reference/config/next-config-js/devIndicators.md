---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/devIndicators
source_hash: sha256:aee9f55c61ac9558251c5a7d5736dffa2bcc4d47d4329cda6da13abc50cf275f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# devIndicators

你可以在 `next.config` 中使用 `devIndicators` 来设置 Next.js 开发指示器的初始位置，或在空闲时隐藏它。

请参阅 [Next.js DevTools 指南](../../../guides/devtools.md)以打开 DevTools、移动指示器以及折叠诊断徽标。

## 位置

在 `next.config.ts` 中设置 `devIndicators.position` 以选择指示器初始出现的位置。默认值为 `bottom-left`。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  devIndicators: {
    position: 'bottom-right', // 'bottom-left' | 'bottom-right' | 'top-left' | 'top-right'
  },
}

export default nextConfig
```

要在浏览器中切换角落，可以拖动徽标或使用[位置偏好设置](../../../guides/devtools.md#position)。

## 隐藏指示器

要隐藏空闲指示器，请把 `devIndicators` 设为 `false`。编译错误、运行时错误和 Insights 仍会显示，并且只要有诊断徽标可见，你随时可以打开 DevTools 菜单。要在浏览器中临时隐藏指示器，请使用偏好设置中的[显示指示器](../../../guides/devtools.md#show-indicator)。

```ts title="next.config.ts"
const nextConfig: NextConfig = {
  devIndicators: false,
}

export default nextConfig
```

## 疑难解答

### 指示器未将路由标记为静态

有关 Static/Dynamic 标签以及它与 Cache Components 的关系，请参阅 [DevTools 中的路由信息](../../../guides/devtools.md#route-information)。

## 版本历史

| 版本   | 变更                                                                                                                                             |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.0.0` | 已移除 `appIsrStatus`、`buildActivity` 和 `buildActivityPosition` 选项。                                                             |
| `v15.2.0` | 改进的屏幕指示器新增 `position` 选项。`appIsrStatus`、`buildActivity` 和 `buildActivityPosition` 选项已弃用。 |
| `v15.0.0` | 通过 `appIsrStatus` 选项添加了静态屏幕指示器。                                                                                        |
