---
source_url: https://docs.expo.dev/versions/latest/config/package-json
source_hash: sha256:463afa6103d35569a611ec91583368e2586d382aab9a7c4931bbfd9dd7b95286
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# package.json

Expo 专有属性的参考，这些属性可用于 package.json 文件。

**package.json** 是一个 JSON 文件，包含 JavaScript 项目的元数据。本文是 Expo 专有属性的参考，这些属性可通过在 **package.json** 文件中添加 `expo` 字段来使用。

## `install.exclude`

以下命令会对项目中安装的库执行版本检查，当某个库的版本与 Expo 推荐的版本不一致时给出警告：

-   `npx expo start` 和 `npx expo-doctor`
-   `npx expo install`（在安装该库的新版本时，或使用 `--check` 或 `--fix` 选项时）

将库添加到 **package.json** 文件的 `install.exclude` 数组中，即可将其排除在版本检查之外：

```json package.json
{
  "expo": {
    "install": {
      "exclude": ["expo-updates", "expo-splash-screen"]
    }
  }
}
```

## `autolinking`

可通过 **package.json** 中的 `autolinking` 属性来配置模块解析行为。

```json package.json
{
  "expo": {
    "autolinking": {
      "nativeModulesDir": "./modules"
    }
  }
}
```

完整参考请见 [Autolinking configuration](https://docs.expo.dev/modules/autolinking.md#configuration)。

## `doctor`

可配置 [`npx expo-doctor`](../../../develop/tools.md#expo-doctor) 命令的行为。

### `reactNativeDirectoryCheck`

默认情况下，Expo Doctor 会依据 [React Native directory](https://reactnative.directory/) 校验你的项目依赖包。该检查会抛出警告，并列出未收录在 React Native Directory 中的包。

你可以在项目的 **package.json** 文件中添加以下配置来自定义该检查：

```json package.json
{
  "expo": {
    "doctor": {
      "reactNativeDirectoryCheck": {
        "enabled": true,
        "exclude": ["/foo/", "bar"],
        "listUnknownPackages": true
      }
    }
  }
}
```

默认情况下该检查处于启用状态，且会列出未知的包。

### `appConfigFieldsNotSyncedCheck`

Expo Doctor 会检查你的项目是否包含原生工程目录，例如 **android** 或 **ios**。如果这些目录存在，但未列在 **.gitignore** 或 [**.easignore**](https://docs.expo.dev/build-reference/easignore.md) 文件中，Expo Doctor 会校验是否存在 app config 文件。如果该文件存在，说明你的项目已配置为使用 [Prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild)。

当 **android** 或 **ios** 目录存在时，Expo Build 不会将 app config 属性同步到原生工程。若上述条件成立，Expo Doctor 会抛出警告。

你可以在项目的 **package.json** 文件中添加以下配置来停用或启用该检查：

```json package.json
{
  "expo": {
    "doctor": {
      "appConfigFieldsNotSyncedCheck": {
        "enabled": false
      }
    }
  }
}
```
