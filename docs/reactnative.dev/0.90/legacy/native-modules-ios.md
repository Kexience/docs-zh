---
source_url: https://reactnative.dev/docs/legacy/native-modules-ios
source_hash: sha256:6c8f2a2e2ed4022a07a334e22272e1ffc14d8e9a137fd5f57ebc71faab56f3b7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# iOS 原生模块

:::info
原生模块和原生组件是旧架构所使用的稳定技术。
当新架构稳定后，它们将被弃用。新架构使用 [Turbo 原生模块](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md) 和 [Fabric 原生组件](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/fabric-native-components.md) 来达到类似的效果。
:::

欢迎阅读 iOS 原生模块。请先阅读[原生模块简介](./native-modules-intro.md)，了解原生模块是什么。

## 创建一个日历原生模块

在下面的指南中，你将创建一个原生模块 `CalendarModule`，它让你可以从 JavaScript 访问 Apple 的日历 API。完成之后，你就能在 JavaScript 中调用 `CalendarModule.createCalendarEvent('Dinner Party', 'My House');`，从而调用一个创建日历事件的原生方法。

### 环境准备

首先，在 Xcode 中打开你的 React Native 应用里的 iOS 项目。在 React Native 应用中，你可以在这里找到你的 iOS 项目：

![在 Xcode 中打开 React Native 应用的 iOS 项目的图片。](https://reactnative.dev/docs/assets/native-modules-ios-open-project.png)
  找到你的 iOS 项目位置的图片

我们推荐使用 Xcode 编写原生代码。Xcode 专为 iOS 开发而构建，使用它可以帮助你快速解决代码语法之类的小错误。

### 创建自定义原生模块文件

第一步是创建我们主要的自定义原生模块头文件和实现文件。创建一个名为 `RCTCalendarModule.h` 的新文件

![创建名为 RCTCalendarModule.h 的类的图片。](https://reactnative.dev/docs/assets/native-modules-ios-add-class.png)
  在与 AppDelegate 相同的文件夹中创建自定义原生模块文件的图片

并向其中添加以下内容：

```objectivec
//  RCTCalendarModule.h
#import <React/RCTBridgeModule.h>
@interface RCTCalendarModule : NSObject <RCTBridgeModule>
@end

```

你可以使用任何适合你正在构建的原生模块的名称。这里把类命名为 `RCTCalendarModule`，因为你正在创建一个日历原生模块。由于 ObjC 不像 Java 或 C++ 那样在语言层面支持命名空间，惯例是在类名前加上一个子串作为前缀。这个子串可以是你的应用名称或基础设施名称的缩写。在本例中，RCT 指的是 React。

如下所示，CalendarModule 类实现了 `RCTBridgeModule` 协议。原生模块就是一个实现了 `RCTBridgeModule` 协议的 Objective-C 类。

接下来，我们开始实现原生模块。在 xcode 中使用 cocoa touch class 创建对应的实现文件 `RCTCalendarModule.m`，放在同一个文件夹下，并包含以下内容：

```objectivec
// RCTCalendarModule.m
#import "RCTCalendarModule.h"

@implementation RCTCalendarModule

// To export a module named RCTCalendarModule
RCT_EXPORT_MODULE();

@end

```

### 模块名称

目前，你的 `RCTCalendarModule.m` 原生模块只包含一个 `RCT_EXPORT_MODULE` 宏，它会把该原生模块类导出并注册到 React Native。`RCT_EXPORT_MODULE` 宏还可以接受一个可选参数，用于指定该模块在你的 JavaScript 代码中可用的名称。

这个参数不是字符串字面量。在下面的示例中，传入的是 `RCT_EXPORT_MODULE(CalendarModuleFoo)`，而不是 `RCT_EXPORT_MODULE("CalendarModuleFoo")`。

```objectivec
// To export a module named CalendarModuleFoo
RCT_EXPORT_MODULE(CalendarModuleFoo);
```

之后就可以在 JS 中这样访问该原生模块：

```tsx
const {CalendarModuleFoo} = ReactNative.NativeModules;
```

如果你不指定名称，JavaScript 模块名将与 Objective-C 类名一致，但会去掉所有的 "RCT" 或 "RK" 前缀。

我们按下面的示例来，不带任何参数调用 `RCT_EXPORT_MODULE`。结果就是该模块将以 `CalendarModule` 这个名字暴露给 React Native，因为那是去掉 RCT 之后的 Objective-C 类名。

```objectivec
// Without passing in a name this will export the native module name as the Objective-C class name with “RCT” removed
RCT_EXPORT_MODULE();
```

之后就可以在 JS 中这样访问该原生模块：

```tsx
const {CalendarModule} = ReactNative.NativeModules;
```

### 向 JavaScript 导出一个原生方法

除非明确指定，否则 React Native 不会把原生模块中的任何方法暴露给 JavaScript。这可以通过 `RCT_EXPORT_METHOD` 宏来完成。用 `RCT_EXPORT_METHOD` 宏编写的方法是异步的，因此返回类型始终是 void。要把 `RCT_EXPORT_METHOD` 方法的结果传给 JavaScript，你可以使用回调或发出事件（下文会介绍）。现在我们用 `RCT_EXPORT_METHOD` 宏为 `CalendarModule` 原生模块设置一个原生方法。把它叫做 `createCalendarEvent()`，暂时让它接收 name 和 location 两个字符串参数。参数类型选项稍后会介绍。

```objectivec
RCT_EXPORT_METHOD(createCalendarEvent:(NSString *)name location:(NSString *)location)
{
}
```

:::note
请注意，除非你的方法依赖 RCT 的参数转换（见下面的参数类型），否则在 TurboModules 中不再需要 `RCT_EXPORT_METHOD` 宏。最终 React Native 会移除 `RCT_EXPORT_MACRO,`，因此我们不建议大家使用 `RCTConvert`。你可以在方法体内自行完成参数转换。
:::

在实现 `createCalendarEvent()` 方法的功能之前，先在方法里加一条 console log，这样你就能确认它已从 React Native 应用的 JavaScript 中被调用。使用 React 的 `RCTLog` API。我们在文件顶部导入该头文件，然后添加日志调用。

```objectivec
#import <React/RCTLog.h>
RCT_EXPORT_METHOD(createCalendarEvent:(NSString *)name location:(NSString *)location)
{
 RCTLogInfo(@"Pretending to create an event %@ at %@", name, location);
}
```

### 同步方法

你可以使用 `RCT_EXPORT_BLOCKING_SYNCHRONOUS_METHOD` 创建一个同步原生方法。

```objectivec
RCT_EXPORT_BLOCKING_SYNCHRONOUS_METHOD(getName)
{
return [[UIDevice currentDevice] name];
}
```

该方法的返回类型必须是对象类型（id），并且应当能序列化为 JSON。这意味着该 hook 只能返回 nil 或 JSON 值（例如 NSNumber、NSString、NSArray、NSDictionary）。

目前我们不推荐使用同步方法，因为同步调用方法会带来严重的性能损失，并给你的原生模块引入与线程相关的 bug。此外请注意，如果你选择使用 `RCT_EXPORT_BLOCKING_SYNCHRONOUS_METHOD`，你的应用就不能再使用 Google Chrome 调试器了。这是因为同步方法要求 JS VM 与应用共享内存。而使用 Google Chrome 调试器时，React Native 运行在 Google Chrome 中的 JS VM 里，通过 WebSockets 与移动设备进行异步通信。

### 测试你已经构建的内容

到这里，你已经为 iOS 原生模块搭好了基础框架。通过在 JavaScript 中访问该原生模块并调用它导出的方法来测试一下。

在应用中找到你想添加原生模块 `createCalendarEvent()` 方法调用的位置。下面是一个你可以添加到应用中的组件示例 `NewModuleButton`。你可以在 `NewModuleButton` 的 `onPress()` 函数中调用原生模块。

```tsx
import {Button} from 'react-native';

const NewModuleButton = () => {
  const onPress = () => {
    console.log('We will invoke the native module here!');
  };

  return (
    <Button
      title="Click to invoke your native module!"
      color="#841584"
      onPress={onPress}
    />
  );
};

export default NewModuleButton;
```

要从 JavaScript 访问你的原生模块，你需要先从 React Native 导入 `NativeModules`：

```tsx
import {NativeModules} from 'react-native';
```

然后你可以从 `NativeModules` 上访问 `CalendarModule` 原生模块。

```tsx
const {CalendarModule} = NativeModules;
```

现在 CalendarModule 原生模块已经可用了，你可以调用你的原生方法 `createCalendarEvent()`。下面把它加到 `NewModuleButton` 的 `onPress()` 方法中：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEvent('testName', 'testLocation');
};
```

最后一步是重新构建 React Native 应用，以便使用最新的原生代码（包含你的新原生模块！）。在命令行中，进入 react native 应用所在的目录，运行：

#### npm

```shell
npm run ios
```

#### Yarn

```shell
yarn ios
```

### 迭代时构建

当你跟着这些指南操作并对原生模块进行迭代时，你需要对应用进行原生重新构建，才能在 JavaScript 中获取最新的改动。这是因为你写的代码位于应用的原生部分。React Native 的 metro 打包器可以监视 JavaScript 的改动并为你即时重新构建 JS bundle，但它不会对原生代码这么做。所以如果你想测试最新的原生改动，就需要用上面的命令重新构建。

### 小结✨

现在你应该可以在 JavaScript 中调用原生模块上的 `createCalendarEvent()` 方法了。由于你在函数中使用了 `RCTLog`，你可以通过[在应用中启用调试模式](https://reactnative.dev/docs/debugging#chrome-developer-tools)并查看 Chrome 中的 JS console 或移动应用调试器 Flipper 来确认原生方法是否被调用。每次调用该原生模块方法时，你都应该能看到 `RCTLogInfo(@"Pretending to create an event %@ at %@", name, location);` 这条消息。

![日志的图片。](https://reactnative.dev/docs/assets/native-modules-ios-logs.png)
  Flipper 中 iOS 日志的图片

到这里，你已经创建了一个 iOS 原生模块，并从 React Native 应用的 JavaScript 中调用了它的一个方法。你可以继续阅读，了解更多内容，例如你的原生模块方法接收哪些参数类型，以及如何在原生模块中设置回调与 Promise。

## 日历原生模块之外

### 更好地导出原生模块

像上面那样通过 `NativeModules` 取出来导入原生模块有点笨拙。

为了让原生模块的使用者不必每次都这样做才能访问你的原生模块，你可以为该模块创建一个 JavaScript 包装。新建一个名为 NativeCalendarModule.js 的 JavaScript 文件，内容如下：

```tsx
/**
* This exposes the native CalendarModule module as a JS module. This has a
* function 'createCalendarEvent' which takes the following parameters:

* 1. String name: A string representing the name of the event
* 2. String location: A string representing the location of the event
*/
import {NativeModules} from 'react-native';
const {CalendarModule} = NativeModules;
export default CalendarModule;
```

这个 JavaScript 文件同时也是添加任何 JavaScript 侧功能的好地方。例如，如果你使用 TypeScript 这样的类型系统，可以在这里为原生模块添加类型标注。虽然 React Native 目前还不支持原生到 JS 的类型安全，但有了这些类型标注，你的所有 JS 代码都将是类型安全的。这些标注还能让你日后更容易切换到类型安全的原生模块。下面是为 Calendar Module 添加类型安全的示例：

```tsx
/**
 * This exposes the native CalendarModule module as a JS module. This has a
 * function 'createCalendarEvent' which takes the following parameters:
 *
 * 1. String name: A string representing the name of the event
 * 2. String location: A string representing the location of the event
 */
import {NativeModules} from 'react-native';
const {CalendarModule} = NativeModules;
interface CalendarInterface {
  createCalendarEvent(name: string, location: string): void;
}
export default CalendarModule as CalendarInterface;
```

在你的其他 JavaScript 文件中，你可以这样访问原生模块并调用它的方法：

```tsx
import NativeCalendarModule from './NativeCalendarModule';
NativeCalendarModule.createCalendarEvent('foo', 'bar');
```

:::note
这里假定你导入 `CalendarModule` 的位置与 `NativeCalendarModule.js` 处于同一层级。请根据需要调整相对导入路径。
:::

### 参数类型

当在 JavaScript 中调用原生模块方法时，React Native 会把参数从 JS 对象转换为对应的 Objective-C/Swift 对象。所以举例来说，如果你的 Objective-C 原生模块方法接受 NSNumber，那么在 JS 中你需要用数字来调用该方法。React Native 会为你处理转换。下面是原生模块方法支持的参数类型及其对应的 JavaScript 等价类型的列表。

| Objective-C                                   | JavaScript         |
| --------------------------------------------- | ------------------ |
| NSString                                      | string, ?string    |
| BOOL                                          | boolean            |
| double                                        | number             |
| NSNumber                                      | ?number            |
| NSArray                                       | Array, ?Array      |
| NSDictionary                                  | Object, ?Object    |
| RCTResponseSenderBlock                        | Function (success) |
| RCTResponseSenderBlock, RCTResponseErrorBlock | Function (failure) |
| RCTPromiseResolveBlock, RCTPromiseRejectBlock | Promise            |

:::info
以下类型目前受支持，但 TurboModules 中将不再支持。请避免使用它们。

- Function (failure) -> RCTResponseErrorBlock
- Number -> NSInteger
- Number -> CGFloat
- Number -> float
  :::

对于 iOS，你还可以用 `RCTConvert` 类支持的任何参数类型来编写原生模块方法（关于支持的类型详情见 [RCTConvert](https://github.com/react/react-native/blob/main/packages/react-native/React/Base/RCTConvert.h)）。RCTConvert 辅助函数都接受一个 JSON 值作为输入，并将其映射为原生 Objective-C 类型或类。

### 导出常量

原生模块可以通过重写原生方法 `constantsToExport()` 来导出常量。下面重写了 `constantsToExport()`，它返回一个 Dictionary，其中包含一个默认事件名称属性，你可以在 JavaScript 中这样访问：

```objectivec
- (NSDictionary *)constantsToExport
{
 return @{ @"DEFAULT_EVENT_NAME": @"New Event" };
}
```

之后在 JS 中对该原生模块调用 `getConstants()` 即可访问该常量：

```tsx
const {DEFAULT_EVENT_NAME} = CalendarModule.getConstants();
console.log(DEFAULT_EVENT_NAME);
```

从技术上讲，可以直接从 `NativeModule` 对象上访问在 `constantsToExport()` 中导出的常量。TurboModules 将不再支持这种做法，因此我们鼓励社区改用上面的方式，以避免将来不必要的迁移。

:::note
常量只在初始化时导出，所以如果你在运行时修改 `constantsToExport()` 的值，它不会影响 JavaScript 环境。
:::

对于 iOS，如果你重写了 `constantsToExport()`，那么你还需要实现 `+ requiresMainQueueSetup`，以告知 React Native 你的模块是否需要在任何 JavaScript 代码执行之前于主线程上初始化。否则你会看到一条警告，提示将来你的模块可能会在后台线程上初始化，除非你用 `+ requiresMainQueueSetup:` 显式声明不这样做。如果你的模块不需要访问 UIKit，那么你应该对 `+ requiresMainQueueSetup` 返回 NO。

### 回调

原生模块还支持一种特殊的参数——回调。回调用于把数据从 Objective-C 传给 JavaScript，适用于异步方法。它们也可以用于从原生侧异步执行 JS。

对于 iOS，回调使用 `RCTResponseSenderBlock` 类型实现。下面把回调参数 `myCallBack` 加到 `createCalendarEventMethod()` 中：

```objectivec
RCT_EXPORT_METHOD(createCalendarEvent:(NSString *)title
                location:(NSString *)location
                myCallback:(RCTResponseSenderBlock)callback)

```

然后你可以在原生函数中调用该回调，把你想传给 JavaScript 的结果放在一个数组里传过去。注意 `RCTResponseSenderBlock` 只接受一个参数——即要传给 JavaScript 回调的参数数组。下面你会把之前某次调用中创建的事件 ID 回传。

:::info
有一点很重要：回调并不是在原生函数执行完成后立即被调用的——记住这种通信是异步的。
:::

```objectivec
RCT_EXPORT_METHOD(createCalendarEvent:(NSString *)title location:(NSString *)location callback: (RCTResponseSenderBlock)callback)
{
 NSInteger eventId = ...
 callback(@[@(eventId)]);

 RCTLogInfo(@"Pretending to create an event %@ at %@", title, location);
}

```

然后就可以在 JavaScript 中使用以下代码访问该方法：

```tsx
const onSubmit = () => {
  CalendarModule.createCalendarEvent(
    'Party',
    '04-12-2020',
    eventId => {
      console.log(`Created a new event with id ${eventId}`);
    },
  );
};
```

原生模块应当只调用一次它的回调。不过，它可以把回调保存起来，稍后再调用。这种模式常用于封装需要 delegate 的 iOS API——参见 [`RCTAlertManager`](https://github.com/react/react-native/blob/main/packages/react-native/React/CoreModules/RCTAlertManager.mm) 的示例。如果回调从未被调用，会泄露一些内存。

使用回调处理错误有两种做法。第一种是遵循 Node 的惯例，把传给回调数组的第一个参数当作错误对象。

```objectivec
RCT_EXPORT_METHOD(createCalendarEventCallback:(NSString *)title location:(NSString *)location callback: (RCTResponseSenderBlock)callback)
{
  NSNumber *eventId = [NSNumber numberWithInt:123];
  callback(@[[NSNull null], eventId]);
}
```

在 JavaScript 中，你可以检查第一个参数来判断是否传入了错误：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEventCallback(
    'testName',
    'testLocation',
    (error, eventId) => {
      if (error) {
        console.error(`Error found! ${error}`);
      }
      console.log(`event id ${eventId} returned`);
    },
  );
};
```

另一种做法是使用两个独立的回调：onFailure 和 onSuccess。

```objectivec
RCT_EXPORT_METHOD(createCalendarEventCallback:(NSString *)title
                  location:(NSString *)location
                  errorCallback: (RCTResponseSenderBlock)errorCallback
                  successCallback: (RCTResponseSenderBlock)successCallback)
{
  @try {
    NSNumber *eventId = [NSNumber numberWithInt:123];
    successCallback(@[eventId]);
  }

  @catch ( NSException *e ) {
    errorCallback(@[e]);
  }
}
```

然后在 JavaScript 中，你可以为错误响应和成功响应分别添加回调：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEventCallback(
    'testName',
    'testLocation',
    error => {
      console.error(`Error found! ${error}`);
    },
    eventId => {
      console.log(`event id ${eventId} returned`);
    },
  );
};
```

如果你想向 JavaScript 传递类似错误的对象，请使用 [`RCTUtils.h.`](https://github.com/react/react-native/blob/main/packages/react-native/React/Base/RCTUtils.h) 中的 `RCTMakeError`。目前它只会向 JavaScript 传递一个 Error 形状的字典，但 React Native 的目标是在将来自动生成真正的 JavaScript Error 对象。你也可以提供 `RCTResponseErrorBlock` 参数，它用于错误回调，接受一个 `NSError \* object`。请注意，该参数类型在 TurboModules 中将不再受支持。

### Promise

原生模块也可以履行 promise，这可以简化你的 JavaScript，尤其是在使用 ES2016 的 `async/await` 语法时。当原生模块方法的最后一个参数是 `RCTPromiseResolveBlock` 和 `RCTPromiseRejectBlock` 时，其对应的 JS 方法会返回一个 JS Promise 对象。

把上面的代码改为使用 promise 而不是回调，看起来是这样的：

```objectivec
RCT_EXPORT_METHOD(createCalendarEvent:(NSString *)title
                 location:(NSString *)location
                 resolver:(RCTPromiseResolveBlock)resolve
                 rejecter:(RCTPromiseRejectBlock)reject)
{
 NSInteger eventId = createCalendarEvent();
 if (eventId) {
    resolve(@(eventId));
  } else {
    reject(@"event_failure", @"no event id returned", nil);
  }
}

