---
source_url: https://zed.dev/docs/languages/java
source_hash: sha256:aa9e6c014d84d95fcb861212ad75775af20abeb4d94a676c5b3e5024934ca896
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Java

Zed 中的 Java 语言支持由以下项目提供：

- Zed Java：[zed-extensions/java](https://github.com/zed-extensions/java)
- Tree-sitter：[tree-sitter/tree-sitter-java](https://github.com/tree-sitter/tree-sitter-java)
- 语言服务器：[eclipse-jdtls/eclipse.jdt.ls](https://github.com/eclipse-jdtls/eclipse.jdt.ls)

## 安装 OpenJDK

你需要安装 Java 运行时（OpenJDK）。

- macOS：`brew install openjdk`
- Ubuntu：`sudo apt-get install openjdk-25-jdk`
- Windows：`choco install openjdk`
- Arch Linux：`sudo pacman -S jre-openjdk-headless`

或者手动下载并安装 [OpenJDK 25](https://jdk.java.net/25/)。

## 安装扩展

你可以打开 <code class="hljs">zed: extensions</code>（<kbd class="keybinding">cmd-shift-x&#124;ctrl-shift-x</kbd>）并搜索 `java` 来安装。

## 快速开始与配置

对大多数用户来说，Java 支持应该开箱即用。

- 通常建议打开项目时把 Zed 的项目根目录设在 Java 项目根文件夹上（你通常会在那里放置 `pom.xml` 或 `build.gradle` 文件）。

- 默认情况下扩展会为你下载并运行最新官方版本的 JDTLS，但这要求你的系统上能通过 `$JAVA_HOME` 环境变量或 `$PATH` 中的 `java(.exe)` 可执行文件获得 Java 25 版本。如果你的项目在环境中需要更低的 Java 版本，可以通过 `java_home` 配置选项指定用于运行 JDTLS 的其他 JDK。

- 你可以通过把名为 `jdtls`（Windows 上为 `jdtls.bat`）的可执行文件添加到 `$PATH` 环境变量，为 JDTLS 提供**自定义启动脚本**。如果存在该文件，扩展会跳过下载并启动托管实例，而使用环境中的那一个。

- 要支持 [Lombok](https://projectlombok.org/)，必须在启动 JDTLS 时下载 lombok-jar 并把它注册为 Java-Agent。默认情况下扩展会自动处理这一点，但如果你不希望如此，可以把 `lombok_support` 配置选项设为 `false`。

下面是一个包含上述配置的常见 `settings.json`：

```jsonc
{
  "lsp": {
    "jdtls": {
      "settings": {
        "java_home": "/path/to/your/JDK25+",
        "lombok_support": true,
      },
    },
  },
}
```

## 调试

调试支持通过我们[分叉的 Java Debug](https://github.com/zed-industries/java-debug)启用，扩展会自动为你下载并启动它。关于 Zed 中调试工作方式的通用信息，请参见[调试器文档](../debugger.md#getting-started)。

要开始调试 Java，请在 Debug 菜单中点击 `edit debug.json` 按钮，并用以下内容替换该文件的内容：

```jsonc
[
  {
    "adapter": "Java",
    "request": "launch",
    "label": "Launch Debugger",
    // if your project has multiple entry points, specify the one to use:
    // "mainClass": "com.myorganization.myproject.MyMainClass",
    //
    // this effectively sets a breakpoint at your program entry:
    "stopOnEntry": true,
    // the working directory for the debug process
    "cwd": "$ZED_WORKTREE_ROOT",
  },
]
```

之后你应该就能从调试菜单中用 "Launch Debugger" 场景启动新的调试会话。

## Windows 上的启动脚本（即任务）

该扩展提供了任务，让你可以在 Zed 中通过测试/入口点旁的小播放按钮运行应用程序和测试。然而，由于 Zed 扩展接口的当前限制，我们无法提供同时适用于 Maven 和 Gradle、并且同时适用于 Windows 与类 Unix 系统的脚本，因此开箱即用的启动脚本只能在 Mac 和 Linux 上工作。

有一个相当直接的解决办法：自己提供任务脚本，就能让它在 Windows 上工作。关于如何做到这一点，请参见[这个 Issue](https://github.com/zed-extensions/java/issues/94)，更多信息请阅读 [Zed 文档中的任务部分](../tasks.md)。

## 高级配置/JDTLS 初始化选项

JDTLS 提供了许多配置选项，可以通过 `initialize` LSP 请求传入。扩展会把你的设置中 `lsp.jdtls.settings.initialization_options` 的 JSON 对象传给 JDTLS。可用选项和取值请参见 [JDTLS 配置 Wiki 页面](https://github.com/eclipse-jdtls/eclipse.jdt.ls/wiki/Running-the-JAVA-LS-server-from-the-command-line#initialize-request)。下面是一个 `settings.json` 示例，它会把上述 wiki 页面中的示例配置传给 JDTLS：

```jsonc
{
  "lsp": {
    "jdtls": {
      "settings": {
        // this will be sent to JDTLS as initializationOptions:
        "initialization_options": {
          "bundles": [],
          // use this if your zed project root folder is not the same as the java project root:
          "workspaceFolders": ["file:///home/snjeza/Project"],
          "settings": {
            "java": {
              "home": "/usr/local/jdk-9.0.1",
              "errors": {
                "incompleteClasspath": {
                  "severity": "warning",
                },
              },
              "configuration": {
                "updateBuildConfiguration": "interactive",
                "maven": {
                  "userSettings": null,
                },
              },
              "import": {
                "gradle": {
                  "enabled": true,
                },
                "maven": {
                  "enabled": true,
                },
                "exclusions": [
                  "**/node_modules/**",
                  "**/.metadata/**",
                  "**/archetype-resources/**",
                  "**/META-INF/maven/**",
                  "/**/test/**",
                ],
              },
              "referencesCodeLens": {
                "enabled": false,
              },
              "signatureHelp": {
                "enabled": false,
              },
              "implementationCodeLens": "all",
              "format": {
                "enabled": true,
              },
              "saveActions": {
                "organizeImports": false,
              },
              "contentProvider": {
                "preferred": null,
              },
              "autobuild": {
                "enabled": false,
              },
              "completion": {
                "favoriteStaticMembers": [
                  "org.junit.Assert.*",
                  "org.junit.Assume.*",
                  "org.junit.jupiter.api.Assertions.*",
                  "org.junit.jupiter.api.Assumptions.*",
                  "org.junit.jupiter.api.DynamicContainer.*",
                  "org.junit.jupiter.api.DynamicTest.*",
                ],
                "importOrder": ["java", "javax", "com", "org"],
              },
            },
          },
        },
      },
    },
  },
}
```

## 另请参见

[Zed Java 仓库](https://github.com/zed-extensions/java)
[Eclipse JDTLS 仓库](https://github.com/eclipse-jdtls/eclipse.jdt.ls)
