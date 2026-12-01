---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/web.html
source_hash: sha256:175a71773a601e9dd223c93984cd7ac2354faa82211f56c9824bfe42662cc75e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 自定义Web客户端

> **危险**
> 本教程已过时。

本指南介绍如何为Odoo的Web客户端创建模块。

要使用Odoo创建网站，请参阅[构建网站主题](./website_theme.md)；要添加业务功能或扩展Odoo现有的业务系统，请参阅[构建模块](./backend.md)。

> **警告**
> 本指南假定您已了解：
>
> - Javascript基础知识和良好实践
> - [jQuery](http://jquery.org)
> - [Underscore.js](http://underscorejs.org)
>
> 此外还需要[已安装的Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise.html)和[Git](http://git-scm.com)。

## 一个简单的模块

让我们从一个简单的Odoo模块开始，该模块包含基本的Web组件配置，并让我们能够测试Web框架。

示例模块可在线获取，可以使用以下命令下载：

```bash
$ git clone http://github.com/odoo/petstore
```

这将在您执行该命令的位置创建一个`petstore`文件夹。然后，您需要将该文件夹添加到Odoo的[`附加模块路径`](../reference/cli.md#cmdoption-odoo-bin-addons-path)中，创建一个新数据库并安装`oepetstore`模块。

如果您浏览`petstore`文件夹，您应该会看到以下内容：

```text
oepetstore
|-- images
|   |-- alligator.jpg
|   |-- ball.jpg
|   |-- crazy_circle.jpg
|   |-- fish.jpg
|   `-- mice.jpg
|-- __init__.py
|-- oepetstore.message_of_the_day.csv
|-- __manifest__.py
|-- petstore_data.xml
|-- petstore.py
|-- petstore.xml
`-- static
    `-- src
        |-- css
        |   `-- petstore.css
        |-- js
        |   `-- petstore.js
        `-- xml
            `-- petstore.xml
```

该模块已包含各种服务器端自定义内容。我们稍后会再回到这些内容，现在让我们专注于`static`文件夹中的Web相关内容。

Odoo模块中用于“Web”端的文件必须放置在`static`文件夹中，以便Web浏览器可以访问，位于该文件夹之外的文件无法被浏览器获取。`src/css`、`src/js`和`src/xml`子文件夹是约定俗成的，并非严格必需。

`oepetstore/static/css/petstore.css`

当前为空，将用于存放宠物商店内容的[CSS](http://www.w3.org/Style/CSS/Overview.en.html)

`oepetstore/static/xml/petstore.xml`

大部分为空，将包含[QWeb模板](../reference/frontend/qweb.md#reference-qweb)模板

`oepetstore/static/js/petstore.js`

最重要（且最有趣）的部分，以Javascript形式包含应用程序的逻辑（或至少其Web浏览器端的逻辑）。它目前应如下所示：

```javascript
odoo.oepetstore = function(instance, local) {
    var _t = instance.web._t,
        _lt = instance.web._lt;
    var QWeb = instance.web.qweb;

    local.HomePage = instance.Widget.extend({
        start: function() {
            console.log("pet store home page loaded");
        },
    });

    instance.web.client_actions.add(
        'petstore.homepage', 'instance.oepetstore.HomePage');
}
```

它仅在浏览器的控制台中打印一条小消息。

`static`文件夹中的文件需要在模块内定义，以便能够正确加载。`src/xml`中的所有内容都在`__manifest__.py`中定义，而`src/css`和`src/js`的内容则在`petstore.xml`或类似文件中定义。

> **警告**
> 所有JavaScript文件都会被拼接并[压缩](../glossary.md#term-minified)，以缩短应用程序加载时间。
>
> 缺点之一是调试会变得更加困难，因为单个文件会消失，代码的可读性会显著降低。可以通过启用“开发者模式”来禁用此过程：登录您的Odoo实例（默认用户名为*admin*，密码为*admin*），打开用户菜单（位于Odoo界面右上角），然后选择关于Odoo，再激活开发者模式：
>
> ![../../_images/about_odoo.png](https://www.odoo.com/documentation/19.0/_images/about_odoo.png)
>
> ![../../_images/devmode.png](https://www.odoo.com/documentation/19.0/_images/devmode.png)
>
> 这将重新加载Web客户端并禁用优化，使开发和调试更加轻松。

## Odoo JavaScript模块

Javascript没有内置模块。因此，在不同文件中定义的变量都会混在一起，并可能发生冲突。这催生了各种用于构建清晰命名空间并降低命名冲突风险的模块模式。

Odoo框架使用其中一种模式在Web附加模块中定义模块，以便为代码划分命名空间并正确安排其加载顺序。

`oepetstore/static/js/petstore.js`包含一个模块声明：

```javascript
odoo.oepetstore = function(instance, local) {
    local.xxx = ...;
}
```

在Odoo Web中，模块被声明为设置在全局`odoo`变量上的函数。函数的名称必须与附加模块相同（在本例中为`oepetstore`），以便框架能够找到它，并自动对其进行初始化。

当Web客户端加载您的模块时，它将调用根函数并提供两个参数：

- 第一个参数是Odoo Web客户端的当前实例，它提供对Odoo定义的各种功能（翻译、网络服务）以及核心或其他模块定义对象的访问。
- 第二个参数是Web客户端自动创建的您自己的本地命名空间。应可从模块外部访问的对象和变量（无论是因为Odoo Web客户端需要调用它们，还是因为其他人可能想要自定义它们）都应设置在该命名空间内。

## 类

与模块一样，与大多数面向对象语言不同，Javascript没有内置*类*[1](#id6)，尽管它提供了大致等效（即使更底层且更冗长）的机制。

为了简单易用，Odoo Web提供了一个基于John Resig的[Simple JavaScript Inheritance](http://ejohn.org/blog/simple-javascript-inheritance/)的类系统。

通过调用`odoo.web.Class()`的`extend()`方法来定义新类：

```javascript
var MyClass = instance.web.Class.extend({
    say_hello: function() {
        console.log("hello");
    },
});
```

`extend()`方法接受一个描述新类内容（方法和静态属性）的字典。在本例中，它将只有一个不带参数的`say_hello`方法。

使用`new`运算符实例化类：

```javascript
var my_object = new MyClass();
my_object.say_hello();
// print "hello" in the console
```

实例的属性可以通过`this`访问：

```javascript
var MyClass = instance.web.Class.extend({
    say_hello: function() {
        console.log("hello", this.name);
    },
});

var my_object = new MyClass();
my_object.name = "Bob";
my_object.say_hello();
// print "hello Bob" in the console
```

类可以通过定义`init()`方法来提供初始化器，以执行实例的初始设置。初始化器接收使用`new`运算符时传递的参数：

```javascript
var MyClass = instance.web.Class.extend({
    init: function(name) {
        this.name = name;
    },
    say_hello: function() {
        console.log("hello", this.name);
    },
});

var my_object = new MyClass("Bob");
my_object.say_hello();
// print "hello Bob" in the console
```

也可以通过在父类上调用`extend()`，从现有的（用户定义的）类创建子类，就像对`Class()`进行子类化时所做的那样：

```javascript
var MySpanishClass = MyClass.extend({
    say_hello: function() {
        console.log("hola", this.name);
    },
});

var my_object = new MySpanishClass("Bob");
my_object.say_hello();
// print "hola Bob" in the console
```

使用继承重写方法时，可以使用`this._super()`调用原始方法：

```javascript
var MySpanishClass = MyClass.extend({
    say_hello: function() {
        this._super();
        console.log("translation in Spanish: hola", this.name);
    },
});

var my_object = new MySpanishClass("Bob");
my_object.say_hello();
// print "hello Bob \n translation in Spanish: hola Bob" in the console
```

> **警告**
> `_super`不是标准方法，它会被动态设置为当前继承链中的下一个方法（如果有）。它仅在方法调用的*同步*部分期间定义，如需在异步处理程序中使用（在网络调用之后或在`setTimeout`回调中），应保留对其值的引用，而不应通过`this`访问：
>
> ```javascript
// broken, will generate an error
say_hello: function () {
    setTimeout(function () {
        this._super();
    }.bind(this), 0);
}

// correct
say_hello: function () {
    // don't forget .bind()
    var _super = this._super.bind(this);
    setTimeout(function () {
        _super();
    }.bind(this), 0);
}
```

## 微件基础

Odoo Web客户端捆绑了[jQuery](http://jquery.org)，以便于操作DOM。它很有用，并提供了比标准[W3C DOM](http://www.w3.org/TR/DOM-Level-3-Core/)[2](#dombugs)更好的API，但不足以构建复杂的应用程序，从而导致难以维护。

与面向对象的桌面UI工具包（例如[Qt](http://qt-project.org)、[Cocoa](https://developer.apple.com/technologies/mac/cocoa.html)或[GTK](http://www.gtk.org)）非常相似，Odoo Web让特定组件负责页面的各个部分。在Odoo Web中，此类组件的基础是`Widget()`类，这是一种专门用于处理页面部分并为用户显示信息的组件。

### 您的第一个微件

初始演示模块已提供一个基本微件：

```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        console.log("pet store home page loaded");
    },
});
```

它扩展了`Widget()`并重写了标准方法`start()`，该方法与之前的`MyClass`一样，目前几乎不做任何事情。

文件末尾的这一行：

```javascript
instance.web.client_actions.add(
    'petstore.homepage', 'instance.oepetstore.HomePage');
```

将我们的基本微件注册为客户端动作。客户端动作将在稍后解释，目前这只是让我们在选择宠物商店 ‣ 宠物商店 ‣ 主页菜单时能够调用并显示我们的微件。

> **警告**
> 因为该微件将从我们的模块外部调用，Web客户端需要它的“完全限定”名称，而不是本地版本。

### 显示内容

微件有许多方法和功能，但基础很简单：

- 设置微件
- 格式化微件的数据
- 显示微件

`HomePage`微件已有一个`start()`方法。该方法是常规微件生命周期的一部分，会在微件插入页面后自动调用。我们可以使用它来显示一些内容。

所有微件都有一个`$el`，它表示它们负责的页面部分（作为[jQuery](http://jquery.org)对象）。微件内容应插入到该处。默认情况下，`$el`是一个空的`<div>`元素。

如果`<div>`元素没有内容（或没有赋予其大小的特定样式），它通常对用户不可见，这就是启动`HomePage`时页面上不显示任何内容的原因。

让我们使用jQuery向微件的根元素添加一些内容：

```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        this.$el.append("<div>Hello dear Odoo user!</div>");
    },
});
```

现在，当您打开宠物商店 ‣ 宠物商店 ‣ 主页时，将显示该消息。

> **注意**
> 要刷新Odoo Web中加载的Javascript代码，您需要重新加载页面。无需重启Odoo服务器。

`HomePage`微件由Odoo Web使用并自动管理。要学习如何“从零开始”使用微件，让我们创建一个新的微件：

```javascript
local.GreetingsWidget = instance.Widget.extend({
    start: function() {
        this.$el.append("<div>We are so happy to see you again in this menu!</div>");
    },
});
```

现在，我们可以通过使用`GreetingsWidget`的`appendTo()`方法，将`GreetingsWidget`添加到`HomePage`中：

```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        this.$el.append("<div>Hello dear Odoo user!</div>");
        var greeting = new local.GreetingsWidget(this);
        return greeting.appendTo(this.$el);
    },
});
```

- `HomePage`首先将其自身内容添加到其DOM根中
- 然后`HomePage`实例化`GreetingsWidget`
- 最后，它告诉`GreetingsWidget`在何处插入自身，将其`$el`的一部分委托给`GreetingsWidget`。

调用`appendTo()`方法时，它会要求微件在指定位置插入自身并显示其内容。在调用`appendTo()`期间将调用`start()`方法。

要查看所显示界面之下发生了什么，我们将使用浏览器的DOM资源管理器。但首先，让我们稍稍修改我们的微件，通过`向其根元素添加类`，以便更轻松地找到它们的位置：

```javascript
local.HomePage = instance.Widget.extend({
    className: 'oe_petstore_homepage',
    ...
});
local.GreetingsWidget = instance.Widget.extend({
    className: 'oe_petstore_greetings',
    ...
});
```

如果您能找到DOM的相关部分（右键单击文本，然后选择检查元素），它应如下所示：

```html
<div class="oe_petstore_homepage">
    <div>Hello dear Odoo user!</div>
    <div class="oe_petstore_greetings">
        <div>We are so happy to see you again in this menu!</div>
    </div>
