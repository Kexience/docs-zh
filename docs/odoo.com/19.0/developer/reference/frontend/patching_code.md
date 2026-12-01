---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/patching_code.html
source_hash: sha256:99be407fca3757a8f566b6eec7ebcd9d2ae01c52416c4ffba86658ef167c7e13
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 给代码打补丁

有时，我们需要自定义用户界面的工作方式。许多常见需求都已由某些受支持的API涵盖。例如，所有注册表都是良好的扩展点：字段注册表允许添加／移除专用的字段组件，主组件注册表允许添加应始终显示的组件。

然而，存在这些手段不足以应对的情况。在这些情况下，我们可能需要就地修改对象或类。为此，Odoo提供了实用函数`patch`。它主要用于覆盖／更新自己无法控制的某些其他组件／代码片段的行为。

<a id="description"></a>

## 描述

`patch`函数位于`@web/core/utils/patch`中：

`patch(objToPatch, extension)`

- **参数** — - **objToPatch** (`object()`) – 应打补丁的对象 - **extension** (`object()`) – 将每个键映射到扩展的对象
- **返回值** — 用于移除补丁的函数

`patch`函数会就地修改`objToPatch`对象（或类），并应用`extension`对象中描述的所有键／值。将返回一个取消补丁的函数，因此如有必要，可使用它在以后移除补丁。

大多数补丁操作都通过使用原生的`super`关键字来提供对父级值的访问（请参见下文示例）。

<a id="patching-a-simple-object"></a>

## 为简单对象打补丁

以下是如何为对象打补丁的一个简单示例：

```javascript
import { patch } from "@web/core/utils/patch";

const object = {
  field: "a field",
  fn() {
    // do something
  },
};

patch(object, {
  fn() {
    // do things
  },
});
```

为函数打补丁时，我们通常希望能够访问`parent`函数。为此，我们只需使用原生的`super`关键字即可：

```javascript
patch(object, {
  fn() {
    super.fn(...arguments);
    // do other things
  },
});
```

> **警告**
> `super`只能在方法中使用，而不能在函数中使用。这意味着以下结构对javascript无效。
>
> ```javascript
const obj = {
  a: function () {
    // Throws: "Uncaught SyntaxError: 'super' keyword unexpected here"
    super.a();
  },
  b: () => {
    // Throws: "Uncaught SyntaxError: 'super' keyword unexpected here"
    super.b();
  },
};
```

取值器和设值器也受支持：

```javascript
patch(object, {
  get number() {
    return super.number / 2;
  },
  set number(value) {
    super.number = value;
  },
});
```

<a id="patching-a-javascript-class"></a>

## 为javascript类打补丁

`patch`函数旨在与任何对象配合使用：对象或ES6类。

然而，由于javascript类采用原型继承方式工作，当希望为类中的标准方法打补丁时，实际上需要为`prototype`打补丁：

```javascript
class MyClass {
  static myStaticFn() {...}
  myPrototypeFn() {...}
}

// this will patch static properties!!!
patch(MyClass, {
  myStaticFn() {...},
});

// this is probably the usual case: patching a class method
patch(MyClass.prototype, {
  myPrototypeFn() {...},
});
```

此外，Javascript以一种特殊的原生方式处理构造函数，这使得无法为其打补丁。唯一的变通方法是在原始构造函数中调用一个方法，并改为为该方法打补丁：

```javascript
class MyClass {
  constructor() {
    this.setup();
  }
  setup() {
    this.number = 1;
  }
}

patch(MyClass.prototype, {
  setup() {
    super.setup(...arguments);
    this.doubleNumber = this.number * 2;
  },
});
```

> **警告**
> 无法直接为类的`constructor`打补丁！

<a id="patching-a-component"></a>

## 为组件打补丁

组件由javascript类定义，因此上述所有信息仍然适用。出于这些原因，Owl组件应使用`setup`方法，以便它们也能轻松被打补丁（请参见[最佳实践](./owl_components.md#frontend-owl-best-practices)一节）。

```javascript
patch(MyComponent.prototype, {
  setup() {
    useMyHook();
  },
});
```

<a id="removing-a-patch"></a>

## 移除补丁

`patch`函数会返回其对应函数。这主要用于测试目的，即在测试开始时为某些内容打补丁，并在结束时取消补丁。

```javascript
const unpatch = patch(object, { ... });
// test stuff here
unpatch();
```

<a id="applying-the-same-patch-to-multiple-objects"></a>

## 将同一补丁应用于多个对象

可能会出现希望将同一补丁应用于多个对象的情况，但由于`super`关键字的工作方式，`extension`只能用于打补丁一次，不能复制／克隆（[请查看该关键字的文档](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/super#description)）。可以使用返回用于打补丁的对象的函数来使其保持唯一。

```javascript
const obj1 = {
  method() {
    doSomething();
  },
};

const obj2 = {
  method() {
    doThings();
  },
};

function createExtensionObj() {
  return {
    method() {
      super.method();
      doCommonThings();
    },
  };
}

patch(obj1, createExtensionObj());
patch(obj2, createExtensionObj());
```

> **警告**
> 如果一个`extension`基于另一个，则应分别应用这两个扩展。请勿复制／克隆扩展。
>
> ```javascript
const object = {
  method1() {
    doSomething();
  },
  method2() {
    doAnotherThing();
  },
};

const ext1 = {
  method1() {
    super.method1();
    doThings();
  },
};

const invalid_ext2 = {
  ...ext1, // this will not work: super will not refer to the correct object in methods coming from ext1
  method2() {
    super.method2();
    doOtherThings();
  },
};

patch(object, invalid_ext2);
object.method1(); // throws: Uncaught TypeError: (intermediate value).method1 is not a function

const valid_ext2 = {
  method2() {
    super.method2();
    doOtherThings();
  },
};

patch(object, ext1); // first patch base extension
patch(object, valid_ext2); // then the new one
object.method1(); // works as expected
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/patching_code.html
