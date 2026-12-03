---
source_url: https://zed.dev/docs/languages/sql
source_hash: sha256:374b8be596fbad2d499ac3cadf3da038dcd7945deb35902c759a62f22e86c74f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# SQL

SQL 文件由 [SQL 扩展](https://github.com/zed-extensions/sql)处理。

- Tree-sitter：[nervenes/tree-sitter-sql](https://github.com/nervenes/tree-sitter-sql)

### 格式化

Zed 支持使用 [`sql-formatter`](https://github.com/sql-formatter-org/sql-formatter) 之类的外部工具自动格式化 SQL。

1. 安装 `sql-formatter`：

```sh
npm install -g sql-formatter
```

2. 确保 `sql-formatter` 在你的路径中可用，并检查版本：

```sh
which sql-formatter
sql-formatter --version
```

3. 在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > SQL 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "SQL": {
      "formatter": {
        "external": {
          "command": "sql-formatter",
          "arguments": ["--language", "mysql"]
        }
      }
    }
  },
```

把上面 `mysql` 替换为你偏好的 [SQL 方言]（`duckdb`、`hive`、`mariadb`、`postgresql`、`redshift`、`snowflake`、`sqlite`、`spark` 等）。

你可以把它加到 Zed 项目设置（`.zed/settings.json`）中，或通过 Zed 用户设置（`~/.config/zed/settings.json`）添加。

### 高级格式化

sql-formatter 还允许通过提供 [sql-formatter 配置选项](https://github.com/sql-formatter-org/sql-formatter#configuration-options)进行更精确的控制。要提供这些选项，请在项目中创建 `.sql-formatter.json` 文件：

```json
{
  "language": "postgresql",
  "tabWidth": 2,
  "keywordCase": "upper",
  "linesBetweenQueries": 2
}
```

使用 `.sql-formatter.json` 文件时，你可以使用简化的 Zed 设置配置：

```json 
{
  "languages": {
    "SQL": {
      "formatter": {
        "external": {
          "command": "sql-formatter"
        }
      }
    }
  }
}
```