```

该方法的 JavaScript 对应实现会返回一个 Promise。这意味着你可以在 async 函数中使用 `await` 关键字来调用它并等待其结果：

```tsx
const onSubmit = async () => {
  try {
    const eventId = await CalendarModule.createCalendarEvent(
      'Party',
      'my house',
    );
    console.log(`Created a new event with id ${eventId}`);
  } catch (e) {
    console.error(e);
  }
};
```

### 向 JavaScript 发送事件

原生模块可以不必被直接调用就向 JavaScript 发出事件信号。例如，你可能想向 JavaScript 发出提醒，告知原生 iOS 日历应用中的一个日历事件即将发生。推荐的做法是继承 `RCTEventEmitter`，实现 `supportedEvents` 并调用自身的 `sendEventWithName`：

更新你的头文件类，导入 `RCTEventEmitter` 并继承 `RCTEventEmitter`：

```objectivec
//  CalendarModule.h

#import <React/RCTBridgeModule.h>
#import <React/RCTEventEmitter.h>

@interface CalendarModule : RCTEventEmitter <RCTBridgeModule>
@end

```

JavaScript 代码可以通过围绕你的模块创建新的 `NativeEventEmitter` 实例来订阅这些事件。

如果在没有监听者的情况下发出事件，白白消耗资源，你会收到一条警告。为避免这种情况，并优化模块的工作负载（例如取消订阅上游通知或暂停后台任务），你可以在 `RCTEventEmitter` 子类中重写 `startObserving` 和 `stopObserving`。

```objectivec
@implementation CalendarModule
{
  bool hasListeners;
}

