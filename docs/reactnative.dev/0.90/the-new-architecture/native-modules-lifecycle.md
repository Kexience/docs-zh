---
source_url: https://reactnative.dev/docs/the-new-architecture/native-modules-lifecycle
source_hash: sha256:5394b9390eb2d54993b1beda3967d086b36e84c9e3bdc18e09d00e70742fd64b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 原生模块生命周期

在 React Native 中，原生模块是单例的。原生模块基础设施会在原生模块第一次被访问时惰性地创建它，并在应用需要它期间一直保留。这是一项性能优化，让我们能够避免在应用启动时立即创建原生模块所带来的开销，并确保更快的启动时间。

在纯 React Native 应用中，原生模块只创建一次，且永远不会被销毁。然而在更复杂的应用中，可能存在需要销毁并重建原生模块的用例。试想一个混合了原生视图与一些 React Native 界面的 brownfield 应用，就像[与现有应用集成指南](../integration-with-existing-apps.md)中所介绍的那样。在这种情况下，当用户从某个 React Native 界面离开时销毁该 React Native 实例、并在用户返回该界面时重新创建它，可能是合理的。

当这种情况发生时，无状态的原生模块不会引起任何问题。但对于有状态的原生模块，可能有必要正确地使原生模块失效，以确保状态被重置、资源被释放。

在本指南中，你将探索如何正确地初始化和使原生模块失效。本指南假定你熟悉如何编写原生模块，并且能够自如地编写原生代码。如果你不熟悉原生模块，请先阅读[原生模块指南](https://reactnative.dev/docs/next/turbo-native-modules-introduction)。

## Android

在 Android 方面，所有原生模块都已实现 [TurboModule](https://github.com/react/react-native/blob/main/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/turbomodule/core/interfaces/TurboModule.kt) 接口，该接口定义了两个方法：`initialize()` 和 `invalidate()`。

`initialize()` 方法由原生模块基础设施在原生模块被创建时调用。这是放置所有需要访问 ReactApplicationContext 的初始化代码的最佳位置。以下是核心中一些实现了 `initialize()` 方法的原生模块：[BlobModule](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/modules/blob/BlobModule.java#L155-L157)、[NetworkingModule](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/modules/network/NetworkingModule.java#L193-L197)。

`invalidate()` 方法由原生模块基础设施在原生模块被销毁时调用。这是放置所有清理代码的最佳位置，用于重置原生模块状态并释放不再需要的资源，例如内存和文件。以下是核心中一些实现了 `invalidate()` 方法的原生模块：[DeviceInfoModule](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/modules/deviceinfo/DeviceInfoModule.kt#L72-L76)、[NetworkModule](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/modules/network/NetworkingModule.java#L200-L212)

## iOS

在 iOS 上，原生模块遵循 [`RCTTurboModule`](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/ReactCommon/react/nativemodule/core/platform/ios/ReactCommon/RCTTurboModule.h#L196-L200) 协议。不过，该协议没有暴露 Android 的 `TurboModule` 类所暴露的 `initialize` 和 `invalidate` 方法。

取而代之，在 iOS 上有两个额外的协议：[`RCTInitializing`](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/React/Base/RCTInitializing.h) 和 [`RCTInvalidating`](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/React/Base/RCTInvalidating.h)。这两个协议分别用于定义 `initialize` 和 `invalidate` 方法。

如果你的模块需要运行一些初始化代码，你可以遵循 `RCTInitializing` 协议并实现 `initialize` 方法。为此，你需要：

1. 修改 `NativeModule.h` 文件，添加以下内容：

```diff title="NativeModule.h"
+ #import <React/RCTInitializing.h>

//...

- @interface NativeModule : NSObject <NativeModuleSpec>
+ @interface NativeModule : NSObject <NativeModuleSpec, RCTInitializing>
//...
@end
```

2. 在 `NativeModule.mm` 文件中实现 `initialize` 方法：

```diff title="NativeModule.mm"
// ...

@implementation NativeModule

+- (void)initialize {
+ // add the initialization code here
+}

@end
```

以下是核心中一些实现了 `initialize` 方法的原生模块：[RCTBlobManager](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/Libraries/Blob/RCTBlobManager.mm#L58-L68)、[RCTTiming](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/React/CoreModules/RCTTiming.mm#L121-L124)。

如果你的模块需要运行一些清理代码，你可以遵循 `RCTInvalidating` 协议并实现 `invalidate` 方法。为此，你需要：

1. 修改 `NativeModule.h` 文件，添加以下内容：

```diff title="NativeModule.h"
+ #import <React/RCTInvalidating.h>

//...

- @interface NativeModule : NSObject <NativeModuleSpec>
+ @interface NativeModule : NSObject <NativeModuleSpec, RCTInvalidating>

//...

@end
```

2. 在 `NativeModule.mm` 文件中实现 `invalidate` 方法：

```diff title="NativeModule.mm"

// ...

@implementation NativeModule

+- (void)invalidate {
+ // add the cleanup code here
+}

@end
```

以下是核心中一些实现了 `invalidate` 方法的原生模块：[RCTAppearance](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/React/CoreModules/RCTAppearance.mm#L151-L155)、[RCTDeviceInfo](https://github.com/react/react-native/blob/0617accecdcb11159ba15c34885f294bc206aa89/packages/react-native/React/CoreModules/RCTDeviceInfo.mm#L127-L133)。
