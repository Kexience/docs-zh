---
source_url: https://zed.dev/docs/extensions/icon-themes
source_hash: sha256:6676128fdc63fe69e3c2fcd8f08c4b87c4c42ec6036bce390a63aa10cbbf1ba2
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 图标主题

扩展可以提供图标主题，用来改变 Zed 用于文件夹和文件的图标。

## 扩展示例

[Material Icon Theme](https://github.com/zed-extensions/material-icon-theme) 是包含图标主题的扩展结构的一个示例。

## 目录结构

图标主题扩展有两个重要的目录：

- `icon_themes`：该目录包含一个或多个定义图标主题的 JSON 文件。
- `icons`：该目录包含随扩展分发的图标资源。你可以按需在该目录中创建子目录。

每个图标主题文件都应遵循 [`https://zed.dev/schema/icon_themes/v0.3.0.json`](https://zed.dev/schema/icon_themes/v0.3.0.json) 中指定的 JSON schema。

下面是一个图标主题结构的示例：

```json 
{
  "$schema": "https://zed.dev/schema/icon_themes/v0.3.0.json",
  "name": "My Icon Theme",
  "author": "Your Name",
  "themes": [
    {
      "name": "My Icon Theme",
      "appearance": "dark",
      "directory_icons": {
        "collapsed": "./icons/folder.svg",
        "expanded": "./icons/folder-open.svg"
      },
      "named_directory_icons": {
        "stylesheets": {
          "collapsed": "./icons/folder-stylesheets.svg",
          "expanded": "./icons/folder-stylesheets-open.svg"
        }
      },
      "chevron_icons": {
        "collapsed": "./icons/chevron-right.svg",
        "expanded": "./icons/chevron-down.svg"
      },
      "file_stems": {
        "Makefile": "make"
      },
      "file_suffixes": {
        "mp3": "audio",
        "rs": "rust"
      },
      "file_icons": {
        "audio": { "path": "./icons/audio.svg" },
        "default": { "path": "./icons/file.svg" },
        "make": { "path": "./icons/make.svg" },
        "rust": { "path": "./icons/rust.svg" }
        // ...
      }
    }
  ]
}
```

每个图标路径相对于扩展目录的根来解析。

在此示例中，扩展的结构如下：

```
extension.toml
icon_themes/
  my-icon-theme.json
icons/
  audio.svg
  chevron-down.svg
  chevron-right.svg
  file.svg
  folder-open.svg
  folder.svg
  rust.svg
```
