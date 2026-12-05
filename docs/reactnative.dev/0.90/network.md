---
source_url: https://reactnative.dev/docs/network
source_hash: sha256:a831ed721b76a3649fa291c0b9144421e44e1f5fc19b69dad892cd93f24b98f2
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 网络

许多移动应用都需要从远程 URL 加载资源。你可能想向 REST API 发起 POST 请求，也可能需要从另一台服务器获取一块静态内容。

## 使用 Fetch

React Native 提供了 [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) 来满足你的网络需求。如果你以前用过 `XMLHttpRequest` 或其他网络 API，Fetch 会看起来很眼熟。更多信息可以参考 MDN 关于[使用 Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) 的指南。

### 发起请求

要从任意 URL 获取内容，把 URL 传给 fetch 即可：

```ts
fetch('https://mywebsite.com/mydata.json');
```

Fetch 还接受一个可选的第二个参数，用来定制 HTTP 请求。你可能想指定额外的请求头，或者发起 POST 请求：

```ts
fetch('https://mywebsite.com/endpoint/', {
  method: 'POST',
  headers: {
    Accept: 'application/json',
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    firstParam: 'yourValue',
    secondParam: 'yourOtherValue',
  }),
});
```

完整的属性列表见 [Fetch 请求文档](https://developer.mozilla.org/en-US/docs/Web/API/Request)。

### 处理响应

上面的示例展示了如何发起请求。很多时候，你还想对响应做点处理。

网络本质上是一种异步操作。Fetch 方法会返回一个 [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)，让你可以直截了当地编写异步风格的代码：

```ts
const getMoviesFromApi = () => {
  return fetch('https://reactnative.dev/movies.json')
    .then(response => response.json())
    .then(json => {
      return json.movies;
    })
    .catch(error => {
      console.error(error);
    });
};
```

你也可以在 React Native 应用中使用 `async` / `await` 语法：

```ts
const getMoviesFromApiAsync = async () => {
  try {
    const response = await fetch(
      'https://reactnative.dev/movies.json',
    );
    const json = await response.json();
    return json.movies;
  } catch (error) {
    console.error(error);
  }
};
```

别忘了捕获 `fetch` 可能抛出的任何错误，否则它们会被静默丢弃。

#### JavaScript

```tsx
import {useEffect, useState} from 'react';
import {ActivityIndicator, FlatList, Text, View} from 'react-native';

const App = () => {
  const [isLoading, setLoading] = useState(true);
  const [data, setData] = useState([]);

  const getMovies = async () => {
    try {
      const response = await fetch('https://reactnative.dev/movies.json');
      const json = await response.json();
      setData(json.movies);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    getMovies();
  }, []);

  return (
    <View style={{flex: 1, padding: 24}}>
      {isLoading ? (
        <ActivityIndicator />
      ) : (
        <FlatList
          data={data}
          keyExtractor={({id}) => id}
          renderItem={({item}) => (
            <Text>
              {item.title}, {item.releaseYear}
            </Text>
          )}
        />
      )}
    </View>
  );
};

export default App;
```

#### TypeScript

```tsx
import {useEffect, useState} from 'react';
import {ActivityIndicator, FlatList, Text, View} from 'react-native';

type Movie = {
  id: string;
  title: string;
  releaseYear: string;
};

type MoviesResponse = {
  title: string;
  description: string;
  movies: Movie[];
};

const App = () => {
  const [isLoading, setLoading] = useState(true);
  const [data, setData] = useState<Movie[]>([]);

  const getMovies = async () => {
    try {
      const response = await fetch('https://reactnative.dev/movies.json');
      const json = (await response.json()) as MoviesResponse;
      setData(json.movies);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    getMovies();
  }, []);

  return (
    <View style={{flex: 1, padding: 24}}>
      {isLoading ? (
        <ActivityIndicator />
      ) : (
        <FlatList
          data={data}
          keyExtractor={({id}) => id}
          renderItem={({item}) => (
            <Text>
              {item.title}, {item.releaseYear}
            </Text>
          )}
        />
      )}
    </View>
  );
};

export default App;
```

:::info
默认情况下，iOS 会强制执行应用传输安全（ATS），要求任何 HTTP 连接都必须使用 HTTPS。如果你需要从明文 URL（以 `http` 开头）获取数据，必须使用 [`NSAppTransportSecurity`](https://developer.apple.com/documentation/bundleresources/information_property_list/nsapptransportsecurity) 在 `Info.plist` 文件中配置 ATS 例外。建议使用 `NSExceptionDomains` 只针对特定域名添加例外，而不是全局禁用 ATS（`NSAllowsArbitraryLoads`），因为 Apple 的 App Store 审核要求为禁用 ATS 提供理由。更多信息见 Apple 关于[防止不安全网络连接](https://developer.apple.com/documentation/security/preventing_insecure_network_connections)的文档。
:::

:::tip
在 Android 上，从 API Level 28 起，明文流量默认也会被阻止。这一行为可以通过在应用清单文件中设置 [`android:usesCleartextTraffic`](https://developer.android.com/guide/topics/manifest/application-element#usesCleartextTraffic) 来覆盖。
:::

## 使用其他网络库

[XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest) 内置于 React Native 中。这意味着你可以使用依赖它的第三方库，例如 [frisbee](https://github.com/niftylettuce/frisbee) 或 [axios](https://github.com/axios/axios)，也可以按自己的偏好直接使用 XMLHttpRequest API。

```ts
const request = new XMLHttpRequest();
request.onreadystatechange = e => {
  if (request.readyState !== 4) {
    return;
  }

  if (request.status === 200) {
    console.log('success', request.responseText);
  } else {
    console.warn('error');
  }
};

request.open('GET', 'https://mywebsite.com/endpoint/');
request.send();
```

:::warning[注意]
XMLHttpRequest 的安全模型与 Web 上不同，因为原生应用中没有 [CORS](https://en.wikipedia.org/wiki/Cross-origin_resource_sharing) 的概念。
:::

## WebSocket 支持

React Native 也支持 [WebSocket](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)，这是一种在单个 TCP 连接上提供全双工通信通道的协议。

```ts
const ws = new WebSocket('ws://host.com/path');

ws.onopen = () => {
  // connection opened
  ws.send('something'); // send a message
};

ws.onmessage = e => {
  // a message was received
  console.log(e.data);
};

ws.onerror = e => {
  // an error occurred
  console.log(e.message);
};

ws.onclose = e => {
  // connection closed
  console.log(e.code, e.reason);
};
```

## `fetch` 与基于 Cookie 的身份验证的已知问题

以下选项目前与 `fetch` 一起使用时不起作用：

- `redirect:manual`

* 在 Android 上，同名请求头只会保留最后一个。临时解决方案见：https://github.com/react/react-native/issues/18837#issuecomment-398779994。
* 基于 Cookie 的身份验证目前不稳定。相关 issue 见：https://github.com/react/react-native/issues/23185
* 至少在 iOS 上，当通过 `302` 重定向且存在 `Set-Cookie` 请求头时，Cookie 无法被正确设置。由于重定向无法手动处理，如果重定向是由会话过期引起的，可能会造成无限请求的情况。

## 在 iOS 上配置 NSURLSession

对某些应用来说，可能需要为 iOS 上运行的 React Native 应用里用于网络请求的底层 `NSURLSession`，提供自定义的 `NSURLSessionConfiguration`。例如，可能需要为来自该应用的所有网络请求设置自定义的 user agent 字符串，或者为 `NSURLSession` 提供一个临时的 `NSURLSessionConfiguration`。函数 `RCTSetCustomNSURLSessionConfigurationProvider` 允许这样的定制。记得在调用 `RCTSetCustomNSURLSessionConfigurationProvider` 的文件中加入下面这行 import：

```objectivec
#import <React/RCTHTTPRequestHandler.h>
```

`RCTSetCustomNSURLSessionConfigurationProvider` 应在应用生命周期早期调用，以便 React 需要时它已就绪。

对于使用 UIScene 生命周期的应用，请在启动 React Native 之前，从 `scene:willConnectToSession:options:` 中调用它：

```objectivec
- (void)scene:(UIScene *)scene
    willConnectToSession:(UISceneSession *)session
                 options:(UISceneConnectionOptions *)connectionOptions
{
  RCTSetCustomNSURLSessionConfigurationProvider(^NSURLSessionConfiguration *{
    NSURLSessionConfiguration *configuration = [NSURLSessionConfiguration defaultSessionConfiguration];
    // configure the session
    return configuration;
  });

  // set up React Native
}
```

对于没有 UIScene 生命周期的应用，请在启动 React Native 之前，从 `application:didFinishLaunchingWithOptions:` 中调用它：

```objectivec
-(void)application:(__unused UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions {

  // set RCTSetCustomNSURLSessionConfigurationProvider
  RCTSetCustomNSURLSessionConfigurationProvider(^NSURLSessionConfiguration *{
     NSURLSessionConfiguration *configuration = [NSURLSessionConfiguration defaultSessionConfiguration];
     // configure the session
     return configuration;
  });

  // set up React
  _bridge = [[RCTBridge alloc] initWithDelegate:self launchOptions:launchOptions];
}
```
