---
source_url: https://nextjs.org/docs/app/guides/progressive-web-apps
source_hash: sha256:3aecf4984a41f609b01d1d0cb46418a95d9474c6f96ec97a1cc17f38595d9531
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何用 Next.js 构建渐进式 Web 应用（PWA）

渐进式 Web 应用（PWA）兼具 Web 应用的覆盖面和可访问性，以及原生移动应用的功能与用户体验。借助 Next.js，你可以创建在各平台上提供无缝、类原生体验的 PWA，而不需要多套代码库，也不需要应用商店审核。

PWA 让你能够：

- 立即部署更新，无需等待应用商店审核
- 用单一代码库创建跨平台应用
- 提供主屏幕安装、推送通知等类原生功能

## 用 Next.js 创建 PWA

### 1. 创建 Web 应用清单

在使用 App Router 时，Next.js 内置支持创建 [Web 应用清单](../api-reference/file-conventions/metadata/manifest.md)。你可以创建静态或动态的清单文件：

例如，创建 `app/manifest.ts` 或 `app/manifest.json` 文件：

**TypeScript**

```tsx title="app/manifest.ts" 
import type { MetadataRoute } from 'next'

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: 'Next.js PWA',
    short_name: 'NextPWA',
    description: 'A Progressive Web App built with Next.js',
    start_url: '/',
    display: 'standalone',
    background_color: '#ffffff',
    theme_color: '#000000',
    icons: [
      {
        src: '/icon-192x192.png',
        sizes: '192x192',
        type: 'image/png',
      },
      {
        src: '/icon-512x512.png',
        sizes: '512x512',
        type: 'image/png',
      },
    ],
  }
}
```

**JavaScript**

```jsx title="app/manifest.js" 
export default function manifest() {
  return {
    name: 'Next.js PWA',
    short_name: 'NextPWA',
    description: 'A Progressive Web App built with Next.js',
    start_url: '/',
    display: 'standalone',
    background_color: '#ffffff',
    theme_color: '#000000',
    icons: [
      {
        src: '/icon-192x192.png',
        sizes: '192x192',
        type: 'image/png',
      },
      {
        src: '/icon-512x512.png',
        sizes: '512x512',
        type: 'image/png',
      },
    ],
  }
}
```

该文件应包含名称、图标，以及它应如何在用户设备上作为图标显示的信息。这能让用户把你的 PWA 安装到主屏幕，从而获得类原生应用的体验。

