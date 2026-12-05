---
source_url: https://reactnative.dev/docs/signed-apk-android
source_hash: sha256:41e89074a612b7dd578a67c71317bea7d5bcfe2842d731f4f034e6857678c15a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 发布到 Google Play 商店

Android 要求所有应用在安装前都必须用证书进行数字签名。为了通过 [Google Play 商店](https://play.google.com/store)分发你的 Android 应用，它需要用 release key 签名，而且该 key 之后还要用于所有未来的更新。自 2017 年起，得益于 [App Signing by Google Play](https://developer.android.com/studio/publish/app-signing#app-signing-google-play) 功能，Google Play 可以自动管理发布版本的签名。不过，在把应用二进制文件上传到 Google Play 之前，它需要用上传密钥（upload key）签名。Android Developers 文档中的[为应用签名](https://developer.android.com/studio/publish/app-signing)页面详细介绍了这一主题。本指南简要介绍该流程，并列出打包 JavaScript bundle 所需的步骤。

:::info
如果你使用 Expo，请阅读 Expo 关于[部署到应用商店](https://docs.expo.dev/distribution/app-stores/)的指南，以构建并提交你的应用到 Google Play 商店。本指南适用于任何 React Native 应用，用于自动化部署流程。
:::

## 生成上传密钥

你可以使用 `keytool` 生成一个私有签名密钥。

### Windows

在 Windows 上，`keytool` 必须以管理员身份从 `C:\Program Files\Java\jdkx.x.x_x\bin` 目录运行。

```shell
keytool -genkeypair -v -storetype PKCS12 -keystore my-upload-key.keystore -alias my-key-alias -keyalg RSA -keysize 2048 -validity 10000
```

该命令会提示你输入 keystore 和 key 的密码，以及密钥的 Distinguished Name 字段。然后它会生成一个名为 `my-upload-key.keystore` 的 keystore 文件。

该 keystore 包含一个密钥，有效期为 10000 天。alias（别名）是你之后为应用签名时会用到的名称，所以记得记下这个 alias。

### macOS

在 macOS 上，如果你不确定 JDK 的 bin 文件夹在哪里，可以执行以下命令来找到它：

```shell
/usr/libexec/java_home
```

它会输出 JDK 的目录，看起来类似于：

```shell
/Library/Java/JavaVirtualMachines/jdkX.X.X_XXX.jdk/Contents/Home
```

使用命令 `cd /your/jdk/path` 进入该目录，并以 sudo 权限使用 keytool 命令，如下所示。

```shell
sudo keytool -genkey -v -keystore my-upload-key.keystore -alias my-key-alias -keyalg RSA -keysize 2048 -validity 10000
```

:::caution
请记住对 keystore 文件保密。如果你丢失了上传密钥或它被泄露，你应当[按照这些说明操作](https://support.google.com/googleplay/android-developer/answer/7384423#reset)。
:::

## 设置 Gradle 变量

1. 把 `my-upload-key.keystore` 文件放到你项目文件夹下的 `android/app` 目录中。
2. 编辑 `~/.gradle/gradle.properties` 或 `android/gradle.properties` 文件，并添加以下内容（把 `*****` 替换为正确的 keystore 密码、alias 和密钥密码），

```
MYAPP_UPLOAD_STORE_FILE=my-upload-key.keystore
MYAPP_UPLOAD_KEY_ALIAS=my-key-alias
MYAPP_UPLOAD_STORE_PASSWORD=*****
MYAPP_UPLOAD_KEY_PASSWORD=*****
```

这些将是全局的 Gradle 变量，我们稍后可以在 Gradle 配置中用它们为应用签名。

:::note[关于使用 git 的说明]
把上述 Gradle 变量保存在 `~/.gradle/gradle.properties` 而不是 `android/gradle.properties` 中，可以防止它们被提交到 git。在添加这些变量之前，你可能需要先在用户主目录中创建 `~/.gradle/gradle.properties` 文件。
:::

:::note[关于安全性的说明]
如果你不喜欢以明文存储密码，并且你使用的是 macOS，你还可以[把凭据存放在钥匙串访问（Keychain Access）应用中](https://pilloxa.gitlab.io/posts/safer-passwords-in-gradle/)。这样就可以跳过 `~/.gradle/gradle.properties` 中的最后两行。
:::

## 向应用的 Gradle 配置添加签名配置

需要完成的最后一个配置步骤，是设置使用上传密钥为 release 构建签名。编辑你项目文件夹中的 `android/app/build.gradle` 文件，并添加签名配置，

```groovy
...
android {
    ...
    defaultConfig { ... }
    signingConfigs {
        release {
            if (project.hasProperty('MYAPP_UPLOAD_STORE_FILE')) {
                storeFile file(MYAPP_UPLOAD_STORE_FILE)
                storePassword MYAPP_UPLOAD_STORE_PASSWORD
                keyAlias MYAPP_UPLOAD_KEY_ALIAS
                keyPassword MYAPP_UPLOAD_KEY_PASSWORD
            }
        }
    }
    buildTypes {
        release {
            ...
            signingConfig signingConfigs.release
        }
    }
}
...
```

## 生成 release AAB

在终端中运行以下命令：

```shell
npx react-native build-android --mode=release
```

该命令底层使用 Gradle 的 `bundleRelease`，它会把运行应用所需的所有 JavaScript 打包进 AAB（[Android App Bundle](https://developer.android.com/guide/app-bundle)）。如果你需要改变 JavaScript bundle 和/或 drawable 资源的打包方式（例如你更改了默认的文件/文件夹名称或项目的整体结构），请查看 `android/app/build.gradle`，了解如何更新它以反映这些改动。

:::note
请确保 `gradle.properties` 中不包含 `org.gradle.configureondemand=true`，因为那会使 release 构建跳过把 JS 和资源打包进应用二进制文件的过程。
:::

生成的 AAB 可以在 `android/app/build/outputs/bundle/release/app-release.aab` 下找到，并已准备好上传到 Google Play。

为了让 Google Play 接受 AAB 格式，需要在 Google Play 控制台中为你的应用配置 App Signing by Google Play。如果你要更新一个未使用 App Signing by Google Play 的既有应用，请查看我们的[迁移章节](#migrating-old-android-react-native-apps-to-use-app-signing-by-google-play)，了解如何完成该配置变更。

## 测试应用的 release 构建

在上传 release 构建到 Play 商店之前，请确保对它做了充分测试。首先卸载你已经安装的任何旧版本应用。在项目根目录使用以下命令把它安装到设备上：

#### npm

```shell
npm run android -- --mode="release"
```

#### Yarn

```shell
yarn android --mode release
```

注意，只有当你按上面的说明设置好签名后，`--mode release` 才可用。

你可以终止任何正在运行的打包器实例，因为你的所有框架代码和 JavaScript 代码都已打包进 APK 的 assets 中。

## 发布到其他商店

默认情况下，生成的 APK 包含 `x86`、`x86_64`、`ARMv7a` 和 `ARM64-v8a` 四种 CPU 架构的原生代码。这让分享能在几乎所有 Android 设备上运行的 APK 变得更容易。但缺点是任何设备上都会有一些未使用的原生代码，导致 APK 不必要地变大。

你可以通过在 `android/app/build.gradle` 文件中添加以下内容，为每种 CPU 各创建一个 APK：

```diff
android {

    splits {
        abi {
            reset()
            enable true
            universalApk false
            include "armeabi-v7a", "arm64-v8a", "x86", "x86_64"
        }
    }

}
```

把这些文件上传到支持设备定向的市场，例如 [Amazon AppStore](https://developer.amazon.com/docs/app-submission/device-filtering-and-compatibility.html) 或 [F-Droid](https://f-droid.org/en/)，用户就会自动获得合适的 APK。如果你想上传到其他市场，例如 [APKFiles](https://www.apkfiles.com/)，它们不支持为单个应用提供多个 APK，那就把 `universalApk false` 这一行改为 `true`，以创建包含两种 CPU 二进制文件的默认通用 APK。

请注意，你还需要配置不同的 version code，正如 Android 官方文档[这一页所建议的](https://developer.android.com/studio/build/configure-apk-splits#configure-APK-versions)。

## 启用 Proguard 以减小 APK 体积（可选）

Proguard 是一个可以略微减小 APK 体积的工具。它的做法是剥离 React Native Java 字节码（及其依赖）中你的应用未使用到的部分。

:::caution[重要]
如果你启用了 Proguard，请务必对应用做充分测试。Proguard 往往需要针对你使用的每个原生库进行特定配置。见 `app/proguard-rules.pro`。
:::

要启用 Proguard，请编辑 `android/app/build.gradle`：

```groovy
/**
 * Run Proguard to shrink the Java bytecode in release builds.
 */
def enableProguardInReleaseBuilds = true
```

## 将旧的 Android React Native 应用迁移为使用 App Signing by Google Play

如果你是从旧版本的 React Native 迁移过来，那么你的应用很可能没有使用 App Signing by Google Play 功能。我们建议你启用它，以便获得自动拆分应用等好处。要从旧的签名方式迁移，你需要先[生成新的上传密钥](#generating-an-upload-key)，然后替换 `android/app/build.gradle` 中的 release 签名配置，改为使用上传密钥而不是 release 密钥（见[向 gradle 添加签名配置](#adding-signing-config-to-your-apps-gradle-config)一节）。完成之后，你应当按照 [Google Play 帮助网站上的说明](https://support.google.com/googleplay/android-developer/answer/7384423)把你的原始 release key 发送给 Google Play。

## 默认权限

默认情况下，`INTERNET` 权限会被添加到你的 Android 应用，因为几乎所有应用都会用到它。`SYSTEM_ALERT_WINDOW` 权限会在 debug 模式下被添加到你的 Android APK，但在生产环境中会被移除。
