---
source_url: https://reactnative.dev/docs/the-new-architecture/custom-cxx-types
source_hash: sha256:04516080f7243525fa3f12d9c864fa71c45e5736e8e39eed8707797728372950
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 进阶：自定义 C++ 类型

:::note
本指南假设你已熟悉 [**纯 C++ Turbo 原生模块**](./pure-cxx-modules.md)指南。本指南是在那份指南基础上的进一步深入。
:::

C++ Turbo 原生模块为大多数 `std::` 标准类型提供[桥接功能](https://github.com/react/react-native/tree/main/packages/react-native/ReactCommon/react/bridging)。你可以在模块中使用其中大多数类型，无需任何额外代码。

如果你想在应用或库中为新类型和自定义类型添加支持，就需要提供必要的 `bridging` 头文件。

## 添加一个新的自定义类型：Int64

C++ Turbo 原生模块目前还不支持 `int64_t` 数字 —— 因为 JavaScript 不支持大于 2^53 的数字。要表示大于 2^53 的数字，我们可以在 JS 中使用 `string` 类型，并在 C++ 中自动把它转换为 `int64_t`。

### 1. 创建桥接头文件

支持新自定义类型的第一步是定义桥接头文件，由它负责把该类型**从** JS 表示转换为 C++ 表示，以及从 C++ 表示**转换到** JS 表示。

1. 在 `shared` 文件夹中新增一个名为 `Int64.h` 的文件
2. 把以下代码添加到该文件：

```cpp title="Int64.h"
#pragma once

#include <react/bridging/Bridging.h>

namespace facebook::react {

template <>
struct Bridging<int64_t> {
  // Converts from the JS representation to the C++ representation
  static int64_t fromJs(jsi::Runtime &rt, const jsi::String &value) {
    try {
      size_t pos;
      auto str = value.utf8(rt);
      auto num = std::stoll(str, &pos);
      if (pos != str.size()) {
        throw std::invalid_argument("Invalid number"); // don't support alphanumeric strings
      }
      return num;
    } catch (const std::logic_error &e) {
      throw jsi::JSError(rt, e.what());
    }
  }

  // Converts from the C++ representation to the JS representation
  static jsi::String toJs(jsi::Runtime &rt, int64_t value) {
    return bridging::toJs(rt, std::to_string(value));
  }
};

}
```

自定义桥接头文件的关键组成部分是：

- 为你的自定义类型显式特化 `Bridging` 结构体。在这个例子中，模板指定的是 `int64_t` 类型。
- 一个 `fromJs` 函数，用于从 JS 表示转换为 C++ 表示
- 一个 `toJs` 函数，用于从 C++ 表示转换为 JS 表示

:::note
在 iOS 上，记得把 `Int64.h` 文件添加到 Xcode 项目中。
:::

### 2. 修改 JS 规格

现在，我们可以修改 JS 规格，添加一个使用新类型的方法。和往常一样，我们的规格可以用 Flow 或 TypeScript。

1. 打开 `specs/NativeSampleTurbomodule`
2. 按如下方式修改规格：

#### TypeScript

```diff title="NativeSampleModule.ts"
import {TurboModule, TurboModuleRegistry} from 'react-native';

export interface Spec extends TurboModule {
  readonly reverseString: (input: string) => string;
+  readonly cubicRoot: (input: string) => number;
}

export default TurboModuleRegistry.getEnforcing<Spec>(
  'NativeSampleModule',
);
```

#### Flow

```diff title="NativeSampleModule.js"
// @flow
import type {TurboModule} from 'react-native';
import { TurboModuleRegistry } from "react-native";

export interface Spec extends TurboModule {
  +reverseString: (input: string) => string;
+  +cubicRoot: (input: string) => number;
}

export default (TurboModuleRegistry.getEnforcing<Spec>(
  "NativeSampleModule"
): Spec);
```

在这些文件中，我们定义了需要在 C++ 中实现的函数。

### 3. 实现原生代码

现在，我们需要实现 JS 规格中声明的函数。

1. 打开 `specs/NativeSampleModule.h` 文件并应用以下改动：

```diff title="NativeSampleModule.h"
#pragma once

#include <AppSpecsJSI.h>
#include <memory>
#include <string>

+ #include "Int64.h"

namespace facebook::react {

class NativeSampleModule : public NativeSampleModuleCxxSpec<NativeSampleModule> {
public:
  NativeSampleModule(std::shared_ptr<CallInvoker> jsInvoker);

  std::string reverseString(jsi::Runtime& rt, std::string input);
+ int32_t cubicRoot(jsi::Runtime& rt, int64_t input);
};

} // namespace facebook::react

```

2. 打开 `specs/NativeSampleModule.cpp` 文件，实现新函数：

```diff title="NativeSampleModule.cpp"
#include "NativeSampleModule.h"
+ #include <cmath>

namespace facebook::react {

NativeSampleModule::NativeSampleModule(std::shared_ptr<CallInvoker> jsInvoker)
    : NativeSampleModuleCxxSpec(std::move(jsInvoker)) {}

std::string NativeSampleModule::reverseString(jsi::Runtime& rt, std::string input) {
  return std::string(input.rbegin(), input.rend());
}

+int32_t NativeSampleModule::cubicRoot(jsi::Runtime& rt, int64_t input) {
+    return std::cbrt(input);
+}

} // namespace facebook::react
```

该实现导入了 `<cmath>` C++ 库来执行数学运算，然后用 `<cmath>` 模块中的 `cbrt` 基本函数实现了 `cubicRoot` 函数。

### 4. 在应用中测试你的代码

现在，我们可以在应用中测试代码了。

首先，我们需要更新 `App.tsx` 文件，使用 TurboModule 中的新方法。然后，我们就可以在 Android 和 iOS 上构建应用了。

1. 打开 `App.tsx` 代码并应用以下改动：

```diff title="App.tsx"
// ...
+ const [cubicSource, setCubicSource] = useState('')
+ const [cubicRoot, setCubicRoot] = useState(0)
  return (
    <SafeAreaView style={styles.container}>
      <View>
        <Text style={styles.title}>
          Welcome to C++ Turbo Native Module Example
        </Text>
        <Text>Write down here the text you want to revert</Text>
        <TextInput
          style={styles.textInput}
          placeholder="Write your text here"
          onChangeText={setValue}
          value={value}
        />
        <Button title="Reverse" onPress={onPress} />
        <Text>Reversed text: {reversedValue}</Text>
+        <Text>For which number do you want to compute the Cubic Root?</Text>
+        <TextInput
+          style={styles.textInput}
+          placeholder="Write your text here"
+          onChangeText={setCubicSource}
+          value={cubicSource}
+        />
+        <Button title="Get Cubic Root" onPress={() => setCubicRoot(SampleTurboModule.cubicRoot(cubicSource))} />
+        <Text>The cubic root is: {cubicRoot}</Text>
      </View>
    </SafeAreaView>
  );
}
//...
```

2. 要在 Android 上测试应用，请在项目根目录运行 `yarn android`。
3. 要在 iOS 上测试应用，请在项目根目录运行 `yarn ios`。

## 添加一个新的结构化自定义类型：Address

上面的做法可以推广到任何类型的类型。对于结构化类型，React Native 提供了一些辅助函数，使它们从 JS 桥接到 C++ 以及反向桥接更加容易。

假设我们想桥接一个自定义的 `Address` 类型，它具有以下属性：

```ts
interface Address {
  street: string;
  num: number;
  isInUS: boolean;
}
```

### 1. 在规格中定义该类型

第一步，让我们在 JS 规格中定义这个新的自定义类型，以便 Codegen 能生成所有配套代码。这样一来，我们就不必手写这些代码。

1. 打开 `specs/NativeSampleModule` 文件并添加以下改动。

#### TypeScript

```diff title="NativeSampleModule (Add Address type and validateAddress function)"
import {TurboModule, TurboModuleRegistry} from 'react-native';

+export type Address = {
+  street: string,
+  num: number,
+  isInUS: boolean,
+};

export interface Spec extends TurboModule {
  readonly reverseString: (input: string) => string;
+ readonly validateAddress: (input: Address) => boolean;
}

export default TurboModuleRegistry.getEnforcing<Spec>(
  'NativeSampleModule',
);
```

#### Flow

```diff title="NativeSampleModule (Add Address type and validateAddress function)"

// @flow
import type {TurboModule} from 'react-native';
import { TurboModuleRegistry } from "react-native";

+export type Address = {
+  street: string,
+  num: number,
+  isInUS: boolean,
+};


export interface Spec extends TurboModule {
  +reverseString: (input: string) => string;
+ +validateAddress: (input: Address) => boolean;
}

export default (TurboModuleRegistry.getEnforcing<Spec>(
  "NativeSampleModule"
): Spec);
```

这段代码定义了新的 `Address` 类型，并为 Turbo 原生模块定义了新的 `validateAddress` 函数。注意 `validateFunction` 需要一个 `Address` 对象作为参数。

也可以有返回自定义类型的函数。

### 2. 定义桥接代码

根据规格中定义的 `Address` 类型，Codegen 会生成两个辅助类型：`NativeSampleModuleAddress` 和 `NativeSampleModuleAddressBridging`。

第一个类型是 `Address` 的定义。第二个类型包含把该自定义类型从 JS 桥接到 C++ 以及反向桥接所需的全部基础设施。我们需要额外做的唯一一步，是定义扩展自 `NativeSampleModuleAddressBridging` 类型的 `Bridging` 结构体。

1. 打开 `shared/NativeSampleModule.h` 文件
2. 在该文件中添加以下代码：

```diff title="NativeSampleModule.h (Bridging the Address type)"
#include "Int64.h"
#include <memory>
#include <string>

namespace facebook::react {
+  using Address = NativeSampleModuleAddress<std::string, int32_t, bool>;

+  template <>
+  struct Bridging<Address>
+      : NativeSampleModuleAddressBridging<Address> {};
  // ...
}
```

这段代码为泛型类型 `NativeSampleModuleAddress` 定义了一个 `Address` 类型别名。**泛型参数的顺序很重要**：第一个模板参数对应结构体的第一个数据类型，第二个对应第二个，以此类推。

接着，代码通过扩展 Codegen 生成的 `NativeSampleModuleAddressBridging`，为新的 `Address` 类型添加了 `Bridging` 特化。

:::note
生成这些类型时遵循这样一个约定：

- 名称的第一部分始终是模块的类型。在本例中是 `NativeSampleModule`。
- 名称的第二部分始终是规格中定义的 JS 类型名称。在本例中是 `Address`。
  :::

### 3. 实现原生代码

现在，我们需要在 C++ 中实现 `validateAddress` 函数。首先，我们需要把函数声明添加到 `.h` 文件中，然后在 `.cpp` 文件中实现它。

1. 打开 `shared/NativeSampleModule.h` 文件并添加函数定义

```diff title="NativeSampleModule.h (validateAddress function prototype)"
  std::string reverseString(jsi::Runtime& rt, std::string input);

+  bool validateAddress(jsi::Runtime &rt, jsi::Object input);
};

} // namespace facebook::react
```

2. 打开 `shared/NativeSampleModule.cpp` 文件并添加函数实现

```cpp title="NativeSampleModule.cpp (validateAddress implementation)"
bool NativeSampleModule::validateAddress(jsi::Runtime &rt, jsi::Object input) {
  std::string street = input.getProperty(rt, "street").asString(rt).utf8(rt);
  int32_t number = input.getProperty(rt, "num").asNumber();

  return !street.empty() && number > 0;
}
```

在实现中，表示 `Address` 的对象是一个 `jsi::Object`。要从中提取值，我们需要使用 `JSI` 提供的访问器：

- `getProperty()` 按名称从对象中取出属性。
- `asString()` 把该属性转换为 `jsi::String`。
- `utf8()` 把 `jsi::String` 转换为 `std::string`。
- `asNumber()` 把该属性转换为 `double`。

手动解析完对象后，我们就可以实现需要的逻辑。

:::note
如果你想进一步了解 `JSI` 及其工作原理，可以看看 App.JS 2024 上的这个[精彩演讲](https://youtu.be/oLmGInjKU2U?feature=shared)
:::

### 4. 在应用中测试代码

要在应用中测试代码，我们必须修改 `App.tsx` 文件。

1. 打开 `App.tsx` 文件。删除 `App()` 函数的内容。
2. 用以下代码替换 `App()` 函数的函数体：

```tsx title="App.tsx (App function body replacement)"
const [street, setStreet] = useState('');
const [num, setNum] = useState('');
const [isValidAddress, setIsValidAddress] = useState<
  boolean | null
>(null);

const onPress = () => {
  let houseNum = parseInt(num, 10);
  if (isNaN(houseNum)) {
    houseNum = -1;
  }
  const address = {
    street,
    num: houseNum,
    isInUS: false,
  };
  const result = SampleTurboModule.validateAddress(address);
  setIsValidAddress(result);
};

return (
  <SafeAreaView style={styles.container}>
    <View>
      <Text style={styles.title}>
        Welcome to C Turbo Native Module Example
      </Text>
      <Text>Address:</Text>
      <TextInput
        style={styles.textInput}
        placeholder="Write your address here"
        onChangeText={setStreet}
        value={street}
      />
      <Text>Number:</Text>
      <TextInput
        style={styles.textInput}
        placeholder="Write your address here"
        onChangeText={setNum}
        value={num}
      />
      <Button title="Validate" onPress={onPress} />
      {isValidAddress != null && (
        <Text>
          Your address is {isValidAddress ? 'valid' : 'not valid'}
        </Text>
      )}
    </View>
  </SafeAreaView>
);
```

恭喜！🎉

你完成了把第一批类型从 JS 桥接到 C++。
