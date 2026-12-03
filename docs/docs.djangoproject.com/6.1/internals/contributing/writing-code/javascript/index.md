---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-code/javascript/
source_hash: sha256:ac3e0a17241819694f34cceac4f4e00bdbbf071e46f7a4c503101dcb5a7083f0
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# JavaScript 代码

虽然 Django 核心大部分是 Python，但 `admin` 和 `gis` 这两个 contrib 应用包含 JavaScript 代码。

在为 Django 贡献 JavaScript 代码时，请遵循以下编码规范。

## 代码风格

- 请遵循 `.editorconfig` 文件中规定的缩进风格。我们建议使用支持 [EditorConfig](https://editorconfig.org/) 的文本编辑器，以避免缩进和空白方面的问题。大多数 JavaScript 文件使用 4 个空格缩进，但也有一些例外。
- 命名变量时，使用 `camelCase` 而不是 `underscore_case`。不同的 JavaScript 文件有时使用不同的代码风格。请尽量遵循每个文件的代码风格。
- 使用 [Biome](https://biomejs.dev/) 代码检查工具检查代码中的 bug 和风格错误。Biome 由 pre-commit 钩子运行。我们还建议在文本编辑器中安装 Biome 插件。
- 尽可能编写即使页面结构之后被 JavaScript 改变也能工作的代码。例如，绑定点击处理器时，使用 `$('body').on('click', selector, func)` 而不是 `$(selector).click(func)`。这样项目更容易用 JavaScript 扩展 Django 的默认行为。

## JavaScript 补丁

Django 的管理系统利用 jQuery 框架来增强管理界面的能力。与此相配合，还强调管理界面 JavaScript 的性能以及尽量减少管理界面媒体文件的总体积。

## JavaScript 测试

Django 的 JavaScript 测试可以在浏览器中运行，也可以在命令行中运行。测试位于顶层的 [js_tests](https://github.com/django/django/blob/main/js_tests) 目录中。

### 编写测试

Django 的 JavaScript 测试使用 [QUnit](https://qunitjs.com/)。下面是一个测试模块示例：

```javascript
QUnit.module('magicTricks', {
    beforeEach: function() {
        const $ = django.jQuery;
        $('#qunit-fixture').append('<button class="button"></button>');
    }
});

QUnit.test('removeOnClick removes button on click', function(assert) {
    const $ = django.jQuery;
    removeOnClick('.button');
    assert.equal($('.button').length, 1);
    $('.button').click();
    assert.equal($('.button').length, 0);
});

QUnit.test('copyOnClick adds button on click', function(assert) {
    const $ = django.jQuery;
    copyOnClick('.button');
    assert.equal($('.button').length, 1);
    $('.button').click();
    assert.equal($('.button').length, 2);
});
```

关于 [QUnit 支持的断言](https://api.qunitjs.com/assert/)类型，请查阅 `QUnit` 文档。

### 运行测试

JavaScript 测试可以在网页浏览器中运行，也可以在命令行中运行。

#### 在网页浏览器中测试

要在网页浏览器中运行测试，请在浏览器中打开 [js_tests/tests.html](https://github.com/django/django/blob/main/js_tests/tests.html)。

要在运行测试时测量代码覆盖率，你需要通过 HTTP 查看该文件。查看代码覆盖率的方法：

- 在根目录（不是 `js_tests` 内部）执行 `python -m http.server`。
- 在网页浏览器中打开 [http://localhost:8000/js_tests/tests.html](http://localhost:8000/js_tests/tests.html)。

#### 在命令行中测试

要在命令行中运行测试，你需要安装 [Node.js](https://nodejs.org/)。

安装 `Node.js` 之后，在你的 Django 检出目录根部运行以下命令来安装 JavaScript 测试依赖：

**Linux/macOS**

```console
$ npm install
```

**Windows**

```text
...\> npm install
```

然后用以下命令运行测试：

**Linux/macOS**

```console
$ npm test
```

**Windows**

```text
...\> npm test
```
