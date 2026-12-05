---
source_url: https://reactnative.dev/docs/devsettings
source_hash: sha256:685f538743d900d763f1cbf52c3b8ba98ad4c33c011960215d4dd51d7bc69bbe
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# DevSettings

`DevSettings` 模块暴露了一些方法，用于在开发环境下定制面向开发者的设置。

# 参考

## 方法

### `addMenuItem()`

```tsx
static addMenuItem(title: string, handler: () => any);
```

向开发者菜单中添加一个自定义菜单项。

**参数：**

| 名称             | 类型     |
| ---------------- | -------- |
| title 必填       | string   |
| handler 必填     | function |

**示例：**

```tsx
DevSettings.addMenuItem('Show Secret Dev Screen', () => {
  Alert.alert('Showing secret dev screen!');
});
```

### `reload()`

```tsx
static reload(reason?: string): void;
```

重新加载应用。可以直接调用，也可以在用户交互时调用。

**示例：**

```tsx
<Button title="Reload" onPress={() => DevSettings.reload()} />
```
