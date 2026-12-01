---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/discover_js_framework/02_build_a_dashboard.html
source_hash: sha256:c1a121612729e0bfcc00bd5c4d8fa1a3025bae6c4bc2a88c9d407272e63fe090
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第2章：构建仪表板

本教程的第一部分向你介绍了Owl的大多数理念。现在是时候完整地学习Web客户端所使用的Odoo JavaScript框架了。

![../../../_images/previously_learned.svg](https://www.odoo.com/documentation/19.0/_images/previously_learned.svg)

要开始，你需要一个正在运行的Odoo服务器和已搭建的开发环境。在进入练习之前，请确保已按照本[教程介绍](../discover_js_framework.md#tutorials-discover-js-framework-setup)中描述的所有步骤操作。在本章中，我们将从`awesome_dashboard`附加模块提供的空仪表板开始。我们将使用Odoo JavaScript框架，逐步向其添加功能。

![../../../_images/overview_02.png](https://www.odoo.com/documentation/19.0/_images/overview_02.png)

解决方案

本章每个练习的解决方案托管在[官方Odoo教程仓库](https://github.com/odoo/tutorials/commits/19.0-discover-js-framework-solutions/awesome_dashboard)上。

<a id="a-new-layout"></a>

## 1. 新布局

Odoo Web客户端中的大多数屏幕都使用通用布局：顶部是带有一些按钮的控制面板，正下方是主内容区。这是使用[Layout组件](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/search/layout.js)完成的，该组件位于`@web/search/layout`中。

1. 更新位于`awesome_dashboard/static/src/`中的`AwesomeDashboard`组件，以使用`Layout`组件。你可以将`{controlPanel: {} }`用作`Layout`组件的`display`属性。
2. 向`Layout`添加`className`属性：`className="'o_dashboard h-100'"`
3. 添加`dashboard.scss`文件，在其中将`.o_dashboard`的background-color设置为灰色（或你喜欢的颜色）

打开[http://localhost:8069/web](http://localhost:8069/web)，然后打开Awesome Dashboard应用，并查看结果。

![../../../_images/new_layout.png](https://www.odoo.com/documentation/19.0/_images/new_layout.png)

> **另见**
> - [示例：在客户端动作中使用Layout](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/webclient/actions/reports/report_action.js)和[模板](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/webclient/actions/reports/report_action.xml)
> - [示例：在看板视图中使用Layout](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/kanban/kanban_controller.xml)

<a id="theory-services"></a>

## 理论：服务

在实践中，每个组件（根组件除外）都可能随时被销毁，并被另一个组件替换（或不替换）。这意味着每个组件的内部状态不是持久的。在许多情况下这没有问题，但肯定存在我们希望保留一些数据的情况。例如，每次显示频道时，不应重新加载所有Discuss消息。

此外，我们可能需要编写一些不是组件的代码。可能是处理所有条形码的代码，或管理用户配置（上下文等）的代码。

Odoo框架定义了[服务](../../reference/frontend/services.md#frontend-services)的概念，它是一段持久的代码，用于导出状态和／或函数。每个服务可以依赖于其他服务，组件可以导入服务。

以下示例注册了一个简单的服务，该服务每5秒显示一次通知：

```js
import { registry } from "@web/core/registry";

const myService = {
    dependencies: ["notification"],
    start(env, { notification }) {
        let counter = 1;
        setInterval(() => {
            notification.add(`Tick Tock ${counter++}`);
        }, 5000);
    },
};

registry.category("services").add("myService", myService);
```

任何组件都可以访问服务。假设我们有一个用于维护某些共享状态的服务：

```js
import { registry } from "@web/core/registry";

const sharedStateService = {
    start(env) {
        let state = {};
        return {
            getValue(key) {
                return state[key];
            },
            setValue(key, value) {
                state[key] = value;
            },
        };
    },
};

registry.category("services").add("shared_state", sharedStateService);
```

然后，任何组件都可以这样做：

```js
import { useService } from "@web/core/utils/hooks";

setup() {
   this.sharedState = useService("shared_state");
   const value = this.sharedState.getValue("somekey");
   // do something with value
}
```

<a id="add-some-buttons-for-quick-navigation"></a>

## 2. 添加一些用于快速导航的按钮

Odoo提供的一个重要服务是`action`服务：它可以执行Odoo定义的所有各类标准动作。例如，以下是一个组件如何通过其xml id执行动作：

```js
import { useService } from "@web/core/utils/hooks";
...
setup() {
      this.action = useService("action");
}
openSettings() {
      this.action.doAction("base_setup.action_general_configuration");
}
...
```

现在让我们向控制面板添加两个按钮：

1. 一个`Customers`按钮，用于打开包含所有客户的看板视图（此动作已存在，因此你应使用[其xml id](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/odoo/addons/base/views/res_partner_views.xml#L510)）。
2. 一个`Leads`按钮，用于在`crm.lead`模型上打开包含列表视图和表单视图的动态动作。请参考[此动作服务的用法示例](https://github.com/odoo/odoo/blob/ef424a9dc22a5abbe7b0a6eff61cf113826f04c0/addons/account/static/src/components/journal_dashboard_activity/journal_dashboard_activity.js#L28-L35)。

![../../../_images/navigation_buttons.png](https://www.odoo.com/documentation/19.0/_images/navigation_buttons.png)

> **另见**
> [代码：action服务](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/webclient/actions/action_service.js)

<a id="add-a-dashboard-item"></a>

## 3. 添加仪表板项目

现在让我们改进内容。

1. 创建一个通用的`DashboardItem`组件，以美观的卡片布局显示其默认插槽。它应接受一个可选的`size`数字属性，默认为`1`。宽度应硬编码为`(18*size)rem`。
2. 向仪表板添加两张卡片。一张不指定大小，另一张大小为2。

![../../../_images/dashboard_item.png](https://www.odoo.com/documentation/19.0/_images/dashboard_item.png)

> **另见**
> [Owl的插槽系统](https://github.com/odoo/owl/blob/master/doc/v2/reference/slots.md)

<a id="call-the-server-add-some-statistics"></a>

## 4. 调用服务器，添加一些统计数据

让我们通过添加几个仪表板项目来改进仪表板，以显示*真实*的业务数据。`awesome_dashboard`附加模块提供了一个`/awesome_dashboard/statistics`路由，用于返回一些有趣的信息。

要调用特定的控制器，我们需要使用[rpc](../../reference/frontend/services.md#frontend-services-rpc)函数。它只导出一个执行请求的函数：`rpc(route, params, settings)`。基本请求可能如下所示：

```js
import { rpc } from "@web/core/network/rpc";
// ...

setup() {
   onWillStart(async () => {
      const result = await rpc("/my/controller", {a: 1, b: 2});
   })
   // ...
}
```

1. 更新`Dashboard`，使其使用`rpc`函数并调用统计路由`/awesome_dashboard/statistics`。
2. 在仪表板中显示几张包含以下内容的卡片：
   - 本月新订单数量
   - 本月新订单总金额
   - 本月每个订单T恤的平均金额
   - 本月已取消订单数量
   - 订单从‘new’变为‘sent’或‘cancelled’的平均时间

![../../../_images/statistics.png](https://www.odoo.com/documentation/19.0/_images/statistics.png)

> **另见**
> [代码：rpc](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/core/network/rpc.js)

<a id="cache-network-calls-create-a-service"></a>

## 5. 缓存网络调用，创建服务

如果打开浏览器开发者工具中的Network选项卡，你会看到每次显示客户端动作时都会调用`/awesome_dashboard/statistics`。这是因为每次挂载`Dashboard`组件时都会调用`onWillStart`钩子。但在这种情况下，我们希望仅在第一次执行，因此实际上需要在`Dashboard`组件之外维护一些状态。这是服务的一个很好的用例！

1. 注册并导入新的`awesome_dashboard.statistics`服务。
2. 它应提供一个`loadStatistics`函数，该函数一旦被调用，便执行实际的rpc，并始终返回相同的信息。
3. 使用来自`@web/core/utils/functions`的[memoize](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/addons/web/static/src/core/utils/functions.js#L11)实用函数，该函数允许缓存统计数据。
4. 在`Dashboard`组件中使用此服务。
5. 检查其是否按预期工作。

> **另见**
> - [示例：简单服务](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/core/network/http_service.js)
> - [示例：带依赖项的服务](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/core/user_service.js)

<a id="display-a-pie-chart"></a>

## 6. 显示饼图

每个人都喜欢图表（！），所以让我们在仪表板中添加一个饼图。它将显示每种尺码已售T恤的比例：S／M／L／XL／XXL。

在本练习中，我们将使用[Chart.js](https://www.chartjs.org/)。它是图表视图使用的图表库。但是，默认情况下不会加载它，因此我们需要将其添加到我们的资源包中，或对其进行延迟加载。延迟加载通常更好，因为如果用户不需要，就不必每次都加载chartjs代码。

1. 创建`PieChart`组件。
2. 在其`onWillStart`方法中，加载chartjs，你可以使用[loadJs](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/addons/web/static/src/core/assets.js#L23)函数来加载`/web/static/lib/Chart/Chart.js`。
3. 在`DashboardItem`中使用`PieChart`组件，以显示[饼图](https://www.chartjs.org/docs/2.8.0/charts/doughnut.html)，该饼图显示每种尺码已售T恤的数量（该信息可在`/statistics`路由中获得）。请注意，你可以使用`size`属性使其看起来更大。
4. `PieChart`组件需要渲染一个canvas，并使用`chart.js`在其上绘制。
5. 使其正常工作！

![../../../_images/pie_chart.png](https://www.odoo.com/documentation/19.0/_images/pie_chart.png)

> **另见**
> - [示例：延迟加载js文件](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/addons/web/static/src/views/graph/graph_renderer.js#L57)
> - [示例：在组件中渲染图表](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/addons/web/static/src/views/graph/graph_renderer.js#L618)

<a id="real-life-update"></a>

## 7. 实时更新

由于我们将数据加载移到了缓存中，它永远不会更新。但假设我们查看的是快速变化的数据，因此希望定期（例如，每10分钟）重新加载新数据。

这实现起来相当简单，只需在统计服务中使用`setTimeout`或`setInterval`。但是，棘手的部分在这里：如果当前正在显示仪表板，应立即对其进行更新。

为此，可以使用`reactive`对象：它就像`useState`返回的代理，但不与任何组件关联。然后组件可以对其执行`useState`以订阅其更改。

1. 更新统计服务以每10分钟重新加载数据（为进行测试，请改用10秒！）
2. 将其修改为返回[reactive](https://github.com/odoo/owl/blob/master/doc/v2/reference/reactivity.md#reactive)对象。重新加载数据应就地更新该reactive对象。
3. `Dashboard`组件现在可以将其与`useState`一起使用

> **另见**
> - [关于响应性的文档](https://github.com/odoo/owl/blob/master/doc/v2/reference/reactivity.md)
> - [示例：在服务中使用reactive](https://github.com/odoo/odoo/blob/bb1b5aed9b6d96ae1b0d044341812b51ed72a05d/addons/mail/static/src/discuss/call/common/rtc_service.js#L124)

<a id="lazy-loading-the-dashboard"></a>

## 8. 延迟加载仪表板

假设我们的仪表板变得相当大，并且只对我们的部分用户有意义。在这种情况下，对我们的仪表板及所有相关资源进行延迟加载可能是有意义的，这样我们仅在实际想要查看它时才付出加载代码的代价。

一种方法是使用`LazyComponent`（来自`@web/core/assets`）作为中间件，它将在显示我们的组件之前加载资源包。

> **示例**
> `example_action.js`：
>
> ```javascript
export class ExampleComponentLoader extends Component {
    static components = { LazyComponent };
    static template = xml`
        <LazyComponent bundle="'example_module.example_assets'" Component="'ExampleComponent'" />
    `;
}

registry.category("actions").add("example_module.example_action", ExampleComponentLoader);
```

1. 将所有仪表板资源移动到子文件夹`/dashboard`中，以便更容易添加到资源包。
2. 创建包含`/dashboard`文件夹所有内容的`awesome_dashboard.dashboard`资源包。
3. 修改`dashboard.js`，使其注册到`lazy_components`注册表，而不是`actions`。
4. 在`src/dashboard_action.js`中，创建一个使用`LazyComponent`的中间组件，并将其注册到`actions`注册表。

<a id="making-our-dashboard-generic"></a>

## 9. 使我们的仪表板通用

到目前为止，我们有了一个运行良好的仪表板。但它目前在仪表板模板中是硬编码的。如果我们想要自定义仪表板，该怎么办？也许某些用户有不同的需求，想要查看其他数据。

因此，下一步是使我们的仪表板通用：不再在模板中硬编码其内容，而是迭代仪表板项目列表。但随后会出现许多问题：如何表示仪表板项目，如何注册它，它应接收什么数据，等等。设计此类系统有许多不同的方法，各有权衡。

在本教程中，我们将仪表板项目定义为具有以下结构的对象：

```js
const item = {
   id: "average_quantity",
   description: "Average amount of t-shirt",
   Component: StandardItem,
   // size and props are optionals
   size: 3,
   props: (data) => ({
      title: "Average amount of t-shirt by order this month",
      value: data.average_quantity
   }),
};
```

`description`值将在后面的练习中有用，用于显示用户可以添加到其仪表板的项目的名称。`size`数字是可选的，仅描述将显示的仪表板项目的大小。最后，`props`函数是可选的。如果未给出，我们将仅把`statistics`对象作为数据提供。但如果已定义，它将用于计算组件的特定属性。

目标是将仪表板的内容替换为以下代码片段：

```xml
<t t-foreach="items" t-as="item" t-key="item.id">
   <DashboardItem size="item.size || 1">
      <t t-set="itemProp" t-value="item.props ? item.props(statistics) : {'data': statistics}"/>
      <t t-component="item.Component" t-props="itemProp" />
   </DashboardItem>
</t>
```

请注意，上面的示例展示了Owl的两个高级特性：动态组件和动态属性。

我们目前有两种项目组件：带标题和数字的数字卡片，以及带一些标签和饼图的饼图卡片。

1. 创建并实现两个组件：`NumberCard`和`PieChartCard`，并带有相应的属性。
2. 创建文件`dashboard_items.js`，在其中定义并导出项目列表，使用`NumberCard`和`PieChartCard`来重建我们当前的仪表板。
3. 在我们的`Dashboard`组件中导入该项目列表，将其添加到组件，并更新模板以使用如上所示的`t-foreach`。
   ```js
setup() {
   this.items = items;
}
```

现在，我们的仪表板模板是通用的！

<a id="making-our-dashboard-extensible"></a>

## 10. 使我们的仪表板可扩展

但是，我们的项目列表的内容仍然是硬编码的。让我们通过使用注册表来修复它：

1. 不再导出列表，而是将所有仪表板项目注册到`awesome_dashboard`注册表中
2. 在`Dashboard`组件中导入`awesome_dashboard`注册表的所有项目

现在仪表板很容易扩展。任何想要向仪表板注册新项目的其他Odoo附加模块只需将其添加到注册表即可。

<a id="add-and-remove-dashboard-items"></a>

## 11. 添加和删除仪表板项目

让我们看看如何使我们的仪表板可自定义。为简单起见，我们将用户仪表板配置保存在本地存储中，以便它是持久的，但目前我们不必处理服务器。

仪表板配置将保存为已删除项目id的列表。

1、在控制面板中添加一个带有齿轮图标的按钮，以表明它是一个设置按钮。
2、点击该按钮应打开一个对话框。
3、在该对话框中，我们希望看到所有现有仪表板项目的列表，每个项目都带有一个复选框。
4、页脚中应有一个`Apply`按钮。点击它将构建一个包含所有未选中项目编号的列表。
5、我们希望将该值存储在本地存储中。
6、并修改`Dashboard`组件，通过移除配置中的项目编号来过滤当前项目。

![../../../_images/items_configuration.png](https://www.odoo.com/documentation/19.0/_images/items_configuration.png)

<a id="going-further"></a>

## 12、更进一步

以下是一些如果你有时间可以尝试做的小改进的列表：

1、确保你的应用程序可以被[翻译](../../howtos/translations.md#reference-translations)（使用`env._t`）。
2、点击饼图的某个部分应打开具有相应尺寸的所有订单的列表视图。
3、将仪表板的内容保存在服务器上的用户设置中！
4、使其具有响应性：在移动模式下，每张卡片应占据宽度的100%。

> **另见**
> - [使用env._t函数的示例](https://github.com/odoo/odoo/blob/457836d19b865fc2f6b9dc3216c1de715e0d7c31/addons/account/static/src/components/bills_upload/bills_upload.js#L116)
> - [代码：web/中的翻译代码](https://github.com/odoo/odoo/blob/457836d19b865fc2f6b9dc3216c1de715e0d7c31/addons/web/static/src/core/l10n/translation.js#L22)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/discover_js_framework/02_build_a_dashboard.html
