---
source_url: https://docs.expo.dev/get-started/set-up-your-environment
source_hash: sha256:bc60494887f0c20b6534d4f1d9127bb83fb26bbbe6beed116653046cf29a2b04
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 配置你的环境

了解如何配置开发环境，开始用 Expo 构建应用。

我们来配置一个本地开发环境，以便在 Android 和 iOS 上运行你的项目。

## 你想在哪里开发？

我们建议在真实设备上开发，这样你能看到与用户完全一致的效果。

## 你想用什么方式开发？

Expo Go 是供学生和初学者快速体验 Expo 的演练场。开发构建则是包含 Expo 开发者工具的、你自己的应用构建。

图片：Expo Go

Expo Go

供学生和初学者快速体验 Expo 并理解基础知识。它是演练场应用，能力有限，不适合构建生产级项目。

图片：开发构建

开发构建

用开发者工具构建你自己的应用，支持自定义原生模块，面向生产项目。

## 使用 Expo Go 的 Android 设备

### 配置使用 Expo Go 的 Android 设备

扫描二维码从 Google Play 商店下载应用，或访问 [Google Play 商店](https://play.google.com/store/apps/details?id=host.exp.exponent&referrer=docs) 上的 Expo Go 页面。

  下载链接：[https://play.google.com/store/apps/details?id=host.exp.exponent&referrer=docs](https://play.google.com/store/apps/details?id=host.exp.exponent&referrer=docs)

---

## 使用开发构建（Expo Build）的 Android 设备

### 配置使用开发构建的 Android 设备

#### 安装 EAS CLI

要构建应用，你需要安装 EAS CLI。在终端中运行以下命令即可安装：

```sh
npm install --global eas-cli
yarn global add eas-cli
pnpm add --global eas-cli
bun add --global eas-cli
```

#### 创建 Expo 账户并登录

要构建应用，你需要创建 Expo 账户并登录 EAS CLI。

1. [注册](https://expo.dev/signup)一个 Expo 账户。
2. 在终端中运行以下命令登录 EAS CLI：
   
```sh
eas login
```

#### 配置你的项目

运行以下命令在项目中创建一个 **eas.json** 文件：

```sh
eas build:configure
```

#### 创建构建

运行以下命令创建开发构建：

```sh
eas build --platform android --profile development
```

#### 在设备上安装开发构建

构建完成后，扫描终端中的二维码，或在设备上打开链接。点击 **Install** 把构建下载到设备，然后点击 **Open** 安装它。

---

## 使用开发构建（本地）的 Android 设备

### 配置使用开发构建的 Android 设备

### 安装 JDK

##### macOS

##### macOS 前置条件

使用 [Homebrew](https://brew.sh/) 之类的包管理器安装以下依赖。

##### 在 macOS 上安装依赖

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

使用 Homebrew 之类的工具[安装 Watchman](https://facebook.github.io/watchman/docs/install#macos)：

```sh
brew install watchman
```

使用 Homebrew 安装名为 Azul Zulu 的 OpenJDK 发行版。该发行版同时为 Apple Silicon 和 Intel Mac 提供 JDK。

在终端中运行以下命令：

```sh
brew install --cask zulu@17
```

安装 JDK 后，在 **~/.bash_profile**（如果使用 Zsh，则是 **~/.zshrc**）中加入 `JAVA_HOME` 环境变量：

```bash
export JAVA_HOME=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
```

##### Windows

##### Windows 前置条件

使用 [Chocolatey](https://chocolatey.org/) 之类的包管理器安装以下依赖。

##### 在 Windows 上安装依赖

安装 [Java SE Development Kit (JDK)](https://openjdk.org/)：

```sh
choco install -y microsoft-openjdk17
```

##### Linux

##### 在 Linux 上安装依赖

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

按 [Watchman 文档中的说明](https://facebook.github.io/watchman/docs/install#linux)从源码编译并安装它。

安装 [Java SE Development Kit (JDK)](https://openjdk.org/)：

你可以从 [AdoptOpenJDK](https://adoptopenjdk.net/) 或系统包管理器下载并安装 [OpenJDK@17](http://openjdk.java.net/)。

### 配置 Android Studio

##### macOS

下载并安装 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio** 应用。首次启动时会出现 **Android Studio Setup Wizard**。在 **Welcome** 屏幕点击 **Next**，然后在 **Install Type** 下选择 **Standard** 并点击 **Next**。

确认设置后点击 **Next**，然后接受许可协议并再次点击 **Next**。向导会下载并安装 Android SDK 及其工具。安装完成后点击 **Finish**。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

复制或记住 **Android SDK Location** 框中列出的路径。

把以下内容加入你的 **~/.zprofile** 或 **~/.zshrc** 配置文件（如果你使用 bash，则加入 **~/.bash_profile** 或 **~/.bashrc**）：

```sh
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

在当前 shell 中重新加载路径环境变量：

```sh
source $HOME/.zshrc
source $HOME/.bashrc
```

最后，确认你可以在终端中运行 `adb`。

**排查：Android Studio 无法识别 JDK**

如果 Android Studio 无法识别你用 Homebrew 安装的 JDK，可以创建一个 Gradle 配置文件来显式指定 Java 路径：

1.  在主目录中创建一个 Gradle 属性文件：

    
```sh
touch ~/.gradle/gradle.properties
```

2.  在 **gradle.properties** 文件中加入下面这一行，把路径替换为你实际的 Java 安装路径：

    ```bash gradle.properties
    java.home=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
    ```

3.  如果项目目录中已有 `.gradle` 文件夹，删除它并在 Android Studio 中重新打开项目：

    
```sh
rm -rf .gradle
```

这应该能解决 Android Studio 检测不到 JDK 安装的问题。

##### Windows

下载 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio Setup**，在 **Select components to install** 下选择 Android Studio 和 Android Virtual Device，然后点击 **Next**。

在 Android Studio Setup Wizard 的 **Install Type** 下选择 **Standard** 并点击 **Next**。

Android Studio Setup Wizard 会让你确认设置，例如 Android SDK、platform-tools 的版本等。确认后点击 **Next**。

在下一个窗口中，接受所有可用组件的许可协议。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

工具安装完成后，配置 `ANDROID_HOME` 环境变量。进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量**，点击 **新建** 创建一个名为 `ANDROID_HOME` 的用户变量，其值为你的 Android SDK 路径：

**如何找到已安装的 SDK 位置？**

默认情况下，Android SDK 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk
```

要手动在 Android Studio 中查看 SDK 位置，进入 **Settings** > **Languages & Frameworks** > **Android SDK**，查看 **Android SDK Location** 旁显示的路径。

要验证新的环境变量已加载，打开 **PowerShell** 并粘贴以下命令：

```sh
Get-ChildItem -Path Env:
```

该命令会输出所有用户环境变量。在列表中查看 `ANDROID_HOME` 是否已添加。

要把 platform-tools 加入 Path，进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量** > **Path** > **编辑** > **新建**，把 platform-tools 的路径加入列表，如下图所示：

**如何找到已安装的 platform-tools 位置**

默认情况下，platform-tools 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk\platform-tools
```

最后，确认你可以在 PowerShell 中运行 `adb`。例如运行 `adb --version` 查看系统当前使用的 `adb` 版本。

### 在 Android 设备上运行应用

#### 安装 expo-dev-client

在项目根目录中运行以下命令：

```sh
npx expo install expo-dev-client
yarn expo install expo-dev-client
pnpm expo install expo-dev-client
bun expo install expo-dev-client
```

#### 启用 USB 调试

大多数 Android 设备默认只能安装和运行从 Google Play 下载的应用。开发期间要安装自己的应用，需要在设备上启用 USB 调试。

要在设备上启用 USB 调试，首先需要打开“开发者选项”菜单：进入 **设置** > **关于手机** > **软件信息**，然后连续点击底部的 `Build number` 七次。之后就可以回到 **设置** > **开发者选项** 启用“USB 调试”。

#### 通过 USB 连接设备

用 USB 数据线把 Android 设备连接到电脑。

在终端中运行 `adb devices`，确认设备能正确连接到 ADB（Android Debug Bridge）。你应该能看到自己的设备，其旁边标注 `device`。例如：

```sh
adb devices
List of devices attached
8AHX0T32K	device
```

#### 运行应用

在终端中运行以下命令：

```sh
npx expo run:android
yarn expo run:android
pnpm expo run:android
bun expo run:android
```

> 该命令会在构建应用后启动开发服务器。你可以跳过下一页中的 `npx expo start`。

---

## 使用 Expo Go 的 Android Emulator

### 配置使用 Expo Go 的 Android Emulator

### 配置 Android Studio

##### macOS

下载并安装 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio** 应用。首次启动时会出现 **Android Studio Setup Wizard**。在 **Welcome** 屏幕点击 **Next**，然后在 **Install Type** 下选择 **Standard** 并点击 **Next**。

确认设置后点击 **Next**，然后接受许可协议并再次点击 **Next**。向导会下载并安装 Android SDK 及其工具。安装完成后点击 **Finish**。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

复制或记住 **Android SDK Location** 框中列出的路径。

把以下内容加入你的 **~/.zprofile** 或 **~/.zshrc** 配置文件（如果你使用 bash，则加入 **~/.bash_profile** 或 **~/.bashrc**）：

```sh
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

在当前 shell 中重新加载路径环境变量：

```sh
source $HOME/.zshrc
source $HOME/.bashrc
```

最后，确认你可以在终端中运行 `adb`。

**排查：Android Studio 无法识别 JDK**

如果 Android Studio 无法识别你用 Homebrew 安装的 JDK，可以创建一个 Gradle 配置文件来显式指定 Java 路径：

1.  在主目录中创建一个 Gradle 属性文件：

    
```sh
touch ~/.gradle/gradle.properties
```

2.  在 **gradle.properties** 文件中加入下面这一行，把路径替换为你实际的 Java 安装路径：

    ```bash gradle.properties
    java.home=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
    ```

3.  如果项目目录中已有 `.gradle` 文件夹，删除它并在 Android Studio 中重新打开项目：

    
```sh
rm -rf .gradle
```

这应该能解决 Android Studio 检测不到 JDK 安装的问题。

##### Windows

下载 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio Setup**，在 **Select components to install** 下选择 Android Studio 和 Android Virtual Device，然后点击 **Next**。

在 Android Studio Setup Wizard 的 **Install Type** 下选择 **Standard** 并点击 **Next**。

Android Studio Setup Wizard 会让你确认设置，例如 Android SDK、platform-tools 的版本等。确认后点击 **Next**。

在下一个窗口中，接受所有可用组件的许可协议。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

工具安装完成后，配置 `ANDROID_HOME` 环境变量。进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量**，点击 **新建** 创建一个名为 `ANDROID_HOME` 的用户变量，其值为你的 Android SDK 路径：

**如何找到已安装的 SDK 位置？**

默认情况下，Android SDK 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk
```

要手动在 Android Studio 中查看 SDK 位置，进入 **Settings** > **Languages & Frameworks** > **Android SDK**，查看 **Android SDK Location** 旁显示的路径。

要验证新的环境变量已加载，打开 **PowerShell** 并粘贴以下命令：

```sh
Get-ChildItem -Path Env:
```

该命令会输出所有用户环境变量。在列表中查看 `ANDROID_HOME` 是否已添加。

要把 platform-tools 加入 Path，进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量** > **Path** > **编辑** > **新建**，把 platform-tools 的路径加入列表，如下图所示：

**如何找到已安装的 platform-tools 位置**

默认情况下，platform-tools 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk\platform-tools
```

最后，确认你可以在 PowerShell 中运行 `adb`。例如运行 `adb --version` 查看系统当前使用的 `adb` 版本。

### 配置模拟器

在 Android Studio 主界面点击 **More Actions**，然后在下拉菜单中选择 **Virtual Device Manager**。

点击工具栏中的 **+**。

在 **Add device** 下选择你想模拟的硬件类型。我们建议针对多种设备测试，但如果你不确定从哪里开始，Pixel 系列中最新的一款是不错的选择。

选择一个要在模拟器上加载的操作系统版本（通常是某个系统镜像），必要时下载该镜像。

按需修改其他设置，然后点击 **Finish** 创建模拟器。之后你可以随时在 **Device Manager** 窗口中点击播放按钮运行该模拟器。

### 安装 Expo Go

当你在[开始开发](./start-developing.md)页面用 `npx expo start` 启动开发服务器后，按 A 即可打开 Android Emulator。Expo CLI 会自动安装 Expo Go。

---

## 使用开发构建（Expo Build）的 Android Emulator

### 配置使用开发构建的 Android Emulator

### 配置 Android Studio

##### macOS

下载并安装 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio** 应用。首次启动时会出现 **Android Studio Setup Wizard**。在 **Welcome** 屏幕点击 **Next**，然后在 **Install Type** 下选择 **Standard** 并点击 **Next**。

确认设置后点击 **Next**，然后接受许可协议并再次点击 **Next**。向导会下载并安装 Android SDK 及其工具。安装完成后点击 **Finish**。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

复制或记住 **Android SDK Location** 框中列出的路径。

把以下内容加入你的 **~/.zprofile** 或 **~/.zshrc** 配置文件（如果你使用 bash，则加入 **~/.bash_profile** 或 **~/.bashrc**）：

```sh
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

在当前 shell 中重新加载路径环境变量：

```sh
source $HOME/.zshrc
source $HOME/.bashrc
```

最后，确认你可以在终端中运行 `adb`。

**排查：Android Studio 无法识别 JDK**

如果 Android Studio 无法识别你用 Homebrew 安装的 JDK，可以创建一个 Gradle 配置文件来显式指定 Java 路径：

1.  在主目录中创建一个 Gradle 属性文件：

    
```sh
touch ~/.gradle/gradle.properties
```

2.  在 **gradle.properties** 文件中加入下面这一行，把路径替换为你实际的 Java 安装路径：

    ```bash gradle.properties
    java.home=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
    ```

3.  如果项目目录中已有 `.gradle` 文件夹，删除它并在 Android Studio 中重新打开项目：

    
```sh
rm -rf .gradle
```

这应该能解决 Android Studio 检测不到 JDK 安装的问题。

##### Windows

下载 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio Setup**，在 **Select components to install** 下选择 Android Studio 和 Android Virtual Device，然后点击 **Next**。

在 Android Studio Setup Wizard 的 **Install Type** 下选择 **Standard** 并点击 **Next**。

Android Studio Setup Wizard 会让你确认设置，例如 Android SDK、platform-tools 的版本等。确认后点击 **Next**。

在下一个窗口中，接受所有可用组件的许可协议。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

工具安装完成后，配置 `ANDROID_HOME` 环境变量。进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量**，点击 **新建** 创建一个名为 `ANDROID_HOME` 的用户变量，其值为你的 Android SDK 路径：

**如何找到已安装的 SDK 位置？**

默认情况下，Android SDK 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk
```

要手动在 Android Studio 中查看 SDK 位置，进入 **Settings** > **Languages & Frameworks** > **Android SDK**，查看 **Android SDK Location** 旁显示的路径。

要验证新的环境变量已加载，打开 **PowerShell** 并粘贴以下命令：

```sh
Get-ChildItem -Path Env:
```

该命令会输出所有用户环境变量。在列表中查看 `ANDROID_HOME` 是否已添加。

要把 platform-tools 加入 Path，进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量** > **Path** > **编辑** > **新建**，把 platform-tools 的路径加入列表，如下图所示：

**如何找到已安装的 platform-tools 位置**

默认情况下，platform-tools 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk\platform-tools
```

最后，确认你可以在 PowerShell 中运行 `adb`。例如运行 `adb --version` 查看系统当前使用的 `adb` 版本。

### 配置模拟器

在 Android Studio 主界面点击 **More Actions**，然后在下拉菜单中选择 **Virtual Device Manager**。

点击工具栏中的 **+**。

在 **Add device** 下选择你想模拟的硬件类型。我们建议针对多种设备测试，但如果你不确定从哪里开始，Pixel 系列中最新的一款是不错的选择。

选择一个要在模拟器上加载的操作系统版本（通常是某个系统镜像），必要时下载该镜像。

按需修改其他设置，然后点击 **Finish** 创建模拟器。之后你可以随时在 **Device Manager** 窗口中点击播放按钮运行该模拟器。

### 创建开发构建

#### 安装 EAS CLI

要构建应用，你需要安装 EAS CLI。在终端中运行以下命令即可安装：

```sh
npm install --global eas-cli
yarn global add eas-cli
pnpm add --global eas-cli
bun add --global eas-cli
```

#### 创建 Expo 账户并登录

要构建应用，你需要创建 Expo 账户并登录 EAS CLI。

1. [注册](https://expo.dev/signup)一个 Expo 账户。
2. 在终端中运行以下命令登录 EAS CLI：
   
```sh
eas login
```

#### 配置你的项目

运行以下命令在项目中创建一个 **eas.json** 文件：

```sh
eas build:configure
```

#### 创建构建

运行以下命令创建开发构建：

```sh
eas build --platform android --profile development
```

#### 在模拟器上安装开发构建

构建完成后，CLI 会提示你把它自动下载并安装到 Android Emulator 上。出现提示时按 Y，即可直接安装到模拟器。

如果错过了这个提示，你可以从终端中给出的链接下载构建，然后把它拖放到 Android Emulator 上安装。

---

## 使用开发构建（本地）的 Android Emulator

### 配置使用开发构建的 Android Emulator

### 安装 JDK

##### macOS

##### macOS 前置条件

使用 [Homebrew](https://brew.sh/) 之类的包管理器安装以下依赖。

##### 在 macOS 上安装依赖

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

使用 Homebrew 之类的工具[安装 Watchman](https://facebook.github.io/watchman/docs/install#macos)：

```sh
brew install watchman
```

使用 Homebrew 安装名为 Azul Zulu 的 OpenJDK 发行版。该发行版同时为 Apple Silicon 和 Intel Mac 提供 JDK。

在终端中运行以下命令：

```sh
brew install --cask zulu@17
```

安装 JDK 后，在 **~/.bash_profile**（如果使用 Zsh，则是 **~/.zshrc**）中加入 `JAVA_HOME` 环境变量：

```bash
export JAVA_HOME=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
```

##### Windows

##### Windows 前置条件

使用 [Chocolatey](https://chocolatey.org/) 之类的包管理器安装以下依赖。

##### 在 Windows 上安装依赖

安装 [Java SE Development Kit (JDK)](https://openjdk.org/)：

```sh
choco install -y microsoft-openjdk17
```

##### Linux

##### 在 Linux 上安装依赖

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

按 [Watchman 文档中的说明](https://facebook.github.io/watchman/docs/install#linux)从源码编译并安装它。

安装 [Java SE Development Kit (JDK)](https://openjdk.org/)：

你可以从 [AdoptOpenJDK](https://adoptopenjdk.net/) 或系统包管理器下载并安装 [OpenJDK@17](http://openjdk.java.net/)。

### 配置 Android Studio

##### macOS

下载并安装 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio** 应用。首次启动时会出现 **Android Studio Setup Wizard**。在 **Welcome** 屏幕点击 **Next**，然后在 **Install Type** 下选择 **Standard** 并点击 **Next**。

确认设置后点击 **Next**，然后接受许可协议并再次点击 **Next**。向导会下载并安装 Android SDK 及其工具。安装完成后点击 **Finish**。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

复制或记住 **Android SDK Location** 框中列出的路径。

把以下内容加入你的 **~/.zprofile** 或 **~/.zshrc** 配置文件（如果你使用 bash，则加入 **~/.bash_profile** 或 **~/.bashrc**）：

```sh
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

在当前 shell 中重新加载路径环境变量：

```sh
source $HOME/.zshrc
source $HOME/.bashrc
```

最后，确认你可以在终端中运行 `adb`。

**排查：Android Studio 无法识别 JDK**

如果 Android Studio 无法识别你用 Homebrew 安装的 JDK，可以创建一个 Gradle 配置文件来显式指定 Java 路径：

1.  在主目录中创建一个 Gradle 属性文件：

    
```sh
touch ~/.gradle/gradle.properties
```

2.  在 **gradle.properties** 文件中加入下面这一行，把路径替换为你实际的 Java 安装路径：

    ```bash gradle.properties
    java.home=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
    ```

3.  如果项目目录中已有 `.gradle` 文件夹，删除它并在 Android Studio 中重新打开项目：

    
```sh
rm -rf .gradle
```

这应该能解决 Android Studio 检测不到 JDK 安装的问题。

##### Windows

下载 [Android Studio](https://developer.android.com/studio)。

打开 **Android Studio Setup**，在 **Select components to install** 下选择 Android Studio 和 Android Virtual Device，然后点击 **Next**。

在 Android Studio Setup Wizard 的 **Install Type** 下选择 **Standard** 并点击 **Next**。

Android Studio Setup Wizard 会让你确认设置，例如 Android SDK、platform-tools 的版本等。确认后点击 **Next**。

在下一个窗口中，接受所有可用组件的许可协议。

默认情况下，Android Studio 会安装最新版本的 Android SDK。但编译 React Native 应用需要 Android 17（CinnamonBun）SDK。

打开 Android Studio，进入 **Settings** > **Languages & Frameworks** > **Android SDK**。在 **SDK Platforms** 标签页中勾选 **Show package details**，然后在 API level 37.0 的 **Android 17.0 (“CinnamonBun”)** 分组下，勾选 **Android SDK Platform 37.0** 和 **Sources for Android 37.0**。

接着点击 **SDK Tools** 标签页，确认你至少安装了一个版本的 **Android SDK Build-Tools** 和 **Android Emulator**。

工具安装完成后，配置 `ANDROID_HOME` 环境变量。进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量**，点击 **新建** 创建一个名为 `ANDROID_HOME` 的用户变量，其值为你的 Android SDK 路径：

**如何找到已安装的 SDK 位置？**

默认情况下，Android SDK 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk
```

要手动在 Android Studio 中查看 SDK 位置，进入 **Settings** > **Languages & Frameworks** > **Android SDK**，查看 **Android SDK Location** 旁显示的路径。

要验证新的环境变量已加载，打开 **PowerShell** 并粘贴以下命令：

```sh
Get-ChildItem -Path Env:
```

该命令会输出所有用户环境变量。在列表中查看 `ANDROID_HOME` 是否已添加。

要把 platform-tools 加入 Path，进入 **Windows 控制面板** > **用户账户** > **用户账户**（再次进入）> **更改我的环境变量** > **Path** > **编辑** > **新建**，把 platform-tools 的路径加入列表，如下图所示：

**如何找到已安装的 platform-tools 位置**

默认情况下，platform-tools 安装在以下位置：

```bash
%LOCALAPPDATA%\Android\Sdk\platform-tools
```

最后，确认你可以在 PowerShell 中运行 `adb`。例如运行 `adb --version` 查看系统当前使用的 `adb` 版本。

### 配置模拟器

在 Android Studio 主界面点击 **More Actions**，然后在下拉菜单中选择 **Virtual Device Manager**。

点击工具栏中的 **+**。

在 **Add device** 下选择你想模拟的硬件类型。我们建议针对多种设备测试，但如果你不确定从哪里开始，Pixel 系列中最新的一款是不错的选择。

选择一个要在模拟器上加载的操作系统版本（通常是某个系统镜像），必要时下载该镜像。

按需修改其他设置，然后点击 **Finish** 创建模拟器。之后你可以随时在 **Device Manager** 窗口中点击播放按钮运行该模拟器。

### 在 Android Emulator 上运行应用

#### 安装 expo-dev-client

在项目根目录中运行以下命令：

```sh
npx expo install expo-dev-client
yarn expo install expo-dev-client
pnpm expo install expo-dev-client
bun expo install expo-dev-client
```

在终端中运行以下命令：

```sh
npx expo run:android
yarn expo run:android
pnpm expo run:android
bun expo run:android
```

> 该命令会在构建应用后启动开发服务器。你可以跳过下一页中的 `npx expo start`。

---

## 使用 Expo Go 的 iOS 设备

### 配置使用 Expo Go 的 iOS 设备

#### 加入 Apple Developer Program

要在 iOS 设备上安装 Expo Go，你需要有 Apple Developer Program 的有效订阅。请在[此处注册 Apple Developer Program](https://developer.apple.com/programs/)。

#### 为 iOS 构建 Expo Go

运行以下命令构建 Expo Go：

```sh
npx eas-cli@latest go
```

#### 安装 TestFlight

下载并安装 [TestFlight 应用](https://apps.apple.com/us/app/testflight/id899247664)。你也可以在 iOS 设备上扫描下方二维码：

下载链接：[https://apps.apple.com/us/app/testflight/id899247664](https://apps.apple.com/us/app/testflight/id899247664)

#### 把自己添加为测试者

1. 访问 [App Store Connect](https://appstoreconnect.apple.com)。
2. 选择 Expo Go 应用。
3. 进入 “TestFlight” 标签页。
4. 把你的 Apple ID 邮箱添加为内部测试者。

完成之后，你会收到一封加入 TestFlight beta 的邮件邀请。接受邀请后，就可以在 iOS 设备上安装 Expo Go 了。

#### 登录 Expo CLI 与 Expo Go

在实体 iOS 设备上，只有当 Expo CLI 与 Expo Go 登录同一个 Expo 账户时，Expo Go 才会打开开发服务器上的项目。如果你还没有账户，可以创建一个免费的 [Expo 账户](https://expo.dev/signup)。

在你的电脑上登录 Expo CLI：

```sh
npx expo login
```

然后在设备上打开 Expo Go，点右上角的账户图标，用同一个账户登录。如果 Expo Go 显示账户错误，见 [Expo Go 需要登录](https://docs.expo.dev/troubleshooting/expo-go-sign-in-required.md)。

---

## 使用开发构建（Expo Build）的 iOS 设备

### 配置使用开发构建的 iOS 设备

#### 加入 Apple Developer Program

要在 iOS 设备上安装开发构建，你需要有 Apple Developer Program 的有效订阅。请在[此处注册 Apple Developer Program](https://developer.apple.com/programs/)。

#### 安装 EAS CLI

要构建应用，你需要安装 EAS CLI。在终端中运行以下命令即可安装：

```sh
npm install --global eas-cli
yarn global add eas-cli
pnpm add --global eas-cli
bun add --global eas-cli
```

#### 创建 Expo 账户并登录

接下来，你需要创建 Expo 账户并登录 EAS CLI。

1. [注册](https://expo.dev/signup)一个 Expo 账户。
2. 在终端中运行以下命令登录 EAS CLI：
   
```sh
eas login
```

#### 配置你的项目

运行以下命令在项目中创建一个 **eas.json** 文件：

```sh
eas build:configure
```

#### 创建 ad hoc 描述文件

要在 iOS 设备上安装开发构建，你需要创建 ad hoc 描述文件。在终端中运行以下命令创建：

```sh
eas device:create
```

#### 创建开发构建

运行以下命令创建开发构建：

```sh
eas build --platform ios --profile development
```

#### 在设备上安装开发构建

构建完成后，扫描终端中的二维码，当它出现在相机应用中时点击 **Open with iTunes**。或者也可以在设备上打开终端中显示的链接。

确认安装后，应用会出现在设备的应用库中。

#### 打开开发者模式

1. 打开 **设置** > **隐私与安全性**，向下滚动到 **开发者模式** 一项并进入。
2. 点开关启用 **开发者模式**。启用后，系统会弹出提示，警告开发者模式会降低设备安全性。要继续启用 **开发者模式**，点击提示中的 **重新启动** 按钮。
3. 设备重启并解锁后，会弹出提示确认你要启用开发者模式。点击 **打开**，并按提示输入设备密码。

> 另外，如果你在 Mac 上安装了 Xcode，也可以用 Xcode [启用 iOS 开发者模式](https://docs.expo.dev/guides/ios-developer-mode.md#connect-an-ios-device-with-a-mac)。

---

## 使用开发构建（本地）的 iOS 设备

### 配置使用开发构建的 iOS 设备

### 配置 Xcode 与 Watchman

#### 安装 Xcode

打开 Mac App Store，搜索 [Xcode](https://apps.apple.com/us/app/xcode/id497799835)，点击 **安装**（如果已安装则点击 **更新**）。

#### 安装 Xcode 命令行工具

打开 Xcode，在 Xcode 菜单中选择 **Settings...**（或按 cmd ⌘ + ,）。在侧栏中选择 **Locations**，然后在 **Command Line Tools** 下拉列表中选择最新版本以安装工具。

#### 在 Xcode 中安装 iOS 模拟器

要安装 iOS 模拟器，打开 **Xcode > Settings... > Components**，在 **Platform Support > iOS ...** 下点击 **Get**。

#### 安装 Watchman

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

[Watchman](https://facebook.github.io/watchman/docs/install#macos) 是一个监视文件系统变化的工具，安装后能带来更好的性能。你可以这样安装：

```sh
brew update
brew install watchman
```

### 配置你的项目

#### 安装 expo-dev-client

在项目根目录中运行以下命令：

```sh
npx expo install expo-dev-client
yarn expo install expo-dev-client
pnpm expo install expo-dev-client
bun expo install expo-dev-client
```

#### 通过 USB 连接设备并启用开发者模式

1. 用 USB 数据线把 iOS 设备连接到 Mac。解锁设备，如有提示则点击 **信任**。

2. 打开 Xcode，从菜单栏选择 **Xcode** > **Open Developer Tool** > **Device Hub**。你会看到启用开发者模式的提示。

3. 在 iOS 设备上打开 **设置** > **隐私与安全性**，向下滚动到 **开发者模式** 一项并进入。

4. 点开关启用 **开发者模式**。启用后，系统会弹出提示，警告开发者模式会降低设备安全性。要继续启用 **开发者模式**，点击提示中的 **重新启动** 按钮。

5. 设备重启并解锁后，会弹出提示确认你要启用开发者模式。点击 **打开**，并按提示输入设备密码。

#### 在设备上运行项目

1. 把根目录 **app.json** 文件中的 `ios.bundleIdentifier` 改成一个唯一值，好让 Xcode 为应用签名步骤生成描述文件。

2. 在项目根目录运行以下命令，并从列表中选择你接入的设备：

```sh
npx expo run:ios --device
yarn expo run:ios --device
pnpm expo run:ios --device
bun expo run:ios --device
```

> 该命令会在构建应用后启动开发服务器。你可以跳过下一页中的 `npx expo start`。

---

## 使用 Expo Go 的 iOS Simulator

### 配置使用 Expo Go 的 iOS Simulator

### 配置 Xcode

#### 安装 Xcode

打开 Mac App Store，搜索 [Xcode](https://apps.apple.com/us/app/xcode/id497799835)，点击 **安装**（如果已安装则点击 **更新**）。

#### 安装 Xcode 命令行工具

打开 Xcode，在 Xcode 菜单中选择 **Settings...**（或按 cmd ⌘ + ,）。在侧栏中选择 **Locations**，然后在 **Command Line Tools** 下拉列表中选择最新版本以安装工具。

#### 在 Xcode 中安装 iOS 模拟器

要安装 iOS 模拟器，打开 **Xcode > Settings... > Components**，在 **Platform Support > iOS ...** 下点击 **Get**。

#### 安装 Watchman

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

[Watchman](https://facebook.github.io/watchman/docs/install#macos) 是一个监视文件系统变化的工具，安装后能带来更好的性能。你可以这样安装：

```sh
brew update
brew install watchman
```

### 安装 Expo Go

当你在[开始开发](./start-developing.md)页面用 `npx expo start` 启动开发服务器后，按 I 即可打开 iOS 模拟器。Expo CLI 会自动安装 Expo Go。

---

## 使用开发构建（Expo Build）的 iOS Simulator

### 配置使用开发构建的 iOS Simulator

### 配置 Xcode

#### 安装 Xcode

打开 Mac App Store，搜索 [Xcode](https://apps.apple.com/us/app/xcode/id497799835)，点击 **安装**（如果已安装则点击 **更新**）。

#### 安装 Xcode 命令行工具

打开 Xcode，在 Xcode 菜单中选择 **Settings...**（或按 cmd ⌘ + ,）。在侧栏中选择 **Locations**，然后在 **Command Line Tools** 下拉列表中选择最新版本以安装工具。

#### 在 Xcode 中安装 iOS 模拟器

要安装 iOS 模拟器，打开 **Xcode > Settings... > Components**，在 **Platform Support > iOS ...** 下点击 **Get**。

#### 安装 Watchman

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

[Watchman](https://facebook.github.io/watchman/docs/install#macos) 是一个监视文件系统变化的工具，安装后能带来更好的性能。你可以这样安装：

```sh
brew update
brew install watchman
```

### 创建开发构建

#### 安装 EAS CLI

要构建应用，你需要安装 EAS CLI。在终端中运行以下命令即可安装：

```sh
npm install --global eas-cli
yarn global add eas-cli
pnpm add --global eas-cli
bun add --global eas-cli
```

#### 创建 Expo 账户并登录

接下来，你需要创建 Expo 账户并登录 EAS CLI。

1. [注册](https://expo.dev/signup)一个 Expo 账户。
2. 在终端中运行以下命令登录 EAS CLI：
   
```sh
eas login
```

#### 配置你的项目

运行以下命令在项目中创建一个 **eas.json** 文件：

```sh
eas build:configure
```

#### 调整构建配置

要创建兼容模拟器的开发构建，你需要在 **eas.json** 中更新构建配置，把 `ios.simulator` 属性设为 `true`：

```json eas.json
{
  "build": {
    "development": {
      "developmentClient": true,
      "distribution": "internal",
      /* @info */
      "ios": {
        "simulator": true
      }
      /* @end */
    }
  }
}
```

#### 创建开发构建

运行以下命令创建开发构建：

```sh
eas build --platform ios --profile development
```

#### 在模拟器上安装开发构建

构建完成后，CLI 会提示你把它自动下载并安装到 iOS 模拟器上。出现提示时按 Y，即可直接安装到模拟器。

如果错过了这个提示，你可以从终端中给出的链接下载构建，然后把它拖放到 iOS 模拟器上安装。

---

## 使用开发构建（本地）的 iOS Simulator

### 配置使用开发构建的 iOS Simulator

### 配置 Xcode 与 Watchman

#### 安装 Xcode

打开 Mac App Store，搜索 [Xcode](https://apps.apple.com/us/app/xcode/id497799835)，点击 **安装**（如果已安装则点击 **更新**）。

#### 安装 Xcode 命令行工具

打开 Xcode，在 Xcode 菜单中选择 **Settings...**（或按 cmd ⌘ + ,）。在侧栏中选择 **Locations**，然后在 **Command Line Tools** 下拉列表中选择最新版本以安装工具。

#### 在 Xcode 中安装 iOS 模拟器

要安装 iOS 模拟器，打开 **Xcode > Settings... > Components**，在 **Platform Support > iOS ...** 下点击 **Get**。

#### 安装 Watchman

> **info** 只有 SDK 55 及更早版本的项目才需要安装 Watchman。

[Watchman](https://facebook.github.io/watchman/docs/install#macos) 是一个监视文件系统变化的工具，安装后能带来更好的性能。你可以这样安装：

```sh
brew update
brew install watchman
```

### 在 iOS Simulator 上运行应用

#### 安装 expo-dev-client

在项目根目录中运行以下命令：

```sh
npx expo install expo-dev-client
yarn expo install expo-dev-client
pnpm expo install expo-dev-client
bun expo install expo-dev-client
```

在终端中运行以下命令：

```sh
npx expo run:ios
yarn expo run:ios
pnpm expo run:ios
bun expo run:ios
```

> 该命令会在构建应用后启动开发服务器。你可以跳过下一页中的 `npx expo start`。

## 下一步

你已经有了一个项目和一套开发环境，现在可以开始开发了。
