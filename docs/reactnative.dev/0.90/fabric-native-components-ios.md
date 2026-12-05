---
source_url: https://reactnative.dev/docs/fabric-native-components-ios
source_hash: sha256:88f706c8970a435f4a6f05f0b95812b3b1bf83aae8a932057055c16498622b5a
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Fabric 原生组件：iOS

现在是时候编写一些 iOS 平台代码，以便能够渲染 web 视图了。你需要遵循的步骤是：

- 运行 Codegen。
- 编写 `RCTWebView` 的代码
- 在应用中注册 `RCTWebView`

### 1. 运行 Codegen

你可以[手动运行](the-new-architecture/codegen-cli.md) Codegen，不过更简单的做法是用你将要演示该组件的应用来替你完成。

```bash
cd ios
bundle install
bundle exec pod install
```

重要的是你会看到来自 Codegen 的日志输出，我们将在 Xcode 中使用它来构建我们的 WebView 原生组件。

:::warning
你应该谨慎对待把生成的代码提交到仓库。生成的代码是特定于每个 React Native 版本的。使用 npm 的 [peerDependencies](https://nodejs.org/en/blog/npm/peer-dependencies) 来限制与 React Native 版本的兼容性。
:::

### 3. 编写 `RCTWebView`

我们需要用 Xcode 完成这 **5 个步骤**来准备好你的 iOS 项目：

1. 打开 CocoaPods 生成的 Xcode Workspace：

```bash
cd ios
open Demo.xcworkspace
```

2. 右键点击 app 并选择 `New Group`，把新 group 命名为 `WebView`。

3. 在 `WebView` group 中，创建 `New`→`File from Template`。

4. 使用 `Objective-C File` 模板，并命名为 `RCTWebView`。

5. 重复步骤 4，创建一个名为 `RCTWebView.h` 的头文件。

6. 把 `RCTWebView.m` 重命名为 `RCTWebView.mm`，使其成为 Objective-C++ 文件。

```text title="Demo/ios"
Podfile
...
Demo
├── AppDelegate.swift
├── SceneDelegate.swift
...
// highlight-start
├── RCTWebView.h
└── RCTWebView.mm
// highlight-end
```

创建好头文件和实现文件之后，你就可以开始实现它们了。

下面是 `RCTWebView.h` 文件的代码，它声明了组件的接口。

```objc title="Demo/RCTWebView/RCTWebView.h"
#import <React/RCTViewComponentView.h>
#import <UIKit/UIKit.h>

NS_ASSUME_NONNULL_BEGIN

@interface RCTWebView : RCTViewComponentView

// You would declare native methods you'd want to access from the view here

@end

NS_ASSUME_NONNULL_END
```

该类定义了一个 `RCTWebView`，它继承 `RCTViewComponentView` 类。这是所有原生组件的基类，由 React Native 提供。

实现文件（`RCTWebView.mm`）的代码如下：

```objc title="Demo/RCTWebView/RCTWebView.mm"
#import "RCTWebView.h"

#import <react/renderer/components/AppSpec/ComponentDescriptors.h>
#import <react/renderer/components/AppSpec/EventEmitters.h>
#import <react/renderer/components/AppSpec/Props.h>
#import <react/renderer/components/AppSpec/RCTComponentViewHelpers.h>
// highlight-next-line
#import <WebKit/WebKit.h>

using namespace facebook::react;

@interface RCTWebView () <RCTCustomWebViewViewProtocol, WKNavigationDelegate>
@end

@implementation RCTWebView {
  NSURL * _sourceURL;
  WKWebView * _webView;
}

-(instancetype)init
{
  if(self = [super init]) {
    // highlight-start
    _webView = [WKWebView new];
    _webView.navigationDelegate = self;
    [self addSubview:_webView];
    // highlight-end
  }
  return self;
}

- (void)updateProps:(Props::Shared const &)props oldProps:(Props::Shared const &)oldProps
{
  const auto &oldViewProps = *std::static_pointer_cast<CustomWebViewProps const>(_props);
  const auto &newViewProps = *std::static_pointer_cast<CustomWebViewProps const>(props);

  // Handle your props here
  if (oldViewProps.sourceURL != newViewProps.sourceURL) {
    NSString *urlString = [NSString stringWithCString:newViewProps.sourceURL.c_str() encoding:NSUTF8StringEncoding];
    _sourceURL = [NSURL URLWithString:urlString];
    // highlight-start
    if ([self urlIsValid:newViewProps.sourceURL]) {
      [_webView loadRequest:[NSURLRequest requestWithURL:_sourceURL]];
    }
    // highlight-end
  }

  [super updateProps:props oldProps:oldProps];
}

-(void)layoutSubviews
{
  [super layoutSubviews];
  _webView.frame = self.bounds;

}

#pragma mark - WKNavigationDelegate

// highlight-start
-(void)webView:(WKWebView *)webView didFinishNavigation:(WKNavigation *)navigation
{
  CustomWebViewEventEmitter::OnScriptLoaded result = CustomWebViewEventEmitter::OnScriptLoaded{CustomWebViewEventEmitter::OnScriptLoadedResult::Success};
  self.eventEmitter.onScriptLoaded(result);
}

- (BOOL)urlIsValid:(std::string)propString
{
  if (propString.length() > 0 && !_sourceURL) {
    CustomWebViewEventEmitter::OnScriptLoaded result = CustomWebViewEventEmitter::OnScriptLoaded{CustomWebViewEventEmitter::OnScriptLoadedResult::Error};

    self.eventEmitter.onScriptLoaded(result);
    return NO;
  }
  return YES;
}

// Event emitter convenience method
- (const CustomWebViewEventEmitter &)eventEmitter
{
  return static_cast<const CustomWebViewEventEmitter &>(*_eventEmitter);
}
// highlight-end

+ (ComponentDescriptorProvider)componentDescriptorProvider
{
  return concreteComponentDescriptorProvider<CustomWebViewComponentDescriptor>();
}

@end
```

这段代码用 Objective-C++ 编写，包含多个细节：

- `@interface` 实现了两个协议：
  - `RCTCustomWebViewViewProtocol`，由 Codegen 生成；
  - `WKNavigationDelegate`，由 WebKit 框架提供，用于处理 web 视图的导航事件；
- `init` 方法实例化 `WKWebView`，把它添加到子视图中，并设置 `navigationDelegate`；
- `updateProps` 方法在组件 props 变化时由 React Native 调用；
- `layoutSubviews` 方法描述自定义视图需要如何布局；
- `webView:didFinishNavigation:` 方法让你处理 `WKWebView` 加载完页面后要做什么；
- `urlIsValid:(std::string)propString` 方法检查作为 prop 收到的 URL 是否有效；
- `eventEmitter` 方法是一个工具，用于获取强类型的 `eventEmitter` 实例
- `componentDescriptorProvider` 返回由 Codegen 生成的 `ComponentDescriptor`；

#### 添加 WebKit 框架

:::note
这一步之所以需要，只是因为我们正在创建一个 Web 视图。iOS 上的 Web 组件需要链接 Apple 提供的 WebKit 框架。如果你的组件不需要访问 web 特有的功能，可以跳过这一步。
:::

web 视图需要访问 Apple 通过随 Xcode 和设备提供的框架之一所提供的某些功能：WebKit。
你可以在原生代码中看到这一点，`RCTWebView.mm` 中添加了 `#import <WebKit/WebKit.h>` 一行。

要在应用中链接 WebKit 框架，请遵循以下步骤：

1. 在 Xcode 中，点击你的项目
2. 选择 app target
3. 选择 General 标签页
4. 向下滚动，直到找到 *"Frameworks, Libraries, and Embedded Contents"* 区块，然后按下 `+` 按钮

5. 在搜索栏中筛选 WebKit
6. 选中 WebKit 框架
7. 点击 Add。
