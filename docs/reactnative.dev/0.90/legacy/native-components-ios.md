---
source_url: https://reactnative.dev/docs/legacy/native-components-ios
source_hash: sha256:a955119a5f8762f104bc9ec9248e63d0dc44684478b9f7c0c4c354c713b9a319
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# iOS 原生 UI 组件

:::info
原生模块和原生组件是旧架构所使用的稳定技术。
当新架构稳定后，它们将被弃用。新架构使用 [Turbo 原生模块](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md) 和 [Fabric 原生组件](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/fabric-native-components.md) 来达到类似的效果。
:::

外面上有大量原生 UI 小组件可用于最新的应用——其中一些是平台的一部分，另一些可以作为第三方库获得，还有更多可能正用在你自己以前的项目里。React Native 已经封装了几个最关键的平台组件，例如 `ScrollView` 和 `TextInput`，但并不是全部，当然也不包括你可能为以前的应用自己编写的那些。幸运的是，我们可以封装这些既有的组件，使其与你的 React Native 应用无缝集成。

与原生模块指南一样，这也是一篇更进阶的指南，假定你对 iOS 编程有一定了解。本指南将展示如何构建一个原生 UI 组件，带你走一遍实现核心 React Native 库中已有的 `MapView` 组件的一个子集的过程。

## iOS MapView 示例

