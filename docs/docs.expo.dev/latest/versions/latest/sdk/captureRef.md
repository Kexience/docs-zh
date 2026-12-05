---
source_url: https://docs.expo.dev/versions/latest/sdk/captureRef
source_hash: sha256:c8f2b2cfb5db0962a5a6f7bac8fc0d050ee08207394bb8fc44d5e0f64f7e1407
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-view-shot

一个可以捕获 React Native 视图并将其保存为图像的库。

Android、iOS、Web，包含在 Expo Go 中

推荐版本：6.1.1

给定一个视图，`captureRef` 实质上会对该视图进行截图，并返回一张图像。这对签名板之类的场景非常有用：用户在上面绘制内容，然后你希望将其保存为图像。

如果你希望从 GLView 中获取快照，我们建议改用 [GLView 的 takeSnapshotAsync](./gl-view.md#takesnapshotasyncoptions)。

## 安装

```sh
# npm
npx expo install react-native-view-shot

# yarn
yarn expo install react-native-view-shot

# pnpm
pnpm expo install react-native-view-shot

# bun
bun expo install react-native-view-shot
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/gre/react-native-view-shot)操作。

## 关于像素值

请记得考虑设备的 `PixelRatio`。在 UI 中处理像素值时，大多数情况下这些单位是"逻辑像素"或"设备无关像素"。而对于 PNG 文件之类的图像，你通常处理的是"物理像素"。你可以使用 React Native API 获取设备的 `PixelRatio`：`PixelRatio.get()`

例如，要保存一张 `1080x1080` 的"FullHD"图片，你会这样做：

```js
const targetPixelCount = 1080; // If you want full HD pictures
const pixelRatio = PixelRatio.get(); // The pixel ratio of the device
// pixels * pixelRatio = targetPixelCount, so pixels = targetPixelCount / pixelRatio
const pixels = targetPixelCount / pixelRatio;

const result = await captureRef(this.imageContainer, {
  result: 'tmpfile',
  height: pixels,
  width: pixels,
  quality: 1,
  format: 'png',
});
```

## 了解更多

[访问官方文档](https://github.com/gre/react-native-view-shot) — 获取 API 及其用法的完整信息。
