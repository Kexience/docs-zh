---
source_url: https://docs.expo.dev/workflow/common-development-errors
source_hash: sha256:74c37d19450deaf67969513d30a0be8e9e5b478fb6c5685424e5b082799989ec
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 常见的开发错误

使用 Expo 的开发者常遇到的一些开发错误列表。

本页列出使用 Expo 的开发者常遇到的一些错误。每个错误的第一条要点解释错误出现的原因，第二条要点给出调试建议。如果你认为某个错误应该收录在这里，欢迎并鼓励你[提交 PR](https://github.com/expo/expo/pulls)！

### Metro bundler ECONNREFUSED 127.0.0.1:19001

-   某个错误导致无法连接到本地开发服务器。
-   运行 `rm -rf .expo` 清除本地状态。检查是否有防火墙或[代理](https://docs.expo.dev/troubleshooting/proxies.md)影响你当前连接的网络。参见[无法连接到开发服务器](https://docs.expo.dev/troubleshooting/development-server-connection.md)。

### Module AppRegistry is not a registered callable module (calling runApplication)

-   你代码中的某个错误导致 JavaScript bundle 无法在启动时执行。
-   尝试运行 `npx expo start --no-dev --minify` 在本地复现生产环境的 JS bundle。如果可以，连接设备并通过 Android Studio 或 Xcode 访问设备日志，设备日志包含更详细的堆栈信息和数据。检查 Babel 配置中是否有改动或错误。极少数情况下，这个问题可能由 Metro 的 JavaScript 压缩器与应用中某些代码不兼容引起。

### npm ERR! No git binary found in $PATH

-   要么你没有安装 git，要么它没有正确配置在你的 `$PATH` 中。
-   如果还没安装，请[安装 git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git)。否则，根据你的操作系统检查如何把它加入 `$PATH`。

### XX.X.X is not a valid SDK version

-   你正在运行的 SDK 版本已被废弃，不再受支持。
-   把项目[升级](./upgrading-expo-sdk-walkthrough.md)到受支持的 SDK 版本。如果你使用的是受支持的版本却看到这条信息，则需要更新 Expo Go 应用。

### React Native version mismatch

-   终端中运行的开发服务器打包的 React Native 版本与设备或模拟器上的应用不一致。
-   检查 **app.json** 和 **package.json** 中的版本，[对齐 react-native 的版本](https://docs.expo.dev/troubleshooting/react-native-version-mismatch.md)。

### Application has not been registered

-   应用中原生部分与 JS 部分注册的 AppKey 不一致。
-   让 AppKey 与项目的原生部分[保持一致](https://docs.expo.dev/troubleshooting/application-has-not-been-registered.md)。

### Filename longer than 260 characters

-   在 Windows 上，由于生成的某个文件路径超过 260 个字符，Android 原生构建失败。
-   按 [Windows 上“文件名超过 260 个字符”错误](https://docs.expo.dev/troubleshooting/windows-long-paths.md)中的步骤操作。

### Application not behaving as expected

-   可能是缓存导致你看不到应用的当前状态。
-   在[类 Unix](https://docs.expo.dev/troubleshooting/clear-cache-macos-linux.md) 或 [Windows](https://docs.expo.dev/troubleshooting/clear-cache-windows.md) 系统上清除与项目相关的所有缓存。
