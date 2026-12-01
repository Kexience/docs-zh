---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/01_build_clicker_game.html
source_hash: sha256:b36a1d61bb13becb440b50f42e156104a216cd69ab1b99a85261eaacbb1a4d2d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第1章：构建点击游戏

对于本项目，我们将一起构建一个[点击游戏](https://en.wikipedia.org/wiki/Incremental_game)，与Odoo完全集成。在本游戏中，目标是积累大量点击，并实现系统自动化。有趣的部分在于，我们将使用Odoo用户界面作为我们的游乐场。例如，我们将在网页客户端的一些随机部分隐藏奖励。

若要开始，你需要一个正在运行的Odoo服务器和一个开发环境。在进入练习之前，请确保你已按照本[教程简介](../master_odoo_web_framework.md#tutorials-master-odoo-web-framework-setup)中描述的所有步骤操作。

![../../../_images/final.png](https://www.odoo.com/documentation/19.0/_images/final.png)

解决方案

本章每个练习的解决方案托管在[Odoo官方教程仓库](https://github.com/odoo/tutorials/commits/19.0-master-odoo-web-framework-solutions/awesome_clicker)上。

## 1. 创建系统托盘项

首先，我们要在系统托盘中显示一个计数器。

1. 创建一个包含Hello World Owl组件的`clicker_systray_item.js`（和`xml`）文件。
2. 将其注册到系统托盘注册表，并确保其可见。
3. 更新该项的内容，使其显示以下字符串：`Clicks: 0`，并在右侧添加一个按钮以增加该值。

![../../../_images/systray.png](https://www.odoo.com/documentation/19.0/_images/systray.png)

瞧，我们就有了一个完全可用的点击游戏！

> **另见**
> - [关于系统托盘注册表的文档](../../reference/frontend/registries.md#frontend-registries-systray)
> - [示例：向注册表添加系统托盘项](https://github.com/odoo/odoo/blob/c4fb9c92d7826ddbc183d38b867ca4446b2fb709/addons/web/static/src/webclient/user_menu/user_menu.js#L41-L42)

## 2. 统计外部点击

嗯，老实说，目前还没有太多乐趣。因此，让我们添加一个新功能：我们希望用户界面中的所有点击都计数，这样用户就会被激励尽可能多地使用Odoo！但显然，对主计数器的有意点击仍应计得更多。

1. 使用`useExternalListener`监听`document.body`上的所有点击。
2. 这些点击中的每一次都应将计数器值增加1。
3. 修改代码，使对计数器的每次点击将值增加10
4. 确保对计数器的一次点击不会将值增加11！
5. 还有一个额外挑战：确保外部监听器捕获事件，这样我们就不会错过任何点击。

> **另见**
> - [关于useExternalListener的Owl文档](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#useexternallistener)
> - [关于事件捕获的MDN页面](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Events#event_capture)

## 3. 创建客户端动作

目前，当前用户界面相当小：它只是一个系统托盘项。我们肯定需要更多空间来显示我们游戏的更多内容。为此，让我们创建一个客户端动作。客户端动作是由网页客户端管理的主动作，用于显示组件。

1. 创建一个包含Hello World组件的`client_action.js`（和`xml`）文件。
2. 将该客户端动作注册到动作注册表中，名称为`awesome_clicker.client_action`
3. 在系统托盘项上添加一个文本为`Open`的按钮。点击它应打开客户端动作`awesome_clicker.client_action`（使用动作服务来执行此操作）。
4. 为避免干扰员工的工作流程，我们更希望客户端动作在弹出框中打开，而不是在全屏模式下打开。修改`doAction`调用，以在弹出框中打开它。
   你可以在`doAction`中使用`target: "new"`在弹出框中打开动作：
```js
{
   type: "ir.actions.client",
   tag: "awesome_clicker.client_action",
   target: "new",
   name: "Clicker"
}
```

![../../../_images/client_action.png](https://www.odoo.com/documentation/19.0/_images/client_action.png)

> **另见**
> - [如何创建客户端动作](../../howtos/javascript_client_action.md#howtos-javascript-client-action)

## 4. 将状态移至服务

目前，我们的客户端动作只是一个Hello World组件。我们希望它显示我们的游戏状态，但该状态目前仅在系统托盘项中可用。因此，这意味着我们需要更改状态的位置，使其可供我们所有的组件使用。这是服务的完美用例。

1. 创建包含相应服务的`clicker_service.js`文件。
2. 此服务应导出一个响应式值（点击次数）和几个用于更新它的函数：
```js
const state = reactive({ clicks: 0 });
...
return {
   state,
   increment(inc) {
      state.clicks += inc
   }
};
```
3. 在系统托盘项和客户端动作中访问该状态（别忘了对其使用`useState`）。修改系统托盘项以移除其自身的本地状态并使用它。另外，你可以移除`+10 clicks`按钮。
4. 在客户端动作中显示该状态，并在其中添加一个`+10`点击按钮。

![../../../_images/increment_button.png](https://www.odoo.com/documentation/19.0/_images/increment_button.png)

> **另见**
> - [关于服务的简短说明](../discover_js_framework/02_build_a_dashboard.md#tutorials-discover-js-framework-services)

## 5. 使用自定义钩子

目前，代码中每个需要使用我们的点击服务的部​​分都必须导入`useService`和`useState`。由于这相当常见，让我们使用自定义钩子。这也有助于更强调`clicker`部分，而较少强调`service`部分。

1. 导出一个`useClicker`钩子。
2. 将当前所有对点击服务的使用更新为新的钩子：
```js
this.clicker = useClicker();
```

> **另见**
> - [关于钩子的文档：](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)

## 6. 人性化显示值

将来我们会显示大数字，因此让我们为此做好准备。有一个`humanNumber`函数可以按更易理解的方式格式化数字：例如，`1234`可以格式化为`1.2k`

1. 使用它来显示我们的计数器（在系统托盘项和客户端动作中）。
2. 创建一个显示该值的`ClickValue`组件。
   > **注意**
   > Owl允许仅包含文本节点的组件！

![../../../_images/humanized_number.png](https://www.odoo.com/documentation/19.0/_images/humanized_number.png)

> **另见**
> - [humanNumber函数的定义](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/src/core/utils/numbers.js#L119)

## 7. 在`ClickValue`组件中添加工具提示

使用`humanNumber`函数后，我们实际上在界面上损失了一些精度。让我们将真实数字显示为工具提示。

1. 工具提示需要一个html元素。将`ClickValue`更改为用`<span/>`元素包裹该值
2. 添加动态`data-tooltip`属性以显示确切值。

![../../../_images/humanized_tooltip.png](https://www.odoo.com/documentation/19.0/_images/humanized_tooltip.png)

> **另见**
> - [工具提示服务中的文档](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/src/core/tooltip/tooltip_service.js#L17)

## 8. 购买ClickBots

让我们让游戏更加有趣：一旦玩家首次达到1000次点击，游戏应解锁一个新功能：玩家可以用1000次点击购买机器人。这些机器人将每10秒生成10次点击。

1. 向我们的状态添加一个`level`数字。这是一个将在某些里程碑处递增的数字，并开放新功能
2. 向我们的状态添加一个`clickBots`数字。它表示已购买的机器人的数量。
3. 修改客户端动作以显示点击机器人的数量（仅当`level >= 1`时），并带有一个在`clicks >= 1000`时启用的`Buy`按钮。`Buy`按钮应将点击机器人的数量增加1。
4. 在服务中设置一个10秒间隔，将点击次数增加`10*clickBots`。
5. 确保如果玩家没有足够的点击，Buy按钮处于禁用状态。

![../../../_images/clickbot.png](https://www.odoo.com/documentation/19.0/_images/clickbot.png)

## 9. 重构为类模型

当前代码以某种函数式风格编写。但为此，我们必须在我们的点击对象中导出状态及其所有更新函数。随着本项目的发展，这可能会变得越来越复杂。为使其更简单，让我们将业务逻辑从服务中拆分出来，放入一个类中。

1. 创建一个导出响应式类的`clicker_model`文件。将所有状态和更新函数从服务移至模型中。
   你可以使用来自`@web/core/utils/reactive`的`Reactive`类扩展ClickerModel。`Reactive`类将模型包装到响应式代理中。
2. 重写点击服务以实例化并导出点击模型类。

> **另见**
> - [继承Reactive的示例](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/src/model/relational_model/datapoint.js#L32)

## 10. 在达到里程碑时通知

当我们达到1k次点击时，几乎没有反馈表明发生了变化。让我们使用`effect`服务来清晰地传达该信息。问题在于我们的点击模型无法访问服务。另外，我们希望尽可能将用户界面关注点排除在模型之外。因此，我们可以探索一种新的通信策略：事件总线。

1. 更新点击模型以实例化一个总线，并在首次达到1000次点击时触发`MILESTONE_1k`事件。
2. 更改点击服务以监听模型总线上的同一事件。
3. 发生这种情况时，使用`effect`服务显示彩虹人。
4. 添加一些文本以说明用户现在可以购买点击机器人。

![../../../_images/milestone.png](https://www.odoo.com/documentation/19.0/_images/milestone.png)

> **另见**
> - [关于事件总线的Owl文档](https://github.com/odoo/owl/blob/master/doc/v2/reference/utils.md#eventbus)
> - [关于effect服务的文档](../../reference/frontend/services.md#frontend-services-effect)

## 11. 添加BigBots

显然，我们需要一种为玩家提供更多选择的方法。让我们添加一种新型点击机器人：`BigBots`，它们只是更强大：它们每10秒提供100次点击，但它们花费5000次点击

1. 当达到5k时递增`level`（因此它应为2）
2. 更新状态以跟踪bigbots
3. bigbots应在`level >=2`时可用
4. 在客户端动作中显示相应信息

如果你需要在模板中将`<`或`>`用作javascript表达式，请小心，因为它可能与xml解析器冲突。为解决此问题，你可以使用特殊别名之一：`gt, gte, lt`或`lte`。请参阅[关于模板表达式的Owl文档页面](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#expression-evaluation)。

![../../../_images/bigbot.png](https://www.odoo.com/documentation/19.0/_images/bigbot.png)

## 12. 添加一种新资源：能量

现在，为添加另一个扩展点，让我们添加一种新资源：能量乘数。这是一个可在`level >= 3`时增加的数字，并乘以机器人的作用（因此，点击机器人现在不再提供一次点击，而是为我们提供`multiplier`次点击）。

1. 当达到100k时递增`level`（因此它应为3）。
2. 更新状态以跟踪能量（初始值为1）。
3. 更改机器人以使用该数字作为乘数。
4. 更新用户界面以显示并让用户购买新的能量等级（花费：50k）。

![../../../_images/bigbot.png](https://www.odoo.com/documentation/19.0/_images/bigbot.png)

## 13. 定义一些随机奖励

我们希望用户有时获得奖励，以奖赏使用Odoo。

1. 在`click_rewards.js`中定义奖励列表。奖励是一个包含以下内容的对象：- 一个`description`字符串。- 一个`apply`函数，它将游戏状态作为参数并可以修改它。- 一个`minLevel`数字（可选），描述奖励在哪个解锁等级可用。- 一个`maxLevel`数字（可选），描述奖励在哪个解锁等级不再可用。
   例如：
```js
export const rewards = [
   {
      description: "Get 1 click bot",
      apply(clicker) {
            clicker.increment(1);
      },
      maxLevel: 3,
   },
   {
      description: "Get 10 click bot",
      apply(clicker) {
            clicker.increment(10);
      },
      minLevel: 3,
      maxLevel: 4,
   },
   {
      description: "Increase bot power!",
      apply(clicker) {
            clicker.multipler += 1;
      },
      minLevel: 3,
   },
];
```
   你可以向该列表添加任何你想要的内容！
2. 定义一个`getReward`函数，它将从与当前解锁等级匹配的奖励列表中选择一个随机奖励。
3. 将在数组中随机选择的代码提取到一个`choose`函数中，你可以将其移至另一个`utils.js`文件。

## 14. 在打开表单视图时提供奖励

1. 为表单控制器打补丁。每次创建表单控制器时，它应随机决定（1%概率）是否应给予奖励。
2. 如果答案为是，则在模型上调用`getReward`方法。
3. 该方法应选择一个奖励，发送一条粘性通知，其中带有一个`Collect`按钮，该按钮随后将应用奖励，最后，它应打开`clicker`客户端动作。

![../../../_images/reward.png](https://www.odoo.com/documentation/19.0/_images/reward.png)

> **另见**
> - [关于为类打补丁的文档](../../reference/frontend/patching_code.md#frontend-patching-class)
> - [patch函数的定义](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/src/core/utils/patch.js#L71)
> - [为类打补丁的示例](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/pos_mercury/static/src/app/screens/receipt_screen/receipt_screen.js#L6)

## 15. 在命令面板中添加命令

1. 向命令面板添加一个`Open Clicker Game`命令。
2. 添加另一个命令：`Buy 1 click bot`。

![../../../_images/command_palette.png](https://www.odoo.com/documentation/19.0/_images/command_palette.png)

> **另见**
> - [命令提供者注册表的使用示例](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/src/core/debug/debug_providers.js#L10)

## 16. 添加另一种资源：树

现在是引入一种全新资源的时候了。这里有一种应该不会太有争议的资源：树。我们现在将允许用户种植（收集？）果树。一棵树花费100万次点击，但它将为我们提供水果（梨或樱桃）。

1. 更新状态以跟踪各种类型的树：梨／樱桃，及其水果。
2. 添加一个计算树和水果总数的函数。
3. 在`clicks >= 1 000 000`处定义一个新的解锁等级。
4. 更新客户端用户界面以显示树和水果的数量，以及购买树。
5. 每30秒为每棵树将水果数量增加1。

![../../../_images/trees.png](https://www.odoo.com/documentation/19.0/_images/trees.png)

## 17. 为系统托盘项使用下拉菜单

我们的游戏开始变得有趣。但目前，系统托盘仅显示点击总数。我们希望看到更多信息：树和水果的总数。另外，能够快速访问一些命令和更多信息会很有用。让我们使用下拉菜单！

1. 将系统托盘项替换为下拉菜单。
2. 它应显示点击次数、树木和果实的数量，每项都配有一个精美的图标。
3. 点击它应打开一个下拉菜单，显示更详细的信息：每种类型的树木和果实。
4. 此外，还有一些带有命令的下拉项：打开点击游戏、购买点击机器人，……

![../../../_images/dropdown.png](https://www.odoo.com/documentation/19.0/_images/dropdown.png)

## 18. 使用`Notebook`组件

我们现在跟踪着更多的信息。让我们通过`Notebook`组件，将信息和功能组织在不同的选项卡中，来改进我们的客户端界面：

1. 使用`Notebook`组件。
2. 所有`click`内容应显示在一个选项卡中。
3. 所有`tree/fruits`内容应显示在另一个选项卡中。

![../../../_images/notebook.png](https://www.odoo.com/documentation/19.0/_images/notebook.png)

> **另见**
> - [Odoo：Notebook组件文档](../../reference/frontend/owl_components.md#frontend-owl-notebook)
> - [Owl：关于插槽的文档](https://github.com/odoo/owl/blob/master/doc/v2/reference/slots.md)
> - [Notebook组件的测试](https://github.com/odoo/odoo/blob/c638913df191dfcc5547f90b8b899e7738c386f1/addons/web/static/tests/core/notebook_tests.js#L27)

## 19. 持久化游戏状态

你肯定已经注意到我们游戏中的一个大缺陷：它是临时的。每次用户关闭浏览器选项卡时，游戏状态都会丢失。让我们来修复它。我们将使用本地存储来持久化该状态。

1. 从`@web/core/browser/browser`导入`browser`以访问本地存储。
2. 每隔10秒序列化该状态（在相同的间隔代码中），并将其存储在本地存储中。
3. 当`clicker`服务启动时，它应从本地存储加载状态（如有），否则自行初始化。

## 20. 引入状态迁移系统

一旦你在某处持久化状态，就会出现一个新问题：当你更新代码，导致状态的结构发生变化，而用户用一个由旧版本创建的状态打开其浏览器时，会发生什么？欢迎来到迁移问题的世界！

尽早解决这个问题可能是明智的。我们在这里要做的是向状态添加一个版本号，并引入一个系统，以便在状态不是最新时自动更新状态。

1. 向状态添加一个版本号。
2. 定义一个（空的）迁移列表。迁移是一个带有`fromVersion`数字、`toVersion`数字和`apply`函数的对象。
3. 每当代码从本地存储加载状态时，它应检查版本号。如果状态不是最新的，它应应用所有必要的迁移。

## 21. 添加另一种类型的树木

为了测试我们的迁移系统，让我们添加一种新类型的树木：桃树。

1. 添加`peach`树木。
2. 递增状态版本号。
3. 定义一个迁移。

![../../../_images/peach_tree.png](https://www.odoo.com/documentation/19.0/_images/peach_tree.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/01_build_clicker_game.html
