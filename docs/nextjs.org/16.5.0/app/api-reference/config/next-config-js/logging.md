---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/logging
source_hash: sha256:4aed0ff655e59b3bd7d9809e45ea5f2c65e89eb9df5aac27574f5d158229770f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# logging

## 选项

### 数据获取

你可以配置在开发模式下运行 Next.js 时的日志级别，以及是否把完整 URL 记录到控制台。

```js title="next.config.js"
module.exports = {
  logging: {
    fetches: {
      fullUrl: true,
    },
  },
}
```

任何从[服务器组件 HMR 缓存](./serverComponentsHmrCache.md)恢复的 `fetch` 请求默认不会被记录。不过，可以通过把 `logging.fetches.hmrRefreshes` 设为 `true` 来启用。

```js title="next.config.js"
module.exports = {
  logging: {
    fetches: {
      hmrRefreshes: true,
    },
  },
}
```

### 服务器函数

在开发期间，[服务器函数](https://react.dev/reference/rsc/server-functions)调用默认会被记录。你可以通过把 `logging.serverFunctions` 设为 `false` 来禁用它。

```js title="next.config.js"
module.exports = {
  logging: {
    serverFunctions: false,
  },
}
```

启用后，终端会显示每次服务器函数调用的函数名、参数和时长：

```bash title="Terminal"
POST /
  └─ ƒ myAction(arg1, arg2) in 5ms app/actions.ts
```

### 传入请求

默认情况下，开发期间所有传入请求都会被记录到控制台。你可以使用 `incomingRequests` 选项来决定忽略哪些请求。
由于这只在开发环境中记录，该选项不会影响生产构建。

```js title="next.config.js"
module.exports = {
  logging: {
    incomingRequests: {
      ignore: [/\/api\/v1\/health/],
    },
  },
}
```

或者你也可以把 `incomingRequests` 设为 `false` 来禁用传入请求日志。

```js title="next.config.js"
module.exports = {
  logging: {
    incomingRequests: false,
  },
}
```

### 浏览器控制台日志

你可以在开发期间把浏览器控制台日志（例如 `console.log`、`console.warn`、`console.error`）转发到终端。这在调试客户端代码时很有用，无需查看浏览器的开发者工具。

```js title="next.config.js"
module.exports = {
  logging: {
    browserToTerminal: true,
  },
}
```

#### 选项

`browserToTerminal` 选项接受以下值：

| 值     | 描述                                         |
| --------- | --------------------------------------------------- |
| `'warn'`  | 默认，仅转发警告和错误        |
| `'error'` | 仅转发错误                                 |
| `true`    | 转发所有控制台输出（log、info、warn、error） |
| `false`   | 禁用浏览器日志转发                      |

```js title="next.config.js"
module.exports = {
  logging: {
    browserToTerminal: 'warn',
  },
}
```

#### 源码位置

启用后，浏览器日志默认会包含源码位置信息（文件路径和行号）。例如：

```tsx highlight={8} title="app/page.tsx"
'use client'

export default function Home() {
  return (
    <button
      type="button"
      onClick={() => {
        console.log('Hello World')
      }}
    >
      Click me
    </button>
  )
}
```

点击该按钮会在终端打印以下消息：

```bash title="Terminal"
[browser] Hello World (app/page.tsx:8:17)
```

### 禁用日志

此外，你可以通过把 `logging` 设为 `false` 来禁用开发日志。

```js title="next.config.js"
module.exports = {
  logging: false,
}
```

## 版本历史

| 版本   | 变更                                                                          |
| --------- | -------------------------------------------------------------------------------- |
| `v16.2.0` | 新增 `browserToTerminal`（从 `experimental.browserDebugInfoInTerminal` 移入） |
| `v15.4.0` | 引入 `experimental.browserDebugInfoInTerminal`                             |
| `v15.2.0` | 新增 `incomingRequests`                                                         |
| `v15.0.0` | 新增 `logging: false` 选项，为 App Router 新增 `fetches.hmrRefreshes`       |
| `v14.0.0` | `logging.fetches` 在 App Router 中转为稳定功能                                 |
