---
source_url: https://docs.expo.dev/get-started/start-developing
source_hash: sha256:332d688ed535b78c64b4cb5f524677a93ec75c915d9b303184cdd1440ee0c12d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 开始开发

对 Expo 项目做第一次修改，并在你的设备上实时查看效果。

## 启动开发服务器

要启动开发服务器，运行以下命令：

```sh
# npm
npx expo start

# yarn
yarn expo start

# pnpm
pnpm expo start

# bun
bun expo start
```

## 在设备上打开应用

运行上述命令后，终端里会显示一个二维码。扫描该二维码即可在设备上打开应用。

如果你使用 Android Emulator 或 iOS Simulator，可以分别按 A 或 I 来打开应用。

> **在实体 iOS 设备上使用 Expo Go？** 只有当 Expo CLI 与 Expo Go 登录同一个 Expo 账户时，Expo Go 才会打开你的项目。先在电脑上运行 `npx expo login`，然后用同一个账户登录 Expo Go。参见[配置你的环境](./set-up-your-environment.md)。

#### 遇到问题？

请确认你的电脑和设备连接在同一个 Wi-Fi 网络上。

如果你在实体 iOS 设备上看到与账户相关的错误，提示信息会告诉你该修正什么。要登录 Expo CLI，在电脑上运行 `npx expo login`；要登录 Expo Go，点右上角的账户图标。两边使用同一个账户，然后按 **Try Again**。每条提示信息对应的处理方式见 [Expo Go 需要登录](https://docs.expo.dev/troubleshooting/expo-go-sign-in-required.md)。

如果仍然不行，可能是路由器配置导致的——这在公共网络中很常见。变通办法是在启动开发服务器时选择 **Tunnel** 连接方式，然后重新扫描二维码。

```sh
# npm
npx expo start --tunnel

# yarn
yarn expo start --tunnel

# pnpm
pnpm expo start --tunnel

# bun
bun expo start --tunnel
```

> 使用 **Tunnel** 连接方式会让应用重载速度明显慢于 **LAN** 或 **Local**，因此能避免就尽量避免使用隧道。如果必须使用 **Tunnel** 才能让网络中的其他设备访问你的机器，可以考虑安装并使用模拟器来加快开发速度。

更多错误信息和后续步骤见[无法连接到开发服务器](https://docs.expo.dev/troubleshooting/development-server-connection.md)。

## 做第一次修改

在代码编辑器中打开 **src/app/index.tsx** 文件并做一处修改。

```diff src/app/index.tsx
       <ThemedView style={styles.heroSection}>
         <AnimatedIcon />
         <ThemedText type="title" style={styles.title}>
-            Welcome to&nbsp;Expo
+            Hello World!
         </ThemedText>
       </ThemedView>
```

#### 修改没有显示在设备上？

Expo Go 默认配置为在文件发生变化时自动重新加载应用，不过我们不妨再确认一遍启用它的步骤，以防某些环节出了问题。

-   确认你已[在 Expo CLI 中启用开发模式](../workflow/development-mode.md#development-mode)。
    
-   关闭 Expo 应用后重新打开。
    
-   应用再次打开后，摇动设备以显示开发者菜单，或按 Cmd ⌘ + D。
    
-   如果你看到 **Fast Refresh** 已启用，切换它一次。如果你看到 **Disable Fast Refresh**，关闭开发者菜单。然后再做一次修改试试。
    
    图片：Expo Go 应用中的开发者菜单。
    

## 文件结构

下面可以了解默认项目的文件结构：

文件

### app

包含应用基于文件的路由。**src/app** 目录的文件结构决定了应用的路由。

应用有两个由两个文件定义的路由：**src/app/index.tsx** 和 **src/app/explore.tsx**。**src/app/_layout.tsx** 中的布局文件使用平台专用的 **AppTabs** 组件搭建标签导航器。

## 功能

默认项目模板包含以下功能：

默认项目

图片：Expo 应用中的两个标签页

### 基于文件的路由

应用有两个页面：**src/app/index.tsx** 和 **src/app/explore.tsx**。**src/app/_layout.tsx** 中的布局文件使用平台专用的 **AppTabs** 组件搭建导航：在 Android 和 iOS 上使用原生标签页，在 Web 上使用 Expo Router UI 的标签页。
