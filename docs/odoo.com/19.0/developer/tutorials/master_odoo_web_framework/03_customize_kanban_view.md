---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/03_customize_kanban_view.html
source_hash: sha256:21833afd70167cfaf6e900a7eeb87cf609f03e79a03f145f9692804d72bd3493
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第3章：自定义看板视图

我们已经了解了Web框架提供的众多功能。接下来，我们将自定义一个看板视图。这是一个更为复杂的项目，将展示该框架一些非同寻常的方面。目标是练习组合视图、协调界面的各个方面，并以可维护的方式实现。

Bafien有了一个有史以来最棒的想法：看板视图和列表视图的混合将完美满足你的需求！简而言之，他希望在CRM看板视图的左侧显示一个客户列表。当你点击左侧边栏中的某个客户时，右侧的看板视图将被过滤，仅显示与该客户关联的商机。

![../../../_images/overview3.png](https://www.odoo.com/documentation/19.0/_images/overview3.png)

解决方案

本章每个练习的解决方案托管在[Odoo官方教程仓库](https://github.com/odoo/tutorials/commits/19.0-master-odoo-web-framework-solutions/awesome_kanban)上。

## 1. 创建新的看板视图

由于我们正在自定义看板视图，让我们先从扩展它开始，并在CRM的看板视图中使用我们的扩展。

1. 创建一个新的空组件，扩展来自`@web/views/kanban/kanban_controller`的`KanbanController`组件。
2. 创建一个新的视图对象，并从`@web/views/kanban/kanban_view`中的`kanbanView`分配所有的键和值。通过放入你新创建的控制器来覆盖控制器键。
3. 在视图注册表中将其注册在`awesome_kanban`下。
4. 更新`awesome_kanban/views/views.xml`中的CRM看板架构以使用扩展视图。这可以通过在看板节点中指定`js_class`属性来完成。

> **另见**
> [示例：通过扩展预先存在的视图来创建新视图](https://github.com/odoo/odoo/blob/0a59f37e7dd73daff2e9926542312195b3de4154/addons/todo/static/src/views/todo_conversion_form/todo_conversion_form_view.js)

## 2. 创建CustomerList组件

我们需要显示客户列表，因此不妨创建该组件。

1. 创建一个`CustomerList`组件，目前仅显示一个带有一些文本的`div`。
2. 它应该有一个`selectCustomer`属性。
3. 创建一个新模板，扩展（XPath）看板控制器模板`web.KanbanView`，以在看板渲染器旁边添加`CustomerList`。暂时给它一个空函数作为`selectCustomer`。
   你可以在模板内使用此xpath在渲染器组件之前添加一个div。
```xml
<xpath expr="//t[@t-component='props.Renderer']" position="before">
   ...
</xpath>
```
4. 对看板控制器进行子类化，以在其子组件中添加`CustomerList`。
5. 确保你在看板视图中看到你的组件。

![../../../_images/customer_list_component.png](https://www.odoo.com/documentation/19.0/_images/customer_list_component.png)

> **另见**
> [模板继承](../../reference/frontend/qweb.md#reference-qweb-template-inheritance)

## 3. 加载并显示数据

1. 修改`CustomerList`组件，以在`onWillStart`中获取所有客户的列表。
2. 用`t-foreach`在模板中显示该列表。
3. 每当选择某个客户时，调用`selectCustomer`函数属性。

![../../../_images/customer_data.png](https://www.odoo.com/documentation/19.0/_images/customer_data.png)

> **另见**
> - [示例：从模型中获取记录](https://github.com/odoo/odoo/blob/986c00c1bd1b3ca16a04ab25f5a2504108136112/addons/project/static/src/views/burndown_chart/burndown_chart_model.js#L26-L31)

## 4. 更新主看板视图

1. 在看板控制器中实现`selectCustomer`以添加适当的域。
   由于与搜索视图交互并非易事，这里有一个用于创建过滤器的代码片段：
```js
this.env.searchModel.createNewFilters([{
      description: partner_name,
      domain: [["partner_id", "=", partner_id]],
      isFromAwesomeKanban: true, // this is a custom key to retrieve our filters later
}])
```
2. 通过点击多个客户，你可以看到旧的客户过滤器没有被替换。确保通过点击某个客户，旧过滤器会被新过滤器替换。
   你可以使用此代码片段来获取客户过滤器并切换它们。
```js
const customerFilters = this.env.searchModel.getSearchItems((searchItem) =>
      searchItem.isFromAwesomeKanban
);

for (const customerFilter of customerFilters) {
   if (customerFilter.isActive) {
         this.env.searchModel.toggleSearchItem(customerFilter.id);
   }
}
```
3. 修改模板，将真正的函数赋给`CustomerList`的`selectCustomer`属性。

> **注意**
> 你可以使用[Symbol](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol)来确保自定义的`isFromAwesomeKanban`键不会与任何其他代码可能添加到该对象的键发生冲突。

![../../../_images/customer_filter.png](https://www.odoo.com/documentation/19.0/_images/customer_filter.png)

## 5. 仅显示有有效订单的客户

在`res.partner`上有一个`opportunity_ids`字段。让我们允许用户按至少有一个商机的客户来过滤结果。

1. 在`CustomerList`组件中添加一个复选框类型的输入，并在其旁边添加标签“有效客户”。
2. 更改复选框的值应过滤客户列表。

![../../../_images/active_customer.png](https://www.odoo.com/documentation/19.0/_images/active_customer.png)

## 6. 向客户列表添加搜索栏

在客户列表上方添加一个输入，允许用户输入字符串，并根据客户名称过滤显示的客户。

你可以使用来自`@web/core/utils/search`的`fuzzyLookup`函数来执行过滤。

![../../../_images/customer_search.png](https://www.odoo.com/documentation/19.0/_images/customer_search.png)

> **另见**
> - [代码：fuzzylookup函数](https://github.com/odoo/odoo/blob/235fc69280a18a5805d8eb84d76ada91ba49fe67/addons/web/static/src/core/utils/search.js#L41-L54)
> - [示例：使用fuzzyLookup](https://github.com/odoo/odoo/blob/1f4e583ba20a01f4c44b0a4ada42c4d3bb074273/addons/web/static/tests/core/utils/search_test.js#L17)

## 7. 重构代码以使用`t-model`

为了解决前两个练习，你可能在输入上使用了事件监听器。让我们看看如何以更声明性的方式，使用[t-model](https://github.com/odoo/owl/blob/master/doc/v2/reference/input_bindings.md)指令来实现。

1. 确保你有一个表示过滤器处于活动状态这一事实的响应式对象（例如`this.state = useState({ displayActiveCustomers: false, searchString: ''})`）。
2. 修改代码以添加一个返回当前有效客户列表的获取器`displayedCustomers`。
3. 修改模板以使用`t-model`。

## 8. 对客户进行分页！

1. 在`CustomerList`中添加一个[分页器](../../reference/frontend/owl_components.md#frontend-pager)，并且仅加载／渲染前20位客户。
2. 每当分页器更改时，客户列表应相应更新。

这实际上相当困难，特别是与上一个练习中完成的过滤相结合时。需要考虑许多边界情况。

![../../../_images/customer_pager.png](https://www.odoo.com/documentation/19.0/_images/customer_pager.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/03_customize_kanban_view.html
