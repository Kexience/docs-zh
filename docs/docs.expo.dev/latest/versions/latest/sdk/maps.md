---
source_url: https://docs.expo.dev/versions/latest/sdk/maps
source_hash: sha256:302ea843bd929af4725b7b7457858623d9f82b6fcb107ca6cb5cf062ce2950ee
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Maps

一个在 Android 上提供对 Google Maps 访问、在 iOS 上提供对 Apple Maps 访问的库。

Android、iOS

推荐版本：~58.0.11

> 在 iOS 上，Expo Maps 使用 Apple Maps，并要求 **iOS 17 或更高版本**。部分功能要求 **iOS 18 或更高版本**，包括标记、注记和覆盖物的点击回调（例如 `onMarkerClick` 和 `onPolylineClick`）以及通过代码选择（`selectMarker` 和 `selectAnnotation`）。

## 安装

#### 安装库

```sh
# npm
npx expo install expo-maps

# yarn
yarn expo install expo-maps

# pnpm
pnpm expo install expo-maps

# bun
bun expo install expo-maps
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-maps`](https://github.com/expo/examples/tree/master/with-maps) 示例已经安装并配置好了 `expo-maps`：

```sh
# npm
npx create-expo-app --example with-maps

# yarn
yarn create expo-app --example with-maps

# pnpm
pnpm create expo-app --example with-maps

# bun
bun create expo --example with-maps
```

  

[观看：Expo Maps 深入解析](https://www.youtube.com/watch?v=jDCuaIQ9vd0) — 使用 expo-maps 库为你的 Expo 应用添加 Google Maps 和 Apple Maps。

## 配置

Expo Maps 提供对 Android 和 iOS 上平台原生地图 API 的访问。

-   **Apple Maps（仅 iOS 可用）**。安装此包后无需额外配置即可使用。
-   **Google Maps（仅 Android 可用）**。尽管 Google 提供了适用于 iOS 的 Google Maps SDK，但 Expo Maps 只在 Android 上支持它。如果你想在 iOS 上使用 Google Maps，可以考虑使用[替代库](https://reactnative.directory/)或[自行编写](https://docs.expo.dev/modules/overview.md)。

### Google Cloud API 设置

**在 Android 上使用 Google Maps 之前**，你需要注册一个 Google Cloud API 项目、启用 Maps SDK for Android，并把相关配置添加到你的 Expo 项目。

#### 在 Android 上设置 Google Maps

> 如果你已经为 Android 上的其他 Google 服务（例如 Google Sign In）注册过项目，只需在项目中启用 **Maps SDK for Android**，然后跳到第 4 步。

**注册 Google Cloud API 项目并启用 Maps SDK for Android**

-   在浏览器中打开 [Google API Manager](https://console.cloud.google.com/apis) 并创建一个项目。
-   创建完成后，进入该项目并启用 **Maps SDK for Android**。

**复制应用的 SHA-1 证书指纹**

#### 用于 Google Play 商店

-   **如果你要将应用部署到 Google Play 商店**，至少需要[把应用二进制上传到 Google Play 控制台](https://docs.expo.dev/submit/android.md)一次。这是 Google 生成应用签名凭据所必需的。
-   进入 **[Google Play 控制台](https://play.google.com/console) >（你的应用）> 发布 > 设置 > 应用完整性 > 应用签名**。
-   复制 **SHA-1 证书指纹**的值。

#### 用于开发构建

-   如果你已经创建了[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md)，你的项目将使用调试密钥库签名。
-   构建完成后，进入[项目仪表盘](https://expo.dev/accounts/%5Busername%5D/projects/%5Bproject-name%5D)，然后在 **项目设置** 下点击 **凭据**。
-   在 **应用标识符** 下，点击你项目的包名，然后在 **Android 密钥库** 下复制 **SHA-1 证书指纹**的值。

**创建 API 密钥**

-   进入 [Google Cloud 凭据管理器](https://console.cloud.google.com/apis/credentials)，点击 **创建凭据**，然后点击 **API 密钥**。
-   在弹出的对话框中，点击 **编辑 API 密钥**。
-   在 **密钥限制** > **应用限制** 下，选择 **Android 应用**。
-   在 **限制对你的 Android 应用的使用** 下，点击 **添加一项**。
-   把 **app.json** 中的 `android.package`（例如：`com.company.myapp`）添加到包名字段中。
-   然后，添加第 2 步中得到的 **SHA-1 证书指纹**的值。
-   点击 **完成**，然后点击 **保存**。

**将 API 密钥添加到你的项目**

-   把你的 **API 密钥**复制到 **app.json** 中的 `android.config.googleMaps.apiKey` 字段。
-   创建一个新的开发构建，现在你就能在 Android 上通过 `expo-maps` 使用 Google Maps API 了。

## 权限

要在地图上显示用户的位置，你需要事先声明并请求位置权限。如果你的项目使用 config plugin（配置插件），可以通过内置的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)进行配置（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)）。该插件允许你配置各种无法在运行时设置的属性，这些属性需要构建新的应用二进制才能生效。如果你的应用**没有**使用 CNG，则需要手动配置该库。

### 带配置插件的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-maps",
        {
          "requestLocationPermission": true,
          "locationPermission": "Allow $(PRODUCT_NAME) to use your location"
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `requestLocationPermission` | `false` | 一个布尔值，用于向 **AndroidManifest.xml** 和 **Info.plist** 添加权限。 |
| `locationPermission` | `"Allow $(PRODUCT_NAME) to use your location"` | 仅限：iOS。一个字符串，用于设置 [`NSLocationWhenInUseUsageDescription`](./maps.md#permission-nslocationwheninuseusagedescription) 权限提示信息。 |

## 用法

```tsx
import { AppleMaps, GoogleMaps } from 'expo-maps';
import { Platform, Text } from 'react-native';

export default function App() {
  if (Platform.OS === 'ios') {
    return <AppleMaps.View style={{ flex: 1 }} />;
  } else if (Platform.OS === 'android') {
    return <GoogleMaps.View style={{ flex: 1 }} />;
  } else {
    return <Text>Maps are only available on Android and iOS</Text>;
  }
}
```

### 自定义标记图标

你可以使用 `expo-image` 中的 [`useImage`](./image.md#useimagesource-options-dependencies) Hook 加载自定义的标记和注记图标。

#### Google Maps

下面的示例展示了如何在 Android 上使用 Google Maps 显示自定义标记图标。

```tsx
import { useImage } from 'expo-image';
import { GoogleMaps } from 'expo-maps';

export default function Map() {
  const icon = useImage('https://example.com/marker.svg', { maxWidth: 48, maxHeight: 48 });

  return (
    <GoogleMaps.View
      style={{ flex: 1 }}
      markers={[
        {
          coordinates: { latitude: 37.78825, longitude: -122.4324 },
          icon: icon ?? undefined,
          anchor: { x: 0.5, y: 0.5 },
        },
      ]}
    />
  );
}
```

`GoogleMaps.Marker.icon` 接受一个图片引用，例如 `expo-image` 包中 `useImage` Hook 返回的值。它不接受直接传入的图片源。

标记的大小由已加载图片的尺寸决定，而不是由标记样式属性决定。对于 SVG 图标，请在 SVG 中设置 `width`、`height` 和 `viewBox`，或者向 `useImage` Hook 传入 `maxWidth` 和 `maxHeight`。你可以使用 `anchor` 让自定义图标与其坐标对齐。

#### Apple Maps

下面的示例展示了如何在 iOS 上使用 Apple Maps 显示自定义注记图标。

```tsx
import { useImage } from 'expo-image';
import { AppleMaps } from 'expo-maps';

export default function Map() {
  const icon = useImage('https://example.com/marker.svg');

  return (
    <AppleMaps.View
      style={{ flex: 1 }}
      annotations={[
        {
          coordinates: { latitude: 37.78825, longitude: -122.4324 },
          icon: icon ?? undefined,
        },
      ]}
    />
  );
}
```

`AppleMaps.Annotation.icon` 接受一个图片引用，例如 `expo-image` 库中 `useImage` Hook 返回的值。你可以使用 `AppleMaps.Annotation` 来显示自定义的图片图标。`AppleMaps.Marker` 支持标记专用的选项，例如 `systemImage`、`monogram` 和 `tintColor`。

## API

```js
import { AppleMaps, GoogleMaps } from 'expo-maps';

// AppleMaps.View and GoogleMaps.View are the React components
```

## 组件

### `AppleMapsView`

支持平台：iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[Component](https://react.dev/reference/react/Component)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[AppleMapsViewProps](./maps.md#applemapsviewprops), 'ref'\>\>\>

AppleMapsViewProps

### `annotations`

支持平台：iOS。

可选 • 类型：[AppleMapsAnnotation[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemapsannotation)

要在地图上显示的注记数组。

### `cameraPosition`

支持平台：iOS。

可选 • 类型：[CameraPosition](https://docs.expo.dev/versions/v58.0.0/sdk/maps.md#cameraposition-2)

地图的初始相机位置。

### `circles`

支持平台：iOS。

可选 • 类型：[AppleMapsCircle[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemapscircle)

要在地图上显示的圆形数组。

### `colorScheme`

支持平台：iOS。

可选 • 类型：[AppleMapsColorScheme](./maps.md#applemapscolorscheme) • 默认值：`AppleMapsColorScheme.AUTOMATIC`

控制地图的配色方案（外观）。可用它强制地图以浅色或深色模式显示。

### `markers`

支持平台：iOS。

可选 • 类型：[AppleMapsMarker[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemapsmarker)

要在地图上显示的标记数组。

### `onAnnotationClick`

支持平台：iOS 18.0+。

可选 • 类型：(event: [AppleMapsAnnotation](./maps.md#applemapsannotation)) => void

点击注记时调用的 lambda。

### `onCameraMove`

支持平台：iOS。

可选 • 类型：(event: [CameraMoveEvent](./maps.md#cameramoveevent)) => void

用户移动地图时调用的 lambda。在初始挂载时也会以起始视口运行一次。

### `onCircleClick`

支持平台：iOS 18.0+。

可选 • 类型：(event: [AppleMapsCircle](./maps.md#applemapscircle)) => void

点击圆形时调用的 lambda。

### `onMapClick`

支持平台：iOS。

可选 • 类型：(event: { coordinates: [Coordinates](./maps.md#coordinates) }) => void

用户点击地图时调用的 lambda。如果用户点击的是 POI 或标记，则不会调用。

### `onMarkerClick`

支持平台：iOS 18.0+。

可选 • 类型：(event: [AppleMapsMarker](./maps.md#applemapsmarker)) => void

点击标记时调用的 lambda。

### `onPolygonClick`

支持平台：iOS 18.0+。

可选 • 类型：(event: [AppleMapsPolygon](./maps.md#applemapspolygon)) => void

点击多边形时调用的 lambda。

### `onPolylineClick`

支持平台：iOS 18.0+。

可选 • 类型：(event: [AppleMapsPolyline](./maps.md#applemapspolyline)) => void

点击折线时调用的 lambda。

### `polygons`

支持平台：iOS。

可选 • 类型：[AppleMapsPolygon[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemapspolygon)

要在地图上显示的多边形数组。

### `polylines`

支持平台：iOS。

可选 • 类型：[AppleMapsPolyline[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemapspolyline)

要在地图上显示的折线数组。

### `properties`

支持平台：iOS。

可选 • 类型：[AppleMapsProperties](./maps.md#applemapsproperties)

地图的属性。

### `ref`

支持平台：iOS。

可选 • 类型：Ref<[AppleMapsViewType](./maps.md#applemapsviewtype)\>

### `style`

支持平台：iOS。

可选 • 类型：StyleProp<[ViewStyle](https://reactnative.dev/docs/view-style-props)\>

### `uiSettings`

支持平台：iOS。

可选 • 类型：[AppleMapsUISettings](./maps.md#applemapsuisettings)

用于地图上 UI 相关设置的 `MapUiSettings`。

### `GoogleMapsView`

支持平台：Android。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[Component](https://react.dev/reference/react/Component)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[GoogleMapsViewProps](./maps.md#googlemapsviewprops), 'ref'\>\>\>

GoogleMapsViewProps

### `cameraPosition`

支持平台：Android。

可选 • 类型：[CameraPosition](https://docs.expo.dev/versions/v58.0.0/sdk/maps.md#cameraposition-2)

地图的初始相机位置。

### `circles`

支持平台：Android。

可选 • 类型：[GoogleMapsCircle[]](https://docs.expo.dev/versions/latest/sdk/maps.md#googlemapscircle)

要在地图上显示的圆形数组。

### `colorScheme`

支持平台：Android。

可选 • 类型：[GoogleMapsColorScheme](./maps.md#googlemapscolorscheme)

定义地图的配色方案。

### `contentPadding`

支持平台：Android。

可选 • 类型：[GoogleMapsContentPadding](./maps.md#googlemapscontentpadding)

用于表示地图边缘附近的某些区域可能被遮挡的内边距值。地图会移动 Google 徽标等内容以避免与内边距重叠。

### `mapOptions`

支持平台：Android。

可选 • 类型：[GoogleMapsMapOptions](./maps.md#googlemapsmapoptions)

定义 GoogleMap 的配置 GoogleMapOptions

### `markers`

支持平台：Android。

可选 • 类型：[GoogleMapsMarker[]](https://docs.expo.dev/versions/latest/sdk/maps.md#googlemapsmarker)

要在地图上显示的标记数组。

### `onCameraMove`

支持平台：Android。

可选 • 类型：(event: [CameraMoveEvent](./maps.md#cameramoveevent)) => void

用户移动地图时调用的 lambda。在初始挂载时也会以起始视口运行一次。

### `onCircleClick`

支持平台：Android。

可选 • 类型：(event: [GoogleMapsCircle](./maps.md#googlemapscircle)) => void

点击圆形时调用的 lambda。

### `onMapClick`

支持平台：Android。

可选 • 类型：(event: { coordinates: [Coordinates](./maps.md#coordinates) }) => void

用户点击地图时调用的 lambda。如果用户点击的是 POI 或标记，则不会调用。

### `onMapLoaded`

支持平台：Android。

可选 • 类型：`() => void`

地图加载完成时调用的 lambda。

### `onMapLongClick`

支持平台：Android。

可选 • 类型：(event: { coordinates: [Coordinates](./maps.md#coordinates) }) => void

用户长按地图时调用的 lambda。

### `onMarkerClick`

支持平台：Android。

可选 • 类型：(event: [GoogleMapsMarker](./maps.md#googlemapsmarker)) => void

点击标记时调用的 lambda

### `onPOIClick`

支持平台：Android。

可选 • 类型：(event: { coordinates: [Coordinates](./maps.md#coordinates), name: string }) => void

点击 POI 时调用的 lambda。

### `onPolygonClick`

支持平台：Android。

可选 • 类型：(event: [GoogleMapsPolygon](./maps.md#googlemapspolygon)) => void

点击多边形时调用的 lambda。

### `onPolylineClick`

支持平台：Android。

可选 • 类型：(event: [GoogleMapsPolyline](./maps.md#googlemapspolyline)) => void

点击折线时调用的 lambda。

### `polygons`

支持平台：Android。

可选 • 类型：[GoogleMapsPolygon[]](https://docs.expo.dev/versions/latest/sdk/maps.md#googlemapspolygon)

要在地图上显示的多边形数组。

### `polylines`

支持平台：Android。

可选 • 类型：[GoogleMapsPolyline[]](https://docs.expo.dev/versions/latest/sdk/maps.md#googlemapspolyline)

要在地图上显示的折线数组。

### `properties`

支持平台：Android。

可选 • 类型：[GoogleMapsProperties](./maps.md#googlemapsproperties)

地图的属性。

### `ref`

支持平台：Android。

可选 • 类型：Ref<[GoogleMapsViewType](./maps.md#googlemapsviewtype)\>

### `style`

支持平台：Android。

可选 • 类型：StyleProp<[ViewStyle](https://reactnative.dev/docs/view-style-props)\>

### `uiSettings`

支持平台：Android。

可选 • 类型：[GoogleMapsUISettings](./maps.md#googlemapsuisettings)

用于地图上 UI 相关设置的 `MapUiSettings`。

### `userLocation`

支持平台：Android。

可选 • 类型：[GoogleMapsUserLocation](./maps.md#googlemapsuserlocation)

用户位置，会覆盖默认行为。

### `GoogleStreetView`

支持平台：Android。

类型：React.Element<[GoogleStreetViewProps](./maps.md#googlestreetviewprops)\>

GoogleStreetViewProps

### `isPanningGesturesEnabled`

支持平台：Android。

可选 • 类型：`boolean`

### `isStreetNamesEnabled`

支持平台：Android。

可选 • 类型：`boolean`

### `isUserNavigationEnabled`

支持平台：Android。

可选 • 类型：`boolean`

### `isZoomGesturesEnabled`

支持平台：Android。

可选 • 类型：`boolean`

### `position`

支持平台：Android。

类型：[StreetViewCameraPosition](./maps.md#streetviewcameraposition)

### `style`

支持平台：Android。

可选 • 类型：StyleProp<[ViewStyle](https://reactnative.dev/docs/view-style-props)\>

## Hooks

### `useLocationPermissions(options)`

支持平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问位置的权限。它同时使用 `requestPermissionsAsync` 和 `getPermissionsAsync` 来与权限系统交互。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = useLocationPermissions();
```

## 方法

### `Maps.getPermissionsAsync()`

支持平台：Android、iOS。

返回：`Promise<PermissionResponse>`

### `Maps.requestPermissionsAsync()`

支持平台：Android、iOS。

返回：`Promise<PermissionResponse>`

## 类型

### `AppleMapsAnchor`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| x | `number` | 归一化的水平锚点，从 0.0（左边缘）到 1.0（右边缘）。 |
| y | `number` | 归一化的垂直锚点，从 0.0（上边缘）到 1.0（下边缘）。 |

### `AppleMapsAnnotation`

支持平台：iOS。

类型：[AppleMapsMarker](./maps.md#applemapsmarker)，并由以下属性扩展：

| Property | Type | Description |
| --- | --- | --- |
| anchor(optional) | [AppleMapsAnchor](./maps.md#applemapsanchor) | 注记内容中放置在坐标处的那个点。默认值为将内容居中于坐标，因此针形图标需要 `{ x: 0.5, y: 1 }` 才能让针尖指向坐标。锚点相对于整个注记内容解析，也就是图标加上 `text`。设置了 `text` 时，内容可能比图标更大，同样的值会锚定到内容中的不同点。注意：GoogleMaps.Marker 使用相同的坐标系，但默认值为 { x: 0.5, y: 1 }，即图标的底部中心。 |
| backgroundColor(optional) | `string` | 注记的背景颜色。 |
| icon(optional) | [SharedRefType](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\> | 在注记中显示的自定义图标。 |
| text(optional) | `string` | 在注记中显示的文字。 |
| textColor(optional) | `string` | 注记的文字颜色。 |

### `AppleMapsCircle`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| center | [Coordinates](./maps.md#coordinates) | 圆形的坐标。 |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 圆形的颜色。 |
| id(optional) | `string` | 圆形的唯一标识符。可用于在 `onCircleClick` 事件中识别被点击的圆形。 |
| lineColor(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 圆形线条的颜色。 |
| lineWidth(optional) | `number` | 圆形线条的宽度。 |
| radius | `number` | 圆形的半径（单位为米）。 |
| width(optional) | `number` | 圆形的宽度。 |

### `AppleMapsMarker`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| coordinates(optional) | [Coordinates](./maps.md#coordinates) | 标记的坐标。 |
| id(optional) | `string` | 标记的唯一标识符。可用于在 `onMarkerClick` 事件中识别被点击的标记。 |
| monogram(optional) | `string` | 支持平台：iOS 17.0+。一段简短文字（通常是首字母或 1-2 个字符），显示在标记气泡上。它与 `systemImage` 互斥。如果两者都提供，则以 `systemImage` 为准。 |
| systemImage(optional) | `string` | 为标记显示的 SF Symbol。它与 `monogram` 互斥。如果两者都提供，则以 `systemImage` 为准。 |
| tintColor(optional) | `string` | 标记的着色颜色。 |
| title(optional) | `string` | 标记的标题，在点击标记时显示在气泡中。 |

### `AppleMapsPointOfInterestCategories`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| excluding(optional) | [AppleMapPointOfInterestCategory[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemappointofinterestcategory) | 要排除的 POI 类别。要显示所有 POI，请将其设置为空数组。 |
| including(optional) | [AppleMapPointOfInterestCategory[]](https://docs.expo.dev/versions/latest/sdk/maps.md#applemappointofinterestcategory) | 要包含的 POI 类别。要隐藏所有 POI，请将其设置为空数组。 |

### `AppleMapsPolygon`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 多边形的颜色。 |
| coordinates | [Coordinates[]](https://docs.expo.dev/versions/latest/sdk/maps.md#coordinates) | 圆形的坐标。 |
| id(optional) | `string` | 多边形的唯一标识符。可用于在 `onPolygonClick` 事件中识别被点击的多边形。 |
| lineColor(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 多边形的颜色。 |
| lineWidth(optional) | `number` | 多边形的宽度。 |

### `AppleMapsPolyline`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 折线的颜色。 |
| contourStyle(optional) | [AppleMapsContourStyle](./maps.md#applemapscontourstyle) | 折线的样式。 |
| coordinates | [Coordinates[]](https://docs.expo.dev/versions/latest/sdk/maps.md#coordinates) | 折线的坐标。 |
| id(optional) | `string` | 折线的唯一标识符。可用于在 `onPolylineClick` 事件中识别被点击的折线。 |
| width(optional) | `number` | 折线的宽度。 |

### `AppleMapsProperties`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| elevation(optional) | [AppleMapsMapStyleElevation](./maps.md#applemapsmapstyleelevation) | 用于决定地图是否渲染海拔的值。 |
| emphasis(optional) | [AppleMapsMapStyleEmphasis](./maps.md#applemapsmapstyleemphasis) | 控制框架如何强调地图要素的值。 |
| isMyLocationEnabled(optional) | `boolean` | 是否在地图上显示用户位置。默认值：`false` |
| isTrafficEnabled(optional) | `boolean` | 是否在地图上启用路况图层。 |
| mapType(optional) | [AppleMapsMapType](./maps.md#applemapsmaptype) | 定义应使用哪种地图类型。 |
| pointsOfInterest(optional) | [AppleMapsPointOfInterestCategories](./maps.md#applemapspointofinterestcategories) | 用于定义要在地图上包含或排除的兴趣点的结构。 |
| polylineTapThreshold(optional) | `number` | 折线被判定为命中的最大点击距离（单位：米）。如果距离超过该阈值，则折线不被视为命中。若发生命中，将触发 `onPolylineClick` 事件。默认为 20 米。 |
| selectionEnabled(optional) | `boolean` | 如果为 true，用户可以选择地图上的位置以获取更多信息。 |

### `AppleMapsUISettings`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| compassEnabled(optional) | `boolean` | 是否在地图上启用指南针。如果启用，指南针仅在旋转地图时可见。 |
| myLocationButtonEnabled(optional) | `boolean` | 我的位置按钮是否可见。 |
| scaleBarEnabled(optional) | `boolean` | 缩放时是否显示比例尺。 |
| togglePitchEnabled(optional) | `boolean` | 是否允许用户切换俯仰类型。 |

### `AppleMapsViewType`

支持平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| openLookAroundAsync | (coordinates: [Coordinates](./maps.md#coordinates)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 在指定坐标处打开环视视图。coordinates: [Coordinates](./maps.md#coordinates)。要打开环视视图的位置坐标。 |
| selectAnnotation | `(id: string, options: { moveCamera: boolean, zoom: number }) => void` | 支持平台：iOS 18.0+。通过 ID 以代码方式选择一个注记。`id: string`。要选择的注记 ID，传 `undefined` 可清除选择。`options: { moveCamera: boolean, zoom: number }`。可选的选中配置。 |
| selectMarker | `(id: string, options: { moveCamera: boolean, zoom: number }) => void` | 支持平台：iOS 18.0+。通过 ID 以代码方式选择一个标记。`id: string`。要选择的标记 ID，传 `undefined` 可清除选择。`options: { moveCamera: boolean, zoom: number }`。可选的选中配置。 |
| setCameraPosition | (config: [CameraPosition](https://docs.expo.dev/versions/v58.0.0/sdk/maps.md#cameraposition-2)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 更新相机位置。iOS 不支持动画时长。返回的 Promise 在相机更新被调度后即完成，而不是在动画结束时完成。取消动画不会使该 Promise 被拒绝。如果原生视图不可用，则 Promise 完成但不会移动相机。config: [CameraPosition](https://docs.expo.dev/versions/v58.0.0/sdk/maps.md#cameraposition-2)。新的相机位置。 |

### `CameraMoveEvent`

支持平台：Android、iOS。

`AppleMaps.View` 和 `GoogleMaps.View` 上 `onCameraMove` 回调的事件负载。

| Property | Type | Description |
| --- | --- | --- |
| bearing | `number` | 相机的方位角，单位为度。 |
| coordinates | [Coordinates](./maps.md#coordinates) | 相机中心的坐标。 |
| latitudeDelta | `number` | 可见区域的高度，以纬度度数表示 |
| longitudeDelta | `number` | 可见区域的宽度，以经度度数表示 |
| tilt | `number` | 相机的倾斜角，单位为度。 |
| zoom | `number` | 相机的缩放级别。 |

### `CameraPosition`

支持平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| coordinates(optional) | [Coordinates](./maps.md#coordinates) | 相机的中心点。 |
| zoom(optional) | `number` | 相机的缩放级别。对于某些视图尺寸，较低的缩放级别可能不可用。 |

### `Coordinates`

支持平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| latitude(optional) | `number` | 坐标的纬度。 |
| longitude(optional) | `number` | 坐标的经度。 |

### `GoogleMapsAnchor`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| x | `number` | 归一化的水平锚点，从 0.0（左边缘）到 1.0（右边缘）。 |
| y | `number` | 归一化的垂直锚点，从 0.0（上边缘）到 1.0（下边缘）。 |

### `GoogleMapsCircle`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| center | [Coordinates](./maps.md#coordinates) | 圆形的坐标。 |
| clickCoordinates(optional) | [Coordinates](./maps.md#coordinates) | 地图上点击点的地理坐标。 |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 圆形的颜色。 |
| id(optional) | `string` | 圆形的唯一标识符。可用于在 `onCircleClick` 事件中识别被点击的圆形。 |
| lineColor(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 圆形线条的颜色。 |
| lineWidth(optional) | `number` | 圆形线条的宽度。 |
| radius | `number` | 圆形的半径。 |

### `GoogleMapsContentPadding`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| bottom(optional) | `number` | 地图底部的内边距。 |
| end(optional) | `number` | 在 LTR 语境中，`end` 作用于右边缘。在 RTL 语境中，`end` 对应左边缘。 |
| start(optional) | `number` | 在 LTR 语境中，`start` 作用于左边缘。在 RTL 语境中，`start` 对应右边缘。 |
| top(optional) | `number` | 地图顶部的内边距。 |

### `GoogleMapsMapOptions`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| mapId(optional) | `string` | 地图 ID 是一个唯一标识符，代表存储在 Google Cloud 中的 Google 地图样式和配置设置。参见：更多信息见 https://developers.google.com/maps/documentation/android-sdk/map-ids/mapid-over |

### `GoogleMapsMapStyleOptions`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| json | `string` | 地图样式选项的 JSON 字符串。参见：创建地图样式选项见 https://mapstyle.withgoogle.com/ |

### `GoogleMapsMarker`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| anchor(optional) | [GoogleMapsAnchor](./maps.md#googlemapsanchor) | 用于相对其坐标定位锚点的锚点。默认值：`bottom-center of the icon` |
| coordinates(optional) | [Coordinates](./maps.md#coordinates) | 标记的坐标。 |
| draggable(optional) | `boolean` | 标记是否可拖动。 |
| icon(optional) | [SharedRefType](https://docs.expo.dev/versions/v58.0.0/sdk/expo.md#sharedreftype)<'image'\> | 为标记显示的自定义图标。 |
| id(optional) | `string` | 标记的唯一标识符。可用于在 `onMarkerClick` 事件中识别被点击的标记。 |
| showCallout(optional) | `boolean` | 点击标记时是否显示气泡。 |
| snippet(optional) | `string` | 标记的摘要文字，在点击标记时显示在气泡中。 |
| title(optional) | `string` | 标记的标题，在点击标记时显示在气泡中。 |
| zIndex(optional) | `number` | 标记使用的 z-index。默认值：`0` |

### `GoogleMapsPolygon`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 多边形的颜色。 |
| coordinates | [Coordinates[]](https://docs.expo.dev/versions/latest/sdk/maps.md#coordinates) | 圆形的坐标。 |
| id(optional) | `string` | 多边形的唯一标识符。可用于在 `onPolygonClick` 事件中识别被点击的多边形。 |
| lineColor(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 多边形的颜色。 |
| lineWidth(optional) | `number` | 多边形的宽度。 |

### `GoogleMapsPolyline`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| color(optional) | [ProcessedColorValue](https://reactnative.dev/docs/colors) \| string | 折线的颜色。 |
| coordinates | [Coordinates[]](https://docs.expo.dev/versions/latest/sdk/maps.md#coordinates) | 折线的坐标。 |
| geodesic(optional) | `boolean` | 折线是否为测地线。 |
| id(optional) | `string` | 折线的唯一标识符。可用于在 `onPolylineClick` 事件中识别被点击的折线。 |
| width(optional) | `number` | 折线的宽度。 |

### `GoogleMapsProperties`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| isBuildingEnabled(optional) | `boolean` | 是否在地图上启用建筑物图层。 |
| isIndoorEnabled(optional) | `boolean` | 是否在地图上启用室内图层。 |
| isMyLocationEnabled(optional) | `boolean` | 是否在地图上启用查找用户位置。 |
| isTrafficEnabled(optional) | `boolean` | 是否在地图上启用路况图层。 |
| mapStyleOptions(optional) | [GoogleMapsMapStyleOptions](./maps.md#googlemapsmapstyleoptions) | 通过样式选项，你可以自定义标准 Google 地图样式的呈现方式，改变道路、公园和其他兴趣点等要素的视觉显示。 |
| mapType(optional) | [GoogleMapsMapType](./maps.md#googlemapsmaptype) | 定义应使用哪种地图类型。 |
| maxZoomPreference(optional) | `number` | 地图的最大缩放级别。 |
| minZoomPreference(optional) | `number` | 地图的最小缩放级别。 |
| selectionEnabled(optional) | `boolean` | 如果为 true，用户可以选择地图上的位置以获取更多信息。 |

### `GoogleMapsUISettings`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| compassEnabled(optional) | `boolean` | 是否在地图上启用指南针。如果启用，指南针仅在旋转地图时可见。 |
| indoorLevelPickerEnabled(optional) | `boolean` | 是否启用室内楼层选择器。 |
| mapToolbarEnabled(optional) | `boolean` | 地图工具栏是否可见。 |
| myLocationButtonEnabled(optional) | `boolean` | 我的位置按钮是否可见。 |
| rotationGesturesEnabled(optional) | `boolean` | 是否启用旋转手势。 |
| scaleBarEnabled(optional) | `boolean` | 缩放时是否显示比例尺。 |
| scrollGesturesEnabled(optional) | `boolean` | 是否启用滚动手势。 |
| scrollGesturesEnabledDuringRotateOrZoom(optional) | `boolean` | 在旋转或缩放期间是否启用滚动手势。 |
| tiltGesturesEnabled(optional) | `boolean` | 是否启用倾斜手势。 |
| togglePitchEnabled(optional) | `boolean` | 是否允许用户切换俯仰类型。 |
| zoomControlsEnabled(optional) | `boolean` | 缩放控件是否可见。 |
| zoomGesturesEnabled(optional) | `boolean` | 是否启用缩放手势。 |

### `GoogleMapsUserLocation`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| coordinates | [Coordinates](./maps.md#coordinates) | 用户位置坐标。 |
| followUserLocation | `boolean` | 相机是否应跟随用户位置。 |

### `GoogleMapsViewType`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| selectMarker | (id: string, options: { moveCamera: boolean, zoom: number }) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 这是一个将相机动画移动到标记的异步操作。如果快速连续调用，前一个动画可能被取消，从而导致返回的 Promise 被拒绝。`id: string`。要选择的标记 ID，传 `undefined` 可清除选择。`options: { moveCamera: boolean, zoom: number }`。可选的选中配置。 |
| setCameraPosition | (config: [SetCameraPositionConfig](./maps.md#setcamerapositionconfig)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 更新相机位置。对于带动画的移动，返回的 Promise 在动画结束时完成，若动画被中断则被拒绝。如果原生视图不可用，则 Promise 完成但不会移动相机。config: [SetCameraPositionConfig](./maps.md#setcamerapositionconfig)。新的相机位置配置。 |

### `SetCameraPositionConfig`

支持平台：Android。

类型：[CameraPosition](https://docs.expo.dev/versions/v58.0.0/sdk/maps.md#cameraposition-2)，并由以下属性扩展：

| Property | Type | Description |
| --- | --- | --- |
| duration(optional) | `number` | 动画的持续时间，单位为毫秒。必须非负。使用 0 表示立即更新。 |

### `StreetViewCameraPosition`

支持平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| bearing(optional) | `number` | - |
| coordinates | [Coordinates](./maps.md#coordinates) | - |
| tilt(optional) | `number` | - |
| zoom(optional) | `number` | - |

## 枚举

### `AppleMapPointOfInterestCategory`

支持平台：iOS。

> **参见：** [https://developer.apple.com/documentation/mapkit/AppleMapPointOfInterestCategory](https://developer.apple.com/documentation/mapkit/AppleMapPointOfInterestCategory)

#### `AIRPORT`

`AppleMapPointOfInterestCategory.AIRPORT = "AIRPORT"`

#### `AMUSEMENT_PARK`

`AppleMapPointOfInterestCategory.AMUSEMENT_PARK = "AMUSEMENT_PARK"`

#### `ANIMAL_SERVICE`

`AppleMapPointOfInterestCategory.ANIMAL_SERVICE = "ANIMAL_SERVICE"`

#### `AQUARIUM`

`AppleMapPointOfInterestCategory.AQUARIUM = "AQUARIUM"`

#### `ATM`

`AppleMapPointOfInterestCategory.ATM = "ATM"`

#### `AUTOMOTIVE_REPAIR`

`AppleMapPointOfInterestCategory.AUTOMOTIVE_REPAIR = "AUTOMOTIVE_REPAIR"`

#### `BAKERY`

`AppleMapPointOfInterestCategory.BAKERY = "BAKERY"`

#### `BANK`

`AppleMapPointOfInterestCategory.BANK = "BANK"`

#### `BASEBALL`

`AppleMapPointOfInterestCategory.BASEBALL = "BASEBALL"`

#### `BASKETBALL`

`AppleMapPointOfInterestCategory.BASKETBALL = "BASKETBALL"`

#### `BEACH`

`AppleMapPointOfInterestCategory.BEACH = "BEACH"`

#### `BEAUTY`

`AppleMapPointOfInterestCategory.BEAUTY = "BEAUTY"`

#### `BOWLING`

`AppleMapPointOfInterestCategory.BOWLING = "BOWLING"`

#### `BREWERY`

`AppleMapPointOfInterestCategory.BREWERY = "BREWERY"`

#### `CAFE`

`AppleMapPointOfInterestCategory.CAFE = "CAFE"`

#### `CAMPGROUND`

`AppleMapPointOfInterestCategory.CAMPGROUND = "CAMPGROUND"`

#### `CAR_RENTAL`

`AppleMapPointOfInterestCategory.CAR_RENTAL = "CAR_RENTAL"`

#### `CASTLE`

`AppleMapPointOfInterestCategory.CASTLE = "CASTLE"`

#### `CONVENTION_CENTER`

`AppleMapPointOfInterestCategory.CONVENTION_CENTER = "CONVENTION_CENTER"`

#### `DISTILLERY`

`AppleMapPointOfInterestCategory.DISTILLERY = "DISTILLERY"`

#### `EV_CHARGER`

`AppleMapPointOfInterestCategory.EV_CHARGER = "EV_CHARGER"`

#### `FAIRGROUND`

`AppleMapPointOfInterestCategory.FAIRGROUND = "FAIRGROUND"`

#### `FIRE_STATION`

`AppleMapPointOfInterestCategory.FIRE_STATION = "FIRE_STATION"`

#### `FISHING`

`AppleMapPointOfInterestCategory.FISHING = "FISHING"`

#### `FITNESS_CENTER`

`AppleMapPointOfInterestCategory.FITNESS_CENTER = "FITNESS_CENTER"`

#### `FOOD_MARKET`

`AppleMapPointOfInterestCategory.FOOD_MARKET = "FOOD_MARKET"`

#### `FORTRESS`

`AppleMapPointOfInterestCategory.FORTRESS = "FORTRESS"`

#### `GAS_STATION`

`AppleMapPointOfInterestCategory.GAS_STATION = "GAS_STATION"`

#### `GO_KART`

`AppleMapPointOfInterestCategory.GO_KART = "GO_KART"`

#### `GOLF`

`AppleMapPointOfInterestCategory.GOLF = "GOLF"`

#### `HIKING`

`AppleMapPointOfInterestCategory.HIKING = "HIKING"`

#### `HOSPITAL`

`AppleMapPointOfInterestCategory.HOSPITAL = "HOSPITAL"`

#### `HOTEL`

`AppleMapPointOfInterestCategory.HOTEL = "HOTEL"`

#### `KAYAKING`

`AppleMapPointOfInterestCategory.KAYAKING = "KAYAKING"`

#### `LANDMARK`

`AppleMapPointOfInterestCategory.LANDMARK = "LANDMARK"`

#### `LAUNDRY`

`AppleMapPointOfInterestCategory.LAUNDRY = "LAUNDRY"`

#### `LIBRARY`

`AppleMapPointOfInterestCategory.LIBRARY = "LIBRARY"`

#### `MAILBOX`

`AppleMapPointOfInterestCategory.MAILBOX = "MAILBOX"`

#### `MARINA`

`AppleMapPointOfInterestCategory.MARINA = "MARINA"`

#### `MINI_GOLF`

`AppleMapPointOfInterestCategory.MINI_GOLF = "MINI_GOLF"`

#### `MOVIE_THEATER`

`AppleMapPointOfInterestCategory.MOVIE_THEATER = "MOVIE_THEATER"`

#### `MUSEUM`

`AppleMapPointOfInterestCategory.MUSEUM = "MUSEUM"`

#### `MUSIC_VENUE`

`AppleMapPointOfInterestCategory.MUSIC_VENUE = "MUSIC_VENUE"`

#### `NATIONAL_MONUMENT`

`AppleMapPointOfInterestCategory.NATIONAL_MONUMENT = "NATIONAL_MONUMENT"`

#### `NATIONAL_PARK`

`AppleMapPointOfInterestCategory.NATIONAL_PARK = "NATIONAL_PARK"`

#### `NIGHTLIFE`

`AppleMapPointOfInterestCategory.NIGHTLIFE = "NIGHTLIFE"`

#### `PARK`

`AppleMapPointOfInterestCategory.PARK = "PARK"`

#### `PARKING`

`AppleMapPointOfInterestCategory.PARKING = "PARKING"`

#### `PHARMACY`

`AppleMapPointOfInterestCategory.PHARMACY = "PHARMACY"`

#### `PLANETARIUM`

`AppleMapPointOfInterestCategory.PLANETARIUM = "PLANETARIUM"`

#### `POLICE`

`AppleMapPointOfInterestCategory.POLICE = "POLICE"`

#### `POST_OFFICE`

`AppleMapPointOfInterestCategory.POST_OFFICE = "POST_OFFICE"`

#### `PUBLIC_TRANSPORT`

`AppleMapPointOfInterestCategory.PUBLIC_TRANSPORT = "PUBLIC_TRANSPORT"`

#### `RESTAURANT`

`AppleMapPointOfInterestCategory.RESTAURANT = "RESTAURANT"`

#### `RESTROOM`

`AppleMapPointOfInterestCategory.RESTROOM = "RESTROOM"`

#### `ROCK_CLIMBING`

`AppleMapPointOfInterestCategory.ROCK_CLIMBING = "ROCK_CLIMBING"`

#### `RV_PARK`

`AppleMapPointOfInterestCategory.RV_PARK = "RV_PARK"`

#### `SCHOOL`

`AppleMapPointOfInterestCategory.SCHOOL = "SCHOOL"`

#### `SKATE_PARK`

`AppleMapPointOfInterestCategory.SKATE_PARK = "SKATE_PARK"`

#### `SKATING`

`AppleMapPointOfInterestCategory.SKATING = "SKATING"`

#### `SKIING`

`AppleMapPointOfInterestCategory.SKIING = "SKIING"`

#### `SOCCER`

`AppleMapPointOfInterestCategory.SOCCER = "SOCCER"`

#### `SPA`

`AppleMapPointOfInterestCategory.SPA = "SPA"`

#### `STADIUM`

`AppleMapPointOfInterestCategory.STADIUM = "STADIUM"`

#### `STORE`

`AppleMapPointOfInterestCategory.STORE = "STORE"`

#### `SURFING`

`AppleMapPointOfInterestCategory.SURFING = "SURFING"`

#### `SWIMMING`

`AppleMapPointOfInterestCategory.SWIMMING = "SWIMMING"`

#### `TENNIS`

`AppleMapPointOfInterestCategory.TENNIS = "TENNIS"`

#### `THEATER`

`AppleMapPointOfInterestCategory.THEATER = "THEATER"`

#### `UNIVERSITY`

`AppleMapPointOfInterestCategory.UNIVERSITY = "UNIVERSITY"`

#### `VOLLEYBALL`

`AppleMapPointOfInterestCategory.VOLLEYBALL = "VOLLEYBALL"`

#### `WINERY`

`AppleMapPointOfInterestCategory.WINERY = "WINERY"`

#### `ZOO`

`AppleMapPointOfInterestCategory.ZOO = "ZOO"`

### `AppleMapsColorScheme`

支持平台：iOS。

控制地图的配色方案（外观）。

#### `AUTOMATIC`

`AppleMapsColorScheme.AUTOMATIC = "AUTOMATIC"`

地图跟随应用的配色方案（浅色/深色模式）。

#### `DARK`

`AppleMapsColorScheme.DARK = "DARK"`

地图始终以深色模式显示。

#### `LIGHT`

`AppleMapsColorScheme.LIGHT = "LIGHT"`

地图始终以浅色模式显示。

### `AppleMapsContourStyle`

支持平台：iOS。

折线的样式。

#### `GEODESIC`

`AppleMapsContourStyle.GEODESIC = "GEODESIC"`

一条测地线。

#### `STRAIGHT`

`AppleMapsContourStyle.STRAIGHT = "STRAIGHT"`

一条直线。

### `AppleMapsMapStyleElevation`

支持平台：iOS。

#### `AUTOMATIC`

`AppleMapsMapStyleElevation.AUTOMATIC = "AUTOMATIC"`

默认的海拔样式，渲染平坦的 2D 地图。

#### `FLAT`

`AppleMapsMapStyleElevation.FLAT = "FLAT"`

平坦的海拔样式。

#### `REALISTIC`

`AppleMapsMapStyleElevation.REALISTIC = "REALISTIC"`

渲染逼真 3D 地图的值。

### `AppleMapsMapStyleEmphasis`

支持平台：iOS。

#### `AUTOMATIC`

`AppleMapsMapStyleEmphasis.AUTOMATIC = "AUTOMATIC"`

默认的强调程度。

#### `MUTED`

`AppleMapsMapStyleEmphasis.MUTED = "MUTED"`

柔和的强调样式，会弱化地图的影像表现。

### `AppleMapsMapType`

支持平台：iOS。

要显示的地图类型。

#### `HYBRID`

`AppleMapsMapType.HYBRID = "HYBRID"`

该区域的卫星影像，并在其上叠加道路和道路名称图层。

#### `IMAGERY`

`AppleMapsMapType.IMAGERY = "IMAGERY"`

该区域的卫星影像。

#### `STANDARD`

`AppleMapsMapType.STANDARD = "STANDARD"`

显示所有道路位置和部分道路名称的街道地图。

### `GoogleMapsColorScheme`

支持平台：Android。

#### `DARK`

`GoogleMapsColorScheme.DARK = "DARK"`

#### `FOLLOW_SYSTEM`

`GoogleMapsColorScheme.FOLLOW_SYSTEM = "FOLLOW_SYSTEM"`

#### `LIGHT`

`GoogleMapsColorScheme.LIGHT = "LIGHT"`

### `GoogleMapsMapType`

支持平台：Android。

要显示的地图类型。

#### `HYBRID`

`GoogleMapsMapType.HYBRID = "HYBRID"`

叠加了道路和兴趣点的卫星影像。

#### `NORMAL`

`GoogleMapsMapType.NORMAL = "NORMAL"`

标准道路地图。

#### `SATELLITE`

`GoogleMapsMapType.SATELLITE = "SATELLITE"`

卫星影像。

#### `TERRAIN`

`GoogleMapsMapType.TERRAIN = "TERRAIN"`

地形数据。

## 权限

### Android

要在地图上显示用户的位置，`expo-maps` 库需要以下权限：

-   `ACCESS_COARSE_LOCATION`：用于获取设备的大致位置
-   `ACCESS_FINE_LOCATION`：用于获取设备的精确位置

| Android permission | Description |
| --- | --- |
| `ACCESS_COARSE_LOCATION` | 允许应用访问大致位置。或者，你可能需要 ACCESS_FINE_LOCATION。 |
| `ACCESS_FINE_LOCATION` | 允许应用访问精确位置。或者，你可能需要 ACCESS_COARSE_LOCATION。 |
| `FOREGROUND_SERVICE` | 允许普通应用使用 Service.startForeground。允许普通应用使用 Service.startForeground。 |
| `FOREGROUND_SERVICE_LOCATION` | 允许普通应用使用类型为 "location" 的 Service.startForeground。允许普通应用使用类型为 "location" 的 Service.startForeground。 |
| `ACCESS_BACKGROUND_LOCATION` | 允许应用在后台访问位置。如果你请求此权限，还必须同时请求 ACCESS_COARSE_LOCATION 或 ACCESS_FINE_LOCATION。仅请求此权限本身不会授予位置访问权限。 |

### iOS

本库使用以下用途描述键：

| Info.plist key | Description |
| --- | --- |
| `NSLocationWhenInUseUsageDescription` | 一段告知用户应用为何在应用于前台运行时请求访问其位置信息的消息。 |
