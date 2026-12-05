---
source_url: https://docs.expo.dev/versions/latest/sdk/gl-view
source_hash: sha256:814c10a782afb4937383db435d756b37f65b5df20756952ee43b7f83a4360432
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo GLView

一个库，提供充当 OpenGL ES 渲染目标并提供 GLContext 的 GLView。适用于渲染 2D 和 3D 图形。

Android, iOS, Web, Included in Expo Go

推荐版本：~58.0.4

`expo-gl` 提供了一个充当 OpenGL ES 渲染目标的 `View`，适用于渲染 2D 和 3D 图形。在挂载时会创建 OpenGL ES 上下文。它的绘图缓冲区每一帧都会作为该 `View` 的内容呈现。

## 安装

```sh
# npm
npx expo install expo-gl

# yarn
yarn expo install expo-gl

# pnpm
pnpm expo install expo-gl

# bun
bun expo install expo-gl
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 用法

```jsx Basic GL usage
import { View } from 'react-native';
import { GLView } from 'expo-gl';

export default function App() {
  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <GLView style={{ width: 300, height: 300 }} onContextCreate={onContextCreate} />
    </View>
  );
}

function onContextCreate(gl) {
  gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
  gl.clearColor(0, 1, 1, 1);

  // Create vertex shader (shape & position)
  const vert = gl.createShader(gl.VERTEX_SHADER);
  gl.shaderSource(
    vert,
    `
    void main(void) {
      gl_Position = vec4(0.0, 0.0, 0.0, 1.0);
      gl_PointSize = 150.0;
    }
  `
  );
  gl.compileShader(vert);

  // Create fragment shader (color)
  const frag = gl.createShader(gl.FRAGMENT_SHADER);
  gl.shaderSource(
    frag,
    `
    void main(void) {
      gl_FragColor = vec4(0.0, 0.0, 0.0, 1.0);
    }
  `
  );
  gl.compileShader(frag);

  // Link together into a program
  const program = gl.createProgram();
  gl.attachShader(program, vert);
  gl.attachShader(program, frag);
  gl.linkProgram(program);
  gl.useProgram(program);

  gl.clear(gl.COLOR_BUFFER_BIT);
  gl.drawArrays(gl.POINTS, 0, 1);

  gl.flush();
  gl.endFrameEXP();
}
```

## 高层 API

由于 WebGL API 相当底层，在底层通过 `GLView` 渲染、同时使用更高层图形 API 往往会很有帮助。以下库集成了流行的图形 API：

-   [expo-three](https://github.com/expo/expo-three)，用于 [three.js](https://threejs.org)

任何期望 [WebGLRenderingContext](https://www.khronos.org/registry/webgl/specs/latest/1.0/#5.14) 的、支持 WebGL 的库原则上都可以使用。有时这类库会假定存在 web 的 JavaScript 上下文（例如假定存在 `document`）。这通常与资源加载或事件处理有关，而主要渲染逻辑仍然只用纯 WebGL。因此这些库通常仍可以通过一些小变通手段使用。上面提到的 Expo 专用集成已包含针对一些流行库的变通处理。

## 与 Reanimated worklet 集成

要在 Reanimated worklet 内部使用该 API，你需要把 GL 上下文 ID 传入 worklet，并像下面示例中那样重新创建 GL 对象。

```jsx GL usage in reanimated worklet
import { View } from 'react-native';
import { runOnUI } from 'react-native-reanimated';
import { GLView } from 'expo-gl';

function render(gl) {
  'worklet';
  // add your WebGL code here
}

function onContextCreate(gl) {
  runOnUI((contextId: number) => {
    'worklet';
    const gl = GLView.getWorkletContext(contextId);
    render(gl);
  })(gl.contextId);
}

