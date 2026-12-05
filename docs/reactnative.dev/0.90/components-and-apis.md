---
source_url: https://reactnative.dev/docs/components-and-apis
source_hash: sha256:68c040b6bf185cd91b7cd28ee36c97c641d65831187682be2a02f68493c90ff7
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 核心组件与 API

React Native 提供了许多内置的[核心组件](./intro-react-native-components.md)，可以直接用来构建应用。你可以在左侧边栏（窄屏时是上方菜单）找到它们的完整列表。如果拿不准从哪里开始，可以先看看下面这些分类：

- [基础组件](./components-and-apis.md#basic-components)
- [用户界面](./components-and-apis.md#user-interface)
- [列表视图](./components-and-apis.md#list-views)
- [Android 专用](./components-and-apis.md#android-components-and-apis)
- [iOS 专用](./components-and-apis.md#ios-components-and-apis)
- [其他](./components-and-apis.md#others)

你并不局限于 React Native 自带的组件和 API。React Native 有成千上万的社区开发者。如果你在找一个实现某个具体功能的库，请参考[这篇关于寻找库的指南](./libraries.md#finding-libraries)。

## 基础组件

大多数应用最终都会用到下面这些基础组件中的一个或多个。

- [**View**](./view.md)：构建 UI 最基础的组件。
- [**Text**](./text.md)：用于显示文本的组件。
- [**Image**](./image.md)：用于显示图片的组件。
- [**TextInput**](./textinput.md)：用于通过键盘向应用输入文本的组件。
- [**Pressable**](./pressable.md)：可以检测按压交互各个阶段的包装组件，作用于它的任意子元素。
- [**ScrollView**](./scrollview.md)：提供可承载多个组件和视图的滚动容器。
- [**StyleSheet**](./stylesheet.md)：提供类似 CSS 样式表的抽象层。

## 用户界面

下面这些常用的用户界面控件在任何平台上都能渲染。

- [**Button**](./button.md)：处理触摸的基础按钮组件，在各平台上都能渲染得不错。
- [**Switch**](./switch.md)：渲染一个布尔输入控件。

## 列表视图

与更通用的 [`ScrollView`](./scrollview.md) 不同，下面这些列表视图组件只渲染当前显示在屏幕上的元素。这使它们成为展示长列表数据时性能更好的选择。

- [**FlatList**](./flatlist.md)：用于渲染高性能可滚动列表的组件。
- [**SectionList**](./sectionlist.md)：类似 `FlatList`，但用于分节列表。

## Android 组件与 API

下面许多组件为常用的 Android 类提供了包装。

- [**BackHandler**](./backhandler.md)：检测用于返回导航的硬件按键。
- [**DrawerLayoutAndroid**](./drawerlayoutandroid.md)：在 Android 上渲染 `DrawerLayout`。
- [**PermissionsAndroid**](./permissionsandroid.md)：提供对 Android M 引入的权限模型的访问。
- [**ToastAndroid**](./toastandroid.md)：创建一个 Android Toast 提示。

## iOS 组件与 API

下面许多组件为常用的 UIKit 类提供了包装。

- [**ActionSheetIOS**](./actionsheetios.md)：用于显示 iOS 操作表或分享表的 API。

## 其他

这些组件对某些应用可能很有用。组件和 API 的完整清单，请看左侧边栏（窄屏时是上方菜单）。

- [**ActivityIndicator**](./activityindicator.md)：显示一个圆形加载指示器。
- [**Alert**](./alert.md)：按指定的标题和消息弹出一个警告对话框。
- [**Animated**](./animated.md)：用于创建流畅、强大且易于构建和维护的动画的库。
- [**Dimensions**](./dimensions.md)：提供获取设备尺寸的接口。
- [**KeyboardAvoidingView**](./keyboardavoidingview.md)：提供一个会自动避让虚拟键盘的视图。
- [**Linking**](./linking.md)：提供与应用的入站、出站链接交互的通用接口。
- [**Modal**](./modal.md)：提供在封闭视图之上展示内容的简便方式。
- [**PixelRatio**](./pixelratio.md)：提供对设备像素密度的访问。
- [**ReactNativeVersion**](./reactnativeversion.md)：在 JS 侧暴露解析后的 React Native 包版本。
- [**RefreshControl**](./refreshcontrol.md)：在 `ScrollView` 内部使用，添加下拉刷新功能。
- [**StatusBar**](./statusbar.md)：控制应用状态栏的组件。
