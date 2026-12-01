---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/error_handling.html
source_hash: sha256:1501b68f493602b0084b65a11e421d34246c0a92d40f6131c34c05e958199ed1
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="error-handling"></a>

# 错误处理

在编程中，错误处理是一个复杂的话题，有许多陷阱，而当你在框架的约束下编写代码时，它可能会更加令人望而生畏，因为你处理错误的方式需要与框架分派错误的方式相互契合，反之亦然。

本文大致介绍了JavaScript框架和Owl如何处理错误，并就如何以避免常见问题的方式与这些系统对接给出了一些建议。

<a id="errors-in-javascript"></a>

## JavaScript中的错误

在深入探讨Odoo如何处理错误以及如何和在何处自定义错误处理行为之前，最好先确保我们在“错误”的确切含义以及JavaScript中错误处理的一些特性方面达成共识。

### `Error`类

谈到错误处理时，首先想到的可能是内置的`Error`类，或扩展它的类。在本文的其余部分，当我们提到作为该类实例的对象时，我们将使用斜体术语*Error object*。

### 可以抛出任何值

在JavaScript中，你可以抛出任何值。按照惯例会抛出*Error objects*，但也可以抛出任何其他对象，甚至原始值。虽然我们不建议你抛出任何不是*Error object*的值，但Odoo JavaScript框架需要能够处理这些场景，这将有助于你理解我们不得不做出的一些设计决策。

在实例化*Error object*时，浏览器会收集有关当前“调用栈”状态的信息（要么是真正的调用栈，要么是为异步函数和Promise延续重建的调用栈）。这些信息被称为“栈追踪”，对调试非常有用。Odoo框架在可用时会在错误对话框中显示此栈追踪。

当抛出不是*Error object*的值时，浏览器仍会收集有关当前调用栈的信息，但这些信息在JavaScript中不可用：仅在错误未被处理时才能在开发者工具控制台中使用。

抛出*Error objects*使我们能够显示更详细的信息，用户在需要提交缺陷报告时可以复制／粘贴这些信息，但它也使错误处理更加健壮，因为它允许我们在处理错误时根据其类过滤错误。遗憾的是，JavaScript在catch子句中没有按错误类过滤的语法支持，但你可以相对轻松地自己实现：

```javascript
try {
  doStuff();
} catch (e) {
  if (!(e instanceof MyErrorClass)) {
    throw e; // caught an error we can't handle, rethrow
  }
  // handle MyErrorClass
}
```

### Promise拒绝即错误

在采用Promise的早期，Promise常被视为存储结果与“错误”的不交并集的一种方式，使用Promise拒绝来表示软失败相当常见。虽然乍一看这似乎是个好主意，但浏览器和JavaScript运行时早已开始在几乎所有方面将拒绝的Promise与抛出的错误同等对待：

- 在异步函数中抛出与返回以抛出值作为拒绝原因而被拒绝的Promise具有相同效果。
- 异步函数中的catch块会捕获在相应try块中等待的被拒绝的Promise。
- 运行时会收集有关被拒绝Promise的栈信息。
- 未被同步捕获的被拒绝Promise会在全局／window对象上分派一个事件，如果未对该事件调用`preventDefault`，浏览器会记录错误，而像node这样的独立运行时会终止进程。
- 调试器的“在异常处暂停”功能会在Promise被拒绝时暂停

出于这些原因，Odoo框架以与抛出错误完全相同的方式对待被拒绝的Promise。不要在你不会抛出错误的地方创建被拒绝的Promise，并始终以*Error objects*作为拒绝原因来拒绝Promise。

### `error`事件并非错误

除window上的`error`事件外，其他对象（例如`<media>`、`<audio>`、`<img>`、`<script>`和`<link>`元素或XMLHttpRequest对象）上的`error`事件并非错误。就本文而言，“错误”特指抛出的值和被拒绝的Promise。如果你需要处理这些元素上的错误或希望将它们视为错误，你需要为所述事件显式添加事件监听器：

```javascript
const scriptEl = document.createElement("script");
scriptEl.src = "https://example.com/third_party_script.js";
return new Promise((resolve, reject) => {
  scriptEl.addEventListener("error", reject);
  scriptEl.addEventListener("load", resolve);
  document.head.append(scriptEl);
});
```

<a id="lifecycle-of-errors-within-the-odoo-js-framework"></a>

## Odoo JS框架内错误的生命周期

