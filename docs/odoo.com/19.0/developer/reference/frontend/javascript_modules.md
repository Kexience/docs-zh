---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/javascript_modules.html
source_hash: sha256:ece703cef7f94eb796da754b389867fc0cff1536bc25350ca70325a4f0a9a726
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Javascript模块

Odoo支持三种不同类型的JavaScript文件：

- [纯JavaScript文件](#frontend-modules-plain-js)（无模块系统），
- [原生JavaScript模块](#frontend-modules-native-js)。
- [Odoo模块](#frontend-modules-odoo-module)（使用自定义模块系统），

如[资源管理页面](./assets.md#reference-assets)中所述，所有JavaScript文件会被打包在一起并提供给浏览器。请注意，原生JavaScript文件会由Odoo服务器处理并转换为Odoo自定义模块。

让我们简要解释每种JavaScript文件背后的用途。纯JavaScript文件应仅保留给外部库和一些小型的特定底层用途。所有新的JavaScript文件都应使用原生JavaScript模块系统创建。自定义模块系统仅对尚未转换的旧文件有用。

<a id="plain-javascript-files"></a>

## 纯JavaScript文件

纯JavaScript文件可以包含任意内容。建议在编写此类文件时使用*iife*立即调用函数执行风格：

```javascript
(function () {
  // some code here
  let a = 1;
  console.log(a);
})();
```

此类文件的优点在于，我们可以避免将局部变量泄漏到全局作用域。

显然，纯JavaScript文件无法提供模块系统的优势，因此需要注意资源包中的顺序（因为浏览器将严格按该顺序执行它们）。

> **注意**
> 在Odoo中，所有外部库都作为纯JavaScript文件加载。

<a id="native-javascript-modules"></a>

## 原生JavaScript模块

OdooJavaScript代码使用原生JavaScript模块系统。这更简单，并通过与IDE更好地集成带来了更好的开发者体验。

我们来考虑以下位于`web/static/src/file_a.js`中的模块：

```javascript
import { someFunction } from "./file_b";

export function otherFunction(val) {
    return someFunction(val + 3);
}
```

有一个非常重要的知识点：默认情况下，Odoo会将`/static/src`和`/static/tests`下的文件转译为[Odoo模块](#frontend-modules-odoo-module)。该文件随后将被转译为如下所示的Odoo模块：

```javascript
odoo.define('@web/file_a', ['@web/file_b'], function (require) {
'use strict';
let __exports = {};

const { someFunction } = require("@web/file_b");

__exports.otherFunction = function otherFunction(val) {
   return someFunction(val + 3);
};

return __exports;
)};
```

因此，正如您所见，该转换基本上是在顶部添加`odoo.define`并更新导入／导出语句。这是一个可选择退出的系统，可以告知转译器忽略该文件。

```javascript
/** @odoo-module ignore **/
(function () {
  const sum = (a, b) => a + b;
  console.log(sum(1, 2));
)();
```

请注意第一行中的注释：它说明应忽略该文件。

在其他文件夹中，文件默认不会被转译，需要选择加入。Odoo会查看JS文件的第一行，并检查其是否包含带有*@odoo-module*且不带*ignore*标签的注释。如果是，它将自动转换为Odoo模块。

```javascript
/** @odoo-module **/
export function sum(a, b) {
  return a + b;
}
```

另一个重要知识点是，转译后的模块具有正式名称：*@web/file_a*。这就是该模块的实际名称。每个相对导入也都会被转换。位于Odoo附加模块`some_addon/static/src/path/to/file.js`中的每个文件都将被分配一个以附加模块名称为前缀的名称，如下所示：*@some_addon/path/to/file*。

相对导入有效，但仅当这些模块位于同一Odoo附加模块中时才有效。因此，假设我们有以下文件结构：

```
addons/
    web/
        static/
            src/
                file_a.js
                file_b.js
    stock/
        static/
            src/
                file_c.js
```

文件`file_b`可以像这样导入`file_a`：

```javascript
import {something} from `./file_a`;
```

但`file_c`需要使用全名：

```javascript
import {something} from `@web/file_a`;
```

### 别名模块

因为[Odoo模块](#frontend-modules-odoo-module)遵循不同的模块命名模式，所以存在一个系统以实现向新系统的平滑过渡。目前，如果某个文件被转换为模块（从而遵循新的命名约定），项目中其他尚未转换为类似ES6语法的文​​件将无法引用该模块。别名通过创建一个小型代理函数将旧名称与新名称进行映射。然后，该模块便可以通过其新名称*和*旧名称进行调用。

要添加此类别名，文件顶部的注释标签应如下所示：

```javascript
/** @odoo-module alias=web.someName**/
import { someFunction } from './file_b';

export default function otherFunction(val) {
    return someFunction(val + 3);
}
```

然后，转译后的模块还将使用请求的名称创建一个别名：

```javascript
odoo.define(`web.someName`, ['@web/file_a'], function(require) {
    return require('@web/file_a')[Symbol.for("default")];
});
```

别名的默认行为是重新导出其所指向模块的`default`值。这是因为“传统”模块通常导出一个将直接使用的单个值，大致符合默认导出的语义。但也可以更直接地进行委托，并遵循被指向模块的确切行为：

```javascript
/** @odoo-module alias=web.someName default=0**/
import { someFunction } from './file_b';

export function otherFunction(val) {
    return someFunction(val + 3);
}
```

在这种情况下，这将定义一个与原始模块导出的值完全相同的别名：

```javascript
odoo.define(`web.someName`, ["@web/file_a"], function(require) {
    return require('@web/file_a');
});
```

> **注意**
> 使用此方法只能定义一个别名。如果您需要另一个别名，例如，需要三个名称来调用同一模块，则必须手动添加代理。这不是好的做法，除非别无选择，否则应避免。

### 限制

出于性能原因，Odoo不使用完整的JavaScript解析器来转换原生模块。因此，存在一些限制，包括但不限于：

- `import`或`export`关键字前面不能有非空格字符，
- 多行注释或字符串不能包含以`import`或`export`开头的行

```javascript
// supported
import X from "xxx";
export X;
  export default X;
    import X from "xxx";

/*
 * import X ...
 */

/*
 * export X
 */


// not supported

var a= 1;import X from "xxx";
/*
  import X ...
*/
```

- 当导出对象时，其中不能包含注释

```javascript
// supported
export {
  a as b,
  c,
  d,
}

export {
  a
} from "./file_a"


// not supported
export {
  a as b, // this is a comment
  c,
  d,
}

export {
  a /* this is a comment */
} from "./file_a"
```

- Odoo需要一种方法来判断模块是由路径（如`./views/form_view`）还是名称（如`web.FormView`）描述的。它必须使用启发式方法来实现：如果名称中包含`/`，则将其视为路径。这意味着Odoo不再真正支持带有`/`的模块名称。

由于“传统”模块并未被弃用，且目前没有移除它们的计划，如果您遇到原生模块的问题或受到其限制，您可以且应该继续使用它们。两种风格可以在同一Odoo附加模块中共存。

<a id="odoo-module-system"></a>

## Odoo模块系统

Odoo定义了一个小型模块系统（位于文件`addons/web/static/src/js/boot.js`中，需要首先加载）。受AMD启发的Odoo模块系统通过在全局odoo对象上定义函数`define`来工作。然后，我们通过调用该函数来定义每个JavaScript模块。在Odoo框架中，模块是一段将尽快执行的代码。它具有名称，并可能具有一些依赖项。当其依赖项加载后，模块也将被加载。然后，该模块的值就是定义该模块的函数的返回值。

例如，它可能如下所示：

```javascript
// in file a.js
odoo.define('module.A', [], function (require) {
    "use strict";

    var A = ...;

    return A;
});

// in file b.js
odoo.define('module.B', ['module.A'], function (require) {
    "use strict";

    var A = require('module.A');

    var B = ...; // something that involves A

    return B;
});
```

如果缺少某些依赖项／依赖项尚未就绪，则该模块将不会被加载。几秒钟后，控制台中将出现警告。

请注意，不支持循环依赖。这是有道理的，但意味着需要注意。

### 定义模块

`odoo.define`方法接受三个参数：

- `moduleName`：JavaScript模块的名称。它应该是唯一的字符串。约定是使用Odoo附加模块的名称后跟特定描述。例如，`web.Widget`描述了在`web`附加模块中定义的模块，该模块导出`Widget`类（因为首字母大写）。如果名称不唯一，将抛出异常并显示在控制台中。
- `dependencies`：它应该是字符串列表，每个字符串对应一个JavaScript模块。这描述了在执行该模块之前需要加载的依赖项。
- 最后，最后一个参数是定义该模块的函数。其返回值就是该模块的值，该值可能会传递给需要它的其他模块。

```javascript
odoo.define('module.Something', ['web.ajax'], function (require) {
    "use strict";

    var ajax = require('web.ajax');

    // some code here
    return something;
});
```

如果发生错误，它将在控制台中（在调试模式下）被记录：

- `Missing dependencies`：这些模块未出现在页面中。可能是JavaScript文件不在页面中，或者模块名称错误
- `Failed modules`：检测到JavaScript错误
- `Rejected modules`：该模块返回被拒绝的Promise。它（及其依赖模块）不会被加载。
- `Rejected linked modules`：依赖于被拒绝模块的模块
- `Non loaded modules`：依赖于缺失或失败模块的模块

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/javascript_modules.html
