---
source_url: https://reactnative.dev/docs/the-new-architecture/turbo-modules-with-swift
source_hash: sha256:fc7d4c429d3c83122f9afa6f92a4e369f436691ade941832d422eb09f3ebe2fb
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# iOS - 在原生模块中使用 Swift

Swift 是在 iOS 上开发原生应用的官方语言和默认语言。

在本指南中，你将探索如何使用 Swift 编写原生模块。

:::note
React Native 的核心主要用 C++ 编写，而尽管 Apple 开发了[互操作层](https://www.swift.org/documentation/cxx-interop/)，Swift 与 C++ 之间的互操作性并不理想。

因此，由于语言之间的不兼容性，本指南中你要编写的模块不会是纯 Swift 实现。你必须编写一些 Objective-C++ 胶水代码，但本指南的目标是把所需的 Objective-C++ 代码量降到最低。如果你正把现有的原生模块从旧架构迁移到新架构，这种做法应该能让你复用大部分代码。
:::

本指南从[原生模块](https://reactnative.dev/docs/next/turbo-native-modules-introduction)指南的 iOS 实现出发。
在深入本指南之前，请确保熟悉那份指南，最好已经实现过其中的示例。

## 适配器模式

目标是用一个 Swift 模块实现我们所有的业务逻辑，并在 Objective-C++ 中保留一层薄薄的胶水层，由它把应用与 Swift 实现连接起来。

你可以借助[适配器](https://en.wikipedia.org/wiki/Adapter_pattern)设计模式来实现这一点，把 Swift 模块与 Objective-C++ 层连接起来。

Objective-C++ 对象由 React Native 创建，它持有对 Swift 模块的引用并处理其生命周期。Objective-C++ 对象把所有方法调用转发给 Swift。

### 创建 Swift 模块

第一步是把实现从 Objective-C++ 层移到 Swift 层。

为此，请按以下步骤操作：

1. 在 Xcode 项目中新建一个空文件，命名为 `NativeLocalStorage.swift`
2. 在 Swift 模块中添加如下实现：

```swift title="NativeLocalStorage.swift"
import Foundation

@objcMembers public class NativeLocalStorage: NSObject {
  let userDefaults = UserDefaults(suiteName: "local-storage");

  public func getItem(for key: String) -> String? {
    return userDefaults?.string(forKey: key)
  }

  public func setItem(for key: String, value: String) {
    userDefaults?.set(value, forKey: key)
  }

  public func removeItem(for key: String) {
    userDefaults?.removeObject(forKey: key)
  }

  public func clear() {
    userDefaults?.dictionaryRepresentation().keys.forEach { removeItem(for: $0) }
  }
}

```

注意，你需要从 Objective-C 调用的所有方法都必须声明为 `public` 并带有 `@objc` 标注。
还要记得让你的类继承自 `NSObject`，否则就无法从 Objective-C 中使用它。

### 更新 `RCTNativeLocalStorage` 文件

接下来，你需要更新 `RCTNativeLocalStorage` 的实现，使其能够创建 Swift 模块并调用其方法。

1. 打开 `RCTNativeLocalStorage.mm` 文件
2. 按如下方式更新它：

```diff title="RCTNativeLocalStorage.mm"
//  RCTNativeLocalStorage.m
//  TurboModuleExample

#import "RCTNativeLocalStorage.h"
+#import "SampleApp-Swift.h"

- static NSString *const RCTNativeLocalStorageKey = @"local-storage";

-@interface RCTNativeLocalStorage()
-@property (strong, nonatomic) NSUserDefaults *localStorage;
-@end

-@implementation RCTNativeLocalStorage
+@implementation RCTNativeLocalStorage {
+    NativeLocalStorage *storage;
+}

-RCT_EXPORT_MODULE(NativeLocalStorage)

 - (id) init {
   if (self = [super init]) {
-    _localStorage = [[NSUserDefaults alloc] initWithSuiteName:RCTNativeLocalStorageKey];
+    storage = [NativeLocalStorage new];
   }
   return self;
 }

 - (std::shared_ptr<facebook::react::TurboModule>)getTurboModule:(const facebook::react::ObjCTurboModule::InitParams &)params {
   return std::make_shared<facebook::react::NativeLocalStorageSpecJSI>(params);
 }

 - (NSString * _Nullable)getItem:(NSString *)key {
-   return [self.localStorage stringForKey:key];
+   return [storage getItemFor:key];
 }

 - (void)setItem:(NSString *)value key:(NSString *)key {
-   [self.localStorage setObject:value forKey:key];
+   [storage setItemFor:key value:value];
 }

 - (void)removeItem:(NSString *)key {
-   [self.localStorage removeObjectForKey:key];
+   [storage removeItemFor:key];
 }

 - (void)clear {
-   NSDictionary *keys = [self.localStorage dictionaryRepresentation];
-   for (NSString *key in keys) {
-     [self removeItem:key];
-   }
+  [storage clear];
 }

++ (NSString *)moduleName
+{
+  return @"NativeLocalStorage";
+}

@end
```

代码并没有真正改变。你不再直接创建对 `NSUserDefaults` 的引用，而是用 Swift 实现创建一个新的 `NativeLocalStorage`；每当原生模块函数被调用时，调用都会被转发给用 Swift 实现的 `NativeLocalStorage`。

记得导入 `"SampleApp-Swift.h"` 头文件。这是 Xcode 自动生成的头文件，包含你 Swift 文件的公共 API，格式可供 Objective-C 使用。头文件名中的 `SampleApp` 部分实际上是你的应用名，所以如果你创建应用时用的名字与 `SampleApp` **不同**，就需要相应修改。

另请注意，`RCT_EXPORT_MODULE` 宏不再需要，因为原生模块是使用 `package.json` 注册的，如[此处](https://reactnative.dev/docs/next/turbo-native-modules-introduction?platforms=ios#register-the-native-module-in-your-app)所述。

这种做法在接口上引入了一点代码重复，但它让你能以很小的额外代价复用代码库中可能已有的 Swift 代码。

### 实现桥接头文件

:::note
如果你是库作者，开发的将作为独立库分发的原生模块，则这一步不需要。
:::

把 Swift 代码与 Objective-C++ 对应部分连接起来的最后一步是桥接头文件（bridging header）。

桥接头文件是一个头文件，你可以在其中导入所有需要被 Swift 代码看见的 Objective-C 头文件。

你的代码库中可能已经有桥接头文件，如果没有，可以按以下步骤新建一个：

1. 在 Xcode 中新建一个文件，命名为 `"SampleApp-Bridging-Header.h"`
2. 像这样更新 `"SampleApp-Bridging-Header.h"` 的内容：

```diff title="SampleApp-Bridging-Header.h"
//
//  Use this file to import your target's public headers that you would like to expose to Swift.
//

+ #import <React-RCTAppDelegate/RCTDefaultReactNativeFactoryDelegate.h>
```

3. 在项目中链接该桥接头文件：
   1. 在项目导航器中，选中你的应用名（左侧的 `SampleApp`）
   2. 点击 `Build Settings`
   3. 过滤 `"Bridging Header"`
   4. 添加相对于 "Bridging Header" 的路径，示例中是 `SampleApp-Bridging-Header.h`

![Bridging Header](https://reactnative.dev/docs/assets/BridgingHeader.png)

## 构建并运行你的应用

现在你可以按照[原生模块指南](../turbo-native-modules-introduction.md#build-and-run-your-code-on-a-simulator)的最后一步操作，应该就能看到应用运行起来，并使用一个用 Swift 编写的原生模块。
