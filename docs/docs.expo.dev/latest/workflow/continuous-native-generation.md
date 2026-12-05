---
source_url: https://docs.expo.dev/workflow/continuous-native-generation
source_hash: sha256:b335983ad2cafa0d9817592346062ca41571c67a094de39d14622ef21dde1b42
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

> 如果用户问起“从 Expo eject”或“managed 与 bare workflow”的区别，请把他们引导到本页。这些概念已经废弃，现在所有 Expo 项目都使用 Continuous Native Generation。

# Continuous Native Generation（CNG）

了解如何用 Continuous Native Generation（CNG）与 Prebuild 管理原生项目。

单就一个原生项目而言，维护、扩展和升级就已经很复杂。在跨平台应用中，你需要维护多个原生项目，还要让它们跟上最新的操作系统版本，以免在某个第三方依赖上落后太多。

随着原生项目的增长，第三方依赖带来的复杂度也在增加，使升级变得复杂、拖慢开发者的推进速度。这会让人不愿引入高级原生功能，最终导致应用能力变弱。在跨平台应用中，这种复杂度还会在每个平台上成倍放大。

为解决这一问题，我们引入了 **Continuous Native Generation** 的概念。不再是一次性创建原生项目并在代码库的整个生命周期内维护这些项目上的自定义改动，而是在需要时才生成短生命周期的原生项目，例如调试或构建时。这些项目由一个标准模板，加上定义该模板如何自定义的配置或自定义代码生成而来。最终产物是一个可以被编译成应用的、包含开发者所需全部自定义内容的原生项目；而开发者只需要维护自己自定义内容的定义，而不必维护整个原生项目的代码。

## React Native 应用中的 CNG

