---
source_url: https://reactnative.dev/docs/pixelratio
source_hash: sha256:d3106f66dcf0c9dd1e4af5319ca680b6f88e926f3e489c7e666c8dc3649b42c9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PixelRatio

`PixelRatio` 让你可以访问设备的像素密度和字体缩放比例。

## 获取尺寸正确的图片

如果你在高像素密度设备上，就应该获取更高分辨率的图片。一条不错的经验法则是：把要显示的图片尺寸乘以像素比。

```tsx
const image = getImage({
  width: PixelRatio.getPixelSizeForLayoutSize(200),
  height: PixelRatio.getPixelSizeForLayoutSize(100),
});
<Image source={image} style={{width: 200, height: 100}} />;
```

## 像素网格对齐

在 iOS 上，你可以为元素指定任意精度的位置和尺寸，例如 29.674825。但物理显示屏最终只有固定数量的像素，例如第一代 iPhone SE 为 640×1136，iPhone 11 为 828×1792。iOS 会尽可能忠实地贴近用户给定的值，方式是让一个原始像素扩散到多个像素上以欺骗眼睛。这种技术的缺点是会让结果元素看起来模糊。

在实践中我们发现，开发者并不想要这个特性，他们不得不通过手动取整来绕过它，以避免元素模糊。在 React Native 中，我们会自动对所有像素取整。

取整的时机必须谨慎。你绝不会想同时使用取整和未取整的值，因为那样会累积舍入误差。哪怕只有一个舍入误差也是致命的，因为一像素的边框可能会消失或变成两倍粗。

在 React Native 中，JavaScript 和布局引擎里的所有内容都使用任意精度数字。只有在主线程上设置原生元素的位置和尺寸时我们才取整。此外，取整是相对于根节点而不是父节点进行的，同样是为了避免累积舍入误差。

## 示例

```tsx
import {
  Image,
  PixelRatio,
  ScrollView,
  StyleSheet,
  Text,
  View,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const size = 50;
const cat = {
  uri: 'https://reactnative.dev/docs/assets/p_cat1.png',
  width: size,
  height: size,
};

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <ScrollView style={styles.scrollContainer}>
        <View style={styles.container}>
          <Text>Current Pixel Ratio is:</Text>
          <Text style={styles.value}>{PixelRatio.get()}</Text>
        </View>
        <View style={styles.container}>
          <Text>Current Font Scale is:</Text>
          <Text style={styles.value}>{PixelRatio.getFontScale()}</Text>
        </View>
        <View style={styles.container}>
          <Text>On this device images with a layout width of</Text>
          <Text style={styles.value}>{size} px</Text>
          <Image source={cat} />
        </View>
        <View style={styles.container}>
          <Text>require images with a pixel width of</Text>
          <Text style={styles.value}>
            {PixelRatio.getPixelSizeForLayoutSize(size)} px
          </Text>
          <Image
            source={cat}
            style={{
              width: PixelRatio.getPixelSizeForLayoutSize(size),
              height: PixelRatio.getPixelSizeForLayoutSize(size),
            }}
          />
        </View>
      </ScrollView>
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  scrollContainer: {
    flex: 1,
  },
  container: {
    justifyContent: 'center',
    alignItems: 'center',
  },
  value: {
    fontSize: 24,
    marginBottom: 12,
    marginTop: 4,
  },
});

export default App;
```

# 参考

## 方法

### `get()`

```tsx
static get(): number;
```

返回设备像素密度。一些示例：

- `PixelRatio.get() === 1`
  - [mdpi Android 设备](https://material.io/tools/devices/)
- `PixelRatio.get() === 1.5`
  - [hdpi Android 设备](https://material.io/tools/devices/)
- `PixelRatio.get() === 2`
  - iPhone SE、6S、7、8
  - iPhone XR
  - iPhone 11
  - [xhdpi Android 设备](https://material.io/tools/devices/)
- `PixelRatio.get() === 3`
  - iPhone 6S Plus、7 Plus、8 Plus
  - iPhone X、XS、XS Max
  - iPhone 11 Pro、11 Pro Max
  - Pixel、Pixel 2
  - [xxhdpi Android 设备](https://material.io/tools/devices/)
- `PixelRatio.get() === 3.5`
  - Nexus 6
  - Pixel XL、Pixel 2 XL
  - [xxxhdpi Android 设备](https://material.io/tools/devices/)

### `getFontScale()`

```tsx
static getFontScale(): number;
```

返回字体大小的缩放系数。这是用于计算绝对字体大小的比例，因此任何严重依赖它的元素都应使用它来做计算。

- 在 Android 上，该值反映用户在 **设置 > 显示 > 字体大小** 中的偏好设置
- 在 iOS 上，该值反映用户在 **设置 > 显示与亮度 > 文字大小** 中的偏好设置，也可以在 **设置 > 辅助功能 > 显示与文字大小 > 更大的字体** 中更新

如果没有设置字体缩放比例，则返回设备像素比。

### `getPixelSizeForLayoutSize()`

```tsx
static getPixelSizeForLayoutSize(layoutSize: number): number;
```

把布局尺寸（dp）转换为像素尺寸（px）。

保证返回整数。

### `roundToNearestPixel()`

```tsx
static roundToNearestPixel(layoutSize: number): number;
```

把布局尺寸（dp）取整到与整数个像素相对应的最近布局尺寸。例如在 PixelRatio 为 3 的设备上，`PixelRatio.roundToNearestPixel(8.4) = 8.33`，它恰好对应（8.33 \* 3）= 25 像素。
