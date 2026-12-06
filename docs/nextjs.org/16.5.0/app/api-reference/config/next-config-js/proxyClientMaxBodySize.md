---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/proxyClientMaxBodySize
source_hash: sha256:3bf3fed59709b8e771311366af0d1f05e2257fe2e9a637b3ceec04290c6719f1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# proxyClientMaxBodySize

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

使用代理时，Next.js 会自动克隆请求体并将其缓冲在内存中，以便支持多次读取——代理和底层路由处理器都可以读取。为防止内存占用过高，该配置项为缓冲的请求体设置了大小上限。

默认情况下，请求体大小上限为 **10MB**。如果请求体超过该限制，则只会缓冲到上限为止，并记录一条警告，指出是哪个路由超出了限制。

## 选项

### 字符串格式（推荐）

使用便于阅读的字符串格式指定大小：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    proxyClientMaxBodySize: '1mb',
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    proxyClientMaxBodySize: '1mb',
  },
}

module.exports = nextConfig
```

支持的单位：`b`、`kb`、`mb`、`gb`

### 数字格式

或者，用数字以字节为单位指定大小：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    proxyClientMaxBodySize: 1048576, // 1MB in bytes
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    proxyClientMaxBodySize: 1048576, // 1MB in bytes
  },
}

module.exports = nextConfig
```

## 行为

当请求体超出配置的限制时：

1. Next.js 只缓冲前 N 个字节（直到上限为止）
2. 向控制台记录一条警告，指出超出限制的路由
3. 请求会继续正常处理，但只能获取到部分请求体
4. 请求**不会**失败，也不会向客户端返回错误

如果你的应用需要处理完整的请求体，你可以：

- 提高 `proxyClientMaxBodySize` 的限制
- 在应用逻辑中妥善处理部分请求体

## 示例

```ts title="proxy.ts"
import { NextRequest, NextResponse } from 'next/server'

export async function proxy(request: NextRequest) {
  // Next.js automatically buffers the body with the configured size limit
  // You can read the body in proxy...
  const body = await request.text()

  // If the body exceeded the limit, only partial data will be available
  console.log('Body size:', body.length)

  return NextResponse.next()
}
```

```ts title="app/api/upload/route.ts"
import { NextRequest, NextResponse } from 'next/server'

export async function POST(request: NextRequest) {
  // ...and the body is still available in your route handler
  const body = await request.text()

  console.log('Body in route handler:', body.length)

  return NextResponse.json({ received: body.length })
}
```

## Good to know

- 该设置仅在应用中使用代理时生效
- 10MB 的默认限制旨在平衡内存占用与常见使用场景
- 该限制按请求计算，而不是所有并发请求共享的全局限制
- 对于需要处理大文件上传的应用，请考虑相应提高该限制