抛出的错误会展开其调用栈以找到能处理它的catch子句。错误的处理方式取决于在展开调用栈时遇到的代码。虽然错误可能从几乎无限多的地方抛出，但进入JS框架错误处理代码的路径只有几种。

### 在模块的顶层抛出错误

在加载JS模块时，会执行该模块顶层的代码，且该代码可能会抛出错误。虽然框架可能会用对话框报告这些错误，但模块加载对JavaScript框架而言是关键时刻，某些模块抛出错误可能会完全阻止框架代码启动，因此此阶段的任何错误报告都是“尽力而为”。然而，在模块加载期间抛出的错误应始终至少在浏览器控制台中记录一条错误消息。因为这类错误至关重要，应用程序无法恢复，你应以使模块在定义期间不可能抛出错误的方式编写代码。在此阶段发生的任何错误处理和报告纯粹是为了帮助你（开发者）修复抛出错误的代码，我们不提供自定义这些错误处理方式的机制。

### 错误服务

当抛出错误但从未被捕获时，运行时会在全局对象（`window`）上分派一个事件。事件的类型取决于错误是同步抛出还是异步抛出：同步抛出的错误会分派`error`事件，在异步上下文中抛出的错误以及被拒绝的Promise会分派`unhandledrejection`事件。

JS框架包含一个专门处理这些事件的服务：错误服务。在接收到其中一个事件时，错误服务首先创建一个新的*Error object*，用于包装抛出的错误；这是因为可以抛出任何值，Promise可以以任何值（包括`undefined`或`null`）被拒绝，这意味着不能保证其中包含任何信息，也不能保证我们可以在该值上存储任何信息。包装用的*Error object*用于收集有关抛出值的一些信息，以便在需要显示任何类型错误信息的框架代码中统一使用。

错误服务在此包装*Error object*上存储抛出错误的完整栈追踪，并且当调试模式为`assets`时，使用源映射在此栈追踪中添加有关包含每个栈帧函数的源文件的信息。函数在打包资源中的位置会被保留，因为它在某些场景中可能有用。当错误具有`cause`时，此过程还会展开`cause`链以构建完整的复合栈追踪。虽然*Error objects*上的`cause`字段是标准的，但一些主流浏览器仍不显示错误链的完整栈追踪。因此，我们手动添加这些信息。当错误在Owl钩子中抛出时，这特别有用，稍后会详细介绍。

一旦包装错误包含所有必需信息，我们就开始实际处理错误的过程。为此，错误服务会依次调用在`error_handlers`注册表中注册的所有函数，直到其中一个函数返回真值，该真值表示错误已处理。在此之后，如果未对错误事件调用`preventDefault`，且错误服务能够在包装错误对象上添加栈追踪，错误服务会对错误事件调用`preventDefault`，并在控制台中记录栈追踪。这是因为，如前所述，一些浏览器不能正确显示错误链，而事件的默认行为是浏览器记录错误，因此我们只是覆盖该行为以记录更完整的栈追踪。如果错误服务无法收集有关抛出错误的栈追踪信息，我们不会调用`preventDefault`。这种情况可能在抛出非错误值时发生：字符串、未定义或其他随机对象。在这些情况下，浏览器会自行记录栈追踪，因为它拥有这些信息，但不会将其暴露给JS代码。

### `error_handlers`注册表

`error_handlers`注册表是扩展JS框架处理“通用”错误方式的主要途径。在此上下文中，通用错误是指可能在许多地方发生，但应统一处理的错误。一些示例：

- UserError：当用户尝试执行Python代码因业务原因视为无效的操作时，Python代码会引发UserError，rpc函数会在JavaScript中抛出相应的错误。这可能在任何地方的任何rpc上发生，我们不希望开发者必须在所有这些地方显式处理这类错误，我们希望各处都发生相同的行为：停止当前正在执行的代码（这通过抛出实现），并显示一个向用户解释出错原因的对话框。
- AccessError：与用户错误的理由相同：它可能在任何时候发生，无论发生在哪里都应以相同方式显示
- LostConnection：同样理由。

### 在Owl组件中抛出错误

注册或修改Owl组件是扩展Web客户端功能的主要方式。因此，大多数抛出的错误都以某种方式从Owl组件中抛出。有几种可能的场景：

- 在组件的setup中或在渲染期间抛出
- 在生命周期钩子中抛出
- 在事件处理程序中抛出

从事件处理程序或从事件处理程序直接或间接调用的函数或方法中抛出错误意味着Owl的代码和JS框架的代码都不在调用栈中。如果你不捕获该错误，它会直接进入错误服务。

