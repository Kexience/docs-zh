---
source_url: https://reactnative.dev/docs/build-speed
source_hash: sha256:e9578c43fe49eae976bff61d633fa29fefd43604d8a21bf94e6a14d075a828ac
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 加速你的构建阶段

构建 React Native 应用可能**开销很大**，并会耗费开发者好几分钟的时间。
随着项目增长，以及在拥有多名 React Native 开发者的较大组织中，这可能成为问题。

为缓解这一性能损失，本页分享一些关于如何**改善构建时间**的建议。

:::info

请注意，这些建议属于进阶特性，需要对原生构建工具的工作方式有一定程度的理解。

:::

## 开发期间只构建一个 ABI（仅 Android）

在本地构建 Android 应用时，默认会构建全部 4 个[应用二进制接口（ABI）](https://developer.android.com/ndk/guides/abis)：`armeabi-v7a`、`arm64-v8a`、`x86` 和 `x86_64`。

不过，如果你是在本地构建并在模拟器或真机上测试，很可能并不需要构建所有这些 ABI。

这应能把你的**原生构建时间**减少约 75%。

如果你使用 React Native CLI，可以在 `run-android` 命令中加入 `--active-arch-only` 标志。该标志会确保从正在运行的模拟器或已连接的手机中选取正确的 ABI。要确认该方式工作正常，你会在控制台看到类似 `info Detected architectures arm64-v8a` 的消息。

```
$ yarn react-native run-android --active-arch-only

[ ... ]
info Running jetifier to migrate libraries to AndroidX. You can disable it using "--no-jetifier" flag.
Jetifier found 1037 file(s) to forward-jetify. Using 32 workers...
info JS server already running.
info Detected architectures arm64-v8a
info Installing the app...
```

该机制依赖 `reactNativeArchitectures` Gradle 属性。

因此，如果你直接从命令行用 Gradle 构建而不用 CLI，可以这样指定要构建的 ABI：

```
$ ./gradlew :app:assembleDebug -PreactNativeArchitectures=x86,x86_64
```

如果你希望在 CI 上构建 Android 应用，并用矩阵来并行构建不同架构，这会很有用。

如果愿意，你也可以在项目的[顶层目录](https://github.com/react/react-native/blob/19cf70266eb8ca151aa0cc46ac4c09cb987b2ceb/template/android/gradle.properties#L30-L33)中的 `gradle.properties` 文件里本地覆盖该值：

```
# Use this property to specify which architecture you want to build.
# You can also override it from the CLI using
# ./gradlew <task> -PreactNativeArchitectures=x86_64
reactNativeArchitectures=armeabi-v7a,arm64-v8a,x86,x86_64
```

一旦你要构建应用的**发布版本**，别忘了移除这些标志，因为你需要构建一个适用于所有 ABI 的 apk/app bundle，而不仅仅是日常开发工作流中使用的那个。

## 启用配置缓存（仅 Android）

从 React Native 0.79 开始，你也可以启用 Gradle 配置缓存。

当你用 `yarn android` 运行 Android 构建时，执行的 Gradle 构建由两个步骤组成（[来源](https://docs.gradle.org/current/userguide/build_lifecycle.html)）：

- 配置阶段，此时所有 `.gradle` 文件被求值。
- 执行阶段，此时任务真正被执行，Java/Kotlin 代码被编译等等。

现在你可以启用配置缓存，它将允许你在后续构建中跳过配置阶段。

当频繁修改原生代码时这很有益，因为它能改善构建时间。

例如，这里你可以看到在原生代码改动后重新构建 RN-Tester 快了多少：

![gradle 配置缓存](https://reactnative.dev/docs/assets/gradle-config-caching.gif)

你可以在 `android/gradle.properties` 文件中添加以下行来启用 Gradle 配置缓存：

```
org.gradle.configuration-cache=true
```

关于配置缓存的更多资料，请参阅 [Gradle 官方文档](https://docs.gradle.org/current/userguide/configuration_cache.html)。

## 使用 Maven 镜像（仅 Android）

构建 Android 应用时，你的 Gradle 构建需要从 Maven Central 和其他仓库下载所需的依赖。

如果你的组织运行着 Maven 仓库镜像，你应该考虑使用它，因为从镜像而非互联网下载构件会加快构建速度。

你可以在 `android/gradle.properties` 文件中指定 `exclusiveEnterpriseRepository` 属性来配置镜像：

```diff
# Use this property to enable or disable the Hermes JS engine.
# If set to false, you will be using JSC instead.
hermesEnabled=true

# Use this property to configure a Maven enterprise repository
# that will be used exclusively to fetch all of your dependencies.
+exclusiveEnterpriseRepository=https://my.internal.proxy.net/
```

设置该属性后，你的构建将**只**从你指定的仓库获取依赖，而不会从其他仓库获取。

## 使用编译器缓存

如果你频繁进行原生构建（无论是 C++ 还是 Objective-C），使用**编译器缓存**可能会让你受益。

具体来说，你可以使用两种缓存：本地编译器缓存和分布式编译器缓存。

### 本地缓存

:::info
以下说明对 **Android 和 iOS** 都适用。
如果你只构建 Android 应用，那就没问题了。
如果你也构建 iOS 应用，请遵循下面 [Xcode 专属设置](#xcode-specific-setup)小节中的说明。
:::

我们建议使用 [**ccache**](https://ccache.dev/) 来缓存原生构建的编译过程。
Ccache 的工作方式是包装 C++ 编译器，保存编译结果，如果某个中间编译结果此前已被保存，就跳过编译。

Ccach 可在大多数操作系统的包管理器中获取。在 macOS 上，我们可以用 `brew install ccache` 安装 ccache。
或者你可以按照[官方安装说明](https://github.com/ccache/ccache/blob/master/doc/install.md)从源码安装。

然后你可以做两次干净的构建（例如在 Android 上，你可以先运行 `yarn react-native run-android`，删除 `android/app/build` 目录，再运行一次第一个命令）。你会发现第二次构建比第一次快得多（应该只需几秒而不是几分钟）。
构建时，你可以验证 `ccache` 是否正常工作，并用 `ccache -s` 查看缓存命中率

```
$ ccache -s
Summary:
  Hits:             196 /  3068 (6.39 %)
    Direct:           0 /  3068 (0.00 %)
    Preprocessed:   196 /  3068 (6.39 %)
  Misses:          2872
    Direct:        3068
    Preprocessed:  2872
  Uncacheable:        1
Primary storage:
  Hits:             196 /  6136 (3.19 %)
  Misses:          5940
  Cache size (GB): 0.60 / 20.00 (3.00 %)
```

注意 `ccache` 会汇总所有构建的统计信息。你可以在构建前用 `ccache --zero-stats` 重置它们，以验证缓存命中率。

如果需要清空缓存，可以用 `ccache --clear`

#### Xcode 专属设置

为确保 `ccache` 能与 iOS 和 Xcode 正常配合，你需要在 `ios/Podfile` 中启用 React Native 对 ccache 的支持。

在编辑器中打开 `ios/Podfile`，取消对 `ccache_enabled` 那一行的注释。

```ruby
  post_install do |installer|
    # https://github.com/react/react-native/blob/main/packages/react-native/scripts/react_native_pods.rb#L197-L202
    react_native_post_install(
      installer,
      config[:reactNativePath],
      :mac_catalyst_enabled => false,
      # TODO: Uncomment the line below
      :ccache_enabled => true
    )
  end
```

#### 在 CI 上使用该方案

在 macOS 上，Ccache 使用 `/Users/$USER/Library/Caches/ccache` 目录存储缓存。
因此你也可以在 CI 上保存并恢复相应目录，以加速构建。

不过，有几点需要注意：

1. 在 CI 上，我们建议做一次完整的干净构建，以避免缓存被污染的问题。如果你采用上一段提到的方式，应该能够在 4 个不同 ABI 上并行进行原生构建，此时你很可能会在 CI 上不需要 `ccache`。

2. `ccache` 依赖时间戳来计算缓存命中。这在 CI 上效果不佳，因为每次 CI 运行文件都会被重新下载。要克服这一点，你需要使用 `compiler_check content` 选项，它改为依赖[对文件内容做哈希](https://ccache.dev/manual/4.3.html)。

### 分布式缓存

与本地缓存类似，你也可以考虑为原生构建使用分布式缓存。
这在频繁进行原生构建的较大组织中尤其有用。

我们建议使用 [sccache](https://github.com/mozilla/sccache) 来实现这一点。
关于如何设置和使用该工具，请参阅 sccache 的[分布式编译快速入门](https://github.com/mozilla/sccache/blob/main/docs/DistributedQuickstart.md)。
