---
source_url: https://reactnative.dev/docs/running-on-device
source_hash: sha256:2774ab60005f8ccc2176f6821e090dca013b4c9b97634bc3097d3242ba9b435d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 在设备上运行

在向用户发布应用之前，先在真实设备上测试始终是个好主意。本文档将指导你完成在设备上运行 React Native 应用并为其投入生产做好准备的必要步骤。

:::tip
如果你使用 `create-expo-app` 搭建项目，可以通过扫描运行 `npm start` 时显示的二维码，在 Expo Go 中在设备上运行应用。更多信息请参阅 Expo 指南中[在设备上运行项目](https://docs.expo.dev/get-started/expo-go/)的部分。
:::

#### Android

## 在 Android 设备上运行应用

#### 开发操作系统

#### macOS

### 1. 启用 USB 调试

默认情况下，大多数 Android 设备只能安装和运行从 Google Play 下载的应用。在开发期间，你需要在设备上启用 USB 调试才能安装应用。

要在设备上启用 USB 调试，你首先需要启用“开发者选项”菜单：进入 **设置** → **关于手机** → **软件信息**，然后连续点按底部的 `Build number` 一行七次。之后你可以返回 **设置** → **开发者选项** 启用“USB 调试”。

### 2. 通过 USB 连接设备

现在我们来设置一台 Android 设备来运行我们的 React Native 项目。请通过 USB 将设备连接到你的开发机器。

接着运行 `adb devices`，检查设备是否正确连接到 ADB（Android 调试桥）。

```shell
$ adb devices
List of devices attached
emulator-5554 offline   # Google emulator
14ed2fcc device         # Physical device
```

在右列看到 `device` 表示设备已连接。一次只能**连接一台设备**。

:::note
如果你在列表中看到 `unauthorized`，则需要运行 `adb reverse tcp:8081 tcp:8081`，并在设备上按允许 USB 调试。
:::

### 3. 运行应用

在项目根目录下，在命令提示符中输入以下内容，以在设备上安装并启动应用：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

:::note
如果遇到“bridge configuration isn't available”错误，请参见[使用 adb reverse](./running-on-device.md#method-1-using-adb-reverse-recommended)。
:::

:::tip
你也可以使用 `React Native CLI` 生成并运行 `release` 构建（例如在项目根目录下：`yarn android --mode release`）。
:::

## 连接到开发服务器

你也可以连接到开发机器上运行的开发服务器，从而在设备上快速迭代。根据你是否有 USB 线或 Wi-Fi 网络，有几种方式可以实现。

### 方式 1：使用 adb reverse（推荐）

如果你的设备运行 Android 5.0（Lollipop）或更高版本、已启用 USB 调试，并且通过 USB 连接到开发机器，就可以使用此方式。

在命令提示符中运行以下内容：

```shell
$ adb -s <device name> reverse tcp:8081 tcp:8081
```

要查找设备名称，运行以下 adb 命令：

```shell
$ adb devices
```

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

### 方式 2：通过 Wi-Fi 连接

你也可以通过 Wi-Fi 连接到开发服务器。你需要先用 USB 线在设备上安装应用，完成后就可以按照以下说明进行无线调试。继续之前，你需要知道开发机器当前的 IP 地址。

你可以在 **系统设置（或系统偏好设置）** → **网络** 中找到 IP 地址。

1. 确保你的笔记本电脑和手机连接到**同一**个 Wi-Fi 网络。
2. 在设备上打开你的 React Native 应用。
3. 你会看到一个[带错误的红屏](./debugging.md#logbox)。这没关系，下面的步骤会解决它。
4. 打开应用内的[开发者菜单](./debugging.md#opening-the-dev-menu)。
5. 进入 **Dev Settings** → **Debug server host & port for device**。
6. 输入你机器的 IP 地址和本地开发服务器的端口（例如 `10.0.1.1:8081`）。
7. 返回**开发者菜单**并选择 **Reload JS**。

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

## 为生产构建应用

你已经用 React Native 构建了一个出色的应用，现在迫不及待想在 Play Store 上发布它。这个过程与任何其他原生 Android 应用相同，只是有一些额外的注意事项需要考虑。按照[生成签名 APK](./signed-apk-android.md)的指南了解更多。

#### Windows

### 1. 启用 USB 调试

默认情况下，大多数 Android 设备只能安装和运行从 Google Play 下载的应用。在开发期间，你需要在设备上启用 USB 调试才能安装应用。

要在设备上启用 USB 调试，你首先需要启用“开发者选项”菜单：进入 **设置** → **关于手机** → **软件信息**，然后连续点按底部的 `Build number` 一行七次。之后你可以返回 **设置** → **开发者选项** 启用“USB 调试”。

### 2. 通过 USB 连接设备

现在我们来设置一台 Android 设备来运行我们的 React Native 项目。请通过 USB 将设备连接到你的开发机器。

接着运行 `adb devices`，检查设备是否正确连接到 ADB（Android 调试桥）。

```shell
$ adb devices
List of devices attached
emulator-5554 offline   # Google emulator
14ed2fcc device         # Physical device
```

在右列看到 `device` 表示设备已连接。一次只能**连接一台设备**。

### 3. 运行应用

在项目根目录下，在命令提示符中运行以下内容，以在设备上安装并启动应用：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

:::tip
你也可以使用 `React Native CLI` 生成并运行 `release` 构建（例如在项目根目录下：`yarn android --mode release`）。
:::

## 连接到开发服务器

你也可以连接到开发机器上运行的开发服务器，从而在设备上快速迭代。根据你是否有 USB 线或 Wi-Fi 网络，有几种方式可以实现。

### 方式 1：使用 adb reverse（推荐）

如果你的设备运行 Android 5.0（Lollipop）或更高版本、已启用 USB 调试，并且通过 USB 连接到开发机器，就可以使用此方式。

在命令提示符中运行以下内容：

```shell
$ adb -s <device name> reverse tcp:8081 tcp:8081
```

要查找设备名称，运行以下 adb 命令：

```shell
$ adb devices
```

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

### 方式 2：通过 Wi-Fi 连接

你也可以通过 Wi-Fi 连接到开发服务器。你需要先用 USB 线在设备上安装应用，完成后就可以按照以下说明进行无线调试。继续之前，你需要知道开发机器当前的 IP 地址。

打开命令提示符并输入 `ipconfig` 来查找你机器的 IP 地址（[更多信息](https://windows.microsoft.com/en-us/windows/using-command-line-tools-networking-information)）。

1. 确保你的笔记本电脑和手机连接到**同一**个 Wi-Fi 网络。
2. 在设备上打开你的 React Native 应用。
3. 你会看到一个[带错误的红屏](./debugging.md#logbox)。这没关系，下面的步骤会解决它。
4. 打开应用内的[开发者菜单](./debugging.md#opening-the-dev-menu)。
5. 进入 **Dev Settings** → **Debug server host & port for device**。
6. 输入你机器的 IP 地址和本地开发服务器的端口（例如 `10.0.1.1:8081`）。
7. 返回**开发者菜单**并选择 **Reload JS**。

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

## 为生产构建应用

你已经用 React Native 构建了一个出色的应用，现在迫不及待想在 Play Store 上发布它。这个过程与任何其他原生 Android 应用相同，只是有一些额外的注意事项需要考虑。按照[生成签名 APK](./signed-apk-android.md)的指南了解更多。

#### Linux

### 1. 启用 USB 调试

默认情况下，大多数 Android 设备只能安装和运行从 Google Play 下载的应用。在开发期间，你需要在设备上启用 USB 调试才能安装应用。

要在设备上启用 USB 调试，你首先需要启用“开发者选项”菜单：进入 **设置** → **关于手机** → **软件信息**，然后连续点按底部的 `Build number` 一行七次。之后你可以返回 **设置** → **开发者选项** 启用“USB 调试”。

### 2. 通过 USB 连接设备

现在我们来设置一台 Android 设备来运行我们的 React Native 项目。请通过 USB 将设备连接到你的开发机器。

接着用 `lsusb` 检查厂商代码（在 mac 上必须先[安装 lsusb](https://github.com/jlhonora/lsusb)）。`lsusb` 的输出应该类似这样：

```bash
$ lsusb
Bus 002 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 003: ID 22b8:2e76 Motorola PCS
Bus 001 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 004 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 003 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
```

这些行代表当前连接到你的机器的 USB 设备。

你需要的是代表你手机的那一行。如果不确定，可以尝试拔掉手机后再次运行该命令：

```bash
$ lsusb
Bus 002 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 004 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 003 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
```

你会看到，移除手机后，带有手机型号（这里是“Motorola PCS”）的那一行从列表中消失了。这一行就是我们关心的。

`Bus 001 Device 003: ID 22b8:2e76 Motorola PCS`

从上面这一行中，你需要取出设备 ID 的前四位：

`22b8:2e76`

在这个例子中是 `22b8`。这就是 Motorola 的标识符。

你需要把它输入到你的 udev 规则中才能让它正常工作：

```shell
echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="22b8", MODE="0666", GROUP="plugdev"' | sudo tee /etc/udev/rules.d/51-android-usb.rules
```

请确保把 `22b8` 替换为你在上述命令中得到的标识符。

接着运行 `adb devices`，检查设备是否正确连接到 ADB（Android 调试桥）。

```shell
$ adb devices
List of devices attached
emulator-5554 offline   # Google emulator
14ed2fcc device         # Physical device
```

在右列看到 `device` 表示设备已连接。一次只能**连接一台设备**。

### 3. 运行应用

在项目根目录下，在命令提示符中输入以下内容，以在设备上安装并启动应用：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

:::note
如果遇到“bridge configuration isn't available”错误，请参见[使用 adb reverse](./running-on-device.md#method-1-using-adb-reverse-recommended)。
:::

:::tip
你也可以使用 `React Native CLI` 生成并运行 `release` 构建（例如在项目根目录下：`yarn android --mode release`）。
:::

## 连接到开发服务器

你也可以连接到开发机器上运行的开发服务器，从而在设备上快速迭代。根据你是否有 USB 线或 Wi-Fi 网络，有几种方式可以实现。

### 方式 1：使用 adb reverse（推荐）

如果你的设备运行 Android 5.0（Lollipop）或更高版本、已启用 USB 调试，并且通过 USB 连接到开发机器，就可以使用此方式。

在命令提示符中运行以下内容：

```shell
$ adb -s <device name> reverse tcp:8081 tcp:8081
```

要查找设备名称，运行以下 adb 命令：

```shell
$ adb devices
```

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

### 方式 2：通过 Wi-Fi 连接

你也可以通过 Wi-Fi 连接到开发服务器。你需要先用 USB 线在设备上安装应用，完成后就可以按照以下说明进行无线调试。继续之前，你需要知道开发机器当前的 IP 地址。

打开终端并输入 `/sbin/ifconfig` 来查找你机器的 IP 地址。

1. 确保你的笔记本电脑和手机连接到**同一**个 Wi-Fi 网络。
2. 在设备上打开你的 React Native 应用。
3. 你会看到一个[带错误的红屏](./debugging.md#logbox)。这没关系，下面的步骤会解决它。
4. 打开应用内的[开发者菜单](./debugging.md#opening-the-dev-menu)。
5. 进入 **Dev Settings** → **Debug server host & port for device**。
6. 输入你机器的 IP 地址和本地开发服务器的端口（例如 `10.0.1.1:8081`）。
7. 返回**开发者菜单**并选择 **Reload JS**。

现在你可以从[开发者菜单](./debugging.md#opening-the-dev-menu)启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

## 为生产构建应用

你已经用 React Native 构建了一个出色的应用，现在迫不及待想在 Play Store 上发布它。这个过程与任何其他原生 Android 应用相同，只是有一些额外的注意事项需要考虑。按照[生成签名 APK](./signed-apk-android.md)的指南了解更多。

#### iOS

## 在 iOS 设备上运行应用

#### 开发操作系统

#### macOS

### 1. 通过 USB 连接设备

使用 USB 转 Lightning 或 USB-C 线将你的 iOS 设备连接到 Mac。进入项目中的 `ios` 文件夹，然后用 Xcode 打开其中的 `.xcodeproj` 文件，如果你使用 CocoaPods，则打开 `.xcworkspace`。

如果这是你第一次在 iOS 设备上运行应用，你可能需要为开发注册你的设备。从 Xcode 的菜单栏打开 **Product** 菜单，然后进入 **Destination**。在列表中寻找并选择你的设备。Xcode 之后会为开发注册你的设备。

### 2. 配置代码签名

如果你还没有 [Apple 开发者账号](https://developer.apple.com/)，请先注册。

在 Xcode 项目导航器中选择你的项目，然后选择你的主 target（它应该与你的项目同名）。找到“General”标签页。进入“Signing”，确保在 Team 下拉列表中选中了你的 Apple 开发者账号或团队。对 tests target（它以 Tests 结尾，位于主 target 下方）做同样的操作。

对你的项目中的 **Tests** target **重复**这一步。

![](https://reactnative.dev/docs/assets/RunningOnDeviceCodeSigning.png)

### 3. 构建并运行你的应用

如果一切设置正确，你的设备会作为构建目标列在 Xcode 工具栏中，也会出现在 Devices 面板（`Shift ⇧` + `Cmd ⌘` + `2`）中。现在你可以按 **Build and run** 按钮（`Cmd ⌘` + `R`），或者从 **Product** 菜单中选择 **Run**。你的应用很快就会在设备上启动。

![](https://reactnative.dev/docs/assets/RunningOnDeviceReady.png)

:::note
如果遇到任何问题，请查看 Apple 的[在设备上启动你的应用](https://help.apple.com/xcode/mac/current/#/dev60b6fbbc7)文档。
:::

## 连接到开发服务器

你也可以使用开发服务器在设备上快速迭代。你只需要与电脑处于同一个 Wi-Fi 网络。摇动设备打开[开发者菜单](./debugging.md#opening-the-dev-menu)，然后启用 Fast Refresh。只要你的 JavaScript 代码发生变化，应用就会重新加载。

![](https://reactnative.dev/docs/assets/debugging-dev-menu-083.jpg)

### 故障排查

:::tip
如果遇到任何问题，请确保你的 Mac 和设备在同一网络且彼此可达。许多带强制门户的开放无线网络会阻止设备访问网络上的其他设备。这种情况下，你可以使用设备的个人热点功能。你也可以通过 USB 从 Mac 向设备共享你的互联网连接（Wi-Fi/以太网），并通过这条通道连接打包器以获得极高的传输速度。
:::

在尝试连接开发服务器时，你可能会看到一个[带错误的红屏](./debugging.md#logbox)，提示：

:::note
Connection to `http://localhost:8081/debugger-proxy?role=client` timed out. Are you running node proxy? If you are running on the device, check if you have the right IP address in `RCTWebSocketExecutor.m`.
:::

要解决这个问题，请检查以下几点。

#### 1. Wi-Fi 网络。

确保你的笔记本电脑和手机连接到**同一**个 Wi-Fi 网络。

#### 2. IP 地址

确保构建脚本正确检测到了你机器的 IP 地址（例如 `10.0.1.123`）。

![](https://reactnative.dev/docs/assets/XcodeBuildIP.png)

打开 **Report navigator** 标签页，选择最后一次 **Build** 并搜索 `IP=` 后面跟的 IP 地址。嵌入应用中的 IP 地址应与你的机器 IP 地址一致。

## 为生产构建应用

你已经用 React Native 构建了一个出色的应用，现在迫不及待想在 App Store 上发布它。这个过程与任何其他原生 iOS 应用相同，只是有一些额外的注意事项需要考虑。按照[发布到 Apple App Store](./publishing-to-app-store.md)的指南了解更多。

#### Windows

:::info
为 iOS 设备构建应用需要 Mac。或者，你可以参考我们的[环境搭建指南](./environment-setup.md)了解如何使用 Expo CLI 构建应用，这样你就可以使用 Expo 客户端应用运行你的应用。
:::

#### Linux

:::info
为 iOS 设备构建应用需要 Mac。或者，你可以参考我们的[环境搭建指南](./environment-setup.md)了解如何使用 Expo CLI 构建应用，这样你就可以使用 Expo 客户端应用运行你的应用。
:::
