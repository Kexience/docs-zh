---
source_url: https://reactnative.dev/docs/publishing-to-app-store
source_hash: sha256:62939a109eab1c9502a1b96a6a0bd23d4d5ed7769a6702fe54f5a7dcdd971de5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 发布到 Apple App Store

发布流程与其他原生 iOS 应用完全相同，只是有一些额外的注意事项。

:::info
如果你使用 Expo，请阅读 Expo 关于[部署到应用商店](https://docs.expo.dev/distribution/app-stores/)的指南，以便为 Apple App Store 构建并提交应用。本指南适用于任何 React Native 应用，可用来自动化部署流程。
:::

### 1. 配置 Release 方案

要构建用于在 App Store 分发的应用，需要在 Xcode 中使用 `Release` 方案。用 `Release` 构建的应用会自动禁用应用内的开发者菜单，从而避免用户在生产环境中误访问该菜单。它还会把 JavaScript 打包到本地，这样你可以把应用装到设备上，在不连接电脑的情况下测试。

要把应用配置为使用 `Release` 方案构建，请依次进入 **Product** → **Scheme** → **Edit Scheme**。在侧边栏中选择 **Run** 标签，然后把 **Build Configuration** 下拉框设为 `Release`。

![Xcode Release 方案配置](https://reactnative.dev/docs/assets/ConfigureReleaseScheme.png)

#### 进阶提示

每次以真机为目标构建时都会生成静态 bundle，即使在 Debug 模式下也是如此。如果想节省时间，可以在 Xcode 构建阶段 `Bundle React Native code and images` 的 shell 脚本中加入下面这段，关掉 Debug 下的 bundle 生成：

```shell
 if [ "${CONFIGURATION}" == "Debug" ]; then
  export SKIP_BUNDLING=true
 fi
```

### 2. 构建 release 版本

现在你可以按 `Cmd ⌘` + `B`，或在菜单栏选择 **Product** → **Build**，来构建应用的 release 版本。构建完成后，你就能把应用分发给 beta 测试者，并提交到 App Store。

:::info
你也可以用 `React Native CLI` 完成这一操作，通过 `--mode` 选项并取值 `Release`（例如在项目根目录运行：`npm run ios -- --mode="Release"` 或 `yarn ios --mode Release`）。
:::

测试完成、准备发布到 App Store 后，按照下面的步骤操作。

- 打开终端，进入应用的 iOS 文件夹，输入 `open .`。
- 双击 YOUR_APP_NAME.xcworkspace，应该会启动 Xcode。
- 点击 `Product` → `Archive`。注意把设备设为 "Any iOS Device (arm64)"。

:::note
检查你的 Bundle Identifier，确保它与你在 Apple Developer Dashboard 的 Identifiers 中创建的那个完全一致。
:::

- 归档完成后，在归档窗口中点击 `Distribute App`。
- 现在点击 `App Store Connect`（如果你想发布到 App Store）。
- 点击 `Upload` → 确保所有复选框都被选中，然后点 `Next`。
- 根据你的需要，在 `Automatically manage signing` 和 `Manually manage signing` 之间选择。
- 点击 `Upload`。
- 现在你可以在 App Store Connect 的 TestFlight 下找到它。

接着填写必要信息，并在 Build 部分选择该应用的构建版本，然后点击 `Save` → `Submit For Review`。

### 3. 截图

Apple Store 要求你提供最新设备的截图。这类设备的参考要求可在[这里](https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications/)找到。注意，如果某些显示尺寸的截图已经以其他尺寸提供，则不必再提供。
