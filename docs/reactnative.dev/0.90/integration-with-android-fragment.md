---
source_url: https://reactnative.dev/docs/integration-with-android-fragment
source_hash: sha256:957e0d5d33af84378a65a7648f5f26306cc4f65023fa3c38d1323fd7d784ee4d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 与 Android Fragment 集成

[与已有应用集成](./integration-with-existing-apps.md)指南详细介绍了如何把一个全屏的 React Native 应用作为 **Activity** 集成到已有的 Android 应用中。

要在已有应用的 **Fragment** 中使用 React Native 组件，还需要一些额外的设置。

### 1. 把 React Native 加入你的应用

按照[与已有应用集成](./integration-with-existing-apps.md)指南操作到最后，以确保你能在全屏 Activity 中安全地运行 React Native 应用。

### 2. 为 React Native Fragment 添加 FrameLayout

在这个示例中，我们将使用 `FrameLayout` 把 React Native Fragment 加入 Activity。这种方式足够灵活，也可以调整用于在 Bottom Sheet 或 Tab Layout 等其他布局中使用 React Native。

首先，在 Activity 的布局文件（例如 `res/layouts` 目录中的 `main_activity.xml`）中添加一个带 id、宽度和高度的 `<FrameLayout>`。这就是你将用来渲染 React Native Fragment 的布局。

```xml
<FrameLayout
    android:id="@+id/react_native_fragment"
    android:layout_width="match_parent"
    android:layout_height="match_parent" />
```

### 3. 让宿主 Activity 实现 `DefaultHardwareBackBtnHandler`

由于你的宿主 activity 不是 `ReactActivity`，你需要实现 `DefaultHardwareBackBtnHandler` 接口来处理返回键按下事件。
这是 React Native 处理返回键按下事件所必需的。

进入你的宿主 activity 并确保它实现了 `DefaultHardwareBackBtnHandler` 接口：

:::warning[已弃用]
`Activity.onBackPressed()` 自 API level 33 起已[弃用](https://reactnative.dev/docs/<https:/developer.android.com/reference/android/app/Activity#onBackPressed()>)。对于目标是 API level 36 的应用，在 Android 16 设备上将[不再调用](https://developer.android.com/about/versions/16/behavior-changes-16#predictive-back)它，应改用 [OnBackPressedDispatcher](https://developer.android.com/reference/androidx/activity/OnBackPressedDispatcher)。
:::

#### Kotlin

```diff
package <your-package-here>

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
+import com.facebook.react.modules.core.DefaultHardwareBackBtnHandler

+class MainActivity : AppCompatActivity() {
+class MainActivity : AppCompatActivity(), DefaultHardwareBackBtnHandler {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.main_activity)

        findViewById<Button>(R.id.sample_button).setOnClickListener {
            // Handle button click
        }
    }

+   override fun invokeDefaultOnBackPressed() {
+       onBackPressedDispatcher.onBackPressed()
+   }
}
```

#### Java

```diff
package <your-package-here>;

import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;
+import com.facebook.react.modules.core.DefaultHardwareBackBtnHandler;

-class MainActivity extends AppCompatActivity {
+class MainActivity extends AppCompatActivity implements DefaultHardwareBackBtnHandler {

    @Override
    protected void onCreate(@Nullable Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.main_activity);

        findViewById(R.id.button_appcompose).setOnClickListener(button -> {
            // Handle button click
        });
    }

+   @Override
+   public void invokeDefaultOnBackPressed() {
+       getOnBackPressedDispatcher().onBackPressed();
+   }
}
```

### 4. 把 React Native Fragment 加入 FrameLayout

最后，我们可以更新 Activity，把 React Native Fragment 加入 FrameLayout。
在这个具体示例中，我们假设你的 Activity 有一个 id 为 `sample_button` 的按钮，点击它会把一个 React Native Fragment 渲染到 FrameLayout 中。

按如下方式更新 Activity 的 `onCreate` 方法：

#### Kotlin

```diff
package <your-package-here>

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
+import com.facebook.react.ReactFragment
import com.facebook.react.modules.core.DefaultHardwareBackBtnHandler

public class MainActivity : AppCompatActivity(), DefaultHardwareBackBtnHandler {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.main_activity)

        findViewById<Button>(R.id.sample_button).setOnClickListener {
+           val reactNativeFragment = ReactFragment.Builder()
+               .setComponentName("HelloWorld")
+               .setLaunchOptions(Bundle().apply { putString("message", "my value") })
+               .build()
+           supportFragmentManager
+               .beginTransaction()
+               .add(R.id.react_native_fragment, reactNativeFragment)
+               .commit()
        }
    }

   override fun invokeDefaultOnBackPressed() {
       super.onBackPressed()
   }
}
```

#### Java

```diff
package <your-package-here>;

import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;
+import com.facebook.react.ReactFragment;
import com.facebook.react.modules.core.DefaultHardwareBackBtnHandler;

public class MainActivity extends AppCompatActivity implements DefaultHardwareBackBtnHandler {

    @Override
    protected void onCreate(@Nullable Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.main_activity);

        findViewById(R.id.button_appcompose).setOnClickListener(button -> {
+           Bundle launchOptions = new Bundle();
+           launchOptions.putString("message", "my value");
+
+           ReactFragment fragment = new ReactFragment.Builder()
+                   .setComponentName("HelloWorld")
+                   .setLaunchOptions(launchOptions)
+                   .build();
+           getSupportFragmentManager()
+                   .beginTransaction()
+                   .add(R.id.react_native_fragment, fragment)
+                   .commit();
        });
    }

    @Override
    public void invokeDefaultOnBackPressed() {
        super.onBackPressed();
    }
}
```

我们来看看上面的代码。

`ReactFragment.Builder()` 用于创建一个新的 `ReactFragment`，然后我们用 `supportFragmentManager` 把该 Fragment 加入 `FrameLayout`。

在 builder 内部，你可以自定义 fragment 的创建方式：

- `setComponentName` 是你要渲染的组件名称。它与你在 `index.js` 的 `registerComponent` 方法中指定的字符串相同。
- `setLaunchOptions` 是一个可选方法，用于向组件传递初始 props。这是可选的，如果你不用可以删掉。

### 5. 测试你的集成

确保运行 `yarn start` 启动打包器，然后在 Android Studio 中运行你的 Android 应用。应用应从开发服务器加载 JavaScript/TypeScript 代码，并把它显示在 Activity 中的 React Native Fragment 里。

你的应用应该看起来像这样：

![截图](https://reactnative.dev/docs/assets/EmbeddedAppAndroidFragmentVideo.gif)
