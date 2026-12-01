---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/standalone_owl_application.html
source_hash: sha256:f7827294822a69b9f551bbd52e3b4f7ce91b7614e6141516587487c1b5711aae
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 创建独立的Owl应用程序

出于种种原因，您可能希望拥有一个不属于网页客户端一部分的独立Owl应用程序。Odoo中的一个示例是自助点餐应用程序，它让客户可以通过手机订餐。在本章中，我们将介绍实现类似功能所需的内容。

<a id="overview"></a>

## 概述

要拥有独立的Owl应用程序，需要以下几项内容：

- 应用程序的根组件
- 包含设置代码的资源包
- 调用该资源包的QWeb视图
- 渲染该视图的控制器

<a id="root-component"></a>

## 1. 根组件

为了简单起见，让我们从一个非常简单的组件开始，它只渲染“Hello, World!”。这将让我们一眼就能知道我们的设置是否正常工作。

首先，在`/your_module/static/src/standalone_app/root.xml`中创建模板。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="your_module.Root">
        Hello, World!
    </t>
</templates>
```

然后，在`/your_module/static/src/standalone_app/root.js`中为该组件创建JavaScript文件。

```js
import { Component } from "@odoo/owl";

export class Root extends Component {
    static template = "your_module.Root";
    static props = {};
}
```

一般来说，将挂载该组件的应用程序设置代码放在单独的文件中是一个好主意。在`/your_module/static/src/standalone_app/app.js`中创建将挂载该应用程序的JavaScript文件。

```js
import { whenReady } from "@odoo/owl";
import { mountComponent } from "@web/env";
import { Root } from "./root";

whenReady(() => mountComponent(Root, document.body));
```

`mountComponent`实用函数将负责创建Owl应用程序并对其进行正确配置：除其他事项外，它将创建一个环境，启动[服务](../reference/frontend/services.md#frontend-services)，确保该应用程序已翻译，并让该应用程序可以访问来自您的资源包的模板。

> **另见**
> [Owl组件参考](../reference/frontend/owl_components.md#frontend-components)。

<a id="creating-an-assets-bundle-containing-our-code"></a>

## 2. 创建包含我们的代码的资源包

在您的模块的清单文件中，创建一个新的[资源包](../reference/frontend/assets.md#reference-assets-bundle)。它应包含`web._assets_core`包，该包包含OdooJavaScript框架及其所需的核心库（例如Owl和luxon），之后您可以添加一个通配符，将您的应用程序的所有文件添加到该包中。

```py
{
    # ...
    'assets': {
        'your_module.assets_standalone_app': [
            ('include', 'web._assets_helpers'),
            'web/static/src/scss/pre_variables.scss',
            'web/static/lib/bootstrap/scss/_variables.scss',
            ('include', 'web._assets_bootstrap'),
            ('include', 'web._assets_core'),
            'your_module/static/src/standalone_app/**/*',
        ],
    }
}
```

其他行是使Bootstrap正常工作所需的包和scss文件。它们是强制性的，因为网页框架的组件使用bootstrap类进行样式设置和布局。

> **小心**
> 确保独立应用程序的文件仅添加到此包中，如果您已经有`web.assets_backend`或`web.assets_frontend`的定义，并且它们有通配符，请确保这些通配符与独立应用程序的文件不匹配，否则您的应用程序的启动代码将与这些包中现有的启动代码冲突。

> **另见**
> [模块清单文件参考](../reference/backend/module.md#reference-module-manifest)。

<a id="xml-view-that-calls-the-assets-bundle"></a>

## 3. 调用该资源包的XML视图

现在我们已经创建了资源包，我们需要创建一个使用该资源包的[QWeb视图](../reference/user_interface/view_architectures.md#reference-view-architectures-qweb)。

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <template id="your_module.standalone_app">&lt;!DOCTYPE html&gt;
        <html>
            <head>
                <script type="text/javascript">
                    var odoo = {
                        csrf_token: "<t t-nocache="The csrf token must always be up to date." t-esc="request.csrf_token(None)"/>",
                        debug: "<t t-out="debug"/>",
                        __session_info__: <t t-esc="json.dumps(session_info)"/>,
                    };
                </script>
                <t t-call-assets="your_module.assets_standalone_app" />
            </head>
            <body/>
        </html>
    </template>
</odoo>
```

此模板只做两件事：它初始化`odoo`全局变量，然后调用我们刚刚定义的资源包。初始化`odoo`全局变量是必要的步骤。此变量应为包含以下内容的对象：

- CSRF令牌，在许多情况下与HTTP控制器交互需要它。
- 调试值，在许多地方用于添加额外的日志记录或对开发者友好的检查。
- `__session_info__`，包含来自服务器的始终需要的信息，我们不想为此执行额外的请求。更多内容见下一节。

<a id="controller-that-renders-the-view"></a>

## 4. 渲染该视图的控制器

现在我们有了该视图，我们需要让用户可以访问它。为此，我们将创建一个渲染该视图并将其返回给用户的[HTTP控制器](../reference/backend/http.md#reference-controllers)。

```py
from odoo.http import request, route, Controller

class YourController(Controller):
    @route("/your_module/standalone_app", auth="public")
    def standalone_app(self):
        return request.render(
            'your_module.standalone_app',
            {
                'session_info': request.env['ir.http'].get_frontend_session_info(),
            }
        )
```

注意我们如何为该模板提供`session_info`。我们从`get_frontend_session_info`方法获取它，它最终将包含网页框架使用的信息，例如登录用户的当前用户ID、服务器版本、Odoo版本等。

此时，如果您在浏览器中打开网址`/your_module/standalone_app`，您应该会看到一个带有文本“Hello, World!”的空白页面。此时，您可以开始实际编写应用程序的代码。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/standalone_owl_application.html
