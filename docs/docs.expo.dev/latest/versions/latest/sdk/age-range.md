---
source_url: https://docs.expo.dev/versions/latest/sdk/age-range
source_hash: sha256:f27a10b2625f9e5a697d3b619e064da8e7b62d65ca43eb1868e7c03a69b8c02b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo AgeRange

一个库，在 Android 上通过 Play Age Signals API、在 iOS 上通过 Declared Age Range framework 提供访问年龄范围信息的能力。

Android, iOS, Included in Expo Go

`expo-age-range` 提供对用户年龄范围信息的访问。它在 Android 上使用 Google 的 [Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api)，在 iOS 上使用 Apple 的 [Declared Age Range framework](https://developer.apple.com/documentation/declaredagerange/)。

这个库让你可以向应用用户请求年龄范围信息，帮助你遵守适宜年龄内容的法规（例如[美国德克萨斯州](https://developer.apple.com/news/?id=btkirlj8)的相关规定），并在应用中提供适合其年龄的体验。

> **Google 和 Apple 提供的底层原生 API 仍在积极开发中。虽然本库是稳定的，但为了适配这些变化，可能需要引入较多数量的破坏性变更。**

### 限制

我们建议在真实设备上测试该功能，因为模拟器的运行时可能无法按预期工作。

## 安装

```sh
# npm
npx expo install expo-age-range

# yarn
yarn expo install expo-age-range

# pnpm
pnpm expo install expo-age-range

# bun
bun expo install expo-age-range
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

### 配置 iOS 工程

要在 iOS 上使用年龄范围 API，你需要用 Xcode 26.0 或更高版本构建项目，但我们建议使用最新的 Xcode 构建，以便能够访问最新的 API。

需要 `com.apple.developer.declared-age-range` 这一 entitlement。将它添加到你的[应用配置](../config/app.md)文件中：

```json app.json
{
  "expo": {
    "ios": {
      "entitlements": {
        "com.apple.developer.declared-age-range": true
      }
    }
  }
}
```

#### 你是否在现有 React Native 应用中使用该库？

对于现有 React Native 项目，将 entitlement 添加到项目的 **ios/[app]/[app].entitlements** 文件中：

```xml
<key>com.apple.developer.declared-age-range</key>
<true/>
```

## 用法

在 Android 上，Play Age Signals 只在用户同意共享时才会报告年龄范围。请先调用 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync)，并且只在它解析为 `'SHARED'` 时继续。在 iOS 上，同意提示是 `requestAgeRangeAsync` 的一部分，因此该调用会解析为 `null`，下面的示例会继续执行。

```tsx Age Range usage
import * as AgeRange from 'expo-age-range';
import { useState } from 'react';
import { StyleSheet, Text, View, Button } from 'react-native';

export default function App() {
  const [result, setResult] = useState<AgeRange.AgeRangeResponse | { error: string } | null>(null);

  const requestAgeRange = async () => {
    try {
      // On Android, ask the user to share their age signals first. Resolves with null on iOS.
      const status = await AgeRange.requestAgeSignalsAccessAsync();
      if (status !== null && status !== 'SHARED') {
        setResult({ error: `Age signals are not shared: ${status}` });
        return;
      }

      const ageRange = await AgeRange.requestAgeRangeAsync({
        threshold1: 10,
        threshold2: 13,
        threshold3: 18,
      });
      setResult(ageRange);
    } catch (error) {
      setResult({ error: error instanceof Error ? error.message : String(error) });
    }
  };

  return (
    <View style={styles.container}>
      <Button title="Request age range" onPress={requestAgeRange} />
      {result && (
        <Text style={styles.result}>
          {'error' in result ? `Error: ${result.error}` : `Lower age bound: ${result.lowerBound}`}
        </Text>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    padding: 20,
  },
  result: {
    marginTop: 20,
    fontSize: 16,
  },
});
```

## 在 Android 上测试年龄信号

Google Play 只会向它已启用的账号报告年龄信号，所以你的测试账号可能没有你需要的年龄范围。此时可以通过 Google Play 的 [`FakeAgeSignalsManager`](https://developer.android.com/google/play/age-signals/test-age-signals-api) 使用 [`setFakeAgeSignals`](./age-range.md#agerangesetfakeagesignalsfake) 来伪造。

只有可调试构建才能伪造信号，因为伪造的信号会让应用中的任何代码绕过你的年龄门槛。在不可调试的构建中传入除 `null` 以外的任何值都会抛出 `ERR_AGE_RANGE_FAKE_SIGNALS_NOT_DEBUGGABLE`。

你的请求本身不变，变的只是它们报告的内容：

```ts
// Report a supervised 13 to 15 year old with a change waiting for approval.
AgeRange.setFakeAgeSignals({
  ageSignalsStatus: 'SHARED',
  lowerBound: 13,
  upperBound: 15,
  ageRangeSource: 'TIER_B',
  significantChangeStatus: 'PENDING',
});

const status = await AgeRange.requestAgeSignalsAccessAsync();
const { lowerBound } = await AgeRange.requestAgeRangeAsync({ threshold1: 18 });

// Report the real signals again.
AgeRange.setFakeAgeSignals(null);
```

要伪造失败，请传入[错误码](https://developer.android.com/google/play/age-signals/handle-errors)而不是信号：

```ts
AgeRange.setFakeAgeSignals({ errorCode: -4 });
```

## 其他资源

-   [Play Age Signals API](https://developer.android.com/google/play/age-signals/use-age-signals-api)：Android 上关于年龄信号的文档
-   [Declared Age Range framework](https://developer.apple.com/documentation/declaredagerange/)：iOS 上关于声明年龄范围的文档

## API

```ts
import * as AgeRange from 'expo-age-range';
```

## 方法

### `AgeRange.getRequiredRegulatoryFeaturesAsync()`

支持的平台：iOS 26.4+。

返回操作系统报告的对当前用户适用的监管特性集合。

可用它来发现哪些年龄保障义务适用。

在低于 26.4 的 iOS 以及 Android 和 web 上解析为 `null` —— 请把 `null` 视为“未知”，而不是“不需要任何特性”。

返回：`Promise<AgeRangeRegulatoryFeature[] | null>`

### `AgeRange.isEligibleForAgeFeaturesAsync()`

支持的平台：iOS 26.2+。

询问操作系统年龄保障法规是否适用于当前用户。Apple 用这种方式来表示账号所在地区受某部法律（例如犹他州或路易斯安那州的年龄保障要求）管辖，这样应用就可以避免在不适用这些规则的司法辖区中对用户设门槛。

-   仅在 Apple 确认法规适用时解析为 `true`。
-   当操作系统确认法规不适用时解析为 `false`。
-   在低于 26.2 的 iOS 以及 Android 和 web 上解析为 `null`。请把 `null` 视为“未知”，而不是确定的 `false`。
-   请求失败时被拒绝 —— 更多信息见 [AgeRangeService.Error](https://developer.apple.com/documentation/declaredagerange/agerangeservice/error)。请把拒绝视为“未知”，然后回退到 [`requestAgeRangeAsync`](./age-range.md#agerangerequestagerangeasyncoptions) 或你自己的门槛逻辑。

推荐做法：先调用它，只有在结果不为 `false` 时才向用户询问其年龄范围。当结果为 `false` 时，用户位于不受监管的司法辖区，你可以直接跳过年龄门槛。

返回：`Promise<boolean | null>`

示例

```ts
try {
  const eligible = await isEligibleForAgeFeaturesAsync();
  if (eligible === false) {
    // Regulation does not apply — no age gate needed.
    return;
  }
} catch {
  // Treat errors as "unknown" and fall through to the prompt below or your own gating logic.
}

const ageRange = await requestAgeRangeAsync({ threshold1: 18 });
```

### `AgeRange.requestAgeRangeAsync(options)`

支持的平台：Android、iOS 26.0+。

| Parameter | Type |
| --- | --- |
| `options` | [AgeRangeRequest](./age-range.md#agerangerequest) |

  

提示用户与应用共享其年龄范围。操作系统可能会缓存响应以供后续请求使用。

返回：`Promise<AgeRangeResponse>`

一个 promise，会解析为用户年龄范围响应，或以错误形式被拒绝。用户需要在设备上登录才能获得有效响应。在不受支持的情况下（低于 iOS 26 以及 web），该调用返回 `lowerBound: 18`，等同于成年用户的响应。

在 Android 上，请先调用 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync)，并且只在它解析为 `'SHARED'` 时调用此函数。否则 Play Age Signals 会把每个字段都报告为 `null`。

### `AgeRange.requestAgeSignalsAccessAsync()`

支持的平台：Android。

请求用户同意共享其年龄信号，会显示 Play Age Signals 的应用内年龄共享同意界面。Play Age Signals 要求在 [`requestAgeRangeAsync`](./age-range.md#agerangerequestagerangeasyncoptions) 之前先执行这一步：只有状态为 `'SHARED'` 时才会报告年龄信号。

-   当用户同意共享其年龄信号时解析为 `'SHARED'`。只有此时 `requestAgeRangeAsync` 才会报告年龄范围。
-   当用户不同意时解析为 `'NOT_SHARED'`。在用户同意之前，`requestAgeRangeAsync` 会把每个字段都报告为 `null`。
-   当用户年龄未知、且所在地区强制要求年龄验证时解析为 `'VERIFICATION_REQUIRED'`。请让用户前往 Play 商店解决其状态问题。
-   当 Play Age Signals 没有报告状态时，以及在 iOS 和 web 上，解析为 `null`。在 iOS 上同意提示本身就是 `requestAgeRangeAsync` 的一部分，因此没有单独的调用。
-   请求失败时被拒绝。

返回：`Promise<AgeSignalsStatus | null>`

### `AgeRange.setFakeAgeSignals(fake)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `fake` | [FakeAgeSignals](./age-range.md#fakeagesignals) \| null | 要报告的信号或错误，或者用 `null` 表示报告真实信号。 |

  

使用 Play Age Signals 的 [`FakeAgeSignalsManager`](https://developer.android.com/google/play/age-signals/test-age-signals-api) 伪造 [`requestAgeRangeAsync`](./age-range.md#agerangerequestagerangeasyncoptions) 和 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync) 所报告的年龄信号。传入 `null` 可恢复为真实信号。

只有可调试构建才能伪造信号。在不可调试的构建中传入除 `null` 以外的任何值都会抛出异常。

返回：`void`

示例

```ts
// A supervised 13 to 15 year old with a change waiting for approval.
setFakeAgeSignals({
  ageSignalsStatus: 'SHARED',
  lowerBound: 13,
  upperBound: 15,
  ageRangeSource: 'TIER_B',
  significantChangeStatus: 'PENDING',
});
```

### `AgeRange.showSignificantUpdateAcknowledgmentAsync(updateDescription)`

支持的平台：iOS 26.4+。

| Parameter | Type | Description |
| --- | --- | --- |
| `updateDescription` | `string` | 要向用户展示的重大更新的说明。 |

  

显示一个由系统提供的界面，让用户确认应用的某项重大更新。

仅在 iOS 26.4+ 上可用，它会展示一个更新确认对话框，并在用户确认后解析，或以错误形式被拒绝。在不支持的平台上，它会立即解析而不显示任何界面。

请先调用 [`getRequiredRegulatoryFeaturesAsync`](./age-range.md#agerangegetrequiredregulatoryfeaturesasync) 判断用户是否确实需要确认某项重大变更 —— 只在返回的特性包含 `'significantAppChangeRequiresAdultNotification'` 时才调用此函数。这样可以避免向不受该法规约束的用户弹出提示。

返回：`Promise<void>`

## 类型

### `AgeRangeRegulatoryFeature`

支持的平台：iOS 26.4+。

字面量类型：`string`

你的应用可能需要为当前用户支持的某一项监管特性。

对应 [`AgeRangeService.RegulatoryFeature`](https://developer.apple.com/documentation/declaredagerange/agerangeservice/regulatoryfeature)。

可接受的值为：`'declaredAgeRangeRequired'` | `'significantAppChangeRequiresAdultNotification'` | `'significantAppChangeRequiresParentalConsent'`

### `AgeRangeRequest`

支持的平台：iOS。

向用户请求年龄范围信息的选项。

| Property | Type | Description |
| --- | --- | --- |
| threshold1 | `number` | 应用要求的最低年龄。 |
| threshold2(optional) | `number` | 你的应用可选的额外最低年龄。 |
| threshold3(optional) | `number` | 你的应用可选的额外最低年龄。 |

### `AgeRangeResponse`

支持的平台：Android、iOS。

包含用户年龄范围信息的响应。

包含年龄边界以及与平台相关的元数据。

| Property | Type | Description |
| --- | --- | --- |
| activeParentalControls(optional) | `string[]` | 支持的平台：iOS。作为年龄范围声明的一部分共享的已启用家长控制列表。 |
| ageRangeDeclaration(optional) | `'selfDeclared' \| 'guardianDeclared' \| 'confirmed' \| null` | 支持的平台：iOS。表示年龄范围是如何声明的：`'selfDeclared'` —— 由用户本人声明。`'guardianDeclared'` —— 由他人（家长、监护人或家庭共享组中的家庭组织者）声明。`'confirmed'` —— 由系统确认（例如通过政府身份证件或支付方式验证）。仅在 iOS 26.2+ 上报告。Android 的对应字段见 `ageRangeSource`。 |
| ageRangeSource(optional) | `'TIER_A' \| 'TIER_B' \| 'TIER_C' \| 'TIER_D' \| null` | 支持的平台：Android。Play Age Signals 判定用户年龄范围所用的方法：`'TIER_A'` —— 用户自行声明了年龄。`'TIER_B'` —— 家长或监护人管理该用户的年龄。`'TIER_C'` —— 通过信用卡、电子邮件地址、自拍评估、政府身份证件或税号来评估年龄。`'TIER_D'` —— 通过政府身份证件与自拍评估的组合，或数字身份证件来核实年龄。当 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync) 报告的共享状态为 `'NOT_SHARED'` 或 `'VERIFICATION_REQUIRED'` 时为 `null`。 |
| installId(optional) | `string \| null` | 支持的平台：Android。Google Play 为受监管用户安装分配的 ID，用于通知你应用审批被撤销。 |
| lowerBound | `number \| null` | 此人的年龄范围下限。 |
| mostRecentApprovalDate(optional) | `number \| null` | 已废弃：请改用 significantChangeApprovalDate —— 它报告相同的值。该字段将在未来版本中移除。支持的平台：Android。最近一次获批的重大变更的生效日期（时间戳）。 |
| significantChangeApprovalDate(optional) | `number \| null` | 支持的平台：Android。最近一次获批的重大变更的生效日期（时间戳）。当你的应用没有记录任何变更时为 `null`。 |
| significantChangeStatus(optional) | `'APPROVED' \| 'PENDING' \| 'DECLINED' \| null` | 支持的平台：Android。监护人是否已批准你的应用所记录的重大变更：`'APPROVED'` —— 最近一次重大变更以及所有更早的变更都已获批准。`'PENDING'` —— 一项或多项重大变更正在等待批准。`'DECLINED'` —— 一项或多项重大变更的批准被拒绝。对于不受监管的账号，以及尚无任何重大变更的受监管账号，为 `null`。 |
| upperBound | `number \| null` | 此人的年龄范围上限。 |

### `AgeSignalsStatus`

支持的平台：Android。

字面量类型：`string`

年龄信号的共享状态，由 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync) 返回。

可接受的值为：`'SHARED'` | `'NOT_SHARED'` | `'VERIFICATION_REQUIRED'`

### `FakeAgeSignals`

支持的平台：Android。

供 [`setFakeAgeSignals`](./age-range.md#agerangesetfakeagesignalsfake) 使用的伪造年龄信号：要么是响应，要么是错误，绝不会同时是两者。

响应中的字段与 [`AgeRangeResponse`](./age-range.md#agerangeresponse) 一致，另外还有用于 [`requestAgeSignalsAccessAsync`](./age-range.md#agerangerequestagesignalsaccessasync) 的 `ageSignalsStatus`。被省略的字段会报告为 `null`。

类型：`object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| ageRangeSource(optional) | `'TIER_A' \| 'TIER_B' \| 'TIER_C' \| 'TIER_D' \| null` | - |
| ageSignalsStatus(optional) | [AgeSignalsStatus](./age-range.md#agesignalsstatus) \| null | - |
| errorCode(optional) | `never` | - |
| installId(optional) | `string \| null` | - |
| lowerBound(optional) | `number \| null` | - |
| significantChangeApprovalDate(optional) | `number \| null` | - |
| significantChangeStatus(optional) | `'APPROVED' \| 'PENDING' \| 'DECLINED' \| null` | - |
| upperBound(optional) | `number \| null` | - |

或者 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| ageRangeSource(optional) | `never` | - |
| ageSignalsStatus(optional) | `never` | - |
| errorCode | `number` | 要让两个请求都失败的 [Google Play Age Signals 错误码](https://developer.android.com/google/play/age-signals/handle-errors)。 |
| installId(optional) | `never` | - |
| lowerBound(optional) | `never` | - |
| significantChangeApprovalDate(optional) | `never` | - |
| significantChangeStatus(optional) | `never` | - |
| upperBound(optional) | `never` | - |

## 错误码

可在原生模块抛出的任何错误的 `code` 属性中获取。Android 专有的错误码请参见 [Use Play Age Signals API 文档](https://developer.android.com/google/play/age-signals/handle-errors)中的“Error code reference”。

| Code | Platform | Description |
| --- | --- | --- |
| `ERR_AGE_RANGE_USER_DECLINED` | iOS | 用户拒绝共享其年龄范围。 |
| `ERR_AGE_RANGE_NOT_AVAILABLE` | iOS | 年龄范围不可用。最可能的原因是用户未在设备上登录其 Apple 账号。 |
| `ERR_AGE_RANGE_INVALID_REQUEST` | iOS | 提供的参数无效。年龄范围之间至少需要相隔 2 岁。 |
| `ERR_AGE_RANGE_TASK_CANCELLED` | Android | 用户关闭了 Play Age Signals 的年龄共享同意界面。 |
| `ERR_AGE_RANGE_FAKE_SIGNALS_CONFLICT` | Android | `setFakeAgeSignals` 同时接收到了 `errorCode` 和年龄信号。 |
| `ERR_AGE_RANGE_FAKE_SIGNALS_NOT_DEBUGGABLE` | Android | `setFakeAgeSignals` 被要求在不可调试的构建中伪造信号。 |
