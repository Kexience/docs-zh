---
source_url: https://reactnative.dev/docs/set-up-your-environment
source_hash: sha256:61630faf93648787c35cddfe2763cdc723174ff5b3e89435a1f51e7b5bdaea81
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 搭建你的环境

在本指南中，你将学习如何搭建环境，以便使用 Android Studio 和 Xcode 运行你的项目。这样你就可以使用 Android 模拟器和 iOS 模拟器进行开发、在本地构建应用等等。

:::info
本指南需要 Android Studio 或 Xcode。如果你已经安装了其中之一，应该能在几分钟内开始运行。如果尚未安装，预计需要花大约一小时安装和配置它们。

#### 是否必须搭建环境？

如果你使用[框架（Framework）](architecture/glossary.md#react-native-framework)，则不需要搭建环境。使用 React Native 框架时，你无需设置 Android Studio 或 Xcode，因为它会替你构建原生应用

如果你有某些限制导致无法使用框架，或者你想编写自己的框架，那么在本地搭建环境就是必需的。环境搭建完成后，了解如何[不使用框架开始上手](./getting-started-without-a-framework.md)。

:::

#### 开发操作系统

#### macOS

#### 目标操作系统

#### Android

## 安装依赖

你需要 Node、Watchman、React Native 命令行界面、JDK 和 Android Studio。

虽然你可以使用任意编辑器开发应用，但你需要安装 Android Studio，以便配置为 Android 构建 React Native 应用所需的工具。

### Node 与 Watchman

我们建议使用 [Homebrew](https://brew.sh/) 安装 Node 和 Watchman。安装 Homebrew 后，在终端中运行以下命令：

```shell
brew install node
brew install watchman
```

如果你已经在系统中安装了 Node，请确认它是 Node 22.11.0 或更高版本。

[Watchman](https://facebook.github.io/watchman) 是 Facebook 推出的用于监视文件系统变化的工具。强烈建议你安装它以获得更好的性能。

### Java 开发工具包

我们建议使用 [Homebrew](https://brew.sh/) 安装名为 Azul **Zulu** 的 OpenJDK 发行版。安装 Homebrew 后，在终端中运行以下命令：

```shell
brew install --cask zulu@17

# Get path to where cask was installed to find the JDK installer
brew info --cask zulu@17

# ==> zulu@17: <version number>
# https://www.azul.com/downloads/
# Installed
# /opt/homebrew/Caskroom/zulu@17/<version number> (185.8MB) (note that the path is /usr/local/Caskroom on non-Apple Silicon Macs)
# Installed using the formulae.brew.sh API on 2024-06-06 at 10:00:00

# Navigate to the folder
open /opt/homebrew/Caskroom/zulu@17/<version number> # or /usr/local/Caskroom/zulu@17/<version number>
```

打开 Finder 后，双击 `Double-Click to Install Azul Zulu JDK 17.pkg` 包来安装 JDK。

安装 JDK 后，在 `~/.zshrc`（或 `~/.bash_profile`）中添加或更新 `JAVA_HOME` 环境变量。

如果按上述步骤操作，JDK 很可能位于 `/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home`：

```shell
export JAVA_HOME=/Library/Java/JavaVirtualMachines/zulu-17.jdk/Contents/Home
```

Zulu OpenJDK 发行版提供适用于 **Intel 和 M1 Mac** 的 JDK。与使用基于 Intel 的 JDK 相比，这能确保你在 M1 Mac 上构建得更快。

如果你已经在系统中安装了 JDK，我们建议使用 JDK 17。使用更高的 JDK 版本可能会遇到问题。

### Android 开发环境

如果你是 Android 开发新手，搭建开发环境可能会有些繁琐。如果你已经熟悉 Android 开发，可能需要配置一些内容。无论哪种情况，都请务必仔细遵循接下来的几个步骤。

#### 1. 安装 Android Studio

[下载并安装 Android Studio](https://developer.android.com/studio)。在 Android Studio 安装向导中，确保勾选以下所有项目旁的复选框：

- `Android SDK`
- `Android SDK Platform`
- `Android Virtual Device`

然后点击“Next”安装所有这些组件。

:::note
如果复选框是灰色的，你之后还有机会安装这些组件。
:::

设置完成后，你会看到欢迎界面，此时继续下一步。

#### 2. 安装 Android SDK

Android Studio 默认会安装最新的 Android SDK。但是，构建包含原生代码的 React Native 应用需要特别是 `Android 15 (VanillaIceCream)` 这个 SDK。其他 Android SDK 可以通过 Android Studio 中的 SDK Manager 安装。

为此，打开 Android Studio，点击“More Actions”按钮并选择“SDK Manager”。

![Android Studio 欢迎界面](https://reactnative.dev/docs/assets/GettingStartedAndroidStudioWelcomeMacOS.png)

:::tip
SDK Manager 也可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到。
:::

在 SDK Manager 中选择“SDK Platforms”标签页，然后勾选右下角的“Show Package Details”复选框。找到并展开 `Android 15 (VanillaIceCream)` 条目，然后确保勾选以下项目：

- `Android SDK Platform 35`
- `Intel x86 Atom_64 System Image` 或 `Google APIs Intel x86 Atom System Image` 或（适用于 Apple M1 Silicon）`Google APIs ARM 64 v8a System Image`

接着，选择“SDK Tools”标签页，并同样勾选这里的“Show Package Details”复选框。找到并展开“Android SDK Build-Tools”条目，然后确保选中 `36.0.0` 和 `Android SDK Command-line Tools (latest)`。

最后，点击“Apply”下载并安装 Android SDK 及相关构建工具。

#### 3. 配置 ANDROID_HOME 环境变量

React Native 工具需要设置一些环境变量，才能构建包含原生代码的应用。

将以下行添加到你的 `~/.zprofile` 或 `~/.zshrc`（如果你使用 `bash`，则添加到 `~/.bash_profile` 或 `~/.bashrc`）配置文件中：

```shell
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

运行 `source ~/.zprofile`（对于 `bash` 则是 `source ~/.bash_profile`）将配置加载到当前 shell。运行 `echo $ANDROID_HOME` 验证 ANDROID_HOME 已设置，并运行 `echo $PATH` 验证相应目录已添加到你的路径中。

:::note
请确保你使用了正确的 Android SDK 路径。你可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到 SDK 的实际位置。
:::

## 准备 Android 设备

你需要一台 Android 设备来运行 React Native Android 应用。这可以是物理 Android 设备，或者更常见的是，你可以使用 Android 虚拟设备（AVD），它能在你的电脑上模拟 Android 设备。

无论哪种方式，你都需要准备好设备以便在开发中运行 Android 应用。

### 使用物理设备

如果你有物理 Android 设备，可以用 USB 线将其连接到电脑，按照[这里](./running-on-device.md)的说明操作，用它代替 AVD 进行开发。

### 使用虚拟设备

如果你使用 Android Studio 打开 `./AwesomeProject/android`，则可以通过在 Android Studio 中打开“AVD Manager”看到可用的 Android 虚拟设备（AVD）列表。寻找如下所示的图标：

![Android Studio AVD Manager](https://reactnative.dev/docs/assets/GettingStartedAndroidStudioAVD.svg)

如果你最近才安装 Android Studio，很可能需要[创建一个新的 AVD](https://developer.android.com/studio/run/managing-avds.html)。选择“Create Virtual Device...”，然后从列表中选择任意手机并点击“Next”，接着选择 **VanillaIceCream** API Level 35 镜像。

点击“Next”然后点击“Finish”创建你的 AVD。此时你应该可以点击 AVD 旁边的绿色三角形按钮来启动它。

### 就是这样！

恭喜！你已成功搭建好开发环境。

## 接下来做什么？

- 如果你想把这套新的 React Native 代码添加到已有应用中，请查看[集成指南](./integration-with-existing-apps.md)。
- 如果你想进一步了解 React Native，请查看 [React Native 简介](./getting-started.md)。

#### iOS

## 安装依赖

你需要 Node、Watchman、React Native 命令行界面、Xcode 和 CocoaPods。

虽然你可以使用任意编辑器开发应用，但你需要安装 Xcode，以便配置为 iOS 构建 React Native 应用所需的工具。

### Node 与 Watchman

我们建议使用 [Homebrew](https://brew.sh/) 安装 Node 和 Watchman。安装 Homebrew 后，在终端中运行以下命令：

```shell
brew install node
brew install watchman
```

如果你已经在系统中安装了 Node，请确认它是 Node 22.11.0 或更高版本。

[Watchman](https://facebook.github.io/watchman) 是 Facebook 推出的用于监视文件系统变化的工具。强烈建议你安装它以获得更好的性能。

### Xcode

请使用**最新版本**的 Xcode。

安装 Xcode 最简单的方式是通过 [Mac App Store](https://apps.apple.com/us/app/xcode/id497799835)。安装 Xcode 还会安装 iOS 模拟器以及构建 iOS 应用所需的所有工具。

#### 命令行工具

你还需要安装 Xcode 命令行工具。打开 Xcode，然后从 Xcode 菜单中选择 **Settings...（或 Preferences...）**。进入 Locations 面板，在 Command Line Tools 下拉列表中选择最新版本以安装这些工具。

![Xcode 命令行工具配置](https://reactnative.dev/docs/assets/GettingStartedXcodeCommandLineTools.png)

#### 在 Xcode 中安装 iOS 模拟器

要安装模拟器，请打开 **Xcode > Settings...（或 Preferences...）** 并选择 **Platforms（或 Components）**标签页。选择与你要使用的 iOS 版本对应的模拟器。

如果你使用 Xcode 14.0 或更高版本安装模拟器，请打开 **Xcode > Settings > Platforms** 标签页，然后点击“+”图标并选择 **iOS…** 选项。

#### CocoaPods

[CocoaPods](https://cocoapods.org/)是 iOS 上可用的依赖管理系统之一。CocoaPods 是一个 Ruby [gem](https://en.wikipedia.org/wiki/RubyGems)。你可以使用最新版本 macOS 自带的 Ruby 版本安装 CocoaPods。

更多信息请访问 [CocoaPods 入门指南](https://guides.cocoapods.org/using/getting-started.html)。

### [可选] 配置你的环境

从 React Native 0.69 版本开始，可以使用模板提供的 `.xcode.env` 文件配置 Xcode 环境。

`.xcode.env` 文件包含一个环境变量，用于在 `NODE_BINARY` 变量中导出 `node` 可执行文件的路径。
这是将构建基础设施与系统 `node` 版本解耦的**推荐做法**。如果与默认值不同，你应该用你自己的路径或你自己的 `node` 版本管理器来自定义这个变量。

此外，还可以添加任何其他环境变量，并在构建脚本阶段 source `.xcode.env` 文件。如果你需要运行需要特定环境的脚本，这是**推荐的做法**：它可以让构建阶段与特定环境解耦。

:::info
如果你已经在使用 [NVM](https://nvm.sh/)（一个帮助你安装和切换 Node.js 版本的工具）和 [zsh](https://ohmyz.sh/)，你可能想将初始化 NVM 的代码从 `~/.zshrc` 移到 `~/.zshenv` 文件中，以帮助 Xcode 找到你的 Node 可执行文件：

```zsh
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"  # This loads nvm
```

你可能还想确保 Xcode 项目的所有“shell script build phase”都使用 `/bin/zsh` 作为其 shell。
:::

### 就是这样！

恭喜！你已成功搭建好开发环境。

## 接下来做什么？

- 如果你想把这套新的 React Native 代码添加到已有应用中，请查看[集成指南](./integration-with-existing-apps.md)。
- 如果你想进一步了解 React Native，请查看 [React Native 简介](./getting-started.md)。

#### Windows

#### 目标操作系统

#### Android

## 安装依赖

你需要 Node、React Native 命令行界面、JDK 和 Android Studio。

虽然你可以使用任意编辑器开发应用，但你需要安装 Android Studio，以便配置为 Android 构建 React Native 应用所需的工具。

### Node、JDK

我们建议通过 [Chocolatey](https://chocolatey.org/install) 安装 Node，它是 Windows 上流行的包管理器。

建议使用 Node 的 LTS 版本。如果你希望能在不同版本之间切换，可以通过 [nvm-windows](https://github.com/coreybutler/nvm-windows)（Windows 上的 Node 版本管理器）安装 Node。

React Native 还需要 [Java SE 开发工具包（JDK）](https://openjdk.java.net/projects/jdk/17/)，它也可以用 Chocolatey 安装。

打开管理员命令提示符（右键点击命令提示符并选择“以管理员身份运行”），然后运行以下命令：

```powershell
choco install -y nodejs-lts microsoft-openjdk17
```

如果你已经在系统中安装了 Node，请确认它是 Node 22.11.0 或更高版本。如果你已经在系统中安装了 JDK，我们建议使用 JDK17。使用更高的 JDK 版本可能会遇到问题。

:::note
你可以在 [Node 下载页面](https://nodejs.org/en/download/)找到其他安装选项。
:::

:::info
如果你使用的是最新版本的 Java 开发工具包，则需要更改项目的 Gradle 版本，以便它能识别该 JDK。你可以进入 `{project root folder}\android\gradle\wrapper\gradle-wrapper.properties` 并将 `distributionUrl` 的值改为升级后的 Gradle 版本。你可以查看[这里的最新 Gradle 发布版本](https://gradle.org/releases/)。
:::

### Android 开发环境

如果你是 Android 开发新手，搭建开发环境可能会有些繁琐。如果你已经熟悉 Android 开发，可能需要配置一些内容。无论哪种情况，都请务必仔细遵循接下来的几个步骤。

#### 1. 安装 Android Studio

[下载并安装 Android Studio](https://developer.android.com/studio)。在 Android Studio 安装向导中，确保勾选以下所有项目旁的复选框：

- `Android SDK`
- `Android SDK Platform`
- `Android Virtual Device`
- 如果你还没有使用 Hyper-V：`Performance (Intel ® HAXM)`（[AMD 或 Hyper-V 请参见此处](https://android-developers.googleblog.com/2018/07/android-emulator-amd-processor-hyper-v.html)）

然后点击“Next”安装所有这些组件。

:::note
如果复选框是灰色的，你之后还有机会安装这些组件。
:::

设置完成后，你会看到欢迎界面，此时继续下一步。

#### 2. 安装 Android SDK

Android Studio 默认会安装最新的 Android SDK。但是，构建包含原生代码的 React Native 应用需要特别是 `Android 15 (VanillaIceCream)` 这个 SDK。其他 Android SDK 可以通过 Android Studio 中的 SDK Manager 安装。

为此，打开 Android Studio，点击“More Actions”按钮并选择“SDK Manager”。

![Android Studio 欢迎界面](https://reactnative.dev/docs/assets/GettingStartedAndroidStudioWelcomeWindows.png)

:::tip
SDK Manager 也可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到。
:::

在 SDK Manager 中选择“SDK Platforms”标签页，然后勾选右下角的“Show Package Details”复选框。找到并展开 `Android 15 (VanillaIceCream)` 条目，然后确保勾选以下项目：

- `Android SDK Platform 35`
- `Intel x86 Atom_64 System Image` 或 `Google APIs Intel x86 Atom System Image`

接着，选择“SDK Tools”标签页，并同样勾选这里的“Show Package Details”复选框。找到并展开 `Android SDK Build-Tools` 条目，然后确保选中 `36.0.0` 和 `Android SDK Command-line Tools (latest)`。

最后，点击“Apply”下载并安装 Android SDK 及相关构建工具。

#### 3. 配置 ANDROID_HOME 环境变量

React Native 工具需要设置一些环境变量，才能构建包含原生代码的应用。

1. 打开 **Windows 控制面板。**
2. 点击 **用户账户，** 然后再次点击 **用户账户**
3. 点击 **更改我的环境变量**
4. 点击 **新建...** 创建一个新的 `ANDROID_HOME` 用户变量，指向你的 Android SDK 路径：

![ANDROID_HOME 环境变量](https://reactnative.dev/docs/assets/GettingStartedAndroidEnvironmentVariableANDROID_HOME.png)

SDK 默认安装在以下位置：

```powershell
%LOCALAPPDATA%\Android\Sdk
```

你可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到 SDK 的实际位置。

打开新的命令提示符窗口，以确保新的环境变量已经加载，然后再继续下一步。

1. 打开 powershell
2. 将 **Get-ChildItem -Path Env:\\** 复制粘贴到 powershell 中
3. 验证 `ANDROID_HOME` 已添加

#### 4. 将 platform-tools 添加到 Path

1. 打开 **Windows 控制面板。**
2. 点击 **用户账户，** 然后再次点击 **用户账户**
3. 点击 **更改我的环境变量**
4. 选择 **Path** 变量。
5. 点击 **编辑。**
6. 点击 **新建** 并将 platform-tools 的路径添加到列表中。

此文件夹的默认位置是：

```powershell
%LOCALAPPDATA%\Android\Sdk\platform-tools
```

## 准备 Android 设备

你需要一台 Android 设备来运行 React Native Android 应用。这可以是物理 Android 设备，或者更常见的是，你可以使用 Android 虚拟设备（AVD），它能在你的电脑上模拟 Android 设备。

无论哪种方式，你都需要准备好设备以便在开发中运行 Android 应用。

### 使用物理设备

如果你有物理 Android 设备，可以用 USB 线将其连接到电脑，按照[这里](./running-on-device.md)的说明操作，用它代替 AVD 进行开发。

### 使用虚拟设备

如果你使用 Android Studio 打开 `./AwesomeProject/android`，则可以通过在 Android Studio 中打开“AVD Manager”看到可用的 Android 虚拟设备（AVD）列表。寻找如下所示的图标：

![Android Studio AVD Manager](https://reactnative.dev/docs/assets/GettingStartedAndroidStudioAVD.svg)

如果你最近才安装 Android Studio，很可能需要[创建一个新的 AVD](https://developer.android.com/studio/run/managing-avds.html)。选择“Create Virtual Device...”，然后从列表中选择任意手机并点击“Next”，接着选择 **VanillaIceCream** API Level 35 镜像。

:::note
如果你还没有安装 HAXM，请点击“Install HAXM”，或按照[这些说明](https://github.com/intel/haxm/wiki/Installation-Instructions-on-Windows)进行设置，然后返回 AVD Manager。
:::

点击“Next”然后点击“Finish”创建你的 AVD。此时你应该可以点击 AVD 旁边的绿色三角形按钮来启动它。

### 就是这样！

恭喜！你已成功搭建好开发环境。

## 接下来做什么？

- 如果你想把这套新的 React Native 代码添加到已有应用中，请查看[集成指南](./integration-with-existing-apps.md)。
- 如果你想进一步了解 React Native，请查看 [React Native 简介](./getting-started.md)。

#### iOS

## 不受支持

:::info
在 iOS 上构建包含原生代码的项目需要 Mac。你可以使用 [Expo](./environment-setup.md#start-a-new-react-native-project-with-expo) 提供的 [Expo Go](https://expo.dev/go) 在你的 iOS 设备上开发应用。
:::

#### Linux

#### 目标操作系统

#### Android

## 安装依赖

你需要 Node、React Native 命令行界面、JDK 和 Android Studio。

虽然你可以使用任意编辑器开发应用，但你需要安装 Android Studio，以便配置为 Android 构建 React Native 应用所需的工具。

### Node

按照[适用于你的 Linux 发行版的安装说明](https://nodejs.org/en/download/package-manager/)安装 Node 22.11.0 或更高版本。

### Java 开发工具包

React Native 目前推荐使用 Java SE 开发工具包（JDK）的 17 版本。使用更高的 JDK 版本可能会遇到问题。你可以从 [AdoptOpenJDK](https://adoptopenjdk.net/) 或你的系统包管理器下载并安装 [OpenJDK](https://openjdk.java.net)。

### Android 开发环境

如果你是 Android 开发新手，搭建开发环境可能会有些繁琐。如果你已经熟悉 Android 开发，可能需要配置一些内容。无论哪种情况，都请务必仔细遵循接下来的几个步骤。

#### 1. 安装 Android Studio

[下载并安装 Android Studio](https://developer.android.com/studio)。在 Android Studio 安装向导中，确保勾选以下所有项目旁的复选框：

- `Android SDK`
- `Android SDK Platform`
- `Android Virtual Device`

然后点击“Next”安装所有这些组件。

:::note
如果复选框是灰色的，你之后还有机会安装这些组件。
:::

设置完成后，你会看到欢迎界面，此时继续下一步。

#### 2. 安装 Android SDK

Android Studio 默认会安装最新的 Android SDK。但是，构建包含原生代码的 React Native 应用需要特别是 `Android 15 (VanillaIceCream)` 这个 SDK。其他 Android SDK 可以通过 Android Studio 中的 SDK Manager 安装。

为此，打开 Android Studio，点击“Configure”按钮并选择“SDK Manager”。

:::tip
SDK Manager 也可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到。
:::

在 SDK Manager 中选择“SDK Platforms”标签页，然后勾选右下角的“Show Package Details”复选框。找到并展开 `Android 15 (VanillaIceCream)` 条目，然后确保勾选以下项目：

- `Android SDK Platform 35`
- `Intel x86 Atom_64 System Image` 或 `Google APIs Intel x86 Atom System Image`

接着，选择“SDK Tools”标签页，并同样勾选这里的“Show Package Details”复选框。找到并展开“Android SDK Build-Tools”条目，然后确保选中 `36.0.0` 和 `Android SDK Command-line Tools (latest)`。

最后，点击“Apply”下载并安装 Android SDK 及相关构建工具。

#### 3. 配置 ANDROID_HOME 环境变量

React Native 工具需要设置一些环境变量，才能构建包含原生代码的应用。

将以下行添加到你的 `$HOME/.bash_profile` 或 `$HOME/.bashrc`（如果你使用 `zsh`，则添加到 `~/.zprofile` 或 `~/.zshrc`）配置文件中：

```shell
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

:::note
`.bash_profile` 是 `bash` 专用的。如果你使用其他 shell，则需要编辑相应 shell 专用的配置文件。
:::

对于 `bash`，输入 `source $HOME/.bash_profile`，或者输入 `source $HOME/.zprofile` 将配置加载到当前 shell。运行 `echo $ANDROID_HOME` 验证 ANDROID_HOME 已设置，并运行 `echo $PATH` 验证相应目录已添加到你的路径中。

:::note
请确保你使用了正确的 Android SDK 路径。你可以在 Android Studio 的“Settings”对话框中的 **Languages & Frameworks** → **Android SDK** 下找到 SDK 的实际位置。
:::

### Watchman

按照 [Watchman 安装指南](https://facebook.github.io/watchman/docs/install#buildinstall)从源码编译并安装 Watchman。

:::info
[Watchman](https://facebook.github.io/watchman/docs/install)是 Facebook 推出的用于监视文件系统变化的工具。强烈建议你安装它，以获得更好的性能，并在某些边界情况下提高兼容性（翻译：你也许不装也能凑合，但效果因人而异；现在装上可以省去日后的头疼）。
:::

## 准备 Android 设备

你需要一台 Android 设备来运行 React Native Android 应用。这可以是物理 Android 设备，或者更常见的是，你可以使用 Android 虚拟设备（AVD），它能在你的电脑上模拟 Android 设备。

无论哪种方式，你都需要准备好设备以便在开发中运行 Android 应用。

### 使用物理设备

如果你有物理 Android 设备，可以用 USB 线将其连接到电脑，按照[这里](./running-on-device.md)的说明操作，用它代替 AVD 进行开发。

### 使用虚拟设备

如果你使用 Android Studio 打开 `./AwesomeProject/android`，则可以通过在 Android Studio 中打开“AVD Manager”看到可用的 Android 虚拟设备（AVD）列表。寻找如下所示的图标：

![Android Studio AVD Manager](https://reactnative.dev/docs/assets/GettingStartedAndroidStudioAVD.svg)

如果你最近才安装 Android Studio，很可能需要[创建一个新的 AVD](https://developer.android.com/studio/run/managing-avds.html)。选择“Create Virtual Device...”，然后从列表中选择任意手机并点击“Next”，接着选择 **VanillaIceCream** API Level 35 镜像。

:::tip
我们建议在你的系统上配置[虚拟机加速](https://developer.android.com/studio/run/emulator-acceleration.html#vm-linux)以提升性能。完成这些说明后，返回 AVD Manager。
:::

点击“Next”然后点击“Finish”创建你的 AVD。此时你应该可以点击 AVD 旁边的绿色三角形按钮来启动它。

### 就是这样！

恭喜！你已成功搭建好开发环境。

## 接下来做什么？

- 如果你想把这套新的 React Native 代码添加到已有应用中，请查看[集成指南](./integration-with-existing-apps.md)。
- 如果你想进一步了解 React Native，请查看 [React Native 简介](./getting-started.md)。

#### iOS

## 不受支持

:::info
在 iOS 上构建包含原生代码的项目需要 Mac。你可以使用 [Expo](./environment-setup.md#start-a-new-react-native-project-with-expo) 提供的 [Expo Go](https://expo.dev/go) 在你的 iOS 设备上开发应用。
:::