假设我们想往应用中加一个可交互的地图——不妨就用 [`MKMapView`](https://developer.apple.com/library/prerelease/mac/documentation/MapKit/Reference/MKMapView_Class/index.html)，我们只需要让它能在 JavaScript 中使用即可。

原生视图由 `RCTViewManager` 的子类创建和操作。这些子类在功能上与视图控制器类似，但本质上都是单例——桥只会为每个子类创建一个实例。它们把原生视图暴露给 `RCTUIManager`，后者再把请求委派回它们，以便按需设置和更新视图的属性。`RCTViewManager` 通常也是这些视图的 delegate，通过桥把事件发送回 JavaScript。

要暴露一个视图，你可以：

- 继承 `RCTViewManager`，为你的组件创建一个 manager。
- 添加 `RCT_EXPORT_MODULE()` 标记宏。
- 实现 `-(UIView *)view` 方法。

```objectivec title='RNTMapManager.m'
#import <MapKit/MapKit.h>

#import <React/RCTViewManager.h>

@interface RNTMapManager : RCTViewManager
@end

@implementation RNTMapManager

RCT_EXPORT_MODULE(RNTMap)

- (UIView *)view
{
  return [[MKMapView alloc] init];
}

@end
```

:::note
不要试图在你通过 `-view` 方法暴露的 `UIView` 实例上设置 `frame` 或 `backgroundColor` 属性。
React Native 会覆盖你的自定义类所设置的值，以匹配你 JavaScript 组件的布局 props。
如果你需要这种细粒度的控制，更好的做法可能是把你想要设置样式的 `UIView` 实例包在另一个 `UIView` 里，并返回那个包装用的 `UIView`。
更多背景见 [Issue 2948](https://github.com/react/react-native/issues/2948)。
:::

:::info
在上面的示例中，我们给类名加了 `RNT` 前缀。前缀用于避免与其他框架名称冲突。
Apple 的框架使用两个字母的前缀，而 React Native 使用 `RCT` 作为前缀。为避免名称冲突，我们建议在你自己的类中使用 `RCT` 以外的三字母前缀。
:::

然后你需要一点点 JavaScript 才能把它变成一个可用的 React 组件：

```tsx {3} title="MapView.tsx"
import {requireNativeComponent} from 'react-native';

export default requireNativeComponent('RNTMap');
```

`requireNativeComponent` 函数会自动把 `RNTMap` 解析为 `RNTMapManager`，并导出我们的原生视图以供 JavaScript 使用。

```tsx title="MyApp.tsx"
import MapView from './MapView.tsx';

export default function MyApp() {
  return <MapView style={{flex: 1}} />;
}
```

:::note
渲染时别忘了把视图撑开，否则你会盯着一个空白的屏幕。
:::

现在这就是一个在 JavaScript 中完全可用的原生地图视图组件了，具备双指缩放和其他原生手势支持。不过我们还无法真正从 JavaScript 控制它。

## 属性

让这个组件更好用的第一件事，是把一些原生属性桥接过来。假设我们想能禁用缩放并指定可见区域。禁用缩放是一个布尔值，所以我们加上这一行：

```objectivec title='RNTMapManager.m'
RCT_EXPORT_VIEW_PROPERTY(zoomEnabled, BOOL)
```

注意我们显式指定了类型为 `BOOL`——React Native 在底层使用 `RCTConvert` 来转换通过桥传递的各种不同数据类型，而错误的值会显示方便的 "RedBox" 错误，让你尽快知道有问题。当情况像这样直截了当时，整个实现都由这个宏替你处理好了。

现在要真正禁用缩放，我们在 JavaScript 中设置该属性：

```tsx {4} title="MyApp.tsx"
import MapView from './MapView.tsx';

export default function MyApp() {
  return <MapView zoomEnabled={false} style={{flex: 1}} />;
}
```

为了给我们的 MapView 组件的属性（以及它们接受哪些值）提供文档，我们会添加一个包装组件并用 TypeScript 记录该接口：

```tsx {6-9} title="MapView.tsx"
import {requireNativeComponent} from 'react-native';

const RNTMap = requireNativeComponent('RNTMap');

export default function MapView(props: {
  /**
   * Whether the user may use pinch gestures to zoom in and out.
   */
  zoomEnabled?: boolean;
}) {
  return <RNTMap {...props} />;
}
```

现在我们有了一个记录完善、可供使用的包装组件。

接下来，我们来添加更复杂的 `region` 属性。先添加原生代码：

```objectivec title='RNTMapManager.m'
RCT_CUSTOM_VIEW_PROPERTY(region, MKCoordinateRegion, MKMapView)
{
  [view setRegion:json ? [RCTConvert MKCoordinateRegion:json] : defaultView.region animated:YES];
}
```

好吧，这比之前的 `BOOL` 情况要复杂。现在我们有一个需要转换函数的 `MKCoordinateRegion` 类型，而且我们还编写了自定义代码，使视图在从 JS 设置区域时带有动画。在我们提供的函数体内，`json` 指的是从 JS 传过来的原始值。还有一个 `view` 变量，让我们可以访问 manager 的视图实例，以及一个 `defaultView`，用于在 JS 传来 null 哨兵值时把属性重置回默认值。

你可以为自己的视图编写任何你想要的转换函数——这里是 `MKCoordinateRegion` 的实现，通过 `RCTConvert` 上的一个 category 完成。它使用了 ReactNative 已有的 category `RCTConvert+CoreLocation`：

```objectivec title='RNTMapManager.m'
#import "RCTConvert+Mapkit.h"
```

```objectivec title='RCTConvert+Mapkit.h'
#import <MapKit/MapKit.h>
#import <React/RCTConvert.h>
#import <CoreLocation/CoreLocation.h>
#import <React/RCTConvert+CoreLocation.h>

@interface RCTConvert (Mapkit)

+ (MKCoordinateSpan)MKCoordinateSpan:(id)json;
+ (MKCoordinateRegion)MKCoordinateRegion:(id)json;

@end

@implementation RCTConvert(MapKit)

+ (MKCoordinateSpan)MKCoordinateSpan:(id)json
{
  json = [self NSDictionary:json];
  return (MKCoordinateSpan){
    [self CLLocationDegrees:json[@"latitudeDelta"]],
    [self CLLocationDegrees:json[@"longitudeDelta"]]
  };
}

+ (MKCoordinateRegion)MKCoordinateRegion:(id)json
{
  return (MKCoordinateRegion){
    [self CLLocationCoordinate2D:json],
    [self MKCoordinateSpan:json]
  };
}

@end
```

这些转换函数的设计目标是安全地处理 JS 可能抛来的任何 JSON：遇到缺失的键或其他开发者错误时，它们会显示 "RedBox" 错误并返回标准的初始化值。

为了完成对 `region` 属性的支持，我们可以用 TypeScript 为它提供文档：

```tsx {6-25} title="MapView.tsx"
import {requireNativeComponent} from 'react-native';

const RNTMap = requireNativeComponent('RNTMap');

export default function MapView(props: {
  /**
   * The region to be displayed by the map.
   *
   * The region is defined by the center coordinates and the span of
   * coordinates to display.
   */
  region?: {
    /**
     * Coordinates for the center of the map.
     */
    latitude: number;
    longitude: number;

    /**
     * Distance between the minimum and the maximum latitude/longitude
     * to be displayed.
     */
    latitudeDelta: number;
    longitudeDelta: number;
  };
  /**
   * Whether the user may use pinch gestures to zoom in and out.
   */
  zoomEnabled?: boolean;
}) {
  return <RNTMap {...props} />;
}
```

现在我们可以向 `MapView` 提供 `region` 属性了：

```tsx {4-9,12} title="MyApp.tsx"
import MapView from './MapView.tsx';

export default function MyApp() {
  const region = {
    latitude: 37.48,
    longitude: -122.16,
    latitudeDelta: 0.1,
    longitudeDelta: 0.1,
  };
  return (
    <MapView
      region={region}
      zoomEnabled={false}
      style={{flex: 1}}
    />
  );
}
```

## 事件

现在我们有了一可以在 JS 中自由控制的原生地图组件，但如何处理来自用户的事件呢，例如双指缩放或平移以改变可见区域？

到目前为止，我们只是从 manager 的 `-(UIView *)view` 方法返回一个 `MKMapView` 实例。我们无法给 `MKMapView` 添加新属性，所以只能从 `MKMapView` 派生出新的子类，作为我们 View 使用。然后我们就可以在这个子类上添加 `onRegionChange` 回调：

```objectivec title='RNTMapView.h'
#import <MapKit/MapKit.h>

#import <React/RCTComponent.h>

@interface RNTMapView: MKMapView

@property (nonatomic, copy) RCTBubblingEventBlock onRegionChange;

@end
```

```objectivec title='RNTMapView.m'
#import "RNTMapView.h"

@implementation RNTMapView

@end
```

注意所有 `RCTBubblingEventBlock` 都必须以 `on` 为前缀。接下来，在 `RNTMapManager` 上声明一个事件处理器属性，让它成为其暴露的所有视图的 delegate，并通过从原生视图调用该事件处理器 block 来把事件转发给 JS。

```objectivec {9,17,31-48} title='RNTMapManager.m'
#import <MapKit/MapKit.h>
#import <React/RCTViewManager.h>

#import "RNTMapView.h"
#import "RCTConvert+Mapkit.h"

@interface RNTMapManager : RCTViewManager <MKMapViewDelegate>
@end

@implementation RNTMapManager

RCT_EXPORT_MODULE()

RCT_EXPORT_VIEW_PROPERTY(zoomEnabled, BOOL)
RCT_EXPORT_VIEW_PROPERTY(onRegionChange, RCTBubblingEventBlock)

RCT_CUSTOM_VIEW_PROPERTY(region, MKCoordinateRegion, MKMapView)
{
  [view setRegion:json ? [RCTConvert MKCoordinateRegion:json] : defaultView.region animated:YES];
}

- (UIView *)view
{
  RNTMapView *map = [RNTMapView new];
  map.delegate = self;
  return map;
}

#pragma mark MKMapViewDelegate

- (void)mapView:(RNTMapView *)mapView regionDidChangeAnimated:(BOOL)animated
{
  if (!mapView.onRegionChange) {
    return;
  }

  MKCoordinateRegion region = mapView.region;
  mapView.onRegionChange(@{
    @"region": @{
      @"latitude": @(region.center.latitude),
      @"longitude": @(region.center.longitude),
      @"latitudeDelta": @(region.span.latitudeDelta),
      @"longitudeDelta": @(region.span.longitudeDelta),
    }
  });
}
@end
```

在 delegate 方法 `-mapView:regionDidChangeAnimated:` 中，事件处理器 block 会在对应的视图上带着区域数据被调用。调用 `onRegionChange` 事件处理器 block 的结果就是调用 JavaScript 中相同的回调 prop。该回调会以原始事件被调用，我们通常在包装组件中处理它，以简化 API：

```tsx {3-10,14-17,19} title="MapView.tsx"
// ...

type RegionChangeEvent = {
  nativeEvent: {
    latitude: number;
    longitude: number;
    latitudeDelta: number;
    longitudeDelta: number;
  };
};

export default function MapView(props: {
  // ...
  /**
   * Callback that is called continuously when the user is dragging the map.
   */
  onRegionChange: (event: RegionChangeEvent) => unknown;
}) {
  return <RNTMap {...props} onRegionChange={onRegionChange} />;
}
```

```tsx {6-9,14} title="MyApp.tsx"
import MapView from './MapView.tsx';

export default function MyApp() {
  // ...

  const onRegionChange = useCallback(event => {
    const {region} = event.nativeEvent;
    // Do something with `region.latitude`, etc.
  });

  return (
    <MapView
      // ...
      onRegionChange={onRegionChange}
    />
  );
}
```

## 处理多个原生视图

一个 React Native 视图在视图树中可以有多个子视图，例如

```tsx
<View>
  <MyNativeView />
  <MyNativeView />
  <Button />
</View>
```

在这个示例中，类 `MyNativeView` 是 `NativeComponent` 的包装，并暴露了一些方法，这些方法会在 iOS 平台上被调用。`MyNativeView` 定义在 `MyNativeView.ios.js` 中，包含 `NativeComponent` 的代理方法。

当用户与该组件交互时，例如点击按钮，`MyNativeView` 的 `backgroundColor` 会改变。在这种情况下 `UIManager` 无法知道应该处理哪个 `MyNativeView`、应该改变哪个的 `backgroundColor`。下面你会找到该问题的解决方案：

```tsx
<View>
  <MyNativeView ref={this.myNativeReference} />
  <MyNativeView ref={this.myNativeReference2} />
  <Button
    onPress={() => {
      this.myNativeReference.callNativeMethod();
    }}
  />
</View>
```

现在上面的组件持有对某个特定 `MyNativeView` 的引用，这让我们可以使用特定的 `MyNativeView` 实例。现在按钮可以控制应该改变哪个 `MyNativeView` 的 `backgroundColor`。在这个示例中，我们假设 `callNativeMethod` 会改变 `backgroundColor`。

```tsx title="MyNativeView.ios.tsx"
class MyNativeView extends React.Component {
  callNativeMethod = () => {
    UIManager.dispatchViewManagerCommand(
      ReactNative.findNodeHandle(this),
      UIManager.getViewManagerConfig('RNCMyNativeView').Commands
        .callNativeMethod,
      [],
    );
  };

  render() {
    return <NativeComponent ref={NATIVE_COMPONENT_REF} />;
  }
}
```

`callNativeMethod` 是我们自定义的 iOS 方法，例如它会改变通过 `MyNativeView` 暴露的 `backgroundColor`。该方法使用 `UIManager.dispatchViewManagerCommand`，它需要 3 个参数：

- `(nonnull NSNumber \*)reactTag`  -  react 视图的 id。
- `commandID:(NSInteger)commandID`  -  应被调用的原生方法的 Id
- `commandArgs:(NSArray<id> \*)commandArgs`  -  我们可以从 JS 传给原生的原生方法参数。

```objectivec title='RNCMyNativeViewManager.m'
#import <React/RCTViewManager.h>
#import <React/RCTUIManager.h>
#import <React/RCTLog.h>

RCT_EXPORT_METHOD(callNativeMethod:(nonnull NSNumber*) reactTag) {
    [self.bridge.uiManager addUIBlock:^(RCTUIManager *uiManager, NSDictionary<NSNumber *,UIView *> *viewRegistry) {
        NativeView *view = viewRegistry[reactTag];
        if (!view || ![view isKindOfClass:[NativeView class]]) {
            RCTLogError(@"Cannot find NativeView with tag #%@", reactTag);
            return;
        }
        [view callNativeMethod];
    }];

}
```

这里的 `callNativeMethod` 定义在 `RNCMyNativeViewManager.m` 文件中，只包含一个参数 `(nonnull NSNumber*) reactTag`。这个导出的函数会通过 `addUIBlock`（它包含 `viewRegistry` 参数）找到特定的视图，并根据 `reactTag` 返回该组件，从而能在正确的组件上调用方法。

## 样式

由于我们所有的原生的 react 视图都是 `UIView` 的子类，大多数样式属性都会按你的预期开箱即用。不过有些组件会想要有自己的默认样式，例如尺寸固定的 `UIDatePicker`。这种默认样式对布局算法按预期工作很重要，但我们也希望在使用该组件时能覆盖默认样式。`DatePickerIOS` 的做法是：把原生组件包在一个额外视图里（这个视图的样式是灵活的），并在内层原生组件上使用固定样式（该样式由从原生传入的常量生成）：

```tsx title="DatePickerIOS.ios.tsx"
import {UIManager} from 'react-native';
const RCTDatePickerIOSConsts = UIManager.RCTDatePicker.Constants;
...
  render: function() {
    return (
      <View style={this.props.style}>
        <RCTDatePickerIOS
          ref={DATEPICKER}
          style={styles.rkDatePickerIOS}
          ...
        />
      </View>
    );
  }
});

const styles = StyleSheet.create({
  rkDatePickerIOS: {
    height: RCTDatePickerIOSConsts.ComponentHeight,
    width: RCTDatePickerIOSConsts.ComponentWidth,
  },
});
```

`RCTDatePickerIOSConsts` 常量是从原生导出的，做法是抓取原生组件的实际 frame，像这样：

```objectivec title='RCTDatePickerManager.m'
- (NSDictionary *)constantsToExport
{
  UIDatePicker *dp = [[UIDatePicker alloc] init];
  [dp layoutIfNeeded];

  return @{
    @"ComponentHeight": @(CGRectGetHeight(dp.frame)),
    @"ComponentWidth": @(CGRectGetWidth(dp.frame)),
    @"DatePickerModes": @{
      @"time": @(UIDatePickerModeTime),
      @"date": @(UIDatePickerModeDate),
      @"datetime": @(UIDatePickerModeDateAndTime),
    }
  };
}
```

本指南涵盖了桥接自定义原生组件的许多方面，但你可能还需要考虑更多，例如用于插入和布局子视图的自定义 hook。如果你想更深入，可以查看一些已实现组件的[源代码](https://github.com/react/react-native/tree/main/packages/react-native/React/Views)。
