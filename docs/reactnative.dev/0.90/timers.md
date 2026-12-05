---
source_url: https://reactnative.dev/docs/timers
source_hash: sha256:d628b4b7460ba898dd15c6a9460b13a00d8f3a94de2534d5666441bed7d2d6c8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 定时器

定时器是应用的重要组成部分，React Native 实现了[浏览器定时器](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous/Timeouts_and_intervals)。

## 定时器

- `setTimeout` 与 `clearTimeout`
- `setInterval` 与 `clearInterval`
- `setImmediate` 与 `clearImmediate`
- `requestAnimationFrame` 与 `cancelAnimationFrame`

`requestAnimationFrame(fn)` 与 `setTimeout(fn, 0)` 并不相同——前者在所有帧刷新完成后触发，后者则尽可能快地触发（在 iPhone 5S 上每秒超过 1000 次）。

`setImmediate` 在当前 JavaScript 执行块的末尾执行，也就是在把批量响应发回原生之前。注意，如果你在 `setImmediate` 回调里调用 `setImmediate`，它会立即执行，中间不会让出控制权给原生。

`Promise` 的实现使用 `setImmediate` 作为其异步机制。

:::note
在 Android 上调试时，如果调试器与设备之间的时间发生漂移，动画、事件行为等可能无法正常工作，或者结果不准确。
请在调试器所在机器上运行 ``adb shell "date `date +%m%d%H%M%Y.%S%3N`"`` 来校正时间。在真机上使用需要 root 权限。
:::
