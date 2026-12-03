---
source_url: https://zed.dev/docs/development/debugging-crashes
source_hash: sha256:6d9af84f823791c56676e695406d790dae6d35d0e64d66d90341fb7cf26e7687
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 调试崩溃

当 Zed panic 或崩溃时，它会向一个 sidecar 进程发送消息，该进程会检查编辑器的内存，并在 `~/Library/Logs/Zed` 或 `$XDG_DATA_HOME/zed/logs` 中创建一个 [minidump](https://chromium.googlesource.com/breakpad/breakpad/+/master/docs/getting_started_with_breakpad.md#the-minidump-file-format)。你可以用这个 minidump 为所有线程栈生成回溯。

如果启用了遥测，Zed 会在你重启应用时上传这些报告。报告会发送到一个 [Slack 频道](https://zed-industries.slack.com/archives/C0977J9MA1Y)和 [Sentry](https://zed-dev.sentry.io/issues)（两者都仅限 Zed 员工访问）。

这些崩溃报告包含有用的数据，但如果没有 span 或符号信息，它们很难读懂。你仍然可以在本地分析它们：为你使用的 Zed 版本下载源码和未剥离的二进制（或单独的符号文件），然后运行：

```sh
zstd -d ~/.local/share/zed/<uuid>.dmp -o minidump.dmp
minidump-stackwalk minidump.dmp
```

在日志目录中，除了 minidump 之外你还应该看到一个 `<uuid>.json` 文件，其中有 panic 消息、span 和系统规格等元数据。

## 使用调试器

如果你能稳定复现崩溃，请使用调试器检查崩溃点的程序状态。

设置细节见[使用调试器](./debuggers.md#debugging-panics-and-crashes)。