</div>
```

这清楚地显示了由`Widget()`自动创建的两个`<div>`元素，因为我们在它们上面添加了一些类。

我们还可以看到我们自己添加的两个包含消息的div

最后，请注意，表示`GreetingsWidget`实例的`<div class="oe_petstore_greetings">`元素位于表示`HomePage`实例的`<div class="oe_petstore_homepage">`*内部*，因为我们执行了追加操作。

### 微件父级和子级

在上一部分中，我们使用以下语法实例化了一个微件：

```javascript
new local.GreetingsWidget(this);
```

第一个参数是`this`，在该情况下它是一个`HomePage`实例。这告诉正在创建的微件哪个其他微件是它的*父级*。

正如我们所见，微件通常由另一个微件插入到DOM中，并且位于该另一个微件根元素的*内部*。这意味着大多数微件是另一个微件的“组成部分”，并代表它而存在。我们将容器称为*父级*，将包含的微件称为*子级*。

由于多种技术和概念上的原因，微件必须知道谁是它的父级以及谁是它的子级。

`getParent()`

可用于获取微件的父级：

```javascript
local.GreetingsWidget = instance.Widget.extend({
    start: function() {
        console.log(this.getParent().$el );
        // will print "div.oe_petstore_homepage" in the console
    },
});
```

`getChildren()`

可用于获取其子级列表：

```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        var greeting = new local.GreetingsWidget(this);
        greeting.appendTo(this.$el);
        console.log(this.getChildren()[0].$el);
        // will print "div.oe_petstore_greetings" in the console
    },
});
```

重写微件的`init()`方法时，*至关重要*的是将父级传递给`this._super()`调用，否则该关系将无法正确建立：

```javascript
local.GreetingsWidget = instance.Widget.extend({
    init: function(parent, name) {
        this._super(parent);
        this.name = name;
    },
});
```

最后，如果微件没有父级（例如，因为它是应用程序的根微件），可以将`null`作为父级提供：

```javascript
new local.GreetingsWidget(null);
```

### 销毁微件

如果您可以向用户显示内容，您也应该能够将其清除。这通过`destroy()`方法完成：

```javascript
greeting.destroy();
```

销毁微件时，它将首先对其所有子级调用`destroy()`。然后将其自身从DOM中删除。如果您在`init()`或`start()`中设置了必须显式清理的永久结构（因为垃圾回收器不会处理它们），您可以重写`destroy()`。

> **危险**
> 重写`destroy()`时，必须始终调用`_super()`，否则微件及其子级将无法正确清理，即使不显示错误，也可能导致内存泄漏和“幽灵事件”。

## QWeb模板引擎

在上一节中，我们通过直接操作（并添加至）其DOM向微件添加了内容：

```javascript
this.$el.append("<div>Hello dear Odoo user!</div>");
```

这允许生成和显示任何类型的内容，但在生成大量DOM时会变得难以处理（大量重复、引号问题等）

与许多其他环境一样，Odoo的解决方案是使用[模板引擎](http://en.wikipedia.org/wiki/Web_template_system)。Odoo的模板引擎称为[QWeb模板](../reference/frontend/qweb.md#reference-qweb)。

QWeb是一种基于XML的模板语言，类似于[Genshi](http://en.wikipedia.org/wiki/Genshi_(templating_language))、[Thymeleaf](http://en.wikipedia.org/wiki/Thymeleaf)或[Facelets](http://en.wikipedia.org/wiki/Facelets)。它具有以下特征：

- 它完全用JavaScript实现，并在浏览器中渲染
- 每个模板文件（XML文件）包含多个模板
- 它在Odoo Web的`Widget()`中有特殊支持，尽管它也可以在Odoo Web客户端之外使用（也可以不依赖QWeb而使用`Widget()`）

> **注意**
> 使用QWeb而不是现有Javascript模板引擎的原因在于对预先存在（第三方）模板的可扩展性，就像Odoo[视图](../reference/user_interface/view_records.md)一样。
>
> 大多数Javascript模板引擎基于文本，这排除了轻松的结构可扩展性，而基于XML的模板引擎可以使用例如XPath或CSS以及树修改DSL（甚至仅使用XSLT）进行通用修改。这种灵活性和可扩展性是Odoo的核心特征，失去它被认为是不可接受的。

### 使用QWeb

首先，让我们在几乎为空的`oepetstore/static/src/xml/petstore.xml`文件中定义一个简单的QWeb模板：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="HomePageTemplate">
        <div style="background-color: red;">This is some simple HTML</div>
    </t>
</templates>
```

