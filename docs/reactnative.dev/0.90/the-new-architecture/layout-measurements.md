---
source_url: https://reactnative.dev/docs/the-new-architecture/layout-measurements
source_hash: sha256:38182c47df1d6954b3ea1c8a90ad03c745794c52de92dbe60c52a45d5bc98126
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 测量布局

有时你需要测量当前布局，以便对整体布局做一些调整，或者据此做决策并调用某些特定逻辑。

React Native 提供了一些原生方法，用来获知视图的测量结果。

调用这些方法的最佳方式是在 `useLayoutEffect` Hook 中：这样你能拿到这些测量值的最新结果，并且可以在测量计算完成的同一帧内应用改动。

典型的代码看起来像这样：

```tsx
function AComponent({children}) {
  const targetRef = useRef(null);

  useLayoutEffect(
    () => {
      targetRef.current?.measure(
        (x, y, width, height, pageX, pageY) => {
          //do something with the measurements
        },
      );
    },
    [/* add dependencies here */],
  );

  return <View ref={targetRef}>{children}</View>;
}
```

:::note
这里描述的方法在 React Native 提供的大多数默认组件上都可用。不过，它们_不_可用于那些并非直接由原生视图支撑的组合组件。这通常包括你自己在应用中定义的绝大多数组件。
:::

## measure(callback)

确定给定视图在视口中的屏幕位置（`x` 和 `y`）、`width` 和 `height`。通过异步回调返回这些值。如果成功，回调会以以下参数被调用：

- `x`：被测视图原点（左上角）在视口中的 `x` 坐标。
- `y`：被测视图原点（左上角）在视口中的 `y` 坐标。
- `width`：视图的 `width`。
- `height`：视图的 `height`。
- `pageX`：视图在视口（通常是整个屏幕）中的 `x` 坐标。
- `pageY`：视图在视口（通常是整个屏幕）中的 `y` 坐标。

此外，`measure()` 返回的 `width` 和 `height` 是组件在视口中的 `width` 和 `height`。

## measureInWindow(callback)

确定给定视图在窗口中的位置（`x` 和 `y`），并通过异步回调返回这些值。如果 React 根视图嵌入在另一个原生视图中，这将给出绝对坐标。如果成功，回调会以以下参数被调用：

- `x`：视图在当前窗口中的 `x` 坐标。
- `y`：视图在当前窗口中的 `y` 坐标。
- `width`：视图的 `width`。
- `height`：视图的 `height`。