你可以使用 [favicon 生成器](https://realfavicongenerator.net/)之类的工具来创建不同的图标集，并把生成的文件放到 `public/` 目录中。

### 2. 实现 Web 推送通知

所有现代浏览器都支持 Web 推送通知，包括：

- 安装到主屏幕的应用在 iOS 16.4+ 上
- macOS 13 或更高版本上的 Safari 16
- 基于 Chromium 的浏览器
- Firefox

这让 PWA 成为原生应用的一个可行替代方案。值得注意的是，你可以在不需要离线支持的情况下触发安装提示。

Web 推送通知让你即使在用户没有主动使用应用时也能重新吸引他们。下面说明如何在 Next.js 应用中实现它们：

首先，我们在 `app/page.tsx` 中创建主页面组件。为了便于理解，我们会把它拆成几个较小的部分。先添加一些需要的 import 和工具函数。这里引用的服务器操作还不存在，这没关系：

**TypeScript**

```tsx
'use client'

import { useState, useEffect } from 'react'
import { subscribeUser, unsubscribeUser, sendNotification } from './actions'

function urlBase64ToUint8Array(base64String: string) {
  const padding = '='.repeat((4 - (base64String.length % 4)) % 4)
  const base64 = (base64String + padding).replace(/-/g, '+').replace(/_/g, '/')

  const rawData = window.atob(base64)
  const outputArray = new Uint8Array(rawData.length)

  for (let i = 0; i < rawData.length; ++i) {
    outputArray[i] = rawData.charCodeAt(i)
  }
  return outputArray
}
```

**JavaScript**

```jsx
'use client'

import { useState, useEffect } from 'react'
import { subscribeUser, unsubscribeUser, sendNotification } from './actions'

function urlBase64ToUint8Array(base64String) {
  const padding = '='.repeat((4 - (base64String.length % 4)) % 4)
  const base64 = (base64String + padding).replace(/-/g, '+').replace(/_/g, '/')

  const rawData = window.atob(base64)
  const outputArray = new Uint8Array(rawData.length)

  for (let i = 0; i < rawData.length; ++i) {
    outputArray[i] = rawData.charCodeAt(i)
  }
  return outputArray
}
```

现在我们添加一个组件，用于管理订阅、取消订阅和发送推送通知。

**TypeScript**

```tsx
function PushNotificationManager() {
  const [isSupported, setIsSupported] = useState(false)
  const [subscription, setSubscription] = useState<PushSubscription | null>(
    null
  )
  const [message, setMessage] = useState('')

  useEffect(() => {
    if ('serviceWorker' in navigator && 'PushManager' in window) {
      setIsSupported(true)
      registerServiceWorker()
    }
  }, [])

  async function registerServiceWorker() {
    const registration = await navigator.serviceWorker.register(
      new URL('../lib/service-worker.js', import.meta.url),
      {
        scope: '/',
        updateViaCache: 'none',
      }
    )
    const sub = await registration.pushManager.getSubscription()
    setSubscription(sub)
  }

  async function subscribeToPush() {
    const registration = await navigator.serviceWorker.ready
    const sub = await registration.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: urlBase64ToUint8Array(
        process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY!
      ),
    })
    setSubscription(sub)
    const serializedSub = JSON.parse(JSON.stringify(sub))
    await subscribeUser(serializedSub)
  }

  async function unsubscribeFromPush() {
    await subscription?.unsubscribe()
    setSubscription(null)
    await unsubscribeUser()
  }

  async function sendTestNotification() {
    if (subscription) {
      await sendNotification(message)
      setMessage('')
    }
  }

  if (!isSupported) {
    return <p>Push notifications are not supported in this browser.</p>
  }

  return (
    <div>
      <h3>Push Notifications</h3>
      {subscription ? (
        <>
          <p>You are subscribed to push notifications.</p>
          <button onClick={unsubscribeFromPush}>Unsubscribe</button>
          <input
            type="text"
            placeholder="Enter notification message"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
          />
          <button onClick={sendTestNotification}>Send Test</button>
        </>
      ) : (
        <>
          <p>You are not subscribed to push notifications.</p>
          <button onClick={subscribeToPush}>Subscribe</button>
        </>
      )}
    </div>
  )
}
```

**JavaScript**

```jsx
function PushNotificationManager() {
  const [isSupported, setIsSupported] = useState(false)
  const [subscription, setSubscription] = useState(null)
  const [message, setMessage] = useState('')

  useEffect(() => {
    if ('serviceWorker' in navigator && 'PushManager' in window) {
      setIsSupported(true)
      registerServiceWorker()
    }
  }, [])

  async function registerServiceWorker() {
    const registration = await navigator.serviceWorker.register(
      new URL('../lib/service-worker.js', import.meta.url),
      {
        scope: '/',
        updateViaCache: 'none',
      }
    )
    const sub = await registration.pushManager.getSubscription()
    setSubscription(sub)
  }

  async function subscribeToPush() {
    const registration = await navigator.serviceWorker.ready
    const sub = await registration.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: urlBase64ToUint8Array(
        process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY
      ),
    })
    setSubscription(sub)
    const serializedSub = JSON.parse(JSON.stringify(sub))
    await subscribeUser(serializedSub)
  }

  async function unsubscribeFromPush() {
    await subscription?.unsubscribe()
    setSubscription(null)
    await unsubscribeUser()
  }

  async function sendTestNotification() {
    if (subscription) {
      await sendNotification(message)
      setMessage('')
    }
  }

  if (!isSupported) {
    return <p>Push notifications are not supported in this browser.</p>
  }

  return (
    <div>
      <h3>Push Notifications</h3>
      {subscription ? (
        <>
          <p>You are subscribed to push notifications.</p>
          <button onClick={unsubscribeFromPush}>Unsubscribe</button>
          <input
            type="text"
            placeholder="Enter notification message"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
          />
          <button onClick={sendTestNotification}>Send Test</button>
        </>
      ) : (
        <>
          <p>You are not subscribed to push notifications.</p>
          <button onClick={subscribeToPush}>Subscribe</button>
        </>
      )}
    </div>
  )
}
```

最后，我们创建一个组件，为 iOS 设备显示一条提示，引导用户安装到主屏幕，并且只在应用尚未安装时显示。

**TypeScript**

```tsx
function InstallPrompt() {
  const [isIOS, setIsIOS] = useState(false)
  const [isStandalone, setIsStandalone] = useState(false)

  useEffect(() => {
    setIsIOS(
      /iPad|iPhone|iPod/.test(navigator.userAgent) && !(window as any).MSStream
    )

    setIsStandalone(window.matchMedia('(display-mode: standalone)').matches)
  }, [])

  if (isStandalone) {
    return null // Don't show install button if already installed
  }

  return (
    <div>
      <h3>Install App</h3>
      <button>Add to Home Screen</button>
      {isIOS && (
        <p>
          To install this app on your iOS device, tap the share button
          <span role="img" aria-label="share icon">
            {' '}
            ⎋{' '}
          </span>
          and then "Add to Home Screen"
          <span role="img" aria-label="plus icon">
            {' '}
            ➕{' '}
          </span>
          .
        </p>
      )}
    </div>
  )
}

export default function Page() {
  return (
    <div>
      <PushNotificationManager />
      <InstallPrompt />
    </div>
  )
}
```

**JavaScript**

```jsx
function InstallPrompt() {
  const [isIOS, setIsIOS] = useState(false)
  const [isStandalone, setIsStandalone] = useState(false)

  useEffect(() => {
    setIsIOS(/iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream)

    setIsStandalone(window.matchMedia('(display-mode: standalone)').matches)
  }, [])

  if (isStandalone) {
    return null // Don't show install button if already installed
  }

  return (
    <div>
      <h3>Install App</h3>
      <button>Add to Home Screen</button>
      {isIOS && (
        <p>
          To install this app on your iOS device, tap the share button
          <span role="img" aria-label="share icon">
            {' '}
            ⎋{' '}
          </span>
          and then "Add to Home Screen"
          <span role="img" aria-label="plus icon">
            {' '}
            ➕{' '}
          </span>
          .
        </p>
      )}
    </div>
  )
}

export default function Page() {
  return (
    <div>
      <PushNotificationManager />
      <InstallPrompt />
    </div>
  )
}
```

现在，我们创建这个文件所调用的服务器操作。

### 3. 实现服务器操作

在 `app/actions.ts` 创建一个新文件来存放你的操作。这个文件将处理创建订阅、删除订阅和发送通知。

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import webpush from 'web-push'

webpush.setVapidDetails(
  '<mailto:your-email@example.com>',
  process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY!,
  process.env.VAPID_PRIVATE_KEY!
)

let subscription: PushSubscription | null = null

export async function subscribeUser(sub: PushSubscription) {
  subscription = sub
  // In a production environment, you would want to store the subscription in a database
  // For example: await db.subscriptions.create({ data: sub })
  return { success: true }
}

export async function unsubscribeUser() {
  subscription = null
  // In a production environment, you would want to remove the subscription from the database
  // For example: await db.subscriptions.delete({ where: { ... } })
  return { success: true }
}

export async function sendNotification(message: string) {
  if (!subscription) {
    throw new Error('No subscription available')
  }

  try {
    await webpush.sendNotification(
      subscription,
      JSON.stringify({
        title: 'Test Notification',
        body: message,
        icon: '/icon.png',
      })
    )
    return { success: true }
  } catch (error) {
    console.error('Error sending push notification:', error)
    return { success: false, error: 'Failed to send notification' }
  }
}
```

**JavaScript**

```jsx title="app/actions.js" 
'use server'

import webpush from 'web-push'

webpush.setVapidDetails(
  '<mailto:your-email@example.com>',
  process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY,
  process.env.VAPID_PRIVATE_KEY
)

let subscription = null

export async function subscribeUser(sub) {
  subscription = sub
  // In a production environment, you would want to store the subscription in a database
  // For example: await db.subscriptions.create({ data: sub })
  return { success: true }
}

export async function unsubscribeUser() {
  subscription = null
  // In a production environment, you would want to remove the subscription from the database
  // For example: await db.subscriptions.delete({ where: { ... } })
  return { success: true }
}

export async function sendNotification(message) {
  if (!subscription) {
    throw new Error('No subscription available')
  }

  try {
    await webpush.sendNotification(
      subscription,
      JSON.stringify({
        title: 'Test Notification',
        body: message,
        icon: '/icon.png',
      })
    )
    return { success: true }
  } catch (error) {
    console.error('Error sending push notification:', error)
    return { success: false, error: 'Failed to send notification' }
  }
}
```

发送通知将由我们在第 5 步创建的 Service Worker 处理。

在生产环境中，你会希望把订阅存储到数据库中，以便在服务器重启后仍然保留，并管理多个用户的订阅。

### 4. 生成 VAPID 密钥

要使用 Web Push API，你需要生成 [VAPID](https://vapidkeys.com/) 密钥。最简单的方式是直接使用 web-push CLI：

首先，全局安装 web-push：

**pnpm**

```bash
pnpm add -g web-push
```

**npm**

```bash
npm install -g web-push
```

**yarn**

```bash
yarn global add web-push
```

**bun**

```bash
bun add -g web-push
```

运行以下命令生成 VAPID 密钥：

```bash title="Terminal"
web-push generate-vapid-keys
```

复制输出内容，把密钥粘贴到你的 `.env` 文件中：

```
NEXT_PUBLIC_VAPID_PUBLIC_KEY=your_public_key_here
VAPID_PRIVATE_KEY=your_private_key_here
```

### 5. 创建 Service Worker

为你的 Service Worker 创建 `lib/service-worker.js` 文件：

```js title="lib/service-worker.js"
self.addEventListener('push', function (event) {
  if (event.data) {
    const data = event.data.json()
    const options = {
      body: data.body,
      icon: data.icon || '/icon.png',
      badge: '/badge.png',
      vibrate: [100, 50, 100],
      data: {
        dateOfArrival: Date.now(),
        primaryKey: '2',
      },
    }
    event.waitUntil(self.registration.showNotification(data.title, options))
  }
})

self.addEventListener('notificationclick', function (event) {
  console.log('Notification click received.')
  event.notification.close()
  event.waitUntil(clients.openWindow('<https://your-website.com>'))
})
```

这个 Service Worker 支持自定义图片和通知。它处理传入的 push 事件和通知点击。

- 你可以使用 `icon` 和 `badge` 属性为通知设置自定义图标。
- 可以调整 `vibrate` 模式，在支持的设备上创建自定义振动提醒。
- 可以使用 `data` 属性为通知附加额外数据。

记得彻底测试你的 Service Worker，确保它在不同设备和浏览器上表现符合预期。同时，务必把 `notificationclick` 事件监听器中的 `'https://your-website.com'` 链接改成你应用的正确 URL。

### 6. 添加到主屏幕

第 2 步中定义的 `InstallPrompt` 组件会为 iOS 设备显示一条提示，引导用户安装到主屏幕。

要确保你的应用可以安装到移动设备主屏幕，你必须具备：

1. 一个有效的 Web 应用清单（在第 1 步创建）
2. 通过 HTTPS 提供网站

当满足这些条件时，现代浏览器会自动向用户显示安装提示。你也可以用 [`beforeinstallprompt`](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeinstallprompt_event) 提供自定义的安装按钮，但我们不建议这样做，因为它不跨浏览器和平台（在 Safari iOS 上不起作用）。

### 7. 本地测试

要确保你能在本地查看通知，请确认：

- 你[在本地以 HTTPS 运行](../api-reference/cli/next.md#using-https-during-development)
  - 使用 `next dev --experimental-https` 进行测试
- 你的浏览器（Chrome、Safari、Firefox）已启用通知
  - 本地出现提示时，接受使用通知的权限
  - 确保没有在整个浏览器层面全局禁用通知
  - 如果仍然看不到通知，试着换一个浏览器调试

### 8. 保护你的应用

安全是任何 Web 应用的关键一环，对 PWA 尤其如此。Next.js 允许你通过 `next.config.js` 文件配置安全响应头。例如：

```js title="next.config.js"
module.exports = {
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'X-Frame-Options',
            value: 'DENY',
          },
          {
            key: 'Referrer-Policy',
            value: 'strict-origin-when-cross-origin',
          },
        ],
      },
      {
        source: '/sw.js',
        headers: [
          {
            key: 'Content-Type',
            value: 'application/javascript; charset=utf-8',
          },
          {
            key: 'Cache-Control',
            value: 'no-cache, no-store, must-revalidate',
          },
          {
            key: 'Content-Security-Policy',
            value: "default-src 'self'; script-src 'self'",
          },
        ],
      },
    ]
  },
}
```

我们来看这些选项：

1. 全局响应头（应用于所有路由）：
   1. `X-Content-Type-Options: nosniff`：防止 MIME 类型嗅探，降低恶意文件上传的风险。
   2. `X-Frame-Options: DENY`：通过阻止你的站点被嵌入 iframe 来防御点击劫持攻击。
   3. `Referrer-Policy: strict-origin-when-cross-origin`：控制请求中包含多少 referrer 信息，在安全性和功能性之间取得平衡。
2. Service Worker 专用响应头：
   1. `Content-Type: application/javascript; charset=utf-8`：确保 Service Worker 被正确解释为 JavaScript。
   2. `Cache-Control: no-cache, no-store, must-revalidate`：防止 Service Worker 被缓存，确保用户总是拿到最新版本。
   3. `Content-Security-Policy: default-src 'self'; script-src 'self'`：为 Service Worker 实施严格的内容安全策略，只允许同源的脚本。

进一步了解如何用 Next.js 定义[内容安全策略](./content-security-policy.md)。

## 扩展你的 PWA

1. **探索 PWA 能力**：PWA 可以利用各种 Web API 提供高级功能。可以考虑探索后台同步、周期性后台同步或 File System Access API 等功能来增强你的应用。想获得灵感和关于 PWA 能力的最新信息，可以参考 [What PWA Can Do Today](https://whatpwacando.today/) 之类的资源。
2. **静态导出：** 如果你的应用不需要运行服务器，而是要使用文件的静态导出，可以更新 Next.js 配置来启用这一改动。进一步了解请参阅 [Next.js 静态导出文档](./static-exports.md)。不过，你需要从服务器操作改为调用外部 API，并把已定义的响应头移到代理中。
3. **离线支持**：Next.js 提供了实验性的 [`useOffline`](../api-reference/functions/use-offline.md) hook 和与之配套的 [`experimental.useOffline`](../api-reference/config/next-config-js/useOffline.md) 配置，用于感知连接状态的 UI，以及自动重试失败的导航和服务器操作请求。如需基于 Service Worker 的完整离线缓存，一个可选方案是 [Serwist](https://github.com/serwist/serwist)，它为 [Turbopack](https://github.com/serwist/serwist/tree/main/examples/next-turbo-basic) 和 [webpack](https://github.com/serwist/serwist/tree/main/examples/next-basic) 都提供了 Next.js 集成示例。
4. **安全考量**：确保你的 Service Worker 得到了恰当的防护。这包括使用 HTTPS、验证推送消息的来源，以及实现合适的错误处理。
5. **用户体验**：考虑采用渐进增强技术，确保即使用户的浏览器不支持某些 PWA 功能，你的应用也能正常工作。

- [manifest.json](../api-reference/file-conventions/metadata/manifest.md)：manifest.json 文件的 API 参考。
