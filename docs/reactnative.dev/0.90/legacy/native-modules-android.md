---
source_url: https://reactnative.dev/docs/legacy/native-modules-android
source_hash: sha256:436408ddc68b13ce5539a2f4323d8cf71efd9cfab44d75d0bdcdd623b7769c3e
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Android 原生模块

:::info
原生模块与原生组件是旧架构所使用的稳定技术。
将来新架构稳定后，它们会被弃用。新架构使用 [Turbo 原生模块](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/turbo-modules.md) 与 [Fabric 原生组件](https://github.com/reactwg/react-native-new-architecture/blob/main/docs/fabric-native-components.md) 来实现类似效果。
:::

欢迎阅读 Android 原生模块。请先阅读 [原生模块简介](./native-modules-intro.md)，了解原生模块究竟是什么。

## 创建日历原生模块

在下面的指南中，你将创建一个原生模块 `CalendarModule`，它让你可以在 JavaScript 中访问 Android 的日历 API。读完本指南，你就能在 JavaScript 中调用 `CalendarModule.createCalendarEvent('Dinner Party', 'My House');`，从而调用一个创建日历事件的 Java/Kotlin 方法。

### 准备工作

首先，在 Android Studio 中打开你的 React Native 应用里的 Android 项目。在 React Native 应用中，Android 项目位于这里：

![在 Android Studio 中打开 React Native 应用内 Android 项目的截图。](https://reactnative.dev/docs/assets/native-modules-android-open-project.png)
  Android 项目所在位置的截图

我们建议使用 Android Studio 编写原生代码。Android Studio 是专为 Android 开发打造的 IDE，用它可以帮助你快速解决代码语法错误之类的小问题。

我们还建议启用 [Gradle Daemon](https://docs.gradle.org/2.9/userguide/gradle_daemon.html)，这样在反复迭代 Java/Kotlin 代码时构建会更快。

### 创建自定义原生模块文件

第一步是在 `android/app/src/main/java/com/your-app-name/` 目录下创建（`CalendarModule.java` 或 `CalendarModule.kt`）Java/Kotlin 文件（Kotlin 与 Java 用同一个目录）。这个 Java/Kotlin 文件将包含你的原生模块 Java/Kotlin 类。

![在 Android Studio 中添加名为 CalendarModule.java 的类的截图。](https://reactnative.dev/docs/assets/native-modules-android-add-class.png)
  如何添加 CalendarModuleClass 的截图

然后添加以下内容：

#### Java

```java
package com.your-apps-package-name; // replace your-apps-package-name with your app’s package name
import com.facebook.react.bridge.NativeModule;
import com.facebook.react.bridge.ReactApplicationContext;
import com.facebook.react.bridge.ReactContext;
import com.facebook.react.bridge.ReactContextBaseJavaModule;
import com.facebook.react.bridge.ReactMethod;
import java.util.Map;
import java.util.HashMap;

public class CalendarModule extends ReactContextBaseJavaModule {
   CalendarModule(ReactApplicationContext context) {
       super(context);
   }
}
```

#### Kotlin

```kotlin
package com.your-apps-package-name; // replace your-apps-package-name with your app’s package name
import com.facebook.react.bridge.NativeModule
import com.facebook.react.bridge.ReactApplicationContext
import com.facebook.react.bridge.ReactContext
import com.facebook.react.bridge.ReactContextBaseJavaModule
import com.facebook.react.bridge.ReactMethod

class CalendarModule(reactContext: ReactApplicationContext) : ReactContextBaseJavaModule(reactContext) {...}
```

可以看到，你的 `CalendarModule` 类继承了 `ReactContextBaseJavaModule` 类。在 Android 上，Java/Kotlin 原生模块以类的形式编写，这些类继承 `ReactContextBaseJavaModule` 并实现 JavaScript 所需的功能。

:::note
值得说明的是，从技术上讲，Java/Kotlin 类只需要继承 `BaseJavaModule` 类或实现 `NativeModule` 接口，就能被 React Native 视为原生模块。

不过我们建议你像上面那样使用 `ReactContextBaseJavaModule`。`ReactContextBaseJavaModule` 提供了对 `ReactApplicationContext`（RAC）的访问，这对需要接入 activity 生命周期方法的原生模块很有用。使用 `ReactContextBaseJavaModule` 还能让原生模块将来更容易实现类型安全。关于原生模块的类型安全（将在未来版本中推出），React Native 会读取每个原生模块的 JavaScript 规格，并生成一个继承 `ReactContextBaseJavaModule` 的抽象基类。
:::

### 模块名称

Android 中所有 Java/Kotlin 原生模块都必须实现 `getName()` 方法。该方法返回一个字符串，表示原生模块的名称。之后就可以在 JavaScript 中用这个名称访问原生模块。例如在下面的代码片段中，`getName()` 返回 `"CalendarModule"`。

#### Java

```java
// add to CalendarModule.java
@Override
public String getName() {
   return "CalendarModule";
}
```

#### Kotlin

```kotlin
// add to CalendarModule.kt
override fun getName() = "CalendarModule"
```

之后就可以在 JS 中这样访问该原生模块：

```tsx
const {CalendarModule} = ReactNative.NativeModules;
```

### 向 JavaScript 导出原生方法

接下来你需要给原生模块添加一个方法，用来创建日历事件，并且能在 JavaScript 中调用。所有希望被 JavaScript 调用的原生模块方法都必须加上 `@ReactMethod` 注解。

为 `CalendarModule` 准备一个方法 `createCalendarEvent()`，让它可以在 JS 中通过 `CalendarModule.createCalendarEvent()` 调用。目前这个方法接收名称和地点两个字符串参数。可用的参数类型稍后会介绍。

#### Java

```java
@ReactMethod
public void createCalendarEvent(String name, String location) {
}
```

#### Kotlin

```kotlin
@ReactMethod fun createCalendarEvent(name: String, location: String) {}
```

在方法里加一条调试日志，以便在应用中调用它时确认方法确实被调用了。下面是从 Android util 包中导入并使用 [Log](https://developer.android.com/reference/android/util/Log) 类的示例：

#### Java

```java
import android.util.Log;

@ReactMethod
public void createCalendarEvent(String name, String location) {
   Log.d("CalendarModule", "Create event called with name: " + name
   + " and location: " + location);
}
```

#### Kotlin

```kotlin
import android.util.Log

@ReactMethod
fun createCalendarEvent(name: String, location: String) {
    Log.d("CalendarModule", "Create event called with name: $name and location: $location")
}
```

完成原生模块的实现并在 JavaScript 中接好之后，你可以按照[这些步骤](https://developer.android.com/studio/debug/am-logcat.html)查看应用的日志。

### 同步方法

你可以给原生方法传入 `isBlockingSynchronousMethod = true`，把它标记为同步方法。

#### Java

```java
@ReactMethod(isBlockingSynchronousMethod = true)
```

#### Kotlin

```kotlin
@ReactMethod(isBlockingSynchronousMethod = true)
```

目前我们不推荐这样做，因为同步调用方法会带来明显的性能损失，还会给原生模块引入与线程相关的 bug。此外请注意，如果你选择启用 `isBlockingSynchronousMethod`，应用就不能再使用 Google Chrome 调试器了。这是因为同步方法要求 JS VM 与应用共享内存。而使用 Google Chrome 调试器时，React Native 运行在 Google Chrome 里的 JS VM 中，通过 WebSockets 与移动设备异步通信。

### 注册模块（Android 专有）

原生模块编写完成后，需要注册到 React Native。为此，你需要把原生模块加入一个 `ReactPackage`，再把该 `ReactPackage` 注册到 React Native。初始化期间，React Native 会遍历所有 package，并针对每个 `ReactPackage` 注册其中的每个原生模块。

React Native 会调用 `ReactPackage` 上的 `createNativeModules()` 方法来获取要注册的原生模块列表。在 Android 上，如果某个模块没有在 createNativeModules 中被实例化并返回，就无法从 JavaScript 中使用它。

要把你的原生模块加入 `ReactPackage`，首先在 `android/app/src/main/java/com/your-app-name/` 目录下新建一个实现 `ReactPackage` 的 Java/Kotlin 类，命名为（`MyAppPackage.java` 或 `MyAppPackage.kt`）：

然后添加以下内容：

#### Java

```java
package com.your-app-name; // replace your-app-name with your app’s name
import com.facebook.react.ReactPackage;
import com.facebook.react.bridge.NativeModule;
import com.facebook.react.bridge.ReactApplicationContext;
import com.facebook.react.uimanager.ViewManager;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class MyAppPackage implements ReactPackage {

   @Override
   public List<ViewManager> createViewManagers(ReactApplicationContext reactContext) {
       return Collections.emptyList();
   }

   @Override
   public List<NativeModule> createNativeModules(
           ReactApplicationContext reactContext) {
       List<NativeModule> modules = new ArrayList<>();

       modules.add(new CalendarModule(reactContext));

       return modules;
   }

}
```

#### Kotlin

```kotlin
package com.your-app-name // replace your-app-name with your app’s name

import android.view.View
import com.facebook.react.ReactPackage
import com.facebook.react.bridge.NativeModule
import com.facebook.react.bridge.ReactApplicationContext
import com.facebook.react.uimanager.ReactShadowNode
import com.facebook.react.uimanager.ViewManager

class MyAppPackage : ReactPackage {

    override fun createViewManagers(
        reactContext: ReactApplicationContext
    ): MutableList<ViewManager<View, ReactShadowNode<*>>> = mutableListOf()

    override fun createNativeModules(
        reactContext: ReactApplicationContext
    ): MutableList<NativeModule> = listOf(CalendarModule(reactContext)).toMutableList()
}
```

这个文件导入了你创建的原生模块 `CalendarModule`。然后在 `createNativeModules()` 函数中实例化 `CalendarModule`，并把它作为要注册的 `NativeModules` 列表返回。如果你后续添加更多原生模块，也可以实例化它们并加入这里返回的列表。

:::note
值得说明的是，这种注册原生模块的方式会在应用启动时立即初始化所有原生模块，从而增加应用的启动时间。你可以改用 [TurboReactPackage](https://github.com/react/react-native/blob/main/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/TurboReactPackage.kt)。`createNativeModules` 返回的是已实例化的原生模块对象列表，而 TurboReactPackage 实现了 `getModule(String name, ReactApplicationContext rac)` 方法，在需要时才创建原生模块对象。目前 TurboReactPackage 实现起来要稍微复杂一些。除了实现 `getModule()` 方法，你还必须实现 `getReactModuleInfoProvider()` 方法，它返回该 package 可以实例化的所有原生模块列表，以及实例化它们的函数，示例见[这里](https://github.com/react/react-native/blob/8ac467c51b94c82d81930b4802b2978c85539925/ReactAndroid/src/main/java/com/facebook/react/CoreModulesPackage.java#L86-L165)。再次强调，使用 TurboReactPackage 能让应用启动更快，但目前编写起来有些繁琐。所以如果你选择使用 TurboReactPackage，请谨慎行事。
:::

要注册 `CalendarModule` package，你必须把 `MyAppPackage` 加入 ReactNativeHost 的 `getPackages()` 方法返回的 package 列表。打开你的 `MainApplication.java` 或 `MainApplication.kt` 文件，它位于以下路径：`android/app/src/main/java/com/your-app-name/`。

找到 ReactNativeHost 的 `getPackages()` 方法，把你的 package 加入 `getPackages()` 返回的 package 列表：

#### Java

```java
@Override
protected List<ReactPackage> getPackages() {
    List<ReactPackage> packages = new PackageList(this).getPackages();
    // Packages that cannot be autolinked yet can be added manually here, for example:
    // packages.add(new MyReactNativePackage());
    packages.add(new MyAppPackage());
    return packages;
}
```

#### Kotlin

```kotlin
override fun getPackages(): List<ReactPackage> =
    PackageList(this).packages.apply {
        // Packages that cannot be autolinked yet can be added manually here, for example:
        // add(MyReactNativePackage())
        add(MyAppPackage())
    }
```

现在你已经成功为 Android 注册了原生模块！

### 测试你的成果

到这里，你已经在 Android 上搭好了原生模块的基本骨架。接下来在 JavaScript 中访问该原生模块并调用它导出的方法，测试一下效果。

在应用中找到你想调用原生模块 `createCalendarEvent()` 方法的位置。下面是一个可以加入应用的组件示例 `NewModuleButton`。你可以在 `NewModuleButton` 的 `onPress()` 函数中调用原生模块。

```tsx
import {NativeModules, Button} from 'react-native';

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

要从 JavaScript 访问你的原生模块，首先需要从 React Native 导入 `NativeModules`：

```tsx
import {NativeModules} from 'react-native';
```

然后就可以从 `NativeModules` 上访问 `CalendarModule` 原生模块。

```tsx
const {CalendarModule} = NativeModules;
```

现在 CalendarModule 原生模块已经可用，你可以调用原生方法 `createCalendarEvent()` 了。下面把它加到 `NewModuleButton` 的 `onPress()` 方法中：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEvent('testName', 'testLocation');
};
```

最后一步是重新构建 React Native 应用，好让最新的原生代码（以及你的新原生模块！）可用。在命令行中进入 react native 应用所在目录，运行：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

### 边迭代边构建

在阅读这些指南并迭代原生模块的过程中，你需要对应用做原生重新构建，才能在 JavaScript 中获取最新的改动。这是因为你编写的代码位于应用的原生部分。React Native 的 metro 打包器可以监听 JavaScript 的改动并即时为你重新打包，但它不会为原生代码这样做。所以如果想测试最新的原生改动，就必须用上面的命令重新构建。

### 小结✨

现在你应该能在应用中调用原生模块的 `createCalendarEvent()` 方法了。在我们的示例里，点击 `NewModuleButton` 就会触发调用。你可以查看在 `createCalendarEvent()` 方法中设置的日志来确认这一点。你可以按照[这些步骤](https://developer.android.com/studio/debug/am-logcat.html)在应用中查看 ADB 日志。然后你应该能搜到自己的 `Log.d` 消息（在我们的示例中是 "Create event called with name: testName and location: testLocation"），并在每次调用原生模块方法时看到这条消息被记录。

![日志的截图。](https://reactnative.dev/docs/assets/native-modules-android-logs.png)
  Android Studio 中 ADB 日志的截图

到这里，你已经创建了一个 Android 原生模块，并在 React Native 应用的 JavaScript 中调用了它的原生方法。你可以继续阅读，了解原生模块方法可用的参数类型，以及如何设置回调和 Promise。

## 超出一个日历原生模块

### 更好地导出原生模块

像上面那样从 `NativeModules` 上取用原生模块的导入方式略显笨拙。

为了让原生模块的使用者不必每次访问原生模块时都这样做，你可以为模块创建一个 JavaScript 包装层。新建一个名为 `CalendarModule.js` 的 JavaScript 文件，内容如下：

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

这个 JavaScript 文件同时也是放置 JavaScript 侧功能的好地方。例如，如果你使用 TypeScript 之类的类型系统，就可以在这里为原生模块添加类型标注。虽然 React Native 目前尚不支持原生到 JS 的类型安全，但你的所有 JS 代码都会获得类型安全。这样做还能让你将来更容易迁移到类型安全的原生模块。下面是为 CalendarModule 添加类型安全的示例：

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

在你的其他 JavaScript 文件中，就可以这样访问原生模块并调用它的方法：

```tsx
import CalendarModule from './CalendarModule';
CalendarModule.createCalendarEvent('foo', 'bar');
```

:::note
这里假设你导入 `CalendarModule` 的位置与 `CalendarModule.js` 处于相同的目录层级。请根据需要调整相对导入路径。
:::

### 参数类型

当在 JavaScript 中调用原生模块方法时，React Native 会把参数从 JS 对象转换为其对应的 Java/Kotlin 对象。举例来说，如果你的 Java 原生模块方法接受 double，那么在 JS 中你需要用 number 调用该方法。React Native 会替你完成转换。下面列出原生模块方法支持的参数类型及其对应的 JavaScript 等价类型。

| Java          | Kotlin        | JavaScript |
| ------------- | ------------- | ---------- |
| Boolean       | Boolean       | ?boolean   |
| boolean       |               | boolean    |
| Double        | Double        | ?number    |
| double        |               | number     |
| String        | String        | string     |
| Callback      | Callback      | Function   |
| Promise       | Promise       | Promise    |
| ReadableMap   | ReadableMap   | Object     |
| ReadableArray | ReadableArray | Array      |

:::info
下列类型目前受支持，但 TurboModules 将不再支持它们。请避免使用：

- Integer Java/Kotlin -> ?number
- Float Java/Kotlin -> ?number
- int Java -> number
- float Java -> number
  :::

对于上面未列出的参数类型，你需要自行处理转换。例如在 Android 上，开箱即不支持 `Date` 转换。你可以在原生方法里自行处理到 `Date` 类型的转换，如下所示：

#### Java

```java
    String dateFormat = "yyyy-MM-dd";
    SimpleDateFormat sdf = new SimpleDateFormat(dateFormat);
    Calendar eStartDate = Calendar.getInstance();
    try {
        eStartDate.setTime(sdf.parse(startDate));
    }

```

#### Kotlin

```kotlin
    val dateFormat = "yyyy-MM-dd"
    val sdf = SimpleDateFormat(dateFormat, Locale.US)
    val eStartDate = Calendar.getInstance()
    try {
        sdf.parse(startDate)?.let {
            eStartDate.time = it
        }
    }
```

### 导出常量

原生模块可以通过实现原生方法 `getConstants()` 来导出常量，该方法在 JS 中可用。下面你将实现 `getConstants()`，返回一个包含 `DEFAULT_EVENT_NAME` 常量的 Map，该常量可以在 JavaScript 中访问：

#### Java

```java
@Override
public Map<String, Object> getConstants() {
   final Map<String, Object> constants = new HashMap<>();
   constants.put("DEFAULT_EVENT_NAME", "New Event");
   return constants;
}
```

#### Kotlin

```kotlin
override fun getConstants(): MutableMap<String, Any> =
    hashMapOf("DEFAULT_EVENT_NAME" to "New Event")
```

之后在 JS 中调用原生模块的 `getConstants` 即可访问该常量：

```tsx
const {DEFAULT_EVENT_NAME} = CalendarModule.getConstants();
console.log(DEFAULT_EVENT_NAME);
```

从技术上讲，也可以直接从未经包装的原生模块对象上访问 `getConstants()` 导出的常量。但 TurboModules 将不再支持这种做法，因此我们鼓励社区改用上面的方式，以免将来不得不做迁移。

:::note
目前常量只在初始化时导出，因此如果你在运行时修改 getConstants 的值，它不会影响 JavaScript 环境。TurboModules 会改变这一点。在 TurboModules 中，`getConstants()` 将成为普通的原生模块方法，每次调用都会走到原生侧。
:::

### 回调

原生模块还支持一种特殊的参数：回调。回调用于在异步方法中把数据从 Java/Kotlin 传给 JavaScript。它们也可以用来从原生侧异步执行 JavaScript。

要创建一个带回调的原生模块方法，首先导入 `Callback` 接口，然后给原生模块方法添加一个类型为 `Callback` 的新参数。回调参数有几处细节，TurboModules 很快会解除这些限制。首先，函数参数中最多只能有两个回调——一个 successCallback 和一个 failureCallback。此外，原生模块方法调用的最后一个参数如果是函数，会被当作 successCallback；倒数第二个参数如果是函数，会被当作 failureCallback。

#### Java

```java
import com.facebook.react.bridge.Callback;

@ReactMethod
public void createCalendarEvent(String name, String location, Callback callBack) {
}
```

#### Kotlin

```kotlin
import com.facebook.react.bridge.Callback

@ReactMethod fun createCalendarEvent(name: String, location: String, callback: Callback) {}
```

你可以在 Java/Kotlin 方法中调用回调，传入任何你想传给 JavaScript 的数据。请注意，只能从原生代码向 JavaScript 传递可序列化的数据。如果需要回传原生对象，可以使用 `WriteableMaps`；如果需要使用集合，可以使用 `WritableArrays`。还有一点很重要：回调并不是在原生函数执行完成后立即调用的。下面把之前一次调用所创建事件的 ID 传给了回调。

#### Java

```java
  @ReactMethod
   public void createCalendarEvent(String name, String location, Callback callBack) {
       Integer eventId = ...
       callBack.invoke(eventId);
   }
```

#### Kotlin

```kotlin
  @ReactMethod
  fun createCalendarEvent(name: String, location: String, callback: Callback) {
      val eventId = ...
      callback.invoke(eventId)
  }
```

之后就可以在 JavaScript 中这样访问该方法：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEvent(
    'Party',
    'My House',
    eventId => {
      console.log(`Created a new event with id ${eventId}`);
    },
  );
};
```

另一个需要注意的重要细节是，原生模块方法只能调用一个回调，且只能调用一次。这意味着你可以调用成功回调或失败回调，但不能两者都调用，而且每个回调最多只能被调用一次。不过，原生模块可以保存回调，稍后再调用它。

用回调处理错误有两种方式。第一种是遵循 Node 的惯例，把传给回调的第一个参数当作错误对象。

#### Java

```java
  @ReactMethod
   public void createCalendarEvent(String name, String location, Callback callBack) {
       Integer eventId = ...
       callBack.invoke(null, eventId);
   }
```

#### Kotlin

```kotlin
  @ReactMethod
  fun createCalendarEvent(name: String, location: String, callback: Callback) {
      val eventId = ...
      callback.invoke(null, eventId)
  }
```

然后在 JavaScript 中检查第一个参数，看看是否传入了错误：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEvent(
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

另一种做法是使用 onSuccess 和 onFailure 两个回调：

#### Java

```java
@ReactMethod
public void createCalendarEvent(String name, String location, Callback myFailureCallback, Callback mySuccessCallback) {
}
```

#### Kotlin

```kotlin
@ReactMethod
  fun createCalendarEvent(
      name: String,
      location: String,
      myFailureCallback: Callback,
      mySuccessCallback: Callback
  ) {}
```

然后在 JavaScript 中分别为错误和成功响应添加回调：

```tsx
const onPress = () => {
  CalendarModule.createCalendarEvent(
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

### Promise

原生模块还可以兑现 [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)，这能简化你的 JavaScript，尤其是在使用 ES2016 的 [async/await](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function) 语法时。当原生模块 Java/Kotlin 方法的最后一个参数是 Promise 时，其对应的 JS 方法会返回一个 JS Promise 对象。

把上面的代码重构为使用 promise 而不是回调，大致如下：

#### Java

```java
import com.facebook.react.bridge.Promise;

@ReactMethod
public void createCalendarEvent(String name, String location, Promise promise) {
    try {
        Integer eventId = ...
        promise.resolve(eventId);
    } catch(Exception e) {
        promise.reject("Create Event Error", e);
    }
}
```

#### Kotlin

```kotlin
import com.facebook.react.bridge.Promise

@ReactMethod
fun createCalendarEvent(name: String, location: String, promise: Promise) {
    try {
        val eventId = ...
        promise.resolve(eventId)
    } catch (e: Throwable) {
        promise.reject("Create Event Error", e)
    }
}
```

:::note
与回调类似，原生模块方法对 promise 只能是 reject 或 resolve（不能两者都做），并且最多做一次。这意味着你可以调用成功回调或失败回调，但不能两者都调用，而且每个回调最多只能被调用一次。不过，原生模块可以保存回调，稍后再调用它。
:::

该方法对应的 JavaScript 侧会返回一个 Promise。这意味着你可以在 async 函数中使用 `await` 关键字调用它，并等待其结果：

```tsx
const onSubmit = async () => {
  try {
    const eventId = await CalendarModule.createCalendarEvent(
      'Party',
      'My House',
    );
    console.log(`Created a new event with id ${eventId}`);
  } catch (e) {
    console.error(e);
  }
};
```

reject 方法接受以下参数的不同组合：

#### Java

```java
String code, String message, WritableMap userInfo, Throwable throwable
```

#### Kotlin

```kotlin
code: String, message: String, userInfo: WritableMap, throwable: Throwable
```

更多细节可以查看 `Promise.java` 接口，见[这里](https://github.com/react/react-native/blob/main/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/bridge/Promise.kt)。如果没有提供 `userInfo`，ReactNative 会把它设为 null。其余参数 React Native 会使用默认值。`message` 参数提供了错误调用栈顶部显示的错误 `message`。下面是 Java/Kotlin 中如下 reject 调用在 JavaScript 中显示的错误消息示例。

Java/Kotlin 的 reject 调用：

#### Java

```java
promise.reject("Create Event error", "Error parsing date", e);
```

#### Kotlin

```kotlin
promise.reject("Create Event error", "Error parsing date", e)
```

promise 被 reject 时 React Native 应用中的错误消息：

![React Native 应用中错误消息的截图。](https://reactnative.dev/docs/assets/native-modules-android-errorscreen.png)
  错误消息截图

### 向 JavaScript 发送事件

原生模块无需被直接调用，也可以向 JavaScript 发信号通知事件。例如，你可能想向 JavaScript 发出提醒：Android 原生日历应用中的一个日历事件即将发生。最简单的方法是使用 `RCTDeviceEventEmitter`，它可以像下面代码片段中那样从 `ReactContext` 获取。

#### Java

```java
...
import com.facebook.react.modules.core.DeviceEventManagerModule;
import com.facebook.react.bridge.WritableMap;
import com.facebook.react.bridge.Arguments;
...
private void sendEvent(ReactContext reactContext,
                      String eventName,
                      @Nullable WritableMap params) {
 reactContext
     .getJSModule(DeviceEventManagerModule.RCTDeviceEventEmitter.class)
     .emit(eventName, params);
}

private int listenerCount = 0;

@ReactMethod
public void addListener(String eventName) {
  if (listenerCount == 0) {
    // Set up any upstream listeners or background tasks as necessary
  }

  listenerCount += 1;
}

@ReactMethod
public void removeListeners(Integer count) {
  listenerCount -= count;
  if (listenerCount == 0) {
    // Remove upstream listeners, stop unnecessary background tasks
  }
}
...
WritableMap params = Arguments.createMap();
params.putString("eventProperty", "someValue");
...
sendEvent(reactContext, "EventReminder", params);
```

#### Kotlin

```kotlin
...
import com.facebook.react.bridge.WritableMap
import com.facebook.react.bridge.Arguments
import com.facebook.react.modules.core.DeviceEventManagerModule
...

private fun sendEvent(reactContext: ReactContext, eventName: String, params: WritableMap?) {
    reactContext
      .getJSModule(DeviceEventManagerModule.RCTDeviceEventEmitter::class.java)
      .emit(eventName, params)
}

private var listenerCount = 0

@ReactMethod
fun addListener(eventName: String) {
  if (listenerCount == 0) {
    // Set up any upstream listeners or background tasks as necessary
  }

  listenerCount += 1
}

@ReactMethod
fun removeListeners(count: Int) {
  listenerCount -= count
  if (listenerCount == 0) {
    // Remove upstream listeners, stop unnecessary background tasks
  }
}
...
val params = Arguments.createMap().apply {
    putString("eventProperty", "someValue")
}
...
sendEvent(reactContext, "EventReminder", params)
```

之后 JavaScript 模块就可以通过在 [NativeEventEmitter](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/EventEmitter/NativeEventEmitter.js) 类上调用 `addListener` 来注册接收事件。

```tsx
import {NativeEventEmitter, NativeModules} from 'react-native';
...
useEffect(() => {
    const eventEmitter = new NativeEventEmitter(NativeModules.ToastExample);
    let eventListener = eventEmitter.addListener('EventReminder', event => {
      console.log(event.eventProperty) // "someValue"
    });

    // Removes the listener once unmounted
    return () => {
      eventListener.remove();
    };
  }, []);
```

### 从 startActivityForResult 获取 Activity 结果

如果你想获取通过 `startActivityForResult` 启动的 activity 的结果，就需要监听 `onActivityResult`。为此，你必须继承 `BaseActivityEventListener` 或实现 `ActivityEventListener`。更推荐前者，因为它对 API 变化更有韧性。然后，你需要在模块的构造函数中注册该监听器，如下所示：

#### Java

```java
reactContext.addActivityEventListener(mActivityResultListener);
```

#### Kotlin

```kotlin
reactContext.addActivityEventListener(mActivityResultListener);
```

现在你可以通过实现下面的方法来监听 `onActivityResult`：

#### Java

```java
@Override
public void onActivityResult(
 final Activity activity,
 final int requestCode,
 final int resultCode,
 final Intent intent) {
 // Your logic here
}
```

#### Kotlin

```kotlin
override fun onActivityResult(
    activity: Activity?,
    requestCode: Int,
    resultCode: Int,
    intent: Intent?
) {
    // Your logic here
}
```

下面实现一个基础的图片选择器来演示这一点。该图片选择器会向 JavaScript 暴露 `pickImage` 方法，调用后返回图片路径。

#### Java

```kotlin
public class ImagePickerModule extends ReactContextBaseJavaModule {

  private static final int IMAGE_PICKER_REQUEST = 1;
  private static final String E_ACTIVITY_DOES_NOT_EXIST = "E_ACTIVITY_DOES_NOT_EXIST";
  private static final String E_PICKER_CANCELLED = "E_PICKER_CANCELLED";
  private static final String E_FAILED_TO_SHOW_PICKER = "E_FAILED_TO_SHOW_PICKER";
  private static final String E_NO_IMAGE_DATA_FOUND = "E_NO_IMAGE_DATA_FOUND";

  private Promise mPickerPromise;

  private final ActivityEventListener mActivityEventListener = new BaseActivityEventListener() {

    @Override
    public void onActivityResult(Activity activity, int requestCode, int resultCode, Intent intent) {
      if (requestCode == IMAGE_PICKER_REQUEST) {
        if (mPickerPromise != null) {
          if (resultCode == Activity.RESULT_CANCELED) {
            mPickerPromise.reject(E_PICKER_CANCELLED, "Image picker was cancelled");
          } else if (resultCode == Activity.RESULT_OK) {
            Uri uri = intent.getData();

            if (uri == null) {
              mPickerPromise.reject(E_NO_IMAGE_DATA_FOUND, "No image data found");
            } else {
              mPickerPromise.resolve(uri.toString());
            }
          }

          mPickerPromise = null;
        }
      }
    }
  };

  ImagePickerModule(ReactApplicationContext reactContext) {
    super(reactContext);

    // Add the listener for `onActivityResult`
    reactContext.addActivityEventListener(mActivityEventListener);
  }

  @Override
  public String getName() {
    return "ImagePickerModule";
  }

  @ReactMethod
  public void pickImage(final Promise promise) {
    Activity currentActivity = getCurrentActivity();

    if (currentActivity == null) {
      promise.reject(E_ACTIVITY_DOES_NOT_EXIST, "Activity doesn't exist");
      return;
    }

    // Store the promise to resolve/reject when picker returns data
    mPickerPromise = promise;

    try {
      final Intent galleryIntent = new Intent(Intent.ACTION_PICK);

      galleryIntent.setType("image/*");

      final Intent chooserIntent = Intent.createChooser(galleryIntent, "Pick an image");

      currentActivity.startActivityForResult(chooserIntent, IMAGE_PICKER_REQUEST);
    } catch (Exception e) {
      mPickerPromise.reject(E_FAILED_TO_SHOW_PICKER, e);
      mPickerPromise = null;
    }
  }
}
```

#### Kotlin

```kotlin
class ImagePickerModule(reactContext: ReactApplicationContext) :
    ReactContextBaseJavaModule(reactContext) {

    private var pickerPromise: Promise? = null

    private val activityEventListener =
        object : BaseActivityEventListener() {
            override fun onActivityResult(
                activity: Activity?,
                requestCode: Int,
                resultCode: Int,
                intent: Intent?
            ) {
                if (requestCode == IMAGE_PICKER_REQUEST) {
                    pickerPromise?.let { promise ->
                        when (resultCode) {
                            Activity.RESULT_CANCELED ->
                                promise.reject(E_PICKER_CANCELLED, "Image picker was cancelled")
                            Activity.RESULT_OK -> {
                                val uri = intent?.data

                                uri?.let { promise.resolve(uri.toString())}
                                    ?: promise.reject(E_NO_IMAGE_DATA_FOUND, "No image data found")
                            }
                        }

                        pickerPromise = null
                    }
                }
            }
        }

    init {
        reactContext.addActivityEventListener(activityEventListener)
    }

    override fun getName() = "ImagePickerModule"

    @ReactMethod
    fun pickImage(promise: Promise) {
        val activity = currentActivity

        if (activity == null) {
            promise.reject(E_ACTIVITY_DOES_NOT_EXIST, "Activity doesn't exist")
            return
        }

        pickerPromise = promise

        try {
            val galleryIntent = Intent(Intent.ACTION_PICK).apply { type = "image\/*" }

            val chooserIntent = Intent.createChooser(galleryIntent, "Pick an image")

            activity.startActivityForResult(chooserIntent, IMAGE_PICKER_REQUEST)
        } catch (t: Throwable) {
            pickerPromise?.reject(E_FAILED_TO_SHOW_PICKER, t)
            pickerPromise = null
        }
    }

    companion object {
        const val IMAGE_PICKER_REQUEST = 1
        const val E_ACTIVITY_DOES_NOT_EXIST = "E_ACTIVITY_DOES_NOT_EXIST"
        const val E_PICKER_CANCELLED = "E_PICKER_CANCELLED"
        const val E_FAILED_TO_SHOW_PICKER = "E_FAILED_TO_SHOW_PICKER"
        const val E_NO_IMAGE_DATA_FOUND = "E_NO_IMAGE_DATA_FOUND"
    }
}
```

### 监听生命周期事件

监听 activity 的生命周期事件（例如 `onResume`、`onPause` 等）与实现 `ActivityEventListener` 的方式非常相似。模块必须实现 `LifecycleEventListener`。然后，你需要在模块的构造函数中注册监听器，如下所示：

#### Java

```java
reactContext.addLifecycleEventListener(this);
```

#### Kotlin

```kotlin
reactContext.addLifecycleEventListener(this)
```

现在你可以通过实现下面的方法来监听 activity 的生命周期事件：

#### Java

```java
@Override
public void onHostResume() {
   // Activity `onResume`
}
@Override
public void onHostPause() {
   // Activity `onPause`
}
@Override
public void onHostDestroy() {
   // Activity `onDestroy`
}
```

#### Kotlin

```kotlin
override fun onHostResume() {
    // Activity `onResume`
}

override fun onHostPause() {
    // Activity `onPause`
}

override fun onHostDestroy() {
    // Activity `onDestroy`
}
```

### 线程

到目前为止，在 Android 上，所有原生模块的异步方法都在同一个线程上执行。原生模块不应对自己在哪个线程上被调用做任何假设，因为当前的分配方式将来可能会改变。如果需要阻塞式调用，应把繁重的工作派发到内部管理的 worker 线程，并从那里分发回调。