// Will be called when this module's first listener is added.
-(void)startObserving {
    hasListeners = YES;
    // Set up any upstream listeners or background tasks as necessary
}

// Will be called when this module's last listener is removed, or on dealloc.
-(void)stopObserving {
    hasListeners = NO;
    // Remove upstream listeners, stop unnecessary background tasks
}

- (void)calendarEventReminderReceived:(NSNotification *)notification
{
  NSString *eventName = notification.userInfo[@"name"];
  if (hasListeners) {// Only send events if anyone is listening
    [self sendEventWithName:@"EventReminder" body:@{@"name": eventName}];
  }
}

```

### 线程

除非原生模块提供了自己的方法队列，否则它不应该对在哪个线程上被调用做任何假设。目前，如果原生模块没有提供方法队列，React Native 会为它创建一个独立的 GCD 队列并在那里调用它的方法。请注意这是实现细节，可能会发生变化。如果你想为原生模块显式指定方法队列，请在原生模块中重写 `(dispatch_queue_t) methodQueue` 方法。例如，如果它需要使用仅限主线程的 iOS API，就应该这样指定：

```objectivec
- (dispatch_queue_t)methodQueue
{
  return dispatch_get_main_queue();
}
```

同样，如果某个操作可能需要很长时间才能完成，原生模块可以指定自己的队列来运行操作。再说一次，目前 React Native 会为你的原生模块提供独立的方法队列，但这是你不应依赖的实现细节。如果你不提供自己的方法队列，将来你的原生模块中耗时较长的操作可能会阻塞在其他不相关的原生模块上执行的异步调用。例如，这里的 `RCTAsyncLocalStorage` 模块创建了自己的队列，这样 React 队列就不会因等待可能很慢的磁盘访问而被阻塞。

```objectivec
- (dispatch_queue_t)methodQueue
{
 return dispatch_queue_create("com.facebook.React.AsyncLocalStorageQueue", DISPATCH_QUEUE_SERIAL);
}
```

指定的 `methodQueue` 会被你模块中的所有方法共享。如果只有其中一个方法耗时较长（或者出于某种原因需要与其他方法在不同的队列上运行），你可以在该方法内使用 `dispatch_async`，把该方法自己的代码放到另一个队列上执行，而不影响其他方法：

```objectivec
RCT_EXPORT_METHOD(doSomethingExpensive:(NSString *)param callback:(RCTResponseSenderBlock)callback)
{
 dispatch_async(dispatch_get_global_queue(DISPATCH_QUEUE_PRIORITY_DEFAULT, 0), ^{
   // Call long-running code on background thread
   ...
   // You can invoke callback from any thread/queue
   callback(@[...]);
 });
}

