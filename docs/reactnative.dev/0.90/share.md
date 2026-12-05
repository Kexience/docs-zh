---
source_url: https://reactnative.dev/docs/share
source_hash: sha256:0a4a0d75fe42efcaa9608b7cb125dc2f4154fd5513918ff9dc5e3376e8e3bc16
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Share

## 示例

#### JavaScript

```tsx
import {Alert, Share, Button} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const ShareExample = () => {
  const onShare = async () => {
    try {
      const result = await Share.share({
        message:
          'React Native | A framework for building native apps using React',
      });
      if (result.action === Share.sharedAction) {
        if (result.activityType) {
          // shared with activity type of result.activityType
        } else {
          // shared
        }
      } else if (result.action === Share.dismissedAction) {
        // dismissed
      }
    } catch (error) {
      Alert.alert(error.message);
    }
  };
  return (
    <SafeAreaProvider>
      <SafeAreaView>
        <Button onPress={onShare} title="Share" />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

export default ShareExample;
```

#### TypeScript

```tsx
import {Alert, Share, Button} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const ShareExample = () => {
  const onShare = async () => {
    try {
      const result = await Share.share({
        message:
          'React Native | A framework for building native apps using React',
      });
      if (result.action === Share.sharedAction) {
        if (result.activityType) {
          // shared with activity type of result.activityType
        } else {
          // shared
        }
      } else if (result.action === Share.dismissedAction) {
        // dismissed
      }
    } catch (error: any) {
      Alert.alert(error.message);
    }
  };
  return (
    <SafeAreaProvider>
      <SafeAreaView>
        <Button onPress={onShare} title="Share" />
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

export default ShareExample;
```

# 参考

## 方法

### `share()`

```tsx
static share(content: ShareContent, options?: ShareOptions);
```

打开一个用于分享文本内容的对话框。

在 iOS 上返回一个 Promise，它会被一个包含 `action` 和 `activityType` 的对象兑现。如果用户关闭了对话框，Promise 仍会兑现，此时 action 为 `Share.dismissedAction`，其他键均为 undefined。注意某些分享选项在 iOS 模拟器上不会出现或不起作用。

在 Android 上返回一个 Promise，它总会以 `Share.sharedAction` 作为 action 兑现。

**属性：**

| 名称             | 类型   | 说明                                                                                                                                                                                                                                                                                                                                                                |
| ---------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| content 必填     | object | `message` - 要分享的消息（Android）<br />`url` - 要分享的 URL（iOS）<br />`title` - 消息的标题（Android）<br />至少需要提供 `url` 和 `message` 之一。                                                                                                                                                                                                                 |
| options          | object | `dialogTitle`（Android）<br />`excludedActivityTypes`（iOS）<br />`subject` - 通过邮件分享时的主题（iOS）<br />`tintColor`（iOS）<br />`anchor` - 操作表应锚定到的节点（用于 iPad）（iOS）                                                                                                                                                                         |

## 属性

### `sharedAction`

```tsx
static sharedAction: 'sharedAction';
```

内容已成功分享。

### `dismissedAction`（iOS）

```tsx
static dismissedAction: 'dismissedAction';
```

对话框已被关闭。
