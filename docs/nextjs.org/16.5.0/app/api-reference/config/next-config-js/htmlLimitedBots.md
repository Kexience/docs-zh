---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/htmlLimitedBots
source_hash: sha256:212c49b13b8d2dc47393287a46909844c2c456e1c20defd5999220be2eee17a0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# htmlLimitedBots

`htmlLimitedBots` 配置允许你指定一组用户代理，它们会收到阻塞式元数据，而不是[流式元数据](../../functions/generate-metadata.md#streaming-metadata)。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const config: NextConfig = {
  htmlLimitedBots: /MySpecialBot|MyAnotherSpecialBot|SimpleCrawler/,
}

export default config
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  htmlLimitedBots: /MySpecialBot|MyAnotherSpecialBot|SimpleCrawler/,
}
```

## 默认列表

Next.js 包含一份默认的 HTML 受限机器人列表，其中包括：

- Google 爬虫（例如 Mediapartners-Google、AdsBot-Google、Google-PageRenderer）
- Bingbot
- Twitterbot
- Slackbot

在[此处](https://github.com/vercel/next.js/blob/canary/packages/next/src/shared/lib/router/utils/html-bots.ts)查看完整列表。

指定 `htmlLimitedBots` 配置会覆盖 Next.js 的默认列表。不过这属于高级用法，对大多数情况默认值就已足够。

**TypeScript**

```ts title="next.config.ts" 
const config: NextConfig = {
  htmlLimitedBots: /MySpecialBot|MyAnotherSpecialBot|SimpleCrawler/,
}

export default config
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  htmlLimitedBots: /MySpecialBot|MyAnotherSpecialBot|SimpleCrawler/,
}
```

## 禁用

要完全禁用流式元数据：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const config: NextConfig = {
  htmlLimitedBots: /.*/,
}

export default config
```

```js title="next.config.js" 
module.exports = {
  htmlLimitedBots: /.*/,
}
```

## 版本历史

| 版本 | 变更                              |
| ------- | ------------------------------------ |
| 15.2.0  | 引入 `htmlLimitedBots` 选项。 |