```

:::info[在模块之间共享 dispatch 队列]
`methodQueue` 方法会在模块初始化时被调用一次，然后由 React Native 持有，因此你无需自己保留对该队列的引用，除非你想在模块内部使用它。不过，如果你想在多个模块之间共享同一个队列，那么你需要确保为每个模块保留并返回同一个队列实例。
:::

### 依赖注入

React Native 会自动创建并初始化所有已注册的原生模块。不过，你可能希望创建并初始化自己的模块实例，例如为了注入依赖。

你可以通过创建一个实现 `RCTBridgeDelegate` 协议的类，用该 delegate 作为参数初始化 `RCTBridge`，再用初始化好的 bridge 初始化 `RCTRootView` 来做到这一点。

```objectivec
id<RCTBridgeDelegate> moduleInitialiser = [[classThatImplementsRCTBridgeDelegate alloc] init];

RCTBridge *bridge = [[RCTBridge alloc] initWithDelegate:moduleInitialiser launchOptions:nil];

RCTRootView *rootView = [[RCTRootView alloc]
                        initWithBridge:bridge
                            moduleName:kModuleName
                     initialProperties:nil];
```

### 导出 Swift

Swift 不支持宏，所以在 React Native 中向 JavaScript 暴露原生模块及其方法需要多做一些设置。不过，原理基本相同。假设你有同样一个 `CalendarModule`，但它是 Swift 类：

```swift
// CalendarModule.swift