当在组件的setup中或在渲染期间抛出错误时，Owl会捕获该错误并沿组件层级向上，允许使用`onError`钩子注册了错误处理程序的组件尝试处理该错误。如果其中没有任何组件处理该错误，Owl会销毁应用程序，因为它可能处于损坏状态。

> **另见**
> [Owl文档中的错误处理](https://github.com/odoo/owl/blob/master/doc/v2/reference/error_handling.md)

在Odoo内部，有些地方我们不希望在出错时整个应用程序崩溃，因此框架有几处使用了`onError`钩子。动作服务将动作和视图包装在处理错误的组件中。如果客户端动作或视图在渲染期间抛出错误，它会尝试返回上一个动作。错误会被分派到错误服务，以便无论如何都能显示错误对话框。在框架调用“用户”代码的大多数地方都使用了类似的策略：我们通常停止显示故障组件并显示错误对话框。

当在钩子的回调函数中抛出错误时，Owl会创建一个新的*Error object*，其中包含有关钩子注册位置的栈信息，并将其原因设置为最初抛出的值。这是因为原始错误的栈追踪不包含有关哪个组件在何处注册此钩子的信息，它仅包含有关调用该钩子的内容的信息。因为钩子由Owl代码调用，其中大多数信息对开发者来说*通常*不是很有用，但知道钩子在何处注册以及由哪个组件注册非常有用。

在阅读提到“OwlError: the following error occurred in <hookName>”的错误时，请务必阅读复合栈追踪的两个部分：

```
Error: The following error occurred in onMounted: "My error"
  at wrapError
  at onMounted
  at MyComponent.setup
  at new ComponentNode
  at Root.template
  at MountFiber._render
  at MountFiber.render
  at ComponentNode.initiateRender

Caused by: Error: My error
  at ParentComponent.someMethod
  at MountFiber.complete
  at Scheduler.processFiber
  at Scheduler.processTasks
```

第一行高亮行告诉你哪个组件注册了`onMounted`钩子，而第二行高亮行告诉你哪个函数抛出了错误。在这种情况下，子组件正在调用它从父组件作为属性接收的函数，而该函数是父组件的方法。这两条信息都可能有用，因为该方法可能是子组件错误调用的（或在生命周期中不该调用的时点调用的），但也可能是父组件的方法包含缺陷。

### 将错误标记为已处理

在前面的章节中，我们谈到了注册错误处理程序的两种方式：一种是将它们添加到`error_handlers`注册表，另一种是在Owl中使用`onError`钩子。在这两种情况下，处理程序都必须决定是否将错误标记为已处理。

#### `onError`

对于在Owl中使用`onError`注册的处理程序，除非你重新抛出错误，否则Owl会将其视为已处理。无论你在`onError`中做什么，用户界面可能都与应用程序的状态不同步，因为错误阻止了Owl完成某些工作。如果你无法处理该错误，你应该重新抛出它，并让其余代码处理它。

如果你不重新抛出错误，你需要更改某些状态，以便应用程序能够以不报错的方式重新渲染。此时，如果你不重新抛出错误，它将不会被报告。在某些情况下这是可取的，但在大多数情况下，你应该做的是在Owl之外的单独调用栈中分派此错误。最简单的方法是创建一个以该错误作为拒绝原因的被拒绝Promise：

```javascript
import { Component, onError } from "@odoo/owl";
class MyComponent extends Component {
  setup() {
    onError((error) => {
      // implementation of this method is left as an exercise for the reader
      this.removeErroringSubcomponent();
      Promise.reject(error); // create a rejected Promise without passing it anywhere
    });
  }
}
```

这会导致浏览器在window上分派`unhandledrejection`事件，从而使JS框架的错误处理介入并处理该错误，在大多数情况下是通过打开包含错误信息的对话框。这是动作服务和对话框服务内部使用的策略，用于停止渲染损坏的动作或对话框，同时仍报告错误。

#### `error_handlers`注册表中的处理程序

添加到`error_handlers`注册表的处理程序可以通过两种方式将错误标记为已处理，具有不同的含义。

第一种方式是处理程序可以返回真值，这意味着该处理程序已处理错误并产生了某种效果，因为其收到的错误与其能够处理的错误类型相匹配。这通常意味着它已打开对话框或通知以警告用户该错误。这会阻止错误服务调用序号更高的后续处理程序。

另一种方式是在错误事件上调用`preventDefault`：这具有不同的含义。在判定其能够处理该错误之后，处理程序需要判断其收到的错误是否属于正常操作期间允许发生的情况，如果是，则应调用`preventDefault`。这通常适用于业务错误，例如访问错误或验证错误：用户可以将指向其无权访问资源的链接分享给其他用户，用户也可能尝试保存处于无效状态的记录。

未调用`preventDefault`时，该错误被视为意外错误，在测试期间发生的任何此类情况都会导致测试失败，因为这通常表明代码存在缺陷。

<a id="avoid-throwing-errors-as-much-as-possible"></a>

## 尽可能避免抛出错误

错误会以多种方式引入复杂性，以下是应避免抛出错误的一些原因。

### 错误代价高昂

由于错误需要展开调用栈并在此过程中收集信息，因此抛出错误的速度很慢。此外，JavaScript运行时通常在假设异常很少发生的条件下进行优化，因此通常在假设代码不会抛出的情况下编译代码，如果确实抛出，则回退到较慢的代码路径。

### 抛出错误会使调试更加困难

JavaScript调试器，例如Chrome和Firefox开发者工具中包含的调试器，具有在抛出异常时暂停执行的功能。还可以选择仅在捕获的异常时暂停，还是在捕获的异常和未捕获的异常时都暂停。

当在由Owl或JavaScript框架调用的代码内部抛出错误时（例如在字段、视图、动作、组件……中），由于它们管理资源，它们需要捕获错误并检查它们，以决定该错误是否严重到应用应崩溃，还是该错误是预期的并应以特定方式处理。

因此，在JavaScript代码中抛出的几乎所有错误都会在某个时刻被捕获，尽管如果无法处理它们可能会被重新抛出，这意味着在Odoo中工作时，使用“在未捕获异常时暂停”功能实际上毫无用处，因为它总是在JavaScript框架代码中暂停，而不是在最初抛出错误的代码附近暂停。

然而，“在捕获的异常时暂停”功能仍然非常有用，因为它会在每个throw语句和被拒绝的承诺处暂停执行。这使开发者能够在发生异常情况时停止并检查执行上下文。

然而，这仅在假设很少抛出异常的情况下成立。如果常规地抛出异常，页面中的任何操作都可能导致调试器停止执行，开发者可能需要逐步通过许多“常规”异常，才能到达其真正感兴趣的实际异常场景。在某些情况下，由于点击调试器中的播放按钮会使页面失去焦点，甚至可能导致在不使用恢复执行的键盘快捷键的情况下无法到达感兴趣的抛出场景，从而导致糟糕的开发者体验。

### 抛出会破坏代码的正常流程

抛出错误时，看似应始终执行的代码可能会被跳过，这可能导致许多细微的错误和内存泄漏。以下是一个简单的示例：

```javascript
eventTarget.addEventListener("event", handler);
someFunction();
eventTarget.removeEventListener("event", handler);
```

在此代码块中，我们向事件目标添加事件监听器，然后调用可能在该目标上分派事件的函数。在函数调用之后，我们移除该事件监听器。

如果`someFunction`抛出错误，该事件监听器将永远不会被移除。这意味着与此事件监听器关联的内存实际上已泄漏，除非事件目标本身被释放，否则永远不会被释放。

除了内存泄漏之外，处理程序仍处于附加状态意味着它可能会因`someFunction`调用以外的原因而被分派的事件调用。这是一个错误。

为了解决这一问题，需要将调用包裹在`try`块中，并将清理工作放在`finally`块中：

```javascript
eventTarget.addEventListener("event", handler);
try {
  someFunction();
} finally {
  eventTarget.removeEventListener("event", handler);
}
```

虽然这样现在避免了上述问题，但这不仅需要更多代码，还需要知道该函数可能会抛出错误。将所有可能抛出的代码都包裹在`try/finally`块中将无法管理。

<a id="catching-errors"></a>

## 捕获错误

有时，需要调用已知会抛出错误的代码，并希望处理其中的一些错误。有两件重要的事情需要牢记：

- 重新抛出并非预期错误类型的错误。这通常应通过`instanceof`检查来完成
- 使try块尽可能小。这可避免捕获并非试图捕获的错误。通常，try块应恰好包含*一个*语句。

```javascript
let someVal;
try {
  someVal = someFunction();
  // do not start working with someVal here.
} catch (e) {
  if (!(e instanceof MyError)) {
    throw e;
  }
  someVal = null;
}
// start working with someVal here
```

虽然使用try/catch时这很直接，但在使用`Promise.catch`时，更容易意外地将大得多的代码部分包裹在catch子句中：

```javascript
someFunction().then((someVal) => {
  // work with someVal
}).catch((e) => {
  if (!(e instanceof MyError)) {
    throw e;
  }
  return null;
});
```

在此示例中，catch块实际上捕获了整个then块中的错误，这并非我们想要的结果。在这个特定示例中，由于我们根据错误类型进行了正确过滤，因此没有吞掉错误，但可以看到，如果我们期望单一错误类型并决定不进行instanceof检查，那么吞掉错误可能会容易得多。但请注意，与前一个示例不同，null并未经过使用`someVal`的代码路径。为避免这种情况，catch子句通常应尽可能靠近可能抛出的承诺，并应始终按错误类型进行过滤。

<a id="error-free-control-flow"></a>

## 无错误的控制流

由于上述原因，应避免为做常规事情而抛出错误，特别是为控制流而抛出错误。如果预计函数会经常无法完成其工作，则应在不抛出异常的情况下传达该失败。请考虑以下示例代码：

```javascript
let someVal;
try {
  someVal = someFunction();
} catch (e) {
  if (!(e instanceof MyError)) {
    throw e;
  }
  someVal = null;
}
```

此代码存在许多问题。首先，由于希望变量`someVal`在`try/catch`块之后仍可访问，因此需要在该块之前声明它，并且由于需要在初始化后赋值，因此它不能是`const`。这会损害后续的可读性，因为现在必须注意该变量在代码后面可能被重新赋值。

其次，当捕获错误时，必须检查该错误是否确实是期望捕获的错误类型，如果不是，则重新抛出该错误。如果不这样做，最终可能会吞掉*实际*意外的错误，而不是正确报告它们，例如，如果底层代码尝试访问`null`或`undefined`上的属性，我们可能会捕获并吞掉TypeError。

最后，这不仅非常冗长，而且很容易出错：如果忘记添加`try/catch`，很可能会得到回溯。如果添加了`try/catch`块但忘记重新抛出意外错误，则会吞掉不相关的错误。如果想避免重新为变量赋值，可能会将使用该变量的整个块移到`try`块内部。`try`块中的代码越多，越有可能捕获不相关的错误，如果忘记按错误类型过滤，还会吞掉它们。这还会为整个块增加一个缩进级别，甚至可能最终出现嵌套的`try/catch`块。最后，这使得更难识别哪一行才是真正预期会抛出错误的行。

以下各节概述了可替代使用错误的一些方法。

### 返回`null`或`undefined`

如果函数返回原始值或对象，通常可以使用`null`或`undefined`来表示其无法完成预定工作。这在大多数情况下已足够。代码最终看起来像这样：

```javascript
const someVal = someFunction();
// further
if (someVal !== null) { /* do something */ }
```

如你所见，这要简单得多。

### 返回对象或数组

在某些情况下，`null`或`undefined`值是预期返回值的一部分。在这些情况下，可以改为返回包含返回值或错误的包装对象或双元素数组：

```javascript
const { val: someVal, err } = someFunction();
if (err) {
  return;
}
// do something with someVal as it is known to be valid
```

或使用数组：

```javascript
const [err, someVal] = someFunction();
if (err) {
  return;
}
// do something with someVal as it is known to be valid
```

> **注意**
> 使用双元素数组时，建议将错误作为第一个元素，这样在解构时更难因疏忽而忽略它。需要显式添加占位符或逗号来跳过错误，而如果错误是第二个元素，则很容易只解构第一个元素并错误地忘记处理错误。

<a id="when-to-throw-errors"></a>

## 何时抛出错误

前面的各节给出了许多避免抛出错误的充分理由，那么在哪些情况下抛出错误是最佳做法呢？

- 在许多地方都可能发生但在各处都应同样对待的通用错误；例如，访问错误基本上可能发生在任何RPC上，我们始终希望显示有关用户为何没有访问权限的信息。
- 某项操作应始终满足的某些前置条件未得到满足；例如，由于域无效而无法渲染视图。此类错误通常不打算在任何地方被捕获，它们表明代码不正确或数据已损坏。抛出会迫使框架退出，并防止在损坏状态下运行。
- 递归遍历某些深层数据结构时，与必须手动测试错误并将其转发通过多层调用相比，抛出错误可能更符合人体工学且更不易出错。这在实践中应非常罕见，需要与本文中提到的所有缺点进行权衡。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/error_handling.html
