---
source_url: https://orca.dev/docs/browser/profiles
source_hash: sha256:dd6142f4f225df3f005df2ea43d18a25d0d8004efd7435ff94f458530ef46e4b
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 浏览器使用配置档

浏览器使用配置档（profile）让你以特定身份运行 Orca 浏览器——某个已登录用户、某个 cookie 罐、某个自定义 user-agent。当智能体需要登录、复现与会话相关的 bug，或模拟多个用户时很有用。

## 创建配置档

1. 打开 [Settings → Browser → Profiles](../settings.md)。
2. 点击 **Add profile**，给它起个名字。
3. 可选地为其预置 cookie、user-agent 和视口尺寸。
4. 对于拒绝 Orca 默认 Chrome 形状 UA 的站点（某些 Google 登录流程），创建一个保留**原生 Electron user agent** 而不做伪装的配置档。默认配置档仍使用清理过的 Chrome UA，以获得更广泛的 Cloudflare 兼容性。

当你用脚本配置浏览器时，也可以用 `orca tab profile create --no-ua-spoof` 从 CLI 创建不伪装的配置档。

## Cookie 导入与 Google 登录

在 Settings 或浏览器工具栏中，把 Chrome、Edge、Vivaldi（或某个 cookie 文件）的 cookie 导入到配置档里。Orca 只会替换导入内容中涉及域名的现有 cookie，所以同一配置档里其他站点的登录不受影响。Google 的 cookie 被排除在外——导入菜单会显示 **Google logins aren't imported**，并告诉你要 **Sign in to Google directly in Orca.**。如果某次导入跳过了 Google cookie，会有一条单独的警告说明是哪台主机执行了导入：在该主机的 Orca 中打开一个使用同一配置档的浏览器，然后登录。

如果 Google 登录卡在旧账号上，打开 **Settings → Browser → Session & Cookies**，选择主机和活动配置档，然后选择 **Clear Google cookies…**。确认后会在该配置档中退出 Google；其他站点的 cookie 保持不变。较旧的远程主机可能不支持这个动作。

当某个站点向 USB 安全密钥请求可发现的 passkey 而该密钥提供多个账号时，Orca 会打开账号选择器，而不是静默取消登录。选择你想要的账号或取消请求。操作系统保存的平台 passkey 在 Orca 中暂不可用；这个流程针对外部 FIDO 安全密钥。

## 使用配置档

从浏览器工具栏中选择配置档。该窗格里的所有标签页都会使用它，直到你切换。由智能体驱动的浏览器命令会继承活动配置档。

在项目设置里，选择 **Browser profile** 可以让该项目的**新**标签页使用某个配置档。项目选择会覆盖应用级的配置档范围；显式的 `orca tab create --profile` 会同时覆盖两者。选择 **Browser setting** 可以重新继承应用级范围。手机创建的和无头 `orca serve` 的标签页不应用这个项目选择。

## 隔离

每个配置档都有自己的存储分区——cookie、local storage、缓存。配置档之间不会互相泄漏。