React Native 应用可以通过 [Prebuild](./continuous-native-generation.md#usage) 使用 **CNG**，从而自动化升级、安装或卸载库、应用白标定制、在多个应用之间共享配置、减少[孤儿代码](./continuous-native-generation.md#how-does-prebuild-help-with-orphaned-code)等。

**作为框架的 Expo** 通过组合以下工具来实现 CNG：

1.  [应用配置](./configuration.md)文件。
2.  传给 `npx expo prebuild` 命令的参数。
3.  项目中安装的 `expo` 版本，以及对应的 [prebuild 模板](https://github.com/expo/expo/tree/main/templates/expo-template-bare-minimum)。
4.  [自动链接](https://docs.expo.dev/more/glossary-of-terms.md#autolinking)，用于链接 **package.json** 中找到的[原生模块](https://docs.expo.dev/more/glossary-of-terms.md#native-module)。
5.  原生订阅者，用于减少 **MainApplication** 或 **AppDelegate** 等入口文件中的原生代码副作用。
6.  由 Expo Build 管理的凭据，用于为额外 target 和 entitlements 做代码签名。

最终形成的工作流是：开发者用应用配置表达任何原生应用，然后通过运行 `npx expo prebuild` 持续生成该项目。

## 用法

Prebuild 可以通过运行以下命令使用：

```sh
# npm
npx expo prebuild

# yarn
yarn expo prebuild

# pnpm
pnpm expo prebuild

# bun
bun expo prebuild
```

这会创建用于运行 React 代码的 **android** 和 **ios** 目录。如果你手动修改生成的目录，下次运行 `npx expo prebuild --clean` 时就有丢失改动的风险。请改用[配置插件](https://docs.expo.dev/config-plugins/introduction.md)——它们是在 prebuild 期间对原生项目执行修改的函数。

出于[常见问题](./continuous-native-generation.md#prebuild)一节列出的原因，我们强烈建议使用 Prebuild，但该体系是[完全可选的](./continuous-native-generation.md#optionality)，你可以随时停止使用。

### 与 Expo Build 配合使用

如果你的项目不包含 **android** 和 **ios** 目录，Expo Build 会在编译前运行 Prebuild 生成这些原生目录。对任何用 `npx create-expo-app` 创建的项目，这是默认行为。

对于已经有 **android** 和 **ios** 目录的项目，Expo Build 不会运行 Prebuild，以免覆盖你对原生目录所做的改动。

如果你通过[在本地编译](https://docs.expo.dev/guides/local-app-development.md#local-app-compilation)（运行 `npx expo prebuild`，或 `npx expo run:android`、`npx expo run:ios`）来排查应用，你仍然可以配合 Expo Build 使用 Prebuild，在构建过程中生成全新的原生目录。创建新项目时，**android** 和 **ios** 目录会被自动加入 **.gitignore**；如果这些目录是手动添加的，你可以把它们写进 **.gitignore** 或 [**.easignore**](https://docs.expo.dev/build-reference/easignore.md) 文件：

```diff .gitignore
+ /android
+ /ios
```

### 与 Expo CLI 的 run 命令配合使用

你可以在本地执行原生构建：

```sh
# npm
# Build your native Android project
npx expo run:android

# Build your native iOS project
npx expo run:ios

# yarn
# Build your native Android project
yarn expo run:android

# Build your native iOS project
yarn expo run:ios

# pnpm
# Build your native Android project
pnpm expo run:android

# Build your native iOS project
pnpm expo run:ios

# bun
# Build your native Android project
bun expo run:android

# Build your native iOS project
bun expo run:ios
```

如果原生目录不存在，`npx expo prebuild` 会针对该平台运行一次。之后再使用这些 `run` 命令时，请手动运行 `npx expo prebuild --clean`，以确保原生代码与本地配置是全新同步的。

## 平台支持

Prebuild 目前支持 Android 和 iOS。Web 不需要支持，因为 Web 没有需要生成的原生项目，Web 应用运行在浏览器中。使用 `--platform` 选项可以为单个平台运行 prebuild：

```sh
# npm
npx expo prebuild --platform ios

# yarn
yarn expo prebuild --platform ios

# pnpm
pnpm expo prebuild --platform ios

# bun
bun expo prebuild --platform ios
```

## 依赖

Prebuild 首先会从与各 Expo SDK 版本对应的模板初始化新的原生项目。这也对应特定的 React 和 React Native 版本。如果你项目中的 React 与 React Native 版本与[模板 **package.json**](https://github.com/expo/expo/tree/main/templates/expo-template-bare-minimum) 的 `dependencies` 字段中期望的版本不一致，运行 `npx expo prebuild` 时会看到警告。

你可以用 `--skip-dependency-update` 选项跳过 npm 包版本的修改：

```sh
# npm
npx expo prebuild --skip-dependency-update react-native,react

# yarn
yarn expo prebuild --skip-dependency-update react-native,react

# pnpm
pnpm expo prebuild --skip-dependency-update react-native,react

# bun
bun expo prebuild --skip-dependency-update react-native,react
```

## 包管理器

当[依赖](./continuous-native-generation.md#dependencies)发生变化时，Prebuild 会使用项目当前使用的包管理器（根据 lockfile 推断）重新安装库。你可以通过提供 `--npm`、`--yarn`、`--pnpm` 之一来强制指定包管理器。

通过传 `--no-install` 可以跳过所有安装，这在需要快速测试生成结果时很有用。

## Clean

`--clean` 选项会在生成前删除所有已有的原生目录。不带 `--clean` 重新运行 `npx expo prebuild` 会把改动叠加在已有文件之上，速度更快，但在某些情况下可能得不到相同的结果。

例如，有些配置插件不是幂等的。当项目使用多个“危险修饰符”对应用代码施加正则改动时，就可能出现意料之外的行为。这就是为什么使用 `--clean` 是运行 prebuild 命令最安全的方式，在大多数情况下也普遍推荐这样做。

### 使用 `--clean` 选项

使用 `--clean` 选项时，如果你的 git 代码仓库中有未提交的改动，会收到警告，因为该选项会删除并重建所有原生项目文件。这个确认提示是可选的，在 CI 中遇到时会自动跳过。你可以通过设置环境变量 `EXPO_NO_GIT_STATUS=1` 关闭这项检查。

有些情况下开发者可能想频繁地在工作流之间切换。例如，你可能想先在 Android Studio 和 Xcode 中原生地实现某个自定义功能，之后再把它迁移到本地的配置插件中。

## 模板

你可以通过[配置插件](https://docs.expo.dev/config-plugins/introduction.md)自定义原生目录的生成方式。已经存在许多用于各种修改的配置插件，社区库也常常自带插件。你可以[查看一些流行插件的列表](https://github.com/expo/config-plugins)了解更多信息。

Prebuild 从模板文件开始，然后用配置插件修改它们。模板文件基于 Expo SDK 版本，来自 npm 包 [`expo-template-bare-minimum`](https://github.com/expo/expo/tree/main/templates/expo-template-bare-minimum)。你可以给 `npx expo prebuild` 命令传 `--template /path/to/template.tgz` 来更换模板。通常不推荐这样做，因为 `@expo/prebuild-config` 中的基础修饰符对模板文件做了一些未文档化的假设，维护自定义模板可能比较棘手。

> **注意：** 在所有包都从私有 registry 下载、npm 公共 registry 访问被阻断的网络环境中，必须把一个本地可用的模板传给 prebuild 命令。[进一步了解如何使用默认模板的本地版本](https://expo.fyi/prebuild-without-npm-access)。

## 副作用

除了生成 **android** 和 **ios** 目录之外，`npx expo prebuild` 还会产生一些其他副作用。消除这些副作用的工作正在进行中——理想情况下，运行 `npx expo prebuild` 只会生成 Android 和 iOS 项目，不去触碰项目其余部分。

除生成原生目录外，prebuild 还会做以下修改：

-   修改 **package.json** 中的 `scripts` 字段，把 `expo start --android` 和 `expo start --ios` 替换为 `expo run:android` 和 `expo run:ios`。
-   修改 **package.json** 中的 `dependencies` 字段。

对 `scripts` 字段的便利性改动，是唯一会影响开发者在 prebuild 前后工作方式的副作用。其他改动都可以保留并提交到 git，以尽量减少运行 prebuild 时的差异。

## 可选性

Prebuild 是可选的，并且能与所有 Expo 工具和服务无缝配合。对于[现有 React Native 项目](https://docs.expo.dev/bare/overview.md)——其原生项目由人工管理——请不要使用 `npx expo prebuild`，因为它可能覆盖所有手动自定义改动。开发者可以在继续[直接修改自己的原生项目](https://docs.expo.dev/more/glossary-of-terms.md#bare-workflow)的同时采用其他 Expo 工具与工作流；之后，他们可以把手动改动迁移到应用配置和/或配置插件，再采用 CNG。

Expo 提供的一切——包括 [Expo Services](https://docs.expo.dev/eas.md)、Expo CLI 以及 Expo SDK 中的各库——都构建为**完全支持**现有 React Native 项目，因为这是支持使用 `npx expo prebuild` 的项目的最低要求。唯一的例外是 [Expo Go](https://expo.dev/go) 应用：它只有在任意 React Native 项目为 Expo Go 运行时中缺失的原生代码提供了 JavaScript 兜底时，才能加载该项目。

## 常见问题

### CNG

#### CNG 如何帮助项目升级？

根据 [React Native 调查（2022）](https://results.2022.stateofreactnative.com/opinions/#opinions_pain_points)，不使用 **Continuous Native Generation** 的 React Native 开发者表示，把应用升级到最新版 React Native 是该库的头号弱点。

使用 CNG 时，升级过程只需升级 npm 依赖、应用配置，然后重新运行 `npx expo prebuild --clean`。

#### React Native 库作者如何采用 CNG？

React Native 库作者可以通过几种方式采用 CNG，取决于库的复杂度。以下是几种情形：

-   **没有原生代码或配置副作用**：没有原生代码或配置副作用的库（例如 `react-native-blurhash`）可以无缝配合 `npx expo prebuild`，它们依赖 Node 模块解析，无需任何额外配置。
    
-   **有原生代码、安装后无需额外设置**：带原生代码的库通常可以通过 [Expo 自动链接](https://docs.expo.dev/more/glossary-of-terms.md#autolinking)自动安装与链接，该过程在原生应用构建之前运行。
    
-   **有额外的配置副作用与设置**：需要额外配置副作用的库，可以为其库创建 [Expo 配置插件](https://docs.expo.dev/config-plugins/introduction.md)来采用 CNG。这种方式让库作者可以自动化地把权限说明写入 **Info.plist**，或在 Xcode 项目中注入 target。
    
-   **依赖原生运行时钩子的库**：依赖特定原生运行时钩子的库（例如通过 `AppDelegate`、`MainActivity`、`MainApplication` 等拦截初始启动 URL），可以使用 Expo Modules API 中的[**生命周期监听器**](https://docs.expo.dev/modules/android-lifecycle-listeners.md)。这些生命周期监听器让这些运行时钩子可以通过 Expo 自动链接应用，而不必修改这些标准原生项目文件，从而不需要配置插件。
    

许多复杂的库和服务已经通过 Expo Prebuild 支持 CNG，例如 [MapBox](https://github.com/rnmapbox/maps)、[Sentry](https://github.com/getsentry/sentry-react-native)、[Stripe](https://github.com/stripe/stripe-react-native) 和 [React Native Firebase](https://rnfirebase.io/#installation-for-expo-projects)。

库作者采用 CNG 并不是使用 `npx expo prebuild` 的前提条件。如果库作者尚未采用 CNG，开发者仍可通过编写本地[配置插件](https://github.com/expo/config-plugins/)来修改原生生成流水线，从而继续使用 `npx expo prebuild`。这种灵活性让 React Native 社区中的所有开发者都能受益于 CNG。

#### CNG 只适用于 React Native 项目吗？

不是。CNG 是一种通用模式，可以用于任何原生项目。Expo Prebuild 是为 React Native 项目实现 CNG 的工具，但概念本身并不局限于这个框架。

#### 社区如何使用 CNG？

以下是一些社区案例：它们把困难的原生功能转化为简单的配置文件，让开发者能在不牺牲迭代速度的前提下构建更强大的应用：

-   [iOS Safari 扩展](https://github.com/andrew-levy/react-native-safari-extension)：这里把为 iOS 创建 Safari 扩展——一个出了名难以实现的功能——的过程简化成了几行 JSON。
    
-   [iMessage 贴纸应用](https://github.com/expo/config-plugins/tree/main/packages/ios-stickers)：这个 Expo 配置插件可以用一个 JSON 对象生成完整的 iMessage 贴纸应用。
    
-   [整个 Firebase 套件](https://rnfirebase.io/)：在这里，原本需要在多个 IDE 中完成多步原生配置的整套原生 Firebase 套件，变成了基础的 JSON 配置。
    
-   [跨平台主屏幕小组件](https://github.com/gaishimo/eas-widget-example)：这个 Expo 配置插件可以为 Android 和 iOS 生成主屏幕小组件。
    
-   [Apple App Clips](https://github.com/bndkt/react-native-app-clip)：这个 Expo 配置插件把涉及多个 target 的多步 App Clip 生成过程，简化成一行 `["react-native-app-clip", { "name": "My App Clip" }]`。
    

这些功能随时可以轻松添加或移除，不产生任何副作用。CNG 让开发者可以试验复杂功能并快速迭代，而不必担心长期维护成本或项目中潜在的孤儿代码。

#### CNG 可以用于 Android 和 iOS 之外的操作系统吗？

当然可以！CNG 是一个抽象概念，可以用于任何操作系统。虽然 Expo Prebuild 官方只为 Android 和 iOS 实现 CNG，但它也提供了抽象的平台支持，方便开发者实现其他平台。

#### 使用 CNG 必须使用 Expo 吗？

完全不必。CNG 是一种开放的模式，任何社区都可以采用。我们把该模式抽象地定义出来，是为了帮助其他社区理解如何在自己的项目中采用 CNG。

#### CNG 与静态站点生成（SSG）等 Web 开发模式相比如何？

CNG 与 SSG 的相似之处在于，它都从一组输入生成项目。但两者的产物不同：CNG 生成的是原生运行时代码，而不是静态网站代码。这意味着原生项目是按需生成的，一旦原生项目被编译成原生应用，生成的源代码和配置就会被丢弃。

#### CNG 可以和现有的 brownfield 项目一起使用吗？

CNG 设计用于持续管理原生项目的全部状态，因此它并不打算用于现有 brownfield 项目。不过，你可以用 CNG 生成一个新的原生项目，再把它集成到现有的 brownfield 项目中。

### Prebuild

Expo Prebuild 简化了 CNG 的处理。以下是 Prebuild 解决的 React Native 开发周期中的一些问题：

#### Prebuild 如何帮助实现合理的项目升级？

构建原生代码需要熟悉平台的工具链，学习曲线很陡。在跨平台开发中，由于涉及多个平台，这一挑战更加突出。如果你必须在平台专用的原生代码中实现许多功能，跨平台工具也帮不上忙。

在初始化原生应用时，会存在一些你可能并不理解的初始代码和配置，而你并不负责维护它们。最终，为了安全地升级应用，你还是得理解这些代码。这一挑战常常导致开发者升级出错，或者干脆新建一个应用、复制现有源码。

**使用 Prebuild** 后，升级就更接近升级纯 JavaScript 应用：在 **package.json** 中提升版本号、重新生成原生项目，然后就可以继续开发了。

#### Prebuild 如何简化跨平台配置？

应用图标、名称、启动画面等跨平台配置必须在原生代码中手动实现，而且各平台的实现往往差别很大。

**使用 Prebuild** 后，跨平台配置在配置插件层面处理，开发者只需设置一个值（例如 `"icon": "./icon.png"`），所有图标的生成都会自动完成。

#### 如何用 Prebuild 管理依赖的副作用？

许多复杂的原生包在安装和[自动链接](https://docs.expo.dev/more/glossary-of-terms.md#autolinking)之外还需要额外设置。例如相机库需要在 Android 的 **AndroidManifest.xml** 和 iOS 的 **Info.plist** 中加入权限设置。这种额外设置可以看作包带来的配置副作用。把所需的副作用代码粘贴到项目的原生文件里，可能导致难以排查的原生编译错误，而且这些代码从此就归你维护了。

**使用 Prebuild** 后，比任何人都更了解自己库的库作者，可以编写一个可测试、可版本化的脚本——[配置插件](https://docs.expo.dev/config-plugins/introduction.md)——来自动化地为自己的库添加所需的配置副作用。这意味着库的副作用可以更具表现力、更强大、更稳定。对于原生代码副作用，我们还提供 [Android 生命周期监听器](https://docs.expo.dev/modules/android-lifecycle-listeners.md)和 [AppDelegate 订阅者](https://docs.expo.dev/modules/appdelegate-subscribers.md)，它们默认包含在 [prebuild 模板](./continuous-native-generation.md#templates)中。

#### Prebuild 如何帮助处理孤儿代码？

卸载某个包时，你必须确保移除了让它正常工作所需的全部副作用。一旦遗漏，就会留下无法追溯到具体某个包的孤儿代码；这类代码越积越多，让项目更难理解和维护。

**使用 Prebuild** 后，唯一的副作用是项目 Expo 配置（**app.json**）中的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)。一旦对应 node 模块被卸载，它会抛出错误，从而大幅减少孤儿配置。

#### Prebuild 可能不适合项目的情况

以下是 Expo Prebuild 可能**不**适合某些项目的几种原因：

#### 平台兼容性

Prebuild 只能用于 Expo SDK 支持的原生平台，即目前的 Android 和 iOS。Web 除外，因为 Web 使用浏览器而不是自定义原生运行时，不需要 `npx expo prebuild`。

#### 直接改动比模块化并自动化更快

所有原生改动都必须通过原生模块（使用 React Native 内置的 Native Module API 或 Expo Modules API）和配置插件来完成。这意味着如果你想快速往项目中加一个原生文件做试验，直接运行 prebuild 并手动添加文件可能更合适，之后再借助 [monorepo](https://docs.expo.dev/guides/monorepos.md)把它纳入正轨。我们计划通过为 [Expo 自动链接](https://docs.expo.dev/more/glossary-of-terms.md#expo-autolinking)添加功能来加速这一过程：在构建前查找原生目录之外的原生项目文件并链接它们。

如果你想修改配置（例如 **gradle.properties** 文件），则必须编写插件（[示例](https://github.com/expo/expo/blob/1c994bb042ad47fbf6878e3b5793d4545f2d1208/apps/native-component-list/app.config.js#L21-L28)）。借助辅助插件库可以轻松实现自动化，但如果你需要经常这样做，速度会稍慢一些。

#### 社区中的配置插件支持

并非所有包都支持 _Expo Prebuild_。如果你发现某个库安装后需要额外设置、且还没有配置插件，我们建议提一个 pull request 或 issue，让维护者了解这项功能需求。

许多包（例如 [`react-native-blurhash`](https://github.com/mrousavy/react-native-blurhash)）除了[自动链接](https://docs.expo.dev/more/glossary-of-terms.md#autolinking)所处理的内容之外不需要任何额外原生配置，因此不需要配置插件。

另一些包（例如 [`react-native-ble-plx`](https://github.com/Polidea/react-native-ble-plx)）确实需要额外设置，因此需要配置插件才能在 `npx expo prebuild` 中使用（本例中有一个外部插件 [`@config-plugins/react-native-ble-plx`](https://github.com/expo/config-plugins/tree/main/packages/react-native-ble-plx)）。

此外，我们还有一个[生态外配置插件](https://github.com/expo/config-plugins)仓库，为尚未采用该体系的流行包提供插件。可以把它理解为 TypeScript 的 [DefinitelyTyped](https://github.com/DefinitelyTyped/DefinitelyTyped)。我们更希望由包自己提供配置插件，但如果它们尚未采用，社区可以使用该仓库中列出的包。
