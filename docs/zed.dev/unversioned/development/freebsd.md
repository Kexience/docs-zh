---
source_url: https://zed.dev/docs/development/freebsd
source_hash: sha256:e7e45c2006e008ba2b6c9123a614a5cf0206b587923df39a65f28275cf9b5d12
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 为 FreeBSD 构建 Zed

FreeBSD 目前不是受支持的平台，因此本指南仍在完善中。

## 仓库

克隆 [Zed 仓库](https://github.com/zed-industries/zed)。

## 依赖

- 安装必要的系统软件包和 rustup：

  ```sh
  script/freebsd
  ```

  如果你更愿意，可以查看 [`script/freebsd`](https://github.com/zed-industries/zed/blob/main/script/freebsd) 并手动执行这些步骤。

## 从源码构建

依赖安装完成后，你就可以用 [Cargo](https://doc.rust-lang.org/cargo/) 构建 Zed 了。

编辑器的 debug 构建：

```sh
cargo run
```

运行测试：

```sh
cargo test --workspace
```

在 release 模式下，主要的用户界面是 `cli` crate。你可以在开发时这样运行它：

```sh
cargo run -p cli
```

### WebRTC 说明

目前由于缺少上游支持且没有可用的预构建二进制文件，在 FreeBSD 上构建 `webrtc-sys` 会失败。因此，依赖 WebRTC 的协作功能（语音通话和屏幕共享）被暂时禁用。

更多信息请参见 [Issue #15309: FreeBSD Support] 和 [Discussion #29550: Unofficial FreeBSD port for Zed]。

## 故障排查

### Cargo 报错称某个依赖使用了不稳定特性

尝试 `cargo clean` 然后 `cargo build`。