现在，我们可以在`HomePage`微件内使用此模板。使用在页面顶部定义的`QWeb`加载器变量，我们可以调用XML文件中定义的模板：

```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        this.$el.append(QWeb.render("HomePageTemplate"));
    },
});
```

`QWeb.render()`查找指定的模板，将其渲染为字符串并返回结果。

但是，由于`Widget()`对QWeb有特殊集成，可以通过其`template`属性直接在微件上设置模板：

```javascript
local.HomePage = instance.Widget.extend({
    template: "HomePageTemplate",
    start: function() {
        ...
    },
});
```

尽管结果看起来相似，但这两种用法之间有两个区别：

- 使用第二个版本时，模板在调用`start()`之前立即渲染
- 在第一个版本中，模板的内容被添加到微件的根元素中，而在第二个版本中，模板的根元素被直接*设置为*微件的根元素。这就是“问候”子微件也会获得红色背景的原因

> **警告**
> 模板应该具有单个非`t`根元素，特别是当它们被设置为微件的`template`时。如果存在多个“根元素”，结果是未定义的（通常只会使用第一个根元素，而其他元素将被忽略）
#### QWeb上下文
QWeb模板可以被赋予数据，并且可以包含基本的显示逻辑。
对于对`QWeb.render()`的显式调用，模板数据作为第二个参数传递：
```javascript
QWeb.render("HomePageTemplate", {name: "Klaus"});
```
模板修改为：
```xml
<t t-name="HomePageTemplate">
    <div>Hello <t t-esc="name"/></div>
</t>
```
将得到：
```html
<div>Hello Klaus</div>
```
使用`Widget()`的集成时，无法向模板提供额外数据。模板将被赋予单个`widget`上下文变量，该变量引用在调用`start()`之前正被渲染的微件（该微件的状态本质上将是由`init()`设置的状态）：
```xml
<t t-name="HomePageTemplate">
    <div>Hello <t t-esc="widget.name"/></div>
</t>
```
```javascript
local.HomePage = instance.Widget.extend({
    template: "HomePageTemplate",
    init: function(parent) {
        this._super(parent);
        this.name = "Mordecai";
    },
    start: function() {
    },
});
```
结果：
```html
<div>Hello Mordecai</div>
```
#### 模板声明
我们已经了解了如何*渲染*QWeb模板，现在让我们看看模板本身的语法。
QWeb模板由与QWeb*指令*混合的常规XML组成。QWeb指令通过以`t-`开头的XML属性声明。
最基本的指令是`t-name`，用于在模板文件中声明新模板：
```xml
<templates>
    <t t-name="HomePageTemplate">
        <div>This is some simple HTML</div>
    </t>
</templates>
```
`t-name`采用正在定义的模板的名称，并声明可以使用`QWeb.render()`调用它。它只能在模板文件的顶层使用。
#### 转义
`t-esc`指令可用于输出文本：
```xml
<div>Hello <t t-esc="name"/></div>
```
它采用一个会被求值的Javascript表达式，然后该表达式的结果会被HTML转义并插入文档中。由于它是一个表达式，因此可以像上面那样仅提供一个变量名，或提供更复杂的表达式，例如计算：
```xml
<div><t t-esc="3+5"/></div>
```
或方法调用：
```xml
<div><t t-esc="name.toUpperCase()"/></div>
```
#### 输出HTML
要在正被渲染的页面中注入HTML，请使用`t-raw`。与`t-esc`一样，它采用任意Javascript表达式作为参数，但它不执行HTML转义步骤。
```xml
<div><t t-raw="name.link(user_account)"/></div>
```
> **危险**
> `t-raw`*不得*用于任何可能包含未转义的用户提供内容的数据，因为这会导致[跨站脚本](http://en.wikipedia.org/wiki/Cross-site_scripting)漏洞
<a id="conditionals"></a>
#### 条件
QWeb可以使用`t-if`拥有条件块。该指令采用任意表达式，如果该表达式为假值（`false`、`null`、`0`或空字符串），则整个块会被抑制，否则会显示。
```xml
<div>
    <t t-if="true == true">
        true is true
    </t>
    <t t-if="true == false">
        true is not true
    </t>
</div>
```
> **注意**
> QWeb没有“else”结构，请使用第二个`t-if`并将原始条件取反。如果是复杂或开销大的表达式，您可能希望将该条件存储在局部变量中。
#### 迭代
要在列表上迭代，请使用`t-foreach`和`t-as`。`t-foreach`采用一个返回要迭代的列表的表达式，`t-as`采用一个要在迭代期间绑定到每个项目的变量名。
```xml
<div>
    <t t-foreach="names" t-as="name">
        <div>
            Hello <t t-esc="name"/>
        </div>
    </t>
</div>
```
> **注意**
> `t-foreach`也可以与数字和对象（字典）一起使用
#### 定义属性
QWeb提供两个相关指令来定义计算属性：`t-att-name`和`t-attf-name`。在任一情况下，*name*都是要创建的属性的名称（例如，`t-att-id`在渲染后定义属性`id`）。
`t-att-`采用一个javascript表达式，该表达式的结果被设置为属性的值，如果属性的全部值都是计算得出的，则它最有用：
```xml
<div>
    Input your name:
    <input type="text" t-att-value="defaultName"/>
</div>
```
`t-attf-`采用*格式字符串*。格式字符串是内部带有插值块的字面文本，插值块是位于`{{`和`}}`之间的javascript表达式，它将被该表达式的结果替换。它对于部分字面、部分计算的属性（例如类）最有用：
```xml
<div t-attf-class="container {{ left ? 'text-left' : '' }} {{ extra_class }}">
    insert content here
</div>
```
#### 调用其他模板
模板可以拆分为子模板（为了简单性、可维护性、可重用性，或为了避免过度的标记嵌套）。
这是使用`t-call`指令完成的，该指令采用要渲染的模板的名称：
```xml
<t t-name="A">
    <div class="i-am-a">
        <t t-call="B"/>
    </div>
</t>
<t t-name="B">
    <div class="i-am-b"/>
</t>
```
渲染`A`模板将得到：
```xml
<div class="i-am-a">
    <div class="i-am-b"/>
</div>
```
子模板继承其调用者的渲染上下文。
#### 要了解更多关于QWeb的信息
有关QWeb参考，请参阅[QWeb模板](../reference/frontend/qweb.md#reference-qweb)。
#### 练习
> **练习**
> 微件中QWeb的用法
>
> 创建一个微件，其构造函数除了`parent`之外还采用两个参数：`product_names`和`color`。
>
> - `product_names`应该是一个字符串数组，每一个都是产品的名称
> - `color`是一个包含CSS颜色格式的颜色的字符串（即：黑色为`#000000`）。
>
> 该微件应将给定的产品名称一个接一个地显示在下方，每一个都在一个单独的框中，该框具有值为`color`的背景颜色和边框。您应该使用QWeb来渲染HTML。任何必要的CSS都应在`oepetstore/static/src/css/petstore.css`中。
>
> 在`HomePage`中使用该微件并带有半打产品。
## 微件助手
### `Widget`的jQuery选择器
可以通过在微件的DOM根上调用`find()`方法来选择微件内的DOM元素：
```javascript
this.$el.find("input.my_input")...
```
但由于这是常见操作，`Widget()`通过`$()`方法提供了等效的快捷方式：
```javascript
local.MyWidget = instance.Widget.extend({
    start: function() {
        this.$("input.my_input")...
    },
});
```
> **警告**
> 全局jQuery函数`$()`*绝不*应在除非绝对必要时使用：对微件根的选择限定在该微件范围内并是其局部的，但使用`$()`的选择对页面／应用是全局的，并可能匹配其他微件和视图的部分，从而导致奇怪或危险的副作用。由于微件通常应仅作用于其拥有的DOM部分，因此没有理由进行全局选择。
### 更简单的DOM事件绑定
我们之前已使用常规jQuery事件处理程序（例如`.click()`或`.change()`）在微件元素上绑定了DOM事件：
```javascript
local.MyWidget = instance.Widget.extend({
    start: function() {
        var self = this;
        this.$(".my_button").click(function() {
            self.button_clicked();
        });
    },
    button_clicked: function() {
        ..
    },
});
```
虽然这有效，但它有一些问题：
1. 它相当冗长
2. 它不支持在运行时替换微件的根元素，因为绑定仅在运行`start()`时（在微件初始化期间）执行
3. 它需要处理`this`绑定问题
因此，微件通过`events`提供了DOM事件绑定的快捷方式：
```javascript
local.MyWidget = instance.Widget.extend({
    events: {
        "click .my_button": "button_clicked",
    },
    button_clicked: function() {
        ..
    }
});
```
`events`是一个事件到要在事件触发时调用的函数或方法的对象（映射）：
- 键是事件名称，可能用CSS选择器细化，在这种情况下，仅当事件发生在选定的子元素上时，函数或方法才会运行：`click`将处理微件内的所有点击，但`click .my_button`将仅处理带有`my_button`类的元素中的点击
- 值是在事件触发时要执行的操作
  它可以是函数：
  ```javascript
events: {
    'click': function (e) { /* code here */ }
}
```
  或对象上方法的名称（见上例）。
  在任一情况下，`this`都是微件实例，并且处理程序被赋予单个参数，即该事件的[jQuery事件对象](http://api.jquery.com/category/events/event-object/)。
## 微件事件和属性
### 事件
微件提供事件系统（与上述DOM／jQuery事件系统分离）：微件可以在自身上触发事件，而其他微件（或自身）可以绑定自身并监听这些事件：
```javascript
local.ConfirmWidget = instance.Widget.extend({
    events: {
        'click button.ok_button': function () {
            this.trigger('user_chose', true);
        },
        'click button.cancel_button': function () {
            this.trigger('user_chose', false);
        }
    },
    start: function() {
        this.$el.append("<div>Are you sure you want to perform this action?</div>" +
            "<button class='ok_button'>Ok</button>" +
            "<button class='cancel_button'>Cancel</button>");
    },
});
```
此微件充当外观，将用户输入（通过DOM事件）转换为父微件可以绑定自身的可记录的内部事件。
`trigger()`将要触发的事件的名称作为其第一个（强制）参数，任何进一步的参数都被视为事件数据并直接传递给监听器。
然后，我们可以设置一个父事件，实例化我们的通用微件并使用`on()`监听`user_chose`事件：
```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        var widget = new local.ConfirmWidget(this);
        widget.on("user_chose", this, this.user_chose);
        widget.appendTo(this.$el);
    },
    user_chose: function(confirm) {
        if (confirm) {
            console.log("The user agreed to continue");
        } else {
            console.log("The user refused to continue");
        }
    },
});
```
`on()`绑定一个要在由`event_name`标识的事件发生时调用的函数。`func`参数是要调用的函数，`object`是如果它是方法则该函数相关的对象。如果`trigger()`有任何附加参数，绑定的函数将使用这些附加参数调用。示例：
```javascript
start: function() {
    var widget = ...
    widget.on("my_event", this, this.my_event_triggered);
    widget.trigger("my_event", 1, 2, 3);
},
my_event_triggered: function(a, b, c) {
    console.log(a, b, c);
    // will print "1 2 3"
}
```
> **注意**
> 在另一个微件上触发事件通常是个坏主意。该规则的主要例外是`odoo.web.bus`，它专门存在以在整个Odoo网络应用中广播任何微件都可能感兴趣的事件。
### 属性
属性与常规对象属性非常相似，因为它们允许在微件实例上存储数据，但它们具有在设置时触发事件的附加功能：
```javascript
start: function() {
    this.widget = ...
    this.widget.on("change:name", this, this.name_changed);
    this.widget.set("name", "Nicolas");
},
name_changed: function() {
    console.log("The new value of the property 'name' is", this.widget.get("name"));
}
```
- `set()`设置属性的值并触发`change:propname`（其中*propname*是作为第一个参数传递给`set()`的属性名称）和`change`
- `get()`检索属性的值。
### 练习
> **练习**
> 微件属性和事件
>
> 创建一个微件`ColorInputWidget`，它将显示3个`<input type="text">`。这些`<input>`中的每一个都专用于输入从00到FF的十六进制数字。当用户修改这些`<input>`中的任何一个时，该微件必须查询三个`<input>`的内容，连接它们的值以获得完整的CSS颜色代码（即：`#00FF00`）并将结果放入名为`color`的属性中。请注意，您可以绑定在任何HTML`<input>`元素上的jQuery`change()`事件和可以查询该`<input>`当前值的`val()`方法可能对本练习有用。
>
> 然后，修改`HomePage`微件以实例化`ColorInputWidget`并显示它。`HomePage`微件还应显示一个空矩形。该矩形必须始终、在任何时刻都具有与`ColorInputWidget`实例的`color`属性中的颜色相同的背景颜色。
>
> 使用QWeb生成所有HTML。
## 修改现有微件和类
Odoo网络框架的类系统允许使用`include()`方法直接修改现有类：
```javascript
var TestClass = instance.web.Class.extend({
    testMethod: function() {
        return "hello";
    },
});

TestClass.include({
    testMethod: function() {
        return this._super() + " world";
    },
});

console.log(new TestClass().testMethod());
// will print "hello world"
```
该系统类似于继承机制，只是它将就地改变目标类，而不是创建新类。
在这种情况下，`this._super()`将调用正被替换／重新定义的方法的原始实现。如果该类已经有子类，则子类中对`this._super()`的所有调用都将调用在`include()`调用中定义的新实现。如果该类（或其任何子类）的某些实例是在调用`include()`之前创建的，这也将有效。
<a id="translations"></a>
## 翻译
在Python和JavaScript代码中翻译文本的过程非常相似。您可能已经注意到`petstore.js`文件开头的这些行：
```javascript
var _t = instance.web._t,
    _lt = instance.web._lt;
```
这些行仅用于在当前JavaScript模块中导入翻译函数。它们的使用如下：
```javascript
this.$el.text(_t("Hello user!"));
```
在Odoo中，翻译文件通过扫描源代码自动生成。所有调用特定函数的代码片段都会被检测到，其内容会被添加到翻译文件中，然后该文件将被发送给译者。在Python中，该函数是`_()`。在JavaScript中，该函数是`_t()`（还有`_lt()`）。
`_t()`将返回为其给定的文本定义的翻译。如果没有为该文本定义翻译，它将按原样返回原始文本。
> **注意**
> 要在可翻译字符串中注入用户提供的值，建议在翻译*之后*使用带有命名参数的[_.str.sprintf](http://gabceb.github.io/underscore.string.site/#sprintf)：
>
> ```javascript
this.$el.text(_.str.sprintf(
    _t("Hello, %(user)s!"), {
    user: "Ed"
}));
```
>
> 这使可翻译字符串对译者更可读，并为他们重新排序或忽略参数提供了更大的灵活性。
`_lt()`（“lazy translate”）类似，但有些更复杂：它不是立即翻译其参数，而是返回一个对象，该对象在转换为字符串时将执行翻译。
它用于在翻译系统初始化之前定义可翻译术语，例如对于类属性（因为模块在配置用户语言和下载翻译之前加载）。
## 与Odoo服务器通信
### 联系模型
大多数与Odoo的操作都涉及与实现业务问题的*模型*通信，这些模型然后将（潜在地）与某些存储引擎（通常是[PostgreSQL](http://en.wikipedia.org/wiki/PostgreSQL)）交互。
尽管[jQuery](http://jquery.org)为网络交互提供了[$.ajax](http://api.jquery.com/jquery.ajax/)函数，但与Odoo通信需要额外的元数据，在每次调用之前设置这些元数据会冗长且容易出错。因此，Odoo网络提供了更高级别的通信原语。
为了演示这一点，文件`petstore.py`已包含一个带有示例方法的小模型：
```python
class message_of_the_day(models.Model):
    _name = "oepetstore.message_of_the_day"

    @api.model
    def my_method(self):
        return {"hello": "world"}

    message = fields.Text(),
    color = fields.Char(size=20),
```
这声明了一个带有两个字段的模型，以及一个返回字面字典的方法`my_method()`。
这是一个调用`my_method()`并显示结果的示例微件：
```javascript
local.HomePage = instance.Widget.extend({
    start: function() {
        var self = this;
        var model = new instance.web.Model("oepetstore.message_of_the_day");
        model.call("my_method", {context: new instance.web.CompoundContext()}).then(function(result) {
            self.$el.append("<div>Hello " + result["hello"] + "</div>");
            // will show "Hello world" to the user
        });
    },
});
```
用于调用Odoo模型的类是`odoo.Model()`。它以Odoo模型的名称作为第一个参数实例化（此处为`oepetstore.message_of_the_day`）。
`call()`可用于调用Odoo模型的任何（公共）方法。它采用以下位置参数：
`name`
要调用的方法的名称，此处为`my_method`
`args`
要提供给该方法的[位置参数](https://docs.python.org/2/glossary.html#term-argument)数组。由于该示例没有要提供的位置参数，因此未提供`args`参数。
这是另一个带有位置参数的示例：
```python
@api.model
def my_method2(self, a, b, c): ...
```
```javascript
model.call("my_method", [1, 2, 3], ...
// with this a=1, b=2 and c=3
```
`kwargs`
要传递的[关键字参数](https://docs.python.org/2/glossary.html#term-argument)映射。该示例提供单个命名参数`context`。
```python
@api.model
def my_method2(self, a, b, c): ...
```
```javascript
model.call("my_method", [], {a: 1, b: 2, c: 3, ...
// with this a=1, b=2 and c=3
```
`call()`返回一个延迟对象，该延迟对象以模型方法返回的值作为第一个参数解析。
### CompoundContext
上一节在方法调用中使用了未解释的`context`参数：
```javascript
model.call("my_method", {context: new instance.web.CompoundContext()})
```
上下文就像网络客户端在调用方法时始终会提供给服务器的“神奇”参数。上下文是包含多个键的字典。其中最重要的键之一是用户的语言，服务器用它来翻译应用的所有消息。另一个是用户的时区，如果Odoo被不同国家的人使用，则用于正确计算日期和时间。
`argument`在所有方法中都是必需的，否则可能会发生坏事（例如应用无法正确翻译）。这就是为什么当您调用模型的方法时，应始终提供该参数。实现这一点的解决方案是使用`odoo.web.CompoundContext()`。

`CompoundContext()`是用于将用户的上下文（包含语言、时区等）传递给服务器、同时向上下文添加新键的类（某些模型的方法使用添加到上下文的任意键）。它通过向其构造函数传递任意数量的字典或其他`CompoundContext()`实例来创建。它将在把所有这些上下文发送到服务器之前合并它们。

```javascript
model.call("my_method", {context: new instance.web.CompoundContext({'new_key': 'key_value'})})
```

```python
@api.model
def my_method(self):
    print(self.env.context)
    // will print: {'lang': 'en_US', 'new_key': 'key_value', 'tz': 'Europe/Brussels', 'uid': 1}
```

您可以看到参数`context`中的字典包含一些与Odoo中当前用户的配置相关的键，以及在实例化`CompoundContext()`时添加的`new_key`键。

### 查询

虽然`call()`足以用于与Odoo模型的任何交互，但Odoo Web提供了一个用于更简单、更清晰地查询模型（基于各种条件获取记录）的辅助工具：`query()`，它充当[`search()`](../reference/backend/orm.md#odoo.models.Model.search)和：[`read()`](../reference/backend/orm.md#odoo.models.Model.read)常见组合的快捷方式。它提供了更清晰的搜索和读取模型的语法：

```javascript
model.query(['name', 'login', 'user_email', 'signature'])
     .filter([['active', '=', true], ['company_id', '=', main_company]])
     .limit(15)
     .all().then(function (users) {
    // do work with users records
});
```

相比之下：

```javascript
model.call('search', [['active', '=', true], ['company_id', '=', main_company]], {limit: 15})
    .then(function (ids) {
        return model.call('read', [ids, ['name', 'login', 'user_email', 'signature']]);
    })
    .then(function (users) {
        // do work with users records
    });
```

- `query()`将可选的字段列表作为参数（如果未提供字段，则获取模型的所有字段）。它返回一个`odoo.web.Query()`，该对象可在执行前进一步自定义
- `Query()`表示正在构建的查询。它是不可变的，用于自定义查询的方法实际上返回一个修改后的副本，因此可以并排使用原始版本和新版本。有关其自定义选项，请参阅`Query()`。

当查询按需要设置好后，只需调用`all()`来执行它并返回一个指向其结果的延迟对象。该结果与[`read()`](../reference/backend/orm.md#odoo.models.Model.read)的结果相同，是一个字典数组，其中每个字典是一个请求的记录，每个请求的字段是一个字典键。

## 练习

> **练习**
> 每日消息
>
> 创建一个显示`oepetstore.message_of_the_day`模型的最后一条记录的`MessageOfTheDay`小部件。该小部件应在其显示后立即获取其记录。
>
> 在Pet Store主页中显示该小部件。

> **练习**
> 宠物玩具列表
>
> 创建一个显示5个玩具（使用它们的名称和图像）的`PetToysList`小部件。
>
> 宠物玩具并未存储在新模型中，而是使用特殊类别*Pet Toys*存储在`product.product`中。您可以通过前往Pet Store‣Pet Store‣Pet Toys查看预生成的玩具并添加新玩具。您可能需要研究`product.product`以创建正确的域来仅选择宠物玩具。
>
> 在Odoo中，图像通常存储在编码为[base64](http://en.wikipedia.org/wiki/Base64)的常规字段中，HTML支持使用`<img src="data:mime_type;base64,base64_image_data"/>`直接从base64显示图像
>
> `PetToysList`小部件应显示在主页上`MessageOfTheDay`小部件的右侧。您需要使用CSS进行一些布局以实现这一点。

## 现有Web组件

### 动作管理器

在Odoo中，许多操作都从一个[动作](../reference/backend/actions.md)开始：打开菜单项（到视图）、打印报表，……

动作是描述客户端应对一段内容的激活做出何种反应的数据片段。动作可以被存储（并通过模型读取），也可以即时生成（由javascript代码在客户端本地生成，或由模型的方法远程生成）。

在Odoo Web中，负责处理并响应这些动作的组件是*动作管理器*。

#### 使用动作管理器

可以通过创建一个描述正确类型的[一个动作](../reference/backend/actions.md)的字典，并使用它调用动作管理器实例，从javascript代码中显式调用动作管理器。

`do_action()`是`Widget()`查找“当前”动作管理器并执行动作的快捷方式：

```javascript
instance.web.TestWidget = instance.Widget.extend({
    dispatch_to_new_action: function() {
        this.do_action({
            type: 'ir.actions.act_window',
            res_model: "product.product",
            res_id: 1,
            views: [[false, 'form']],
            target: 'current',
            context: {},
        });
    },
});
```

最常见的动作`type`是`ir.actions.act_window`，它为模型提供视图（以各种方式显示模型），其最常见的属性有：

`res_model`

要在视图中显示的模型

`res_id (optional)`

对于表单视图，`res_model`中预选的记录

`views`

列出可通过该动作使用的视图。一个`[view_id, view_type]`列表，`view_id`可以是正确类型的视图的数据库标识符，也可以是`false`以对指定类型使用默认视图。视图类型不能多次出现。该动作默认将打开列表中的第一个视图。

`target`

`current`（默认值）用该动作替换网页客户端的“content”部分，或`new`以在对话框中打开该动作。

`context`

要在动作中使用的附加上下文数据。

> **练习**
> 跳转到产品
>
> 修改`PetToysList`组件，以便点击玩具时用该玩具的表单视图替换主页。

<a id="client-actions"></a>

### 客户端动作

在本指南中，我们使用了一个简单的`HomePage`小部件，当我们选择正确的菜单项时，网页客户端会自动启动它。但Odoo Web如何知道要启动此小部件？因为该小部件被注册为*客户端动作*。

客户端动作（顾名思义）是一种几乎完全在客户端中定义的动作类型，对于Odoo Web是在javascript中定义。服务器仅发送一个动作标签（任意名称），并可选地添加几个参数，但除此之外，*一切*都由自定义客户端代码处理。

我们的小部件通过以下方式注册为客户端动作的处理程序：

```javascript
instance.web.client_actions.add('petstore.homepage', 'instance.oepetstore.HomePage');
```

`instance.web.client_actions`是一个`Registry()`，动作管理器在需要执行客户端动作时会在其中查找客户端动作处理程序。`add()`的第一个参数是客户端动作的名称（标签），第二个参数是从Odoo网页客户端根到小部件的路径。

当必须执行客户端动作时，动作管理器会在注册表中查找其标签，遍历指定路径并显示在末尾找到的小部件。

> **注意**
> 客户端动作处理程序也可以是常规函数，在这种情况下它将被调用，其结果（如果有）将被解释为要执行的下一个动作。

在服务器端，我们只是定义了一个`ir.actions.client`动作：

```xml
<record id="action_home_page" model="ir.actions.client">
    <field name="tag">petstore.homepage</field>
</record>
```

以及一个打开该动作的菜单：

```xml
<menuitem id="home_page_petstore_menu" parent="petstore_menu"
          name="Home Page" action="action_home_page"/>
```

### 视图的架构

Odoo Web的大部分实用性（和复杂性）都存在于视图中。每种视图类型都是在客户端中显示模型的一种方式。

#### 视图管理器

当`ActionManager`实例收到类型为`ir.actions.act_window`的动作时，它会将视图本身的同步和处理委托给*视图管理器*，视图管理器随后将根据原始动作的要求设置一个或多个视图：

![../../_images/viewarchitecture.png](https://www.odoo.com/documentation/19.0/_images/viewarchitecture.png)

#### 视图

大多数[Odoo视图](../reference/user_interface/view_records.md)都是通过`odoo.web.View()`的子类实现的，该子类为处理事件和显示模型信息提供了一些通用的基本结构。

*搜索视图*被主要的Odoo框架视为一种视图类型，但由网页客户端单独处理（因为它是一个更永久的固定部分，并且可以与其他视图交互，而常规视图则不能）。

视图负责加载其自身的描述XML（使用`fields_view_get`）及其所需的任何其他数据源。为此，视图会获得一个设置为`view_id`属性的可选视图标识符。

视图还会被提供一个`DataSet()`实例，该实例保存大多数必要的模型信息（模型名称以及可能的各种记录标识）。

视图可能还希望通过重写`do_search()`并根据需要更新其`DataSet()`来处理搜索查询。

### 表单视图字段

一个常见的需求是扩展网页表单视图以添加显示字段的新方式。

所有内置字段都有默认的显示实现，可能需要新的表单小部件来正确地与新字段类型交互（例如[GIS](../glossary.md#term-GIS)字段），或为现有字段类型提供新的表示和交互方式（例如验证应包含电子邮件地址并将其显示为电子邮件链接的[`Char`](../reference/backend/orm.md#odoo.fields.Char)字段）。

要显式指定应使用哪个表单小部件来显示字段，只需在视图的XML描述中使用`widget`属性：

```xml
<field name="contact_mail" widget="email"/>
```

> **注意**
> - 在表单视图的“view”（只读）和“edit”模式中使用的是同一个小部件，不可能在一个模式中使用一个小部件而在另一个模式中使用另一个小部件
> - 并且给定字段（名称）不能在同一表单中多次使用
> - 小部件可以忽略表单视图的当前模式，并在视图和编辑模式中保持相同

字段在表单视图读取其XML描述并构建表示该描述的相应HTML之后，由表单视图实例化。此后，表单视图将使用一些方法与字段对象通信。这些方法由`FieldInterface`接口定义。几乎所有字段都继承`AbstractField`抽象类。该类定义了一些需要由大多数字段实现的默认机制。

以下是字段类的一些职责：

- 字段类必须显示字段的值并允许用户编辑该值。
- 它必须正确实现Odoo所有字段中可用的3个字段属性。`AbstractField`类已经实现了一种动态计算这些属性值的算法（它们可能随时更改，因为它们的值会根据其他字段的值而变化）。它们的值存储在*小部件属性*中（小部件属性已在本指南前面解释过）。每个字段类的职责是检查这些小部件属性并根据其值动态调整。以下是每个属性的描述：
  - `required`：该字段在保存前必须有值。如果`required`为`true`且字段没有值，则字段的`is_valid()`方法必须返回`false`。
  - `invisible`：当其为`true`时，该字段必须不可见。`AbstractField`类已经对该行为进行了基本实现，适用于大多数字段。
  - `readonly`：当为`true`时，用户不得编辑该字段。Odoo中的大多数字段根据`readonly`的值具有完全不同的行为。例如，`FieldChar`在可编辑时显示HTML`<input>`，在只读时仅显示文本。这也意味着它比仅实现一种行为需要更多的代码，但这是确保良好用户体验所必需的。
- 字段有两个方法，`set_value()`和`get_value()`，表单视图调用它们来给出要显示的值并取回用户输入的新值。这些方法必须能够处理在对模型执行`read()`时由Odoo服务器给出的值，并为`write()`返回有效值。请记住，在Odoo中，用于表示由`read()`给出的值和提供给`write()`的值的JavaScript/Python数据类型不一定相同。例如，当您读取many2one时，它始终是一个元组，其第一个值是所指记录的标识，第二个是获取的名称（即：`(15, "Agrolait")`）。但当您写入many2one时，它必须是单个整数，而不再是元组。`AbstractField`对这些方法有默认实现，适用于简单数据类型，并设置名为`value`的小部件属性。

请注意，为更好地理解如何实现字段，强烈建议您直接在Odoo网页客户端的代码中查看`FieldInterface`接口和`AbstractField`类的定义。

#### 创建新类型的字段

在这一部分，我们将解释如何创建新类型的字段。此处的示例将是重新实现`FieldChar`类并逐步解释每个部分。

##### 简单只读字段

以下是仅显示文本的第一个实现。用户将无法修改字段的内容。

```javascript
local.FieldChar2 = instance.web.form.AbstractField.extend({
    init: function() {
        this._super.apply(this, arguments);
        this.set("value", "");
    },
    render_value: function() {
        this.$el.text(this.get("value"));
    },
});

instance.web.form.widgets.add('char2', 'instance.oepetstore.FieldChar2');
```

在此示例中，我们声明了一个名为`FieldChar2`的类，它继承自`AbstractField`。我们还将此类注册在注册表`instance.web.form.widgets`中，键为`char2`。这将允许我们通过在视图的XML声明中的`<field/>`标签中指定`widget="char2"`，在任何表单视图中使用此新字段。

在此示例中，我们定义了一个方法：`render_value()`。它所做的只是显示小部件属性`value`。这些是由`AbstractField`类定义的两个工具。如前所述，表单视图将调用字段的`set_value()`方法来设置要显示的值。此方法在`AbstractField`中已有默认实现，仅设置小部件属性`value`。`AbstractField`还会在自身上监视`change:value`事件，并在事件发生时调用`render_value()`。因此，`render_value()`是一个便于在子类中实现的方法，用于在字段值每次更改时执行某些操作。

在`init()`方法中，如果表单视图未指定，我们还定义字段的默认值（此处我们假设`char`字段的默认值应为空字符串）。

##### 读写字段

仅显示内容而不允许用户修改的只读字段可能有用，但Odoo中的大多数字段还允许编辑。这使得字段类更加复杂，主要是因为字段应处理可编辑和不可编辑两种模式，这些模式通常完全不同（出于设计和可用性目的），并且字段必须能够随时在模式之间切换。

为知道当前字段应处于哪种模式，`AbstractField`类设置了一个名为`effective_readonly`的小部件属性。该字段应监视该小部件属性的变化并相应地显示正确的模式。例如：

```javascript
local.FieldChar2 = instance.web.form.AbstractField.extend({
    init: function() {
        this._super.apply(this, arguments);
        this.set("value", "");
    },
    start: function() {
        this.on("change:effective_readonly", this, function() {
            this.display_field();
            this.render_value();
        });
        this.display_field();
        return this._super();
    },
    display_field: function() {
        var self = this;
        this.$el.html(QWeb.render("FieldChar2", {widget: this}));
        if (! this.get("effective_readonly")) {
            this.$("input").change(function() {
                self.internal_set_value(self.$("input").val());
            });
        }
    },
    render_value: function() {
        if (this.get("effective_readonly")) {
            this.$el.text(this.get("value"));
        } else {
            this.$("input").val(this.get("value"));
        }
    },
});

instance.web.form.widgets.add('char2', 'instance.oepetstore.FieldChar2');
```

```xml
<t t-name="FieldChar2">
    <div class="oe_field_char2">
        <t t-if="! widget.get('effective_readonly')">
            <input type="text"></input>
        </t>
    </div>
</t>
```

在`start()`方法（在小部件附加到DOM后立即调用）中，我们绑定到`change:effective_readonly`事件。这使我们能够在小部件属性`effective_readonly`每次更改时重新显示字段。此事件处理程序将调用`display_field()`，该方法也在`start()`中直接调用。此`display_field()`是专门为此字段创建的，它不是`AbstractField`或任何其他类中定义的方法。我们可以使用此方法根据当前模式显示字段的内容。

从现在起，此字段的概念是典型的，只是需要大量验证来了解`effective_readonly`属性的状态：

- 在用于显示该部件内容的QWeb模板中，如果处于读写模式，则会显示一个`<input type="text" />`，而在只读模式下则不显示任何特定内容。
- 在`display_field()`方法中，我们必须绑定`<input type="text" />`的`change`事件，以了解用户何时更改了值。发生这种情况时，我们使用该字段的新值调用`internal_set_value()`方法。这是由`AbstractField`类提供的便捷方法。该方法将在`value`属性中设置新值，但不会触发对`render_value()`的调用（这是不必要的，因为`<input type="text" />`已包含正确的值）。
- 在`render_value()`中，我们根据处于只读模式还是读写模式，使用完全不同的代码来显示该字段的值。

> **练习**
> 创建颜色字段
>
> 创建一个`FieldColor`类。该字段的值应为一个字符串，其中包含如CSS中使用的颜色代码（示例：红色为`#FF0000`）。在只读模式下，此颜色字段应显示一个小色块，其颜色与该字段的值相对应。在读写模式下，您应显示一个`<input type="color" />`。该类型的`<input />`是一个HTML5组件，并非在所有浏览器中都有效，但在Google Chrome中运行良好。因此，用作练习是可以的。
>
> 您可以在`message_of_the_day`模型的表单视图中对名为`color`的字段使用该部件。作为额外奖励，您可以更改在本指南上一部分中创建的`MessageOfTheDay`部件，以使用`color`字段中指示的背景颜色显示每日消息。

### 表单视图自定义部件

表单字段用于编辑单个字段，并且与某个字段内在关联。由于这可能具有限制性，因此也可以创建不受如此限制且与特定生命周期关联较少的*表单部件*。

可以通过`widget`标签将自定义表单部件添加到表单视图中：

```xml
<widget type="xxx" />
```

这种类型的部件将仅由表单视图在根据XML定义创建HTML期间创建。它们具有与字段相同的属性（如`effective_readonly`属性），但它们未被分配给某个确切的字段。因此，它们没有像`get_value()`和`set_value()`这样的方法。它们必须继承自`FormWidget`抽象类。

表单部件可以通过监听表单字段的更改并获取或修改其值来与表单字段交互。它们可以通过其`field_manager`属性访问表单字段：

```javascript
local.WidgetMultiplication = instance.web.form.FormWidget.extend({
    start: function() {
        this._super();
        this.field_manager.on("field_changed:integer_a", this, this.display_result);
        this.field_manager.on("field_changed:integer_b", this, this.display_result);
        this.display_result();
    },
    display_result: function() {
        var result = this.field_manager.get_field_value("integer_a") *
                     this.field_manager.get_field_value("integer_b");
        this.$el.text("a*b = " + result);
    }
});

instance.web.form.custom_widgets.add('multiplication', 'instance.oepetstore.WidgetMultiplication');
```

`FormWidget`通常就是`FormView()`本身，但从中使用的功能应限于由`FieldManagerMixin()`定义的功能，其中最有用的是：

- `get_field_value(field_name)()`，该方法返回某个字段的值。
- `set_values(values)()`设置多个字段值，接受一个`{field_name: value_to_set}`映射
- 每当名为`field_name`的字段的值发生更改时，都会触发事件`field_changed:field_name`

> **练习**
> 在Google地图上显示坐标
>
> 向`product.product`添加两个字段以存储纬度和经度，然后创建一个新的表单部件，以在地图上显示产品产地的纬度和经度。
>
> 要显示地图，请使用Google地图的嵌入代码：
>
> ```html
<iframe width="400" height="300" src="https://maps.google.com/?ie=UTF8&amp;ll=XXX,YYY&amp;output=embed">
</iframe>
```
>
> 其中`XXX`应替换为纬度，`YYY`应替换为经度。
>
> 在产品表单视图的新笔记本页面中显示这两个位置字段和使用它们的一个地图部件。

> **练习**
> 获取当前坐标
>
> 添加一个按钮，将产品的坐标重置为用户的位置，您可以使用[javascript地理定位API](http://diveintohtml5.info/geolocation.html)获取这些坐标。
>
> 现在，我们希望显示一个额外的按钮，以自动将坐标设置为当前用户的位置。
>
> 要获取用户的坐标，一种简单的方法是使用地理定位JavaScript API。[参阅在线文档以了解如何使用它](http://www.w3schools.com/html/html5_geolocation.asp)。
>
> 另请注意，当表单视图处于只读模式时，用户应无法点击该按钮。因此，此自定义部件应像任何字段一样正确处理`effective_readonly`属性。一种方法是当`effective_readonly`为真时使该按钮消失。

[1]作为与实例不同的单独概念。在许多语言中，类是功能完备的对象，本身也是实例（属于元类），但在类与实例之间仍然存在两个相当独立的层级

[2]以及弥合跨浏览器差异，尽管随着时间的推移，这已变得不那么必要

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/web.html
