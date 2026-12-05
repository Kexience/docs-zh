---
source_url: https://reactnative.dev/docs/troubleshooting
source_hash: sha256:711e790c8edb818c808d02caa0ebfcb8bfa9ff14bb261a4ca021b5e83f8596e9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 故障排查

下面是配置 React Native 时可能遇到的一些常见问题。如果你遇到这里没列出的问题，可以试着[在 GitHub 上搜索该问题](https://github.com/react/react-native/issues/)。

### 端口已被占用

[Metro 打包器][metro]运行在 8081 端口。如果已有其他进程占用了该端口，你可以终止那个进程，或者改变打包器使用的端口。

#### 终止占用 8081 端口的进程

运行下面的命令，找出正在监听 8081 端口的进程 id：

```shell
sudo lsof -i :8081
```

然后运行下面的命令终止该进程：

```shell
kill -9 <PID>
```

在 Windows 上，你可以用[资源监视器](https://stackoverflow.com/questions/48198/how-can-you-find-out-which-process-is-listening-on-a-port-on-windows)找到占用 8081 端口的进程，并用任务管理器结束它。

#### 使用 8081 以外的端口

你可以通过 `port` 参数让打包器使用 8081 以外的端口。在项目根目录下运行：

#### npm

```shell
npm start -- --port=8088
```

#### Yarn

```shell
yarn start --port 8088
```

你还需要更新应用，让它从新端口加载 JavaScript bundle。如果是从 Xcode 在真机上运行，可以在 `ios/__App_Name__.xcodeproj/project.pbxproj` 文件中把出现的 `8081` 改成你选的端口。

### NPM 锁错误

如果你在使用 React Native CLI 时遇到诸如 `npm WARN locking Error: EACCES` 的错误，可以试试运行：

```shell
sudo chown -R $USER ~/.npm
sudo chown -R $USER /usr/local/lib/node_modules
```

### React 相关的库缺失

如果你是手动把 React Native 加入项目的，请确保包含了你要用到的所有相关依赖，例如 `RCTText.xcodeproj`、`RCTImage.xcodeproj`。接下来，这些依赖生成的二进制文件必须链接到你的应用二进制文件上。使用 Xcode 工程设置中的 `Linked Frameworks and Binaries` 部分即可。更详细的步骤见：[链接库](./linking-libraries-ios.md)。

如果你使用 CocoaPods，请确认你在 `Podfile` 中加入了 React 及各 subspec。例如，如果你要用到 `<Text />`、`<Image />` 和 `fetch()` API，就需要在 `Podfile` 中加入：

```
pod 'React', :path => '../node_modules/react-native', :subspecs => [
  'RCTText',
  'RCTImage',
  'RCTNetwork',
  'RCTWebSocket',
]
```

接下来，确认你运行过 `pod install`，并且项目中已生成装有 React 的 `Pods/` 目录。此后 CocoaPods 会要求你使用生成的 `.xcworkspace` 文件，以便使用这些已安装的依赖。

#### 作为 CocoaPod 使用时 React Native 无法编译

有一个名为 [cocoapods-fix-react-native](https://github.com/orta/cocoapods-fix-react-native) 的 CocoaPods 插件，用来处理因使用依赖管理器而产生的源码后期修正问题。

#### 参数列表过长：递归头文件展开失败

在项目的构建设置中，`User Search Header Paths` 和 `Header Search Paths` 是两项配置，用来指定 Xcode 应到哪里查找代码中 `#import` 指定的头文件。对于 Pods，CocoaPods 使用一组默认的特定文件夹来查找。请确认这两项配置没有被覆盖，且所配置的文件夹中没有一个过大。如果其中某个文件夹很大，Xcode 会尝试递归搜索整个目录，并在某个时刻抛出上述错误。

要把 `User Search Header Paths` 和 `Header Search Paths` 构建设置恢复成 CocoaPods 设定的默认值——在 Build Settings 面板中选中该项，按删除键即可。这会移除自定义覆盖，恢复 CocoaPods 的默认值。

### No transports available

React Native 为 WebSockets 实现了一个 polyfill。这些 [polyfill](https://github.com/react/react-native/blob/main/packages/react-native/Libraries/Core/InitializeCore.js) 是你通过 `import React from 'react'` 引入的 react-native 模块的一部分，并随之初始化。如果你加载了另一个需要 WebSockets 的模块，例如 [Firebase](https://github.com/react/react-native/issues/3645)，务必在 react-native 之后加载/引入它：

```
import Firebase from 'firebase';
```

## Shell 命令无响应异常

如果你遇到类似下面的 ShellCommandUnresponsiveException 异常：

```
Execution failed for task ':app:installDebug'.
  com.android.builder.testing.api.DeviceException: com.android.ddmlib.ShellCommandUnresponsiveException
```

请在终端中运行下面的命令，重启 ADB 服务器：

```
adb kill-server
adb start-server
```

## 无法启动 react-native 包管理器（在 Linux 上）

### 情形 1：错误 "code":"ENOSPC","errno":"ENOSPC"

该问题由 [inotify](https://github.com/guard/listen/blob/master/README.md#increasing-the-amount-of-inotify-watchers)（Linux 上 watchman 使用）可监控的目录数量不足引起。要解决它，在终端窗口中运行：

```shell
echo fs.inotify.max_user_watches=582222 | sudo tee -a /etc/sysctl.conf && sudo sysctl -p
```

### 错误：spawnSync ./gradlew EACCES

如果你在 macOS 上执行 `npm run android` 或 `yarn android` 时遇到上述错误，可以运行 `sudo chmod +x android/gradlew` 命令，让 `gradlew` 文件变为可执行。

[metro]: https://metrobundler.dev/
