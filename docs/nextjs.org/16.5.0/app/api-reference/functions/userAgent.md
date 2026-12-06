---
source_url: https://nextjs.org/docs/app/api-reference/functions/userAgent
source_hash: sha256:f05f75279ddce4f3b4f6012f7a560d3c7666bfaf8521a945b0dd55125c94fae3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# userAgent

`userAgent` 辅助函数在 [Web Request API](https://developer.mozilla.org/docs/Web/API/Request) 的基础上扩展了额外的属性和方法，用于操作请求中的 user agent 对象。

**TypeScript**

```ts title="proxy.ts" 
import { NextRequest, NextResponse, userAgent } from 'next/server'

export function proxy(request: NextRequest) {
  const url = request.nextUrl
  const { device } = userAgent(request)

  // device.type can be: 'mobile', 'tablet', 'console', 'smarttv',
  // 'wearable', 'embedded', or undefined (for desktop browsers)
  const viewport = device.type || 'desktop'

  url.searchParams.set('viewport', viewport)
  return NextResponse.rewrite(url)
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse, userAgent } from 'next/server'

export function proxy(request) {
  const url = request.nextUrl
  const { device } = userAgent(request)

  // device.type can be: 'mobile', 'tablet', 'console', 'smarttv',
  // 'wearable', 'embedded', or undefined (for desktop browsers)
  const viewport = device.type || 'desktop'

  url.searchParams.set('viewport', viewport)
  return NextResponse.rewrite(url)
}
```

## `isBot`

一个布尔值，指示请求是否来自已知的机器人。

## `browser`

一个包含请求中所用浏览器信息的对象。

- `name`：表示浏览器名称的字符串，若无法识别则为 `undefined`。
- `version`：表示浏览器版本的字符串，若无法识别则为 `undefined`。

## `device`

一个包含请求中所用设备信息的对象。

- `model`：表示设备型号的字符串，若无法识别则为 `undefined`。
- `type`：表示设备类型的字符串，例如 `console`、`mobile`、`tablet`、`smarttv`、`wearable`、`embedded` 或 `undefined`。
- `vendor`：表示设备厂商的字符串，若无法识别则为 `undefined`。

## `engine`

一个包含浏览器引擎信息的对象。

- `name`：表示引擎名称的字符串。可能的值包括：`Amaya`、`Blink`、`EdgeHTML`、`Flow`、`Gecko`、`Goanna`、`iCab`、`KHTML`、`Links`、`Lynx`、`NetFront`、`NetSurf`、`Presto`、`Tasman`、`Trident`、`w3m`、`WebKit` 或 `undefined`。
- `version`：表示引擎版本的字符串，若无法识别则为 `undefined`。

## `os`

一个包含操作系统信息的对象。

- `name`：表示操作系统名称的字符串，若无法识别则为 `undefined`。
- `version`：表示操作系统版本的字符串，若无法识别则为 `undefined`。

## `cpu`

一个包含 CPU 架构信息的对象。

- `architecture`：表示 CPU 架构的字符串。可能的值包括：`68k`、`amd64`、`arm`、`arm64`、`armhf`、`avr`、`ia32`、`ia64`、`irix`、`irix64`、`mips`、`mips64`、`pa-risc`、`ppc`、`sparc`、`sparc64` 或 `undefined`