export default function App() {
  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <GLView
        style={{ width: 300, height: 300 }}
        enableExperimentalWorkletSupport
        onContextCreate={onContextCreate}
      />
    </View>
  );
}
```

关于如何配合 Reanimated 和 Gesture Handler 使用 `expo-gl` 的更深入示例，请查看[该示例](https://github.com/expo/expo/tree/main/apps/native-component-list/src/screens/GL/GLReanimatedExample.tsx)。

### 限制

worklet 运行时对在其中运行的代码有一些限制，所以如果你已有现成的 WebGL 代码，它很可能需要做一些修改才能在 worklet 线程中运行。

-   像 Pixi.js 或 Three.js 这样的第三方库无法在 worklet 中运行，你只能使用开头加上了 `'worklet'` 的函数。
-   如果你需要加载一些资源传给 WebGL 代码，必须在主线程完成，并通过某种引用传给 worklet。如果你使用 `expo-assets`，可以直接把 `Asset.fromModule` 返回的 asset 对象，或 `useAssets` hook 返回的对象传给 `runOnUI` 函数。
-   要实现渲染循环，你需要使用 `requestAnimationFrame`，像 `setTimeout` 这样的 API 不受支持。

要了解更多，请查看 [Reanimated 文档](https://docs.swmansion.com/react-native-reanimated/docs/guides/worklets/)。

## 远程调试与 GLView

在启用远程调试时，该 API 无法按预期工作。React Native 调试器在你的电脑上而不是移动设备上运行 JavaScript。GLView 依赖 Chrome 不支持的同步原生调用。

## API

```js
import { GLView } from 'expo-gl';
```

## 组件

### `GLView`

支持的平台：Android、iOS、Web。

类型：React.[Component](https://react.dev/reference/react/Component)<[GLViewProps](./gl-view.md#glviewprops)\>

一个充当 OpenGL ES 渲染目标的 View。在挂载时会创建 OpenGL ES 上下文。它的绘图缓冲区每一帧都会作为该 View 的内容呈现。

GLViewProps

### `enableExperimentalWorkletSupport`

支持的平台：Android、iOS、Web。

可选 • 类型：`boolean` • 默认值：`false`

启用从 Reanimated worklet 线程上运行的代码中与 `gl` 对象交互的能力。

### `msaaSamples`

支持的平台：iOS。

可选 • 类型：`number` • 默认值：`4`

`GLView` 可以启用 iOS 内置的[多重采样](https://www.khronos.org/registry/OpenGL/extensions/APPLE/APPLE_framebuffer_multisample.txt)。该属性指定要使用的采样数。把它设为 `0` 会关闭多重采样。

### `onContextCreate`

支持的平台：Android、iOS、Web。

类型：(gl: [ExpoWebGLRenderingContext](./gl-view.md#expowebglrenderingcontext)) => void

一个在 OpenGL ES 上下文创建时被调用的函数。该函数接收一个参数 `gl`，它扩展了 [WebGLRenderingContext](https://www.khronos.org/registry/webgl/specs/latest/1.0/#5.14) 接口。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 静态方法

### `createContextAsync()`

支持的平台：Android、iOS、Web。

一个命令式 API，用于创建没有底层视图的 headless 上下文。它适用于 headless 渲染，或者当你希望每个应用只保留一个上下文并在多个组件之间共享时使用。它比常规上下文略快，因为它不交换帧缓冲，也不把它们呈现到画布上，但你可能需要自行截图才能呈现其结果。注意，使用 `createContextAsync` 创建的上下文必须用 `destroyContextAsync` 销毁。另外请注意，在截图之前你需要设置 viewport，并创建自己的帧缓冲和纹理作为绘制目标。

返回：`Promise<ExpoWebGLRenderingContext>`

一个解析为 WebGL 上下文对象的 promise。更多细节见 [WebGL API](./gl-view.md#webgl-api)。

### `destroyContextAsync(exgl)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `exgl`(optional) | number \| [ExpoWebGLRenderingContext](./gl-view.md#expowebglrenderingcontext) | 要销毁的 WebGL 上下文。 |

  

销毁指定的上下文。该方法旨在用于销毁由 `createContextAsync` 创建的 headless 上下文。

返回：`Promise<boolean>`

一个解析为布尔值的 promise，若给定上下文存在且已被成功销毁则为 `true`。

### `takeSnapshotAsync(exgl, options)`

支持的平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `exgl`(optional) | number \| [ExpoWebGLRenderingContext](./gl-view.md#expowebglrenderingcontext) | 要从中截图的 WebGL 上下文。 |
| `options`(optional) | [SnapshotOptions](./gl-view.md#snapshotoptions) | 默认值：`{}` |

  

对帧缓冲截图，并将其作为文件保存到应用的缓存目录中。

返回：`Promise<GLSnapshot>`

一个解析为 `GLSnapshot` 对象的 promise。

## 组件方法

### `createCameraTextureAsync(cameraRefOrHandle)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `cameraRefOrHandle` | [ComponentOrHandle](./gl-view.md#componentorhandle) |

  

返回：`Promise<WebGLTexture>`

### `destroyObjectAsync(glObject)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `glObject` | [WebGLObject](./gl-view.md#webglobject) |

  

返回：`Promise<boolean>`

### `takeSnapshotAsync(options)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [SnapshotOptions](./gl-view.md#snapshotoptions) |

  

与静态的 [`takeSnapshotAsync()`](./gl-view.md#takesnapshotasyncoptions) 相同，但使用与调用该方法的视图关联的 WebGL 上下文。

返回：`Promise<GLSnapshot>`

## 方法

### `GLView.getWorkletContext(contextId)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `contextId` | `number` |

  

返回：`ExpoWebGLRenderingContext | undefined`

## 接口

### `ExpoWebGLRenderingContext`

支持的平台：Android、iOS、Web。

继承自：[WebGL2RenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext)

| Property | Type | Description |
| --- | --- | --- |
| contextId | `number` | - |

ExpoWebGLRenderingContext Methods

### `__expoSetLogging(option)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `option` | [GLLoggingOption](./gl-view.md#glloggingoption) |

  

返回：`void`

### `_expo_texImage2D(...props)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `...props` | `any[]` |

  

返回：`void`

### `_expo_texSubImage2D(...props)`

支持的平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `...props` | `any[]` |

  

返回：`void`

### `endFrameEXP()`

支持的平台：Android、iOS、Web。

返回：`void`

### `flushEXP()`

支持的平台：Android、iOS、Web。

返回：`void`

## 类型

### `ComponentOrHandle`

支持的平台：Android、iOS、Web。

字面量类型：`union`

可接受的值为：`null` | `number` | [Component](https://react.dev/reference/react/Component)<any, any\> | `ComponentClass<any>`

### `GLSnapshot`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| height | `number` | 截图的高度。 |
| localUri | `string` | `uri` 的同义词。使截图对象与 `texImage2D` 兼容。 |
| uri | string \| [Blob](https://developer.mozilla.org/en-US/docs/Web/API/Blob) \| null | 指向该截图的 URI。 |
| width | `number` | 截图的宽度。 |

### `SnapshotOptions`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| compress(optional) | `number` | `0` 到 `1.0` 范围内的一个值，用于指定结果图片的压缩级别。`1.0` 表示不压缩，`0` 表示最高压缩。Default: `1.0` |
| flip(optional) | `boolean` | 是否垂直翻转截图。Default: `false` |
| format(optional) | `'jpeg' \| 'png' \| 'webp'` | 指定应使用哪种压缩类型，以及结果文件扩展名是什么。PNG 压缩是无损的但较慢，JPEG 更快但图片会有可见的瑕疵。注意：使用 WebP 格式时，iOS 版本会打印一条警告，并改为生成 'png' 文件。这种情况下建议使用平台特定代码。Default: `'jpeg'` |
| framebuffer(optional) | [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) | 指定要从中读取的帧缓冲。默认为视图中呈现的底层帧缓冲；若上下文是 headless 的，则为当前帧缓冲。 |
| rect(optional) | `{ height: number, width: number, x: number, y: number }` | 用于裁剪截图的矩形。它会被直接传给 `glReadPixels`。 |

### `SurfaceCreateEvent`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| nativeEvent | `{ exglCtxId: number }` | - |

### `WebGLObject`

支持的平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| id | `number` | - |

## 枚举

### `GLLoggingOption`

支持的平台：Android、iOS、Web。

#### `DISABLED`

`GLLoggingOption.DISABLED = 0`

完全禁用日志记录。

#### `METHOD_CALLS`

`GLLoggingOption.METHOD_CALLS = 1`

记录方法调用、其参数与结果。

#### `GET_ERRORS`

`GLLoggingOption.GET_ERRORS = 2`

在每次其他方法调用之后调用 `gl.getError()`，若返回错误则打印。该选项对性能有显著影响，因为此方法是阻塞的。

#### `RESOLVE_CONSTANTS`

`GLLoggingOption.RESOLVE_CONSTANTS = 4`

把类型为 `number` 的参数解析为其常量名称。

#### `TRUNCATE_STRINGS`

`GLLoggingOption.TRUNCATE_STRINGS = 8`

启用该选项后会截断长字符串。当你的 shader 非常庞大、记录它们会显著降低性能时，这会很有用。

#### `ALL`

`GLLoggingOption.ALL = 15`

启用所有其他选项。它隐含 `GET_ERRORS`，所以请注意性能下降。

## WebGL API

组件挂载并且 OpenGL ES 上下文创建完成之后，通过 `onContextCreate` 属性收到的 `gl` 对象就成为访问该 OpenGL ES 上下文的接口，提供 WebGL API。它类似于 WebGL 2 规范中的 [WebGL2RenderingContext](https://registry.khronos.org/webgl/specs/latest/2.0/#3.7)。

一些较旧的 Android 设备可能不支持 WebGL2 特性。要检查设备是否支持 WebGL2，建议使用 `gl instanceof WebGL2RenderingContext`。

另外还提供了一个方法 `gl.endFrameEXP()`，它通知上下文当前帧已可呈现。这类似于其他 OpenGL 平台中的 'swap buffers' API 调用。

以下 WebGL2RenderingContext 方法目前尚未实现：

-   `getFramebufferAttachmentParameter()`
-   `getRenderbufferParameter()`
-   `compressedTexImage2D()`
-   `compressedTexSubImage2D()`
-   `getTexParameter()`
-   `getUniform()`
-   `getVertexAttrib()`
-   `getVertexAttribOffset()`
-   `getBufferSubData()`
-   `getInternalformatParameter()`
-   `renderbufferStorageMultisample()`
-   `compressedTexImage3D()`
-   `compressedTexSubImage3D()`
-   `fenceSync()`
-   `isSync()`
-   `deleteSync()`
-   `clientWaitSync()`
-   `waitSync()`
-   `getSyncParameter()`
-   `getActiveUniformBlockParameter()`

[`texImage2D()`](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/texImage2D) 的 `pixels` 参数必须是 `null`、带像素数据的 `ArrayBuffer`，或形如 `{ localUri }` 的对象，其中 `localUri` 是设备文件系统中某张图片的 `file://` URI。因此，需要先对 `Asset` 对象调用 `.downloadAsync()`（并等待完成）来获取该资源。

出于效率考虑，这些方法当前的实现不会对参数做类型或边界检查。所以传入无效参数可能导致原生崩溃。我们计划在后续 SDK 版本中更新 API 以进行参数检查。

目前，错误检查的优先级较低，因为各引擎通常并不依赖 OpenGL API 做参数检查；否则，底层 OpenGL ES 实现所做的检查通常已经足够。
