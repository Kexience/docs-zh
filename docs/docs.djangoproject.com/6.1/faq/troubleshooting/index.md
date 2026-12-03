---
source_url: https://docs.djangoproject.com/en/6.1/faq/troubleshooting/
source_hash: sha256:19b9bb5224d23f418d4325f137c3a6740dd98b39b5ccd783b8af297ad6a19d07
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 疑难解答

本页包含一些关于在开发 Django 应用过程中常遇到的错误和问题的建议。

## 运行 `django-admin` 时的问题

### `command not found: django-admin`

如果你是使用 `pip` 安装的 Django，那么 [django-admin](../../ref/django-admin/index.md) 应该在你的系统路径中。如果它不在你的路径里，请确认你已经激活了虚拟环境，也可以试着运行等价的命令 `python -m django`。

### macOS 权限

如果你使用的是 macOS，在尝试运行 `django-admin` 时可能会看到“permission denied”（权限被拒绝）的消息。这是因为在 macOS 这样的类 Unix 系统上，文件必须先被标记为“可执行”，才能作为程序运行。要做到这一点，打开 Terminal.app，用 `cd` 命令切换到安装 [django-admin](../../ref/django-admin/index.md) 的目录，然后运行命令 `sudo chmod +x django-admin`。

## 其他杂项

### 我遇到了 `UnicodeDecodeError`。我做错了什么？

这类错误发生在把一个包含非 ASCII 序列的字节串转换成 Unicode 字符串、而指定的编码不正确的时候。输出通常看起来像这样：

```pytb
UnicodeDecodeError: 'ascii' codec can't decode byte 0x?? in position ?:
ordinal not in range(128)
```

解决办法主要取决于上下文，不过这里有两个会产生该错误的常见陷阱：

- 你的系统区域设置可能是一个默认的 ASCII 区域设置，比如类 UNIX 系统上的“C”区域设置（可以用 `locale` 命令查看）。如果是这种情况，请参考你的系统文档，了解如何把它改为 UTF-8 区域设置。

相关资源：

- [Django 中的 Unicode](../../ref/unicode/index.md)
- [https://wiki.python.org/moin/UnicodeDecodeError](https://wiki.python.org/moin/UnicodeDecodeError)
