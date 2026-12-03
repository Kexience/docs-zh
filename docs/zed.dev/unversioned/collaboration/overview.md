---
source_url: https://zed.dev/docs/collaboration/overview
source_hash: sha256:4bd3786113055f346f2ff722c8200ced0dcace401452118064cb20b7f0c945c5
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 协作 {#collaboration}

Zed 支持实时多人编辑。多个人可以同时在同一项目中工作，实时看到彼此的光标和编辑。

使用 <kbd class="keybinding">cmd-shift-c&#124;ctrl-shift-c</kbd> 打开协作面板。你需要[登录](../authentication.md#signing-in)才能访问协作功能。

## 协作面板 {#collaboration-panel}

协作面板有两个区块：

1. [频道](./channels.md)：用于团队协作的持久项目房间，支持共享项目和语音聊天。
2. [联系人与私人通话](./contacts-and-private-calls.md)：你的联系人列表，用于临时私人会话。

> **警告：** 共享项目会让协作者访问你在该项目内的本地文件系统。请只与你信任的人协作。

更多细节请参见[数据与隐私常见问题](https://zed.dev/faq#data-and-privacy)。

## 音频设置 {#audio-settings}

### 选择音频设备

你可以选择特定的输入和输出音频设备，而不使用系统默认值。要配置音频设备：

1. 打开 <kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>
2. 导航到 **Collaboration** > **Experimental**
3. 使用 **Output Audio Device** 和 **Input Audio Device** 下拉框选择你偏好的设备

改动会立即生效。如果你选择的设备变得不可用，Zed 会回退到系统默认值。

要测试你的音频配置，请在同一区块中点击 **Test Audio**。这会打开一个窗口，你可以在其中验证麦克风和扬声器能否与所选设备正常工作。

**JSON 配置：**

```json 
{
  "audio": {
    "experimental.output_audio_device": "Device Name (device-id)",
    "experimental.input_audio_device": "Device Name (device-id)"
  }
}
```

把其中任一值设为 `null` 即可使用系统默认值。