@objc(CalendarModule)
class CalendarModule: NSObject {

 @objc(addEvent:location:date:)
 func addEvent(_ name: String, location: String, date: NSNumber) -> Void {
   // Date is ready to use!
 }

 @objc
 func constantsToExport() -> [String: Any]! {
   return ["someKey": "someValue"]
 }

}
```

:::note
务必使用 `@objc` 修饰符，以确保该类及其函数被正确导出到 Objective-C 运行时。
:::

然后创建一个私有实现文件，把所需信息注册到 React Native：

```objectivec
// CalendarModuleBridge.m
#import <React/RCTBridgeModule.h>

@interface RCT_EXTERN_MODULE(CalendarModule, NSObject)

RCT_EXTERN_METHOD(addEvent:(NSString *)name location:(NSString *)location date:(nonnull NSNumber *)date)

@end
```

对于刚接触 Swift 和 Objective-C 的你来说，每当你在 iOS 项目中[混用这两种语言](https://developer.apple.com/library/prerelease/ios/documentation/Swift/Conceptual/BuildingCocoaApps/MixandMatch.html)时，你还需要一个额外的桥接文件，也就是桥接头文件（bridging header），用于向 Swift 暴露 Objective-C 文件。如果你通过 Xcode 的 `File>New File` 菜单选项把 Swift 文件添加到应用中，Xcode 会提示为你创建这个头文件。你需要在这个头文件中导入 `RCTBridgeModule.h`。

```objectivec
// CalendarModule-Bridging-Header.h
#import <React/RCTBridgeModule.h>
```

你还可以使用 `RCT_EXTERN_REMAP_MODULE` 和 `_RCT_EXTERN_REMAP_METHOD` 修改你正在导出的模块或方法的 JavaScript 名称。更多信息见 [`RCTBridgeModule`](https://github.com/react/react-native/blob/main/packages/react-native/React/Base/RCTBridgeModule.h)。

:::note
制作第三方模块时的重要提示：包含 Swift 的静态库仅在 Xcode 9 及更高版本中受支持。为了让 Xcode 项目在你在模块中包含的 iOS 静态库中使用 Swift 时能够构建，你的主应用项目本身必须包含 Swift 代码和一个桥接头文件。如果你的应用项目不包含任何 Swift 代码，一个变通方案是添加一个空的 .swift 文件和一个空的桥接头文件。
:::

### 保留的方法名

#### invalidate()

原生模块可以通过实现 `invalidate()` 方法在 iOS 上遵循 [RCTInvalidating](https://github.com/react/react-native/blob/main/packages/react-native/React/Base/RCTInvalidating.h) 协议。当原生桥被失效时（即：在 devmode 重新加载时），该方法[可以被调用](https://github.com/react/react-native/blob/0.62-stable/ReactCommon/turbomodule/core/platform/ios/RCTTurboModuleManager.mm#L456)。请按需使用该机制为你的原生模块完成必需的清理工作。
