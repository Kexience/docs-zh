---
source_url: https://reactnative.dev/docs/turbo-native-modules-ios
source_hash: sha256:095b45de3b2254030ff83ca9595bd80dcaf10659347d125613a6810312efbad8
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Turbo 原生模块：iOS

现在该编写一些 iOS 平台代码，以确保 `localStorage` 在应用关闭后仍然保留。

## 准备你的 Xcode 项目

我们需要使用 Xcode 准备你的 iOS 项目。完成这**6 个步骤**后，你就会有实现了生成的 `NativeLocalStorageSpec` 接口的 `RCTNativeLocalStorage`。

1. 打开 CocoaPods 生成的 Xcode Workspace：

```bash
cd ios
open TurboModuleExample.xcworkspace
```

2. 右键点击 app 并选择 `New Group`，把新分组命名为 `NativeLocalStorage`。

3. 在 `NativeLocalStorage` 分组中，创建 `New`→`File from Template`。

4. 使用 `Cocoa Touch Class`。

5. 把 Cocoa Touch Class 命名为 `RCTNativeLocalStorage`，语言选择 `Objective-C`。

6. 把 `RCTNativeLocalStorage.m` 重命名为 `RCTNativeLocalStorage.mm`，使其成为 Objective-C++ 文件。

## 使用 NSUserDefaults 实现 localStorage

首先更新 `RCTNativeLocalStorage.h`：

```objc title="NativeLocalStorage/RCTNativeLocalStorage.h"
//  RCTNativeLocalStorage.h
//  TurboModuleExample

#import <Foundation/Foundation.h>
// highlight-add-next-line
#import <NativeLocalStorageSpec/NativeLocalStorageSpec.h>

NS_ASSUME_NONNULL_BEGIN

// highlight-remove-next-line
@interface RCTNativeLocalStorage : NSObject
// highlight-add-next-line
@interface RCTNativeLocalStorage : NSObject <NativeLocalStorageSpec>

@end
```

然后把我们的实现更新为使用 `NSUserDefaults`，并配上一个自定义的 [suite name](https://developer.apple.com/documentation/foundation/nsuserdefaults/1409957-initwithsuitename)。

```objc title="NativeLocalStorage/RCTNativeLocalStorage.mm"
//  RCTNativeLocalStorage.m
//  TurboModuleExample

#import "RCTNativeLocalStorage.h"

static NSString *const RCTNativeLocalStorageKey = @"local-storage";

@interface RCTNativeLocalStorage()
@property (strong, nonatomic) NSUserDefaults *localStorage;
@end

@implementation RCTNativeLocalStorage

- (id) init {
  if (self = [super init]) {
    _localStorage = [[NSUserDefaults alloc] initWithSuiteName:RCTNativeLocalStorageKey];
  }
  return self;
}

- (std::shared_ptr<facebook::react::TurboModule>)getTurboModule:(const facebook::react::ObjCTurboModule::InitParams &)params {
  return std::make_shared<facebook::react::NativeLocalStorageSpecJSI>(params);
}

- (NSString * _Nullable)getItem:(NSString *)key {
  return [self.localStorage stringForKey:key];
}

- (void)setItem:(NSString *)value
          key:(NSString *)key {
  [self.localStorage setObject:value forKey:key];
}

- (void)removeItem:(NSString *)key {
  [self.localStorage removeObjectForKey:key];
}

- (void)clear {
  NSDictionary *keys = [self.localStorage dictionaryRepresentation];
  for (NSString *key in keys) {
    [self removeItem:key];
  }
}

+ (NSString *)moduleName
{
  return @"NativeLocalStorage";
}

@end
```

需要注意的重要事项：

- 你可以使用 Xcode 跳转到 Codegen 的 `@protocol NativeLocalStorageSpec`。你也可以用 Xcode 为你生成桩代码。

## 在你的应用中注册原生模块

最后一步是更新 `package.json`，告诉 React Native 原生模块的 JS 规格与这些规格在原生代码中的具体实现之间的关联。

按如下方式修改 `package.json`：

```json title="package.json"
     "start": "react-native start",
     "test": "jest"
   },
   "codegenConfig": {
     "name": "NativeLocalStorageSpec",
     "type": "modules",
     "jsSrcsDir": "specs",
     "android": {
       "javaPackageName": "com.nativelocalstorage"
     },
     // highlight-add-start
     "ios": {
        "modulesProvider": {
          "NativeLocalStorage": "RCTNativeLocalStorage"
        }
     }
     // highlight-add-end
   },

   "dependencies": {
```

此时，你需要重新安装 pods，以确保 codegen 再次运行并生成新文件：

```bash
# from the ios folder
bundle exec pod install
open TurboModuleExample.xcworkspace
```

如果你现在从 Xcode 构建应用，应该能够构建成功。

## 在模拟器上构建并运行你的代码

#### npm

```bash
npm run ios
```

#### Yarn

```bash
yarn run ios
```

<video width="30%" height="30%" playsinline="true" autoplay="true" muted="true" loop="true">
