---
source_url: https://docs.expo.dev/deploy/submit-to-app-stores
source_hash: sha256:46555b6cfee57eab00c6259df2fee2d2bb4667f307bc3e184a18edc88a134da5
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# 提交到应用商店

概述如何把应用提交到 Google Play 商店和 Apple App Store。

发布应用意味着把已签名的二进制文件（Android 用 **.aab**，iOS 用 **.ipa**）上传到 Google Play Console 或 App Store Connect。之后由 Google 和 Apple 负责审核、测试轨道和生产发布。

把二进制文件送进商店有两种方式：用 **Expo Submit** 提交，或通过商店自带的工具手动上传。**推荐使用 Expo Submit**，因为它可以在任何操作系统上工作（包括在 Windows 和 Linux 上提交 iOS），并与 [Expo Build](https://docs.expo.dev/build/introduction.md) 和 [Expo Workflows](https://docs.expo.dev/eas/workflows/introduction.md) 集成，还能在 CI/CD 服务中运行。手动上传适用于你没有使用 Expo Services，或者你更愿意直接在 Play Console 中创建 Android 应用的首次发布的情况。

[如何用 Expo Submit 快速发布到 App Store 与 Play Store](https://www.youtube.com/watch?v=-KZjr576tuE) — Expo Submit 让你用一条简单命令就能把应用发布到 App Store 和 Play Store。

## Expo Submit 如何工作

一次提交就是把一次构建上传到 Google Play Console 或 App Store Connect。`eas submit` 会为你选择的每个平台各创建一次提交。你可以在 Expo 面板中项目的 **Submissions** 页面查看提交记录。

### Android（Google Play 商店）

首次提交之前，需要[在 Google Play Console 中创建应用](https://docs.expo.dev/submit/android.md#prerequisites)。Expo Submit 会把你的 **.aab** 上传到 Google Play Console，并放进你选择的轨道（内部测试、alpha、beta 或生产）。对于全新应用，默认的 `eas submit` 命令会在[内部测试轨道](https://docs.expo.dev/eas/json.md#track)上创建首个发布，即使你还没有完成商店信息填写。要在内部测试之外分发，请在 Play Console 中完成必要的设置任务并提升该发布。如果只想上传构建而不向所在轨道发布，可以在 **eas.json** 中把 [`releaseStatus`](https://docs.expo.dev/eas/json.md#releasestatus) 设为 `draft`。

### iOS（Apple App Store）

如果你的应用还不在 App Store Connect 中，`eas submit` 会在你用 Apple ID 登录后创建它。Expo Submit 会把你的 **.ipa** 上传到 App Store Connect，处理后（通常 10–15 分钟）即可在 [TestFlight](https://docs.expo.dev/submit/testflight.md) 中看到。TestFlight 构建不会自动发布到 App Store。要把它发布到生产环境，请登录 App Store Connect，填写应用元数据和截图，选择该构建，然后提交审核。

## 何时使用 Expo Submit

| 场景 | 建议 |
| --- | --- |
| 把应用二进制文件上传到 [Google Play Console](https://play.google.com/console/about/) 和 [Apple App Store](https://developer.apple.com/app-store-connect/) | ✓ |
| 在 Windows 或 Linux 上上传 iOS 应用二进制文件 | ✓ |
| 避免通过 Play Console、App Store Connect 或 Transporter 手动上传 | ✓ |
| 从 [CI 或自动化工作流](https://docs.expo.dev/eas/workflows/pre-packaged-jobs.md#submit)提交构建 | ✓ |
| 通过 [eas.json](https://docs.expo.dev/eas/json.md) 配置统一发布流程 | ✓ |
| 开发期间的测试 | ✗ |

## 选择提交方式

[用 Expo Submit 提交到 Google Play 商店](https://docs.expo.dev/submit/android.md) — 推荐。一条命令即可从你的电脑或 CI 把 Android 构建上传到 Google Play Console。

[用 Expo Submit 提交到 Apple App Store](https://docs.expo.dev/submit/ios.md) — 推荐。从任何操作系统（包括 Windows 和 Linux）把 iOS 构建上传到 App Store Connect 和 TestFlight。

[首次手动提交 Android 应用](https://docs.expo.dev/submit/android-manual.md) — 按 Play Console 的分步演练创建 Android 应用的首次发布。

[用 Xcode 手动提交 iOS 应用](https://docs.expo.dev/submit/ios-manual.md) — 在 macOS 上用 Xcode 构建、归档并上传 iOS 应用到 App Store Connect。

### 面向 AI 智能体的 Expo Skills

如果你使用 AI 智能体，请安装 [Expo Skills](https://docs.expo.dev/skills.md)，教会它如何提交和发布你的应用：

[eas-app-stores](https://github.com/expo/skills/blob/main/plugins/expo/skills/eas-app-stores/SKILL.md) — 用 EAS 构建并提交 iOS 与 Android 应用到 TestFlight、App Store 或 Google Play。

## 常见问题

#### 可以在上一个构建发布之前提交新构建吗？

可以。创建新的构建，然后再次运行 `eas submit`。每次上传都需要新的 `android.versionCode` 或 `ios.buildNumber`，因为商店会拒绝复用同一个值的构建。要在每次构建时自动递增这些值，请使用[带 `autoIncrement` 的远程版本源](https://docs.expo.dev/build-reference/app-versions.md#remote-version-source)。

-   在 Android 上，Expo Submit 会把新构建上传到你选择的轨道。
-   在 iOS 上，新构建处理后出现在 App Store Connect。在把该版本提交审核之前，先为你的 App Store 版本选择它。如果你已经提交了该版本，请先把它从审核中撤回，然后再选择新构建。

#### 可以提交不是用 Expo Build 创建的构建吗？

可以。Expo Submit 接受任何合法的 **.aab**（Android App Bundle）或 **.ipa**（iOS App Archive）文件。

对于用 Expo Build 创建的构建，运行 `eas submit`，从列表中选择一个构建，或让它自动使用最新构建。

对于本地构建，请用 `--path` 标志指定二进制文件：

```sh
eas submit --platform android --path ./my-app.aab

eas submit --platform ios --path ./my-app.ipa
```

该二进制文件必须已正确签名：Android 需要上传用的 keystore，iOS 需要分发证书和描述文件。

#### Expo Submit 会处理商店元数据或截图吗？

Expo Submit 只上传二进制文件，不管理商店信息中的元数据、截图或发布说明。

对于 Google Play 商店，请在提交前直接在 [Google Play Console](https://play.google.com/console/about/) 中配置商店信息。

对于 Apple App Store，你可以用 [Expo Metadata](https://docs.expo.dev/eas/metadata.md) 自动化应用信息和本地化描述。

#### 如何知道提交为什么失败？

在 [Expo 面板](https://expo.dev/accounts/%5Baccount%5D/projects/%5Bproject%5D/submissions)中打开提交详情页：

-   阅读提交详情页上的日志以了解错误。
-   留意 [“Build Annotations” 气泡](https://expo.dev/changelog/2023-12-01-build-annotations)，它会在日志中直接标出常见失败原因和建议的修复方式。

#### 可以在 Expo Workflows 或其他 CI/CD 流水线中使用 Expo Submit 吗？

可以。Expo Submit 可在 CI 环境中使用，并与 [Expo Workflows](https://docs.expo.dev/eas/workflows/introduction.md) 集成。你可以在工作流配置中添加一个提交任务，例如：

```yaml
jobs:
  submit_ios_to_store:
    type: submit
    needs: [build_ios]
    params:
      build_id: ${{ needs.build_ios.outputs.build_id }}
```

更多信息见 [Expo Workflows 预置任务](https://docs.expo.dev/eas/workflows/pre-packaged-jobs.md#submit)。

在 CI 流水线中，你还可以用 `--non-interactive` 标志跳过交互提示，用 `--latest` 自动选择最近的构建：

```sh
eas submit --platform android --latest --non-interactive
```

使用 `--non-interactive` 时，Expo Submit 无法提示你输入 Google Service Account 密钥或 App Store Connect API 密钥。请先为应用配置好密钥，详见[提交到 Google Play 商店](https://docs.expo.dev/submit/android.md#use-other-cicd-services)和[提交到 Apple App Store](https://docs.expo.dev/submit/ios.md#use-other-cicd-services)。
