---
source_url: https://reactnative.dev/docs/running-on-simulator-ios
source_hash: sha256:78682fe73931338b059414c85328d3535b631559037886ed19775d2869f30f1a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 在模拟器上运行

## 启动模拟器

初始化 React Native 项目之后，你可以在新创建的项目目录中运行以下命令。

#### npm

```shell
npm run ios
```

#### Yarn

```shell
yarn ios
```

如果一切设置正确，你很快就会看到你的新应用在 iOS 模拟器中运行。

## 指定设备

你可以用 `--simulator` 标志指定模拟器应运行的设备，后面跟作为字符串的设备名称。默认是 `"iPhone 14"`。如果你想在 iPhone SE（第 3 代）上运行应用，请运行以下命令：

#### npm

```shell
npm run ios -- --simulator="iPhone SE (3rd generation)"
```

#### Yarn

```shell
yarn ios --simulator "iPhone SE (3rd generation)"
```

设备名称对应 Xcode 中可用设备的列表。你可以在控制台中运行 `xcrun simctl list devices` 来查看可用设备。

### 指定设备版本

如果你安装了多个 iOS 版本，你还需要指定其相应的版本。例如，要在 iPhone 14 Pro（16.0）上运行你的应用，请运行以下命令：

#### npm

```shell
npm run ios -- --simulator="iPhone 14 Pro (16.0)"
```

#### Yarn

```shell
yarn ios --simulator "iPhone 14 Pro (16.0)"
```

## 指定 UDID

你可以指定 `xcrun simctl list devices` 命令返回的设备 UDID。例如，要用 UDID `AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA` 运行你的应用，请运行以下命令：

#### npm

```shell
npm run ios -- --udid="AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA"
```

#### Yarn

```shell
yarn ios --udid "AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA"
```
