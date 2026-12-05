---
source_url: https://docs.expo.dev/versions/latest/sdk/sqlite
source_hash: sha256:d0c992ee4f47030844dc7a1e5b1227a748426e4e8a810a04952ee1993001c459
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SQLite

一个提供数据库访问能力的库，可通过 SQLite API 查询该数据库。

Android、iOS、macOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.18

`expo-sqlite` 让你的应用可以访问一个通过 SQLite API 查询的数据库。数据库在应用重启后依然保留。

> 在 Apple TV 上，遵循 [Apple 平台指南](https://github.com/react-native-tvos/react-native-tvos/issues/68#issuecomment-628327676)，底层数据库文件位于 caches 目录，而不是应用文档目录。

## 安装

#### 安装库

```sh
# npm
npx expo install expo-sqlite

# yarn
yarn expo install expo-sqlite

# pnpm
pnpm expo install expo-sqlite

# bun
bun expo install expo-sqlite
```

如果你要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确认项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

#### 从示例开始

[`with-sqlite`](https://github.com/expo/examples/tree/master/with-sqlite) 示例已经安装并配置好了 `expo-sqlite`：

```sh
# npm
npx create-expo-app --example with-sqlite

# yarn
yarn create expo-app --example with-sqlite

# pnpm
pnpm create expo-app --example with-sqlite

# bun
bun create expo --example with-sqlite
```

### Agent skill

`expo-sqlite` 内置了一个 agent skill，帮助 AI 编码 agent 使用这个库。请在你的项目中安装该库及其 skill。如果库已经安装，你也可以运行这条命令：

```sh
# npm
npx --yes @expo/agent-cli@latest install expo-sqlite

# yarn
yarn dlx @expo/agent-cli@latest install expo-sqlite

# pnpm
pnpm dlx @expo/agent-cli@latest install expo-sqlite

# bun
bunx @expo/agent-cli@latest install expo-sqlite
```

想了解覆盖 Expo 和 Expo Services 的通用 skills，请参阅 [Expo Skills](https://docs.expo.dev/skills.md)。

## 在应用配置中配置

如果你的项目使用 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-sqlite` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 进行高级配置。该插件可以配置各种无法在运行时设置、需要重新构建应用二进制才生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-sqlite",
        {
          "enableFTS": true,
          "useSQLCipher": true,
          "android": {
            // Override the shared configuration for Android
            "enableFTS": false,
            "useSQLCipher": false
          },
          "ios": {
            // You can also override the shared configurations for iOS
            "customBuildFlags": "-DSQLITE_ENABLE_DBSTAT_VTAB=1 -DSQLITE_ENABLE_SNAPSHOT=1"
          }
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `customBuildFlags` | - | 传给 SQLite 构建过程的自定义构建标志。 |
| `enableFTS` | `true` | 是否启用 [FTS3、FTS4](https://www.sqlite.org/fts3.html) 和 [FTS5](https://www.sqlite.org/fts5.html) 扩展。 |
| `useSQLCipher` | `false` | 使用 [SQLCipher](https://www.zetetic.net/sqlcipher/) 实现，而不是默认的 SQLite。 |
| `withSQLiteVecExtension` | `false` | 在 [`bundledExtensions`](./sqlite.md#sqlitebundledextensions) 中包含 [sqlite-vec](https://github.com/asg017/sqlite-vec) 扩展。 |

## Web 配置

要在 web 上使用 `expo-sqlite`，需要配置 Metro bundler 以支持 **wasm** 文件，并添加 HTTP 头以允许使用 [`SharedArrayBuffer`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)。

把下面的配置添加到 **metro.config.js**。如果还没有 **metro.config.js**，可以运行 `npx expo customize metro.config.js`。[了解关于自定义 Metro 的更多信息](https://docs.expo.dev/guides/customizing-metro.md)。

```diff metro.config.js
  /** @type {import('expo/metro-config').MetroConfig} */
  const config = getDefaultConfig(__dirname);

+ // Add wasm asset support
+ config.resolver.assetExts.push('wasm');
+
+ // Add COEP and COOP headers to support SharedArrayBuffer
+ config.server.enhanceMiddleware = (middleware) => {
+   return (req, res, next) => {
+     res.setHeader('Cross-Origin-Embedder-Policy', 'credentialless');
+     res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
+     middleware(req, res, next);
+   };
+ };
+
  module.exports = config;
```

如果你的应用部署到 web 托管服务，还需要在 web 服务器上添加 `Cross-Origin-Embedder-Policy` 和 `Cross-Origin-Opener-Policy` 头。[了解关于 `COEP`、`COOP` 头和 `SharedArrayBuffer` 的更多信息](https://developer.chrome.com/blog/enabling-shared-array-buffer/)。

如果你把应用部署在 [Expo Hosting](https://docs.expo.dev/eas/hosting/introduction.md) 上，可以在应用配置中配置这些头：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-router",
        {
          "headers": {
            "Cross-Origin-Embedder-Policy": "credentialless",
            "Cross-Origin-Opener-Policy": "same-origin"
          }
        }
      ]
    ]
  }
}
```

### 使用自定义 WebAssembly 构建

`enableFTS` 等 config plugin 属性只对 Android 和 iOS 生效。在 web 上，`expo-sqlite` 使用预构建的 SQLite WebAssembly 构建，不包含全文搜索（FTS）。要在 web 上启用 FTS 或其他编译选项，请用 [Emscripten](https://emscripten.org/) 基于 [`expo/wa-sqlite`](https://github.com/expo/wa-sqlite) 构建自己的 WebAssembly 文件：

```sh
git clone https://github.com/expo/wa-sqlite.git
cd wa-sqlite
make deps
make dist/wa-sqlite.js WASQLITE_EXTRA_DEFINES="-DSQLITE_ENABLE_FTS4=1 -DSQLITE_ENABLE_FTS3_PARENTHESIS=1 -DSQLITE_ENABLE_FTS5=1"
```

把 **dist/wa-sqlite.wasm** 复制到项目中的 **assets/wa-sqlite-fts.wasm**。然后在打开任何数据库之前把它传给 [`configureWeb()`](./sqlite.md#sqliteconfigureweboptions)，例如在你的根 layout 中：

```tsx app/_layout.tsx
import * as SQLite from 'expo-sqlite';

if (process.env.EXPO_OS === 'web') {
  SQLite.configureWeb({ wasmURL: require('../assets/wa-sqlite-fts.wasm') });
}
```

> 请使用与你的 `expo-sqlite` 版本匹配的 `expo/wa-sqlite` revision 进行构建。其他 revision 的构建可能无法加载。

## 用法

从 `expo-sqlite` 导入该模块。

```js Import the module from expo-sqlite
import * as SQLite from 'expo-sqlite';
```

### 基本 CRUD 操作

```js Basic CRUD operations
const db = await SQLite.openDatabaseAsync('databaseName');

// `execAsync()` is useful for bulk queries when you want to execute altogether.
// Note that `execAsync()` does not escape parameters and may lead to SQL injection.
await db.execAsync(`
PRAGMA journal_mode = WAL;
CREATE TABLE IF NOT EXISTS test (id INTEGER PRIMARY KEY NOT NULL, value TEXT NOT NULL, intValue INTEGER);
INSERT INTO test (value, intValue) VALUES ('test1', 123);
INSERT INTO test (value, intValue) VALUES ('test2', 456);
INSERT INTO test (value, intValue) VALUES ('test3', 789);
`);

// `runAsync()` is useful when you want to execute some write operations.
const result = await db.runAsync('INSERT INTO test (value, intValue) VALUES (?, ?)', 'aaa', 100);
console.log(result.lastInsertRowId, result.changes);
await db.runAsync('UPDATE test SET intValue = ? WHERE value = ?', 999, 'aaa'); // Binding unnamed parameters from variadic arguments
await db.runAsync('UPDATE test SET intValue = ? WHERE value = ?', [999, 'aaa']); // Binding unnamed parameters from array
await db.runAsync('DELETE FROM test WHERE value = $value', { $value: 'aaa' }); // Binding named parameters from object

// `getFirstAsync()` is useful when you want to get a single row from the database.
const firstRow = await db.getFirstAsync('SELECT * FROM test');
console.log(firstRow.id, firstRow.value, firstRow.intValue);

// `getAllAsync()` is useful when you want to get all results as an array of objects.
const allRows = await db.getAllAsync('SELECT * FROM test');
for (const row of allRows) {
  console.log(row.id, row.value, row.intValue);
}

// `getEachAsync()` is useful when you want to iterate SQLite query cursor.
for await (const row of db.getEachAsync('SELECT * FROM test')) {
  console.log(row.id, row.value, row.intValue);
}
```

### 预处理语句

预处理语句（prepared statement）让你可以只编译一次 SQL 查询，然后用不同的参数多次执行它。它会自动转义输入参数以防御 SQL 注入攻击，推荐用于包含用户输入的查询。你可以调用数据库实例上的 [`prepareAsync()`](./sqlite.md#prepareasyncsource) 或 [`prepareSync()`](./sqlite.md#preparesyncsource) 方法获得预处理语句。预处理语句可以通过调用 [`executeAsync()`](./sqlite.md#executeasyncparams) 或 [`executeSync()`](./sqlite.md#executesyncparams) 方法完成 CRUD 操作。

> **Note：** 使用完预处理语句后记得调用 [`finalizeAsync()`](./sqlite.md#finalizeasync) 或 [`finalizeSync()`](./sqlite.md#finalizesync) 方法释放它。推荐使用 `try-finally` 块来确保预处理语句被 finalize。

```ts Prepared statements
const statement = await db.prepareAsync(
  'INSERT INTO test (value, intValue) VALUES ($value, $intValue)'
);
try {
  let result = await statement.executeAsync({ $value: 'bbb', $intValue: 101 });
  console.log('bbb and 101:', result.lastInsertRowId, result.changes);

  result = await statement.executeAsync({ $value: 'ccc', $intValue: 102 });
  console.log('ccc and 102:', result.lastInsertRowId, result.changes);

  result = await statement.executeAsync({ $value: 'ddd', $intValue: 103 });
  console.log('ddd and 103:', result.lastInsertRowId, result.changes);
} finally {
  await statement.finalizeAsync();
}

const statement2 = await db.prepareAsync('SELECT * FROM test WHERE intValue >= $intValue');
try {
  const result = await statement2.executeAsync<{ value: string; intValue: number }>({
    $intValue: 100,
  });

  // `getFirstAsync()` is useful when you want to get a single row from the database.
  const firstRow = await result.getFirstAsync();
  console.log(firstRow.id, firstRow.value, firstRow.intValue);

  // Reset the SQLite query cursor to the beginning for the next `getAllAsync()` call.
  await result.resetAsync();

  // `getAllAsync()` is useful when you want to get all results as an array of objects.
  const allRows = await result.getAllAsync();
  for (const row of allRows) {
    console.log(row.value, row.intValue);
  }

  // Reset the SQLite query cursor to the beginning for the next `for-await-of` loop.
  await result.resetAsync();

  // The result object is also an async iterable. You can use it in `for-await-of` loop to iterate SQLite query cursor.
  for await (const row of result) {
    console.log(row.value, row.intValue);
  }
} finally {
  await statement2.finalizeAsync();
}
```

### 标签模板字面量 API

为了方便使用并提升开发体验，`expo-sqlite` 通过 `db.sql` 属性提供受 Bun 启发的标签模板字面量 API。该 API 自动转义参数以防 SQL 注入攻击，并根据查询类型自动推断类型。

```ts Tagged template literals API
interface User {
  id: number;
  name: string;
  age: number;
}

const db = await SQLite.openDatabaseAsync('mydb.db');
const sql = db.sql;

const age = 21;
const users = await sql<User>`SELECT * FROM users WHERE age > ${age}`;
// Type: User[]
console.log(users[0].name);

// Mutable queries like INSERT/UPDATE/DELETE return SQLiteRunResult metadata
const result =
  (await sql`INSERT INTO users (name, age) VALUES (${'Alice'}, ${30})`) as SQLite.SQLiteRunResult;
console.log(result.lastInsertRowId, result.changes);

// Get first row only
const user = await sql<User>`SELECT * FROM users WHERE id = ${1}`.first();
if (user) {
  console.log(user.name);
}

// Iterate over results
for await (const user of sql<User>`SELECT * FROM users`.each()) {
  console.log(user.name);
}

// Synchronous API
const syncUsers = sql<User>`SELECT * FROM users WHERE age > ${21}`.allSync();
const syncUser = sql<User>`SELECT * FROM users WHERE id = ${1}`.firstSync();
```

### `useSQLiteContext()` hook

```tsx useSQLiteContext() hook
import { SQLiteProvider, useSQLiteContext, type SQLiteDatabase } from 'expo-sqlite';
import { useEffect, useState } from 'react';
import { View, Text, StyleSheet } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <SQLiteProvider databaseName="test.db" onInit={migrateDbIfNeeded}>
        <Header />
        <Content />
      </SQLiteProvider>
    </View>
  );
}

export function Header() {
  const db = useSQLiteContext();
  const [version, setVersion] = useState('');
  useEffect(() => {
    async function setup() {
      const result = await db.getFirstAsync<{ 'sqlite_version()': string }>(
        'SELECT sqlite_version()'
      );
      setVersion(result?.['sqlite_version()'] ?? '');
    }
    setup();
  }, []);
  return (
    <View style={styles.headerContainer}>
      <Text style={styles.headerText}>SQLite version: {version}</Text>
    </View>
  );
}

interface Todo {
  value: string;
  intValue: number;
}

export function Content() {
  const db = useSQLiteContext();
  const [todos, setTodos] = useState<Todo[]>([]);

  useEffect(() => {
    async function setup() {
      const result = await db.getAllAsync<Todo>('SELECT * FROM todos');
      setTodos(result);
    }
    setup();
  }, []);

  return (
    <View style={styles.contentContainer}>
      {todos.map((todo, index) => (
        <View style={styles.todoItemContainer} key={index}>
          <Text>{`${todo.intValue} - ${todo.value}`}</Text>
        </View>
      ))}
    </View>
  );
}

async function migrateDbIfNeeded(db: SQLiteDatabase) {
  const DATABASE_VERSION = 1;
  const result = await db.getFirstAsync<{ user_version: number }>('PRAGMA user_version');
  let currentDbVersion = result?.user_version ?? 0;
  if (currentDbVersion >= DATABASE_VERSION) {
    return;
  }
  if (currentDbVersion === 0) {
    await db.execAsync(`
PRAGMA journal_mode = 'wal';
CREATE TABLE todos (id INTEGER PRIMARY KEY NOT NULL, value TEXT NOT NULL, intValue INTEGER);
`);
    await db.runAsync('INSERT INTO todos (value, intValue) VALUES (?, ?)', 'hello', 1);
    await db.runAsync('INSERT INTO todos (value, intValue) VALUES (?, ?)', 'world', 2);
    currentDbVersion = 1;
  }
  // if (currentDbVersion === 1) {
  //   Add more migrations
  // }
  await db.execAsync(`PRAGMA user_version = ${DATABASE_VERSION}`);
}

const styles = StyleSheet.create({
  // Your styles...
});
```

### 配合 `React.Suspense` 使用 `useSQLiteContext()` hook

与 [`useSQLiteContext()`](./sqlite.md#usesqlitecontext-hook) hook 一样，你也可以把 [`SQLiteProvider`](./sqlite.md#sqlitesqliteprovider) 与 [`React.Suspense`](https://react.dev/reference/react/Suspense) 集成，在数据库就绪前显示 fallback 组件。要启用该集成，请向 `SQLiteProvider` 组件传入 `useSuspense` 属性。

```tsx useSQLiteContext() hook with React.Suspense
import { SQLiteProvider, useSQLiteContext } from 'expo-sqlite';
import { Suspense } from 'react';
import { View, Text, StyleSheet } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <Suspense fallback={<Text>Loading...</Text>}>
        <SQLiteProvider databaseName="test.db" onInit={migrateDbIfNeeded} useSuspense>
          <Header />
          <Content />
        </SQLiteProvider>
      </Suspense>
    </View>
  );
}
```

### 在异步事务中执行查询

```js Executing queries within an async transaction
const db = await SQLite.openDatabaseAsync('databaseName');

await db.withTransactionAsync(async () => {
  const result = await db.getFirstAsync('SELECT COUNT(*) FROM USERS');
  console.log('Count:', result['COUNT(*)']);
});
```

由于 async/await 的特性，事务处于活动状态时运行的任何查询都会被纳入该事务。这包括传给 `withTransactionAsync()` 的作用域函数之外的查询语句，这种行为可能令人意外。例如，下面的测试用例在传给 `withTransactionAsync()` 的作用域函数内部和外部都运行了查询。然而，由于第二条 `UPDATE` 查询在事务结束前运行，所有查询都会在实际的 SQL 事务内运行。

```ts
Promise.all([
  // 1. A new transaction begins
  db.withTransactionAsync(async () => {
    // 2. The value "first" is inserted into the test table and we wait 2
    //    seconds
    await db.execAsync('INSERT INTO test (data) VALUES ("first")');
    await sleep(2000);

    // 4. Two seconds in, we read the latest data from the table
    const row = await db.getFirstAsync<{ data: string }>('SELECT data FROM test');

    // ❌ The data in the table will be "second" and this expectation will fail.
    //    Additionally, this expectation will throw an error and roll back the
    //    transaction, including the `UPDATE` query below since it ran within
    //    the transaction.
    expect(row.data).toBe('first');
  }),
  // 3. One second in, the data in the test table is updated to be "second".
  //    This `UPDATE` query runs in the transaction even though its code is
  //    outside of it because the transaction happens to be active at the time
  //    this query runs.
  sleep(1000).then(async () => db.execAsync('UPDATE test SET data = "second"')),
]);
```

[`withExclusiveTransactionAsync()`](./sqlite.md#withexclusivetransactionasynctask) 函数解决了这个问题。只有传给 `withExclusiveTransactionAsync()` 的作用域函数内运行的查询才会在实际的 SQL 事务内运行。

> `withExclusiveTransactionAsync()` 在新的数据库连接上运行，因此在原数据库上所做的连接设置（例如 `PRAGMA foreign_keys = ON`）在其中不生效。`PRAGMA foreign_keys` 在事务内无效，所以无法从 `txn` 重新打开它。当你需要外键约束生效时，请使用 `withTransactionAsync()`。

### 执行 PRAGMA 查询

```js Executing PRAGMA queries
const db = await SQLite.openDatabaseAsync('databaseName');
await db.execAsync('PRAGMA journal_mode = WAL');
await db.execAsync('PRAGMA foreign_keys = ON');
```

> **Tip：** 创建新数据库时启用 [WAL journal 模式](https://www.sqlite.org/wal.html)，通常可以提升性能。

### 导入已有数据库

要使用你已有的 **.db** 文件打开一个新的 SQLite 数据库，可以把 [`SQLiteProvider`](./sqlite.md#sqlitesqliteprovider) 与 [`assetSource`](./sqlite.md#assetsource) 一起使用。

```tsx useSQLiteContext() with existing database
import { SQLiteProvider, useSQLiteContext } from 'expo-sqlite';
import { View, Text, StyleSheet } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <SQLiteProvider databaseName="test.db" assetSource={{ assetId: require('./assets/test.db') }}>
        <Header />
        <Content />
      </SQLiteProvider>
    </View>
  );
}
```

### 在应用/扩展之间共享数据库（iOS）

要与同一 App Group 中的其他应用/扩展共享数据库，可以按以下步骤使用共享容器：

在应用配置中配置 App Group：

```json app.json
{
  "expo": {
    "ios": {
      "bundleIdentifier": "com.myapp",
      "entitlements": {
        "com.apple.security.application-groups": ["group.com.myapp"]
      }
    }
  }
}
```

使用 [`expo-file-system`](./filesystem.md) 库中的 [`Paths.appleSharedContainers`](./filesystem.md#applesharedcontainers) 获取共享容器的路径：

```tsx Using Shared Container for SQLite Database on iOS
import { SQLiteProvider, defaultDatabaseDirectory } from 'expo-sqlite';
import { Paths } from 'expo-file-system';
import { useMemo } from 'react';
import { Platform, View } from 'react-native';

export default function App() {
  const dbDirectory = useMemo(() => {
    if (Platform.OS === 'ios') {
      return Object.values(Paths.appleSharedContainers)?.[0]?.uri;
      // or `Paths.appleSharedContainers['group.com.myapp']?.uri` to choose specific container
    }
    return defaultDatabaseDirectory;
  }, []);

  return (
    <View style={styles.container}>
      <SQLiteProvider databaseName="test.db" directory={dbDirectory}>
        <Header />
        <Content />
      </SQLiteProvider>
    </View>
  );
}
```

### 传递二进制数据

使用 [`Uint8Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) 向数据库传递二进制数据：

```ts Passing binary data
await db.execAsync(`
DROP TABLE IF EXISTS blobs;
CREATE TABLE IF NOT EXISTS blobs (id INTEGER PRIMARY KEY NOT NULL, data BLOB);
`);

const blob = new Uint8Array([0x00, 0x01, 0x02, 0x03, 0x04, 0x05]);
await db.runAsync('INSERT INTO blobs (data) VALUES (?)', blob);

const row = await db.getFirstAsync<{ data: Uint8Array }>('SELECT * FROM blobs');
expect(row.data).toEqual(blob);
```

### 浏览设备上的数据库

`expo-sqlite` 库内置了一个 DevTools 检查器插件，在开发模式下自动启用，无需额外配置。它让你直接在浏览器中浏览表、查看和编辑行、运行 SQL 查询以及导出数据库。要打开它，在 Expo CLI 终端中按 Shift + M 打开 dev tools 菜单，然后选择 **Open expo-sqlite** 启动检查器。

图片：SQLite 检查器展示了带表格行、编辑/删除操作和表列表侧边栏的数据浏览器

或者，你也可以使用 [`drizzle-studio-expo` dev tools 插件](https://github.com/drizzle-team/drizzle-studio-expo) 直接从 Expo CLI 启动连接到你应用中某个数据库的 [Drizzle Studio](https://orm.drizzle.team/drizzle-studio/overview)。该插件可用于任何 `expo-sqlite` 配置，且不依赖 [Drizzle ORM](./sqlite.md#drizzle-orm)。[了解如何安装和使用该插件](https://github.com/drizzle-team/drizzle-studio-expo)。

### 键值存储

`expo-sqlite` 库提供 [`Storage`](./sqlite.md#sqlitestorage)，作为 [`@react-native-async-storage/async-storage`](https://github.com/react-native-async-storage/async-storage) 库的直接替代品。这个键值存储由 SQLite 支撑。如果你的项目已经在使用 `expo-sqlite`，可以直接使用 `expo-sqlite/kv-store`，无需再添加其他依赖。

[`Storage`](./sqlite.md#sqlitestorage) 提供与 `@react-native-async-storage/async-storage` 相同的 API：

```ts Using the Store
// The storage API is the default export, you can call it Storage, AsyncStorage, or whatever you prefer.
import Storage from 'expo-sqlite/kv-store';

await Storage.setItem('key', JSON.stringify({ entity: 'value' }));
const value = await Storage.getItem('key');
const entity = JSON.parse(value);
console.log(entity); // { entity: 'value' }
```

使用 `expo-sqlite/kv-store` 的一个主要好处是额外提供了同步 API，使用更便捷：

```ts Using the Store with synchronous APIs
// The storage API is the default export, you can call it Storage, AsyncStorage, or whatever you prefer.
import Storage from 'expo-sqlite/kv-store';

Storage.setItemSync('key', 'value');
const value = Storage.getItemSync('key');
```

如果你当前在项目中使用 `@react-native-async-storage/async-storage`，切换到 `expo-sqlite/kv-store` 只需修改 import 语句：

```diff
- import AsyncStorage from '@react-native-async-storage/async-storage';
+ import AsyncStorage from 'expo-sqlite/kv-store';
```

### `localStorage` API

`expo-sqlite/localStorage/install` 模块为 [`localStorage`](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) API 提供了直接替代实现。如果你已经熟悉 web 上的这个 API，或者希望在 web 与其他平台之间共享存储代码，这个模块会很有用。要使用它，只需导入 `expo-sqlite/localStorage/install` 模块：

> **Note：** `import 'expo-sqlite/localStorage/install';` 在 web 上是空操作，会从生产环境的 JS bundle 中排除。

```ts Install globalThis.localStorage
import 'expo-sqlite/localStorage/install';

globalThis.localStorage.setItem('key', 'value');
console.log(globalThis.localStorage.getItem('key')); // 'value'
```

## 安全

SQL 注入是一类漏洞，攻击者会诱使你的应用把用户输入当作 SQL 代码执行。你必须转义所有传给 SQLite 的用户输入，以防 SQL 注入。[预处理语句](./sqlite.md#prepared-statements)是对抗这个问题的有效手段。它们把 SQL 查询的逻辑与输入参数显式分开，SQLite 在执行预处理语句时会自动转义输入。

## 第三方库集成

`expo-sqlite` 库旨在提供稳固的 SQLite 基础。它支持与第三方库进行更广泛的集成，以实现更高级的上层功能。以下是可与 `expo-sqlite` 一起使用的一些库。

### Drizzle ORM

[Drizzle](https://orm.drizzle.team/) 是一个[「有头的无头 TypeScript ORM」](https://orm.drizzle.team/docs/overview)。它可运行在 Node.js、Bun、Deno 和 React Native 上。还有一个名为 [`drizzle-kit`](https://orm.drizzle.team/kit-docs/overview) 的 CLI 配套工具，用于生成 SQL 迁移。

更多细节请查看 [Drizzle ORM 文档](https://orm.drizzle.team/)和 [`expo-sqlite` 集成指南](https://orm.drizzle.team/docs/get-started/expo-new)。

### Knex.js

[Knex.js](https://knexjs.org/) 是一个 SQL 查询构建器，[「灵活、可移植、用起来很有趣！」](https://github.com/knex/knex)

更多细节请查看 [`expo-sqlite` 集成指南](https://github.com/expo/knex-expo-sqlite-dialect)。

## SQLCipher

> **Note：** [Expo Go](https://expo.dev/go) 不支持 SQLCipher。

[SQLCipher](https://www.zetetic.net/sqlcipher/) 是 SQLite 的一个分支，为数据库增加了加密和认证能力。`expo-sqlite` 库在 Android、iOS 和 macOS 上支持 SQLCipher。要使用 SQLCipher，需要按 [在应用配置中配置](./sqlite.md#configuration-in-app-config)一节所示，在 **app.json** 中添加 `useSQLCipher` 配置，并运行 `npx expo prebuild`。

打开数据库之后，需要立即用 `PRAGMA key = 'password'` 语句为数据库设置密码。

```ts Add a password to the database
const db = await SQLite.openDatabaseAsync('databaseName');
await db.execAsync(`PRAGMA key = 'password'`);
```

> 如果应用二进制中没有包含 SQLCipher，`PRAGMA key` 不会生效，也不会抛错。SQLite 会忽略它不认识的 pragma，因此数据库会以未加密的方式存储。这种情况会出现在 Expo Go 中、在你修改了 `useSQLCipher` 却没有运行 `npx expo prebuild` 并重新构建应用时，以及当前平台的 `useSQLCipher` 为 `false` 时。

要确认设置密码前 SQLCipher 是否可用，请查询 `PRAGMA cipher_version`。只有当应用使用 SQLCipher 时它才会返回一行。

```ts Check for SQLCipher before you add a password
const db = await SQLite.openDatabaseAsync('databaseName');
const cipher = await db.getFirstAsync<{ cipher_version: string }>('PRAGMA cipher_version');
if (cipher == null) {
  throw new Error(
    'SQLCipher is not available in this build, so the database would not be encrypted. Set `useSQLCipher` in the expo-sqlite config plugin and rebuild the app.'
  );
}
await db.execAsync(`PRAGMA key = 'password'`);
```

## API

### 常用 API 速查表

下表汇总了 [`SQLiteDatabase`](./sqlite.md#sqlitedatabase) 和 [`SQLiteStatement`](./sqlite.md#sqlitestatement) 类的常用 API：

| [`SQLiteDatabase`](./sqlite.md#sqlitedatabase) methods | [`SQLiteStatement`](./sqlite.md#sqlitestatement) methods | Description | Use case |
| --- | --- | --- | --- |
| [`runAsync()`](./sqlite.md#runasyncsource-params) | [`executeAsync()`](./sqlite.md#executeasyncparams) | 执行一条 SQL 查询，返回所做更改的信息。 | 适合 `INSERT`、`UPDATE`、`DELETE` 等 SQL 写操作。 |
| [`getFirstAsync()`](./sqlite.md#getfirstasyncsource-params) | [`executeAsync()`](./sqlite.md#executeasyncparams) + [`getFirstAsync()`](./sqlite.md#getfirstasync) | 从查询结果中取出第一行。 | 适合从数据库中取单行。例如：`getFirstAsync('SELECT * FROM Users WHERE id = ?', userId)`。 |
| [`getAllAsync()`](./sqlite.md#getallasyncsource-params) | [`executeAsync()`](./sqlite.md#executeasyncparams) + [`getFirstAsync()`](./sqlite.md#getallasync) | 一次性取出全部查询结果。 | 最适合结果集较小的场景，例如带 LIMIT 子句的查询（如 `SELECT * FROM Table LIMIT 100`），你希望一批取回所有结果。 |
| [`getEachAsync()`](./sqlite.md#geteachasyncsource-params) | [`executeAsync()`](./sqlite.md#executeasyncparams) + `for-await-of` 异步迭代器 | 提供遍历结果集的迭代器。该方法一次从数据库取一行，相比 `getAllAsync()` 可能减少内存占用。 | 推荐用于增量处理大结果集，例如无限滚动实现。 |

## 常量

### `SQLite.AsyncStorage`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[SQLiteStorage](./sqlite.md#sqlitestorage)

这个 [`SQLiteStorage`](./sqlite.md#sqlitestorage-1) 类的默认实例，用作 [`@react-native-async-storage/async-storage`](https://github.com/react-native-async-storage/async-storage) 中 `AsyncStorage` 模块的直接替代品。

### `SQLite.bundledExtensions`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：`Record<string, { entryPoint: string, libPath: string } | undefined>`

预打包的 SQLite 扩展。

### `SQLite.defaultDatabaseDirectory`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：`any`

SQLite 数据库的默认目录。

### `SQLite.SQLiteProvider`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[MemoExoticComponent](https://react.dev/reference/react/memo)<(__namedParameters: [SQLiteProviderProps](./sqlite.md#sqlitesqliteprovider)) => [Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)\>

Context.Provider 组件，向所有子组件提供 SQLite 数据库。该组件的所有后代都可以通过 [`useSQLiteContext`](./sqlite.md#usesqlitecontext) hook 访问该数据库。

### `SQLite.Storage`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[SQLiteStorage](./sqlite.md#sqlitestorage)

[`AsyncStorage`](./sqlite.md#sqliteasyncstorage) 的别名，因为该存储不仅提供异步方法。

## Hooks

### `useSQLiteContext()`

支持的平台：Android、iOS、macOS、tvOS、Web。

一个全局 hook，用于在各组件之间访问 SQLite 数据库。该 hook 只应在 [`<SQLiteProvider>`](./sqlite.md#sqlitesqliteprovider) 组件内使用。

返回：`SQLiteDatabase`

示例

```tsx
export default function App() {
  return (
    <SQLiteProvider databaseName="test.db">
      <Main />
    </SQLiteProvider>
  );
}

export function Main() {
  const db = useSQLiteContext();
  console.log('sqlite version', db.getFirstSync('SELECT sqlite_version()'));
  return <View />
}
```

## 类

### `SQLiteDatabase`

支持的平台：Android、iOS、macOS、tvOS、Web。

一个 SQLite 数据库。

SQLiteDatabase 属性

### `databasePath`

支持的平台：Android、iOS、macOS、tvOS、Web。

只读　•　类型：`string`

### `nativeDatabase`

支持的平台：Android、iOS、macOS、tvOS、Web。

只读　•　类型：[NativeDatabase](./sqlite.md#nativedatabase)

### `options`

支持的平台：Android、iOS、macOS、tvOS、Web。

只读　•　类型：[SQLiteOpenOptions](./sqlite.md#sqliteopenoptions)

SQLiteDatabase 方法

### `closeAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

关闭数据库。

返回：`Promise<void>`

### `closeSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

关闭数据库。

返回：`void`

### `createSessionAsync(dbName)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `dbName`(optional) | `string` | 要为其创建 session 的数据库名称。默认值为 `main`。Default: `'main'` |

  

为数据库创建一个新的 session。

返回：`Promise<SQLiteSession>`

> **See：** [`sqlite3session_create`](https://www.sqlite.org/session/sqlite3session_create.html)

### `createSessionSync(dbName)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `dbName`(optional) | `string` | 要为其创建 session 的数据库名称。默认值为 `main`。Default: `'main'` |

  

为数据库创建一个新的 session。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteSession`

> **See：** [`sqlite3session_create`](https://www.sqlite.org/session/sqlite3session_create.html)

### `execAsync(source)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含所有 SQL 查询的字符串。 |

  

执行所提供字符串中的所有 SQL 查询。

> 注意：这些查询不会为你转义！构造查询时要小心。

返回：`Promise<void>`

### `execSync(source)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含所有 SQL 查询的字符串。 |

  

执行所提供字符串中的所有 SQL 查询。

> **Note：** 这些查询不会为你转义！构造查询时要小心。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

### `getAllAsync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareAsync()`](./sqlite.md#prepareasyncsource)、[`SQLiteStatement.executeAsync()`](./sqlite.md#executeasyncparams)、[`SQLiteExecuteAsyncResult.getAllAsync()`](./sqlite.md#getallasync) 和 [`SQLiteStatement.finalizeAsync()`](./sqlite.md#finalizeasync) 的便捷封装。

返回：`Promise<T[]>`

示例

```ts
// For unnamed parameters, you pass values in an array.
db.getAllAsync('SELECT * FROM test WHERE intValue = ? AND name = ?', [1, 'Hello']);

// For unnamed parameters, you pass values in variadic arguments.
db.getAllAsync('SELECT * FROM test WHERE intValue = ? AND name = ?', 1, 'Hello');

// For named parameters, you should pass values in object.
db.getAllAsync('SELECT * FROM test WHERE intValue = $intValue AND name = $name', { $intValue: 1, $name: 'Hello' });
```

### `getAllSync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareSync()`](./sqlite.md#preparesyncsource)、[`SQLiteStatement.executeSync()`](./sqlite.md#executesyncparams)、[`SQLiteExecuteSyncResult.getAllSync()`](./sqlite.md#getallsync) 和 [`SQLiteStatement.finalizeSync()`](./sqlite.md#finalizesync) 的便捷封装。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`T[]`

### `getEachAsync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareAsync()`](./sqlite.md#prepareasyncsource)、[`SQLiteStatement.executeAsync()`](./sqlite.md#executeasyncparams)、[`SQLiteExecuteAsyncResult`](./sqlite.md#sqliteexecuteasyncresult) `AsyncIterator` 和 [`SQLiteStatement.finalizeAsync()`](./sqlite.md#finalizeasync) 的便捷封装。

返回：`AsyncIterableIterator<T>`

该函数不返回 Promise，而是返回一个 [`AsyncIterableIterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator)。你可以使用 `for await...of` 遍历 SQLite 查询结果中的行。

### `getEachSync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareSync()`](./sqlite.md#preparesyncsource)、[`SQLiteStatement.executeSync()`](./sqlite.md#executesyncparams)、[`SQLiteExecuteSyncResult`](./sqlite.md#sqliteexecutesyncresult) `Iterator` 和 [`SQLiteStatement.finalizeSync()`](./sqlite.md#finalizesync) 的便捷封装。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`IterableIterator<T>`

该函数返回一个 [`IterableIterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator)。你可以使用 `for...of` 遍历 SQLite 查询结果中的行。

### `getFirstAsync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareAsync()`](./sqlite.md#prepareasyncsource)、[`SQLiteStatement.executeAsync()`](./sqlite.md#executeasyncparams)、[`SQLiteExecuteAsyncResult.getFirstAsync()`](./sqlite.md#getfirstasync) 和 [`SQLiteStatement.finalizeAsync()`](./sqlite.md#finalizeasync) 的便捷封装。

返回：`Promise<T | null>`

### `getFirstSync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareSync()`](./sqlite.md#preparesyncsource)、[`SQLiteStatement.executeSync()`](./sqlite.md#executesyncparams)、[`SQLiteExecuteSyncResult.getFirstSync()`](./sqlite.md#getfirstsync) 和 [`SQLiteStatement.finalizeSync()`](./sqlite.md#finalizesync) 的便捷封装。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`T | null`

### `interruptSync()`

支持的平台：Android、iOS、macOS、tvOS。

中断此连接上正在运行的异步操作。该函数立即返回；请等待这些操作完成以观察它们的错误，然后再关闭或复用该连接。

影响该连接上所有正在运行的语句，包括共享的缓存句柄。中断写操作会回滚其整个显式事务。空闲时调用没有效果；即将完成的操作仍可能成功完成。

如果关闭已在进行中会抛错。请在调用 `closeAsync()` 或 `closeSync()` 之前中断并等待未完成的操作。关闭不会自动取消操作。对于 `withExclusiveTransactionAsync()`，请在回调的 `txn` 连接上调用它。

返回：`void`

> **See：** [https://www.sqlite.org/c3ref/interrupt.html](https://www.sqlite.org/c3ref/interrupt.html)

### `isInTransactionAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步调用，返回数据库当前是否处于事务中。

返回：`Promise<boolean>`

### `isInTransactionSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步调用，返回数据库当前是否处于事务中。

返回：`boolean`

### `loadExtensionAsync(libPath, entryPoint)`

支持的平台：Android、iOS、macOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `libPath` | `string` | 扩展库文件的路径。 |
| `entryPoint`(optional) | `string` | 扩展的入口点。如果未提供，则由 [`sqlite3_load_extension`](https://www.sqlite.org/c3ref/load_extension.html) 推断默认入口点。 |

  

加载 SQLite 扩展。

返回：`Promise<void>`

示例

```ts
// Load `sqlite-vec` from `bundledExtensions`. You need to enable `withSQLiteVecExtension` to include `sqlite-vec`.
const extension = SQLite.bundledExtensions['sqlite-vec'];
await db.loadExtensionAsync(extension.libPath, extension.entryPoint);

// You can also load a custom extension.
await db.loadExtensionAsync('/path/to/extension');
```

### `loadExtensionSync(libPath, entryPoint)`

支持的平台：Android、iOS、macOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `libPath` | `string` | 扩展库文件的路径。 |
| `entryPoint`(optional) | `string` | 扩展的入口点。如果未提供，则由 [`sqlite3_load_extension`](https://www.sqlite.org/c3ref/load_extension.html) 推断默认入口点。 |

  

加载 SQLite 扩展。

返回：`void`

示例

```ts
// Load `sqlite-vec` from `bundledExtensions`. You need to enable `withSQLiteVecExtension` to include `sqlite-vec`.
const extension = SQLite.bundledExtensions['sqlite-vec'];
db.loadExtensionSync(extension.libPath, extension.entryPoint);

// You can also load a custom extension.
db.loadExtensionSync('/path/to/extension');
```

### `prepareAsync(source)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |

  

创建一个[预处理 SQLite 语句](https://www.sqlite.org/c3ref/prepare.html)。

返回：`Promise<SQLiteStatement>`

### `prepareSync(source)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |

  

创建一个[预处理 SQLite 语句](https://www.sqlite.org/c3ref/prepare.html)。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteStatement`

### `runAsync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareAsync()`](./sqlite.md#prepareasyncsource)、[`SQLiteStatement.executeAsync()`](./sqlite.md#executeasyncparams) 和 [`SQLiteStatement.finalizeAsync()`](./sqlite.md#finalizeasync) 的便捷封装。

返回：`Promise<SQLiteRunResult>`

### `runSync(source, params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `source` | `string` | 包含 SQL 查询的字符串。 |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

对 [`SQLiteDatabase.prepareSync()`](./sqlite.md#preparesyncsource)、[`SQLiteStatement.executeSync()`](./sqlite.md#executesyncparams) 和 [`SQLiteStatement.finalizeSync()`](./sqlite.md#finalizesync) 的便捷封装。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteRunResult`

### `serializeAsync(databaseName)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName`(optional) | `string` | 当前已附加数据库的名称。默认值为 `main`，即默认数据库名。Default: `'main'` |

  

[把数据库序列化](https://sqlite.org/c3ref/serialize.html)为 `Uint8Array`。

返回：`Promise<Uint8Array<ArrayBufferLike>>`

### `serializeSync(databaseName)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName`(optional) | `string` | 当前已附加数据库的名称。默认值为 `main`，即默认数据库名。Default: `'main'` |

  

[把数据库序列化](https://sqlite.org/c3ref/serialize.html)为 `Uint8Array`。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`Uint8Array`

### `sql(strings, ...values)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `strings` | [TemplateStringsArray](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TemplateStringsArray) |
| `...values` | `unknown[]` |

  

使用标签模板字面量（Bun 风格 API）执行 SQL 查询。查询会自动通过预处理语句防止 SQL 注入。

查询结果可以直接 await，默认返回对象数组。使用 `.values()`、`.first()` 或 `.each()` 获得不同的结果格式。

返回：`SQLiteTaggedQuery<T>`

示例

```ts
// Direct await - returns array of objects
const users = await sql<User>`SELECT * FROM users WHERE age > ${21}`;

// Get first row only
const user = await sql<User>`SELECT * FROM users WHERE id = ${userId}`.first();

// Get values as arrays
const rows = await sql`SELECT name, age FROM users`.values();
// Returns: [["Alice", 30], ["Bob", 25]]

// INSERT/UPDATE/DELETE - returns SQLiteRunResult
const result = await sql`INSERT INTO users (name, age) VALUES (${name}, ${age})` as SQLiteRunResult;
console.log('Inserted row:', result.lastInsertRowId);

// Iteration
for await (const user of db<User>`SELECT * FROM users`.each()) {
  console.log(user.name);
}

// Synchronous API
const users = sql<User>`SELECT * FROM users WHERE age > ${21}`.allSync();
const user = sql<User>`SELECT * FROM users WHERE id = ${userId}`.firstSync();
```

### `withExclusiveTransactionAsync(task)`

支持的平台：Android、iOS、macOS、tvOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `task` | (txn: Transaction) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 在事务内执行的异步函数。事务内的任何查询都必须在 `txn` 对象上执行。`txn` 对象具有与 [`SQLiteDatabase`](./sqlite.md#sqlitedatabase) 对象相同的接口。你可以像使用 [`SQLiteDatabase`](./sqlite.md#sqlitedatabase) 对象那样使用 `txn`。 |

  

执行一个事务，并根据 `task` 的结果自动提交/回滚。

该事务可能是排他的。只要该事务被转换为写事务，其他异步写查询就会以 `database is locked` 错误中止。

> **Note：** 该函数在 web 上不受支持。

返回：`Promise<void>`

示例

```ts
db.withExclusiveTransactionAsync(async (txn) => {
  await txn.execAsync('UPDATE test SET name = "aaa"');
});
```

### `withTransactionAsync(task)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `task` | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | 在事务内执行的异步函数。 |

  

执行一个事务，并根据 `task` 的结果自动提交/回滚。

> **Note：** 该事务不是排他的，可能被其他异步查询打断。

返回：`Promise<void>`

示例

```ts
db.withTransactionAsync(async () => {
  await db.execAsync('UPDATE test SET name = "aaa"');

  //
  // We cannot control the order of async/await order, so order of execution is not guaranteed.
  // The following UPDATE query out of transaction may be executed here and break the expectation.
  //

  const result = await db.getFirstAsync<{ name: string }>('SELECT name FROM Users');
  expect(result?.name).toBe('aaa');
});
db.execAsync('UPDATE test SET name = "bbb"');
```

如果你担心执行顺序，请改用 `withExclusiveTransactionAsync`。

### `withTransactionSync(task)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `task` | `() => void` | 在事务内执行的异步函数。 |

  

执行一个事务，并根据 `task` 的结果自动提交/回滚。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

### `SQLiteSession`

支持的平台：Android、iOS、macOS、tvOS、Web。

表示 SQLite session 扩展实例的类。

> **See：** [Session Extension](https://www.sqlite.org/sessionintro.html)

SQLiteSession 方法

### `applyChangesetAsync(changeset)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `changeset` | [Changeset](./sqlite.md#changeset) | 要应用的 changeset。 |

  

异步应用 changeset。

返回：`Promise<void>`

> **See：** [`sqlite3changeset_apply`](https://www.sqlite.org/session/sqlite3changeset_apply.html)

### `applyChangesetSync(changeset)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `changeset` | [Changeset](./sqlite.md#changeset) | 要应用的 changeset。 |

  

同步应用 changeset。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

> **See：** [`sqlite3changeset_apply`](https://www.sqlite.org/session/sqlite3changeset_apply.html)

### `attachAsync(table)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `table` | `string \| null` | 要附加的表。如果为 `null`，则附加所有表。 |

  

异步向 session 附加一个表。

返回：`Promise<void>`

> **See：** [`sqlite3session_attach`](https://www.sqlite.org/session/sqlite3session_attach.html)

### `attachSync(table)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `table` | `string \| null` | 要附加的表。 |

  

同步向 session 附加一个表。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

> **See：** [`sqlite3session_attach`](https://www.sqlite.org/session/sqlite3session_attach.html)

### `closeAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步关闭 session。

返回：`Promise<void>`

> **See：** [`sqlite3session_delete`](https://www.sqlite.org/session/sqlite3session_delete.html)

### `closeSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步关闭 session。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

> **See：** [`sqlite3session_delete`](https://www.sqlite.org/session/sqlite3session_delete.html)

### `createChangesetAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步创建 changeset。

返回：`Promise<Changeset>`

> **See：** [`sqlite3session_changeset`](https://www.sqlite.org/session/sqlite3session_changeset.html)

### `createChangesetSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步创建 changeset。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`Changeset`

> **See：** [`sqlite3session_changeset`](https://www.sqlite.org/session/sqlite3session_changeset.html)

### `createInvertedChangesetAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步创建反转的 changeset。这是 [`createChangesetAsync()`](./sqlite.md#createchangesetasync) + [`invertChangesetAsync()`](./sqlite.md#invertchangesetasyncchangeset) 的简写。

返回：`Promise<Changeset>`

### `createInvertedChangesetSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步创建反转的 changeset。这是 [`createChangesetSync()`](./sqlite.md#createchangesetsync) + [`invertChangesetSync()`](./sqlite.md#invertchangesetsyncchangeset) 的简写。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`Changeset`

### `enableAsync(enabled)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `enabled` | `boolean` | 启用还是禁用 session。 |

  

异步启用或禁用 session。

返回：`Promise<void>`

> **See：** [`sqlite3session_enable`](https://www.sqlite.org/session/sqlite3session_enable.html)

### `enableSync(enabled)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `enabled` | `boolean` | 启用还是禁用 session。 |

  

同步启用或禁用 session。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

> **See：** [`sqlite3session_enable`](https://www.sqlite.org/session/sqlite3session_enable.html)

### `invertChangesetAsync(changeset)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `changeset` | [Changeset](./sqlite.md#changeset) | 要反转的 changeset。 |

  

异步反转 changeset。

返回：`Promise<Changeset>`

> **See：** [`sqlite3changeset_invert`](https://www.sqlite.org/session/sqlite3changeset_invert.html)

### `invertChangesetSync(changeset)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `changeset` | [Changeset](./sqlite.md#changeset) | 要反转的 changeset。 |

  

同步反转 changeset。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`Changeset`

> **See：** [`sqlite3changeset_invert`](https://www.sqlite.org/session/sqlite3changeset_invert.html)

### `SQLiteStatement`

支持的平台：Android、iOS、macOS、tvOS、Web。

由 [`SQLiteDatabase.prepareAsync()`](./sqlite.md#prepareasyncsource) 或 [`SQLiteDatabase.prepareSync()`](./sqlite.md#preparesyncsource) 返回的一条预处理语句，可以绑定参数并执行。

SQLiteStatement 方法

### `executeAsync(params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

运行预处理语句并返回 [`SQLiteExecuteAsyncResult`](./sqlite.md#sqliteexecuteasyncresult) 实例。

返回：`Promise<SQLiteExecuteAsyncResult<T>>`

### `executeSync(params)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `params` | [SQLiteBindParams](./sqlite.md#sqlitebindparams) | 要绑定到预处理语句的参数。你可以用数组、对象或可变参数的形式传值。关于绑定值的更多信息，请参阅 [`SQLiteBindValue`](./sqlite.md#sqlitebindvalue)。 |

  

运行预处理语句并返回 [`SQLiteExecuteSyncResult`](./sqlite.md#sqliteexecutesyncresult) 实例。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteExecuteSyncResult<T>`

### `finalizeAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

finalize 预处理语句。底层会调用 [`sqlite3_finalize()`](https://www.sqlite.org/c3ref/finalize.html) C 函数。

尝试访问已 finalize 的语句会导致错误。

> **Note：** 虽然 `expo-sqlite` 在关闭数据库时会自动 finalize 所有孤立的预处理语句，但最佳实践是在预处理语句不再需要时立即手动 finalize。这有助于防止资源泄漏。可以使用 `try...finally` 语句确保即使发生错误预处理语句也会被 finalize。

返回：`Promise<void>`

### `finalizeSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

finalize 预处理语句。底层会调用 [`sqlite3_finalize()`](https://www.sqlite.org/c3ref/finalize.html) C 函数。

尝试访问已 finalize 的语句会导致错误。

> **Note：** 虽然 `expo-sqlite` 在关闭数据库时会自动 finalize 所有孤立的预处理语句，但最佳实践是在预处理语句不再需要时立即手动 finalize。这有助于防止资源泄漏。可以使用 `try...finally` 语句确保即使发生错误预处理语句也会被 finalize。

返回：`void`

### `getColumnNamesAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取预处理语句的列名。

返回：`Promise<string[]>`

### `getColumnNamesSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取预处理语句的列名。

返回：`string[]`

### `SQLiteStorage`

支持的平台：Android、iOS、macOS、tvOS、Web。

由 SQLite 支撑的键值存储。该类在其构造函数中接受 `databaseName` 参数，即用于该存储的数据库文件名。

SQLiteStorage 方法

### `clear()`

支持的平台：Android、iOS、macOS、tvOS、Web。

[`clearAsync()`](./sqlite.md#clearasync) 方法的别名。

返回：`Promise<void>`

### `clearAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步清除存储中的所有键值对。

返回：`Promise<boolean>`

### `clearSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步清除存储中的所有键值对。

返回：`boolean`

### `close()`

支持的平台：Android、iOS、macOS、tvOS、Web。

[`closeAsync()`](./sqlite.md#closeasync-1) 方法的别名。

返回：`Promise<void>`

### `closeAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步关闭数据库连接。

返回：`Promise<void>`

### `closeSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步关闭数据库连接。

返回：`void`

### `getAllKeys()`

支持的平台：Android、iOS、macOS、tvOS、Web。

[`getAllKeysAsync()`](./sqlite.md#getallkeysasync) 方法的别名。

返回：`Promise<string[]>`

### `getAllKeysAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步获取存储中保存的所有键。

返回：`Promise<string[]>`

### `getAllKeysSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步获取存储中保存的所有键。

返回：`string[]`

### `getItem(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

[`getItemAsync()`](./sqlite.md#getitemasynckey) 方法的别名。

返回：`Promise<string | null>`

### `getItemAsync(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

异步获取与给定键关联的值。

返回：`Promise<string | null>`

### `getItemSync(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

同步获取与给定键关联的值。

返回：`string | null`

### `getKeyByIndexAsync(index)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `index` | `number` |

  

异步获取给定索引处的键。

返回：`Promise<string | null>`

### `getKeyByIndexSync(index)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `index` | `number` |

  

同步获取给定索引处的键。

返回：`string | null`

### `getLengthAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

异步获取存储中保存的键值对数量。

返回：`Promise<number>`

### `getLengthSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步获取存储中保存的键值对数量。

返回：`number`

### `mergeItem(key, value)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |
| `value` | `string` |

  

异步把给定值与给定键的现有值合并。如果现有值是 JSON 对象，则执行深度合并。

返回：`Promise<void>`

### `multiGet(keys)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `keys` | `string[]` |

  

异步获取与给定键关联的值。

返回：`Promise<undefined>`

### `multiMerge(keyValuePairs)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `keyValuePairs` | `undefined` |

  

异步合并多个键值对。如果现有值是 JSON 对象，则执行深度合并。

返回：`Promise<void>`

### `multiRemove(keys)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `keys` | `string[]` |

  

异步移除与给定键关联的值。

返回：`Promise<void>`

### `multiSet(keyValuePairs)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `keyValuePairs` | `undefined` |

  

异步设置多个键值对。

返回：`Promise<void>`

### `removeItem(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

[`removeItemAsync()`](./sqlite.md#removeitemasynckey) 方法的别名。

返回：`Promise<void>`

### `removeItemAsync(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

异步移除与给定键关联的值。

返回：`Promise<boolean>`

### `removeItemSync(key)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |

  

同步移除与给定键关联的值。

返回：`boolean`

### `setItem(key, value)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |
| `value` | string \| [SQLiteStorageSetItemUpdateFunction](./sqlite.md#sqlitestoragesetitemupdatefunctionprevvalue) |

  

[`setItemAsync()`](./sqlite.md#setitemasynckey-value) 方法的别名。

返回：`Promise<void>`

### `setItemAsync(key, value)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |
| `value` | string \| [SQLiteStorageSetItemUpdateFunction](./sqlite.md#sqlitestoragesetitemupdatefunctionprevvalue) |

  

异步为给定键设置值。如果提供了函数，它会基于之前的值计算出新值。

返回：`Promise<void>`

### `setItemSync(key, value)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `key` | `string` |
| `value` | string \| [SQLiteStorageSetItemUpdateFunction](./sqlite.md#sqlitestoragesetitemupdatefunctionprevvalue) |

  

同步为给定键设置值。如果提供了函数，它会基于之前的值计算出新值。

返回：`void`

### `SQLiteTaggedQuery`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：Class implements [PromiseLike](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<SQLiteTaggedQueryResult<T\>\>

带标签模板字面量 API 的 SQL 查询，可以直接 await（默认返回对象数组），或用 .values()、.first() 方法进行转换。

该 API 的灵感来自 Bun 的 SQL 接口：

示例

```ts
// Default: returns array of objects
const users = await sql`SELECT * FROM users WHERE age > ${21}`;

// Get values as arrays
const values = await sql`SELECT name, age FROM users`.values();
// Returns: [["Alice", 30], ["Bob", 25]]

// Get first row only
const user = await sql`SELECT * FROM users WHERE id = ${1}`.first();

// With type parameter
const users = await sql<User>`SELECT * FROM users`;

// Mutable queries return SQLiteRunResult
const result = await sql`INSERT INTO users (name) VALUES (${"Alice"})` as SQLiteRunResult;
console.log(result.lastInsertRowId, result.changes);

// Synchronous API
const users = sql<User>`SELECT * FROM users WHERE age > ${21}`.allSync();
const user = sql<User>`SELECT * FROM users WHERE id = ${userId}`.firstSync();
```

SQLiteTaggedQuery 方法

### `allSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步执行查询，根据查询类型返回行或元数据。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteTaggedQueryResult<T>`

### `each()`

支持的平台：Android、iOS、macOS、tvOS、Web。

执行查询并返回遍历各行的异步迭代器。

返回：`AsyncIterableIterator<T>`

示例

```ts
for await (const user of sql`SELECT * FROM users`.each()) {
  console.log(user.name);
}
```

### `eachSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步执行查询并返回迭代器。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`IterableIterator<T>`

### `first()`

支持的平台：Android、iOS、macOS、tvOS、Web。

执行查询，只返回第一行。如果没有匹配的行则返回 null。

返回：`Promise<T | null>`

示例

```ts
const user = await sql`SELECT * FROM users WHERE id = ${1}`.first();
```

### `firstSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步执行查询并返回第一行。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`T | null`

### `values()`

支持的平台：Android、iOS、macOS、tvOS、Web。

执行查询并以值的数组（Bun 风格）返回各行。每一行是一个数组，其中的值按列顺序排列。

返回：`Promise<any[][]>`

示例

```ts
const rows = await sql`SELECT name, age FROM users`.values();
// Returns: [["Alice", 30], ["Bob", 25]]
```

### `valuesSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

同步执行查询并以值的数组返回各行。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`any[][]`

## Props

### `assetSource`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：[SQLiteProviderAssetSource](./sqlite.md#sqliteproviderassetsource)

从指定的 asset 模块导入打包的数据库文件。

示例

```ts
assetSource={{ assetId: require('./assets/db.db') }}
```

### `children`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[ReactNode](https://reactnative.dev/docs/react-node)

要渲染的子元素。

### `databaseName`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：`string`

要打开的数据库文件名。

### `directory`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：`string`　•　默认值：`defaultDatabaseDirectory`

数据库文件所在的目录。

### `onError`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：(error: [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)) => void　•　默认值：`rethrow the error`

处理来自 SQLiteProvider 的错误。

### `onInit`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：(db: [SQLiteDatabase](./sqlite.md#sqlitedatabase)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\>

在渲染子元素之前运行的自定义初始化处理函数。可以用它来执行数据库迁移或其他设置任务。

### `options`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：[SQLiteOpenOptions](./sqlite.md#sqliteopenoptions)

打开选项。

### `useSuspense`

支持的平台：Android、iOS、macOS、tvOS、Web。

可选　•　类型：`boolean`　•　默认值：`false`

启用 [`React.Suspense`](https://react.dev/reference/react/Suspense) 集成。

示例

```tsx
export default function App() {
  return (
    <Suspense fallback={<Text>Loading...</Text>}>
      <SQLiteProvider databaseName="test.db" useSuspense={true}>
        <Main />
      </SQLiteProvider>
    </Suspense>
  );
}
```

## 方法

### `SQLite.backupDatabaseAsync(options)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | { destDatabase: [SQLiteDatabase](./sqlite.md#sqlitedatabase), destDatabaseName: string, sourceDatabase: [SQLiteDatabase](./sqlite.md#sqlitedatabase), sourceDatabaseName: string } | 备份选项 |

  

把数据库备份到另一个数据库。

返回：`Promise<void>`

> **See：** [https://www.sqlite.org/c3ref/backup_finish.html](https://www.sqlite.org/c3ref/backup_finish.html)

### `SQLite.backupDatabaseSync(options)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options` | { destDatabase: [SQLiteDatabase](./sqlite.md#sqlitedatabase), destDatabaseName: string, sourceDatabase: [SQLiteDatabase](./sqlite.md#sqlitedatabase), sourceDatabaseName: string } | 备份选项 |

  

把数据库备份到另一个数据库。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

> **See：** [https://www.sqlite.org/c3ref/backup_finish.html](https://www.sqlite.org/c3ref/backup_finish.html)

### `SQLite.configureWeb(options)`

支持的平台：Web。

| Parameter | Type |
| --- | --- |
| `options` | [SQLiteWebOptions](./sqlite.md#sqliteweboptions) |

  

配置 `expo-sqlite` 在 web 上的运行方式。每次调用都会替换上一次调用的选项。它对 Android、iOS 和服务器端渲染没有影响。

请在打开任何数据库之前调用它。如果在打开数据库后更改 `wasmURL`，它会抛错，因为 web worker 只会加载一次 SQLite。

返回：`void`

示例

```ts
SQLite.configureWeb({ wasmURL: require('./assets/wa-sqlite-fts.wasm') });
const db = await SQLite.openDatabaseAsync('app.db');
```

### `SQLite.deepEqual(a, b)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type |
| --- | --- |
| `a` | `undefined \| undefined` |
| `b` | `undefined \| undefined` |

  

深度比较两个对象是否相等。

返回：`boolean`

### `SQLite.deleteDatabaseAsync(databaseName, directory)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName` | `string` | 要删除的数据库文件名。 |
| `directory`(optional) | `string` | 数据库文件所在的目录。默认值为 `defaultDatabaseDirectory`。 |

  

删除数据库文件。

返回：`Promise<void>`

### `SQLite.deleteDatabaseSync(databaseName, directory)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName` | `string` | 要删除的数据库文件名。 |
| `directory`(optional) | `string` | 数据库文件所在的目录。默认值为 `defaultDatabaseDirectory`。 |

  

删除数据库文件。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`void`

### `SQLite.deserializeDatabaseAsync(serializedData, options)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `serializedData` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | 要反序列化的二进制数组，来源于 [`SQLiteDatabase.serializeAsync()`](./sqlite.md#serializeasyncdatabasename)。 |
| `options`(optional) | [SQLiteOpenOptions](./sqlite.md#sqliteopenoptions) | 打开选项。 |

  

给定 `Uint8Array` 数据并[反序列化为内存数据库](https://sqlite.org/c3ref/deserialize.html)。

返回：`Promise<SQLiteDatabase>`

### `SQLite.deserializeDatabaseSync(serializedData, options)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `serializedData` | [Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) | 要反序列化的二进制数组，来源于 [`SQLiteDatabase.serializeSync()`](./sqlite.md#serializesyncdatabasename) |
| `options`(optional) | [SQLiteOpenOptions](./sqlite.md#sqliteopenoptions) | 打开选项。 |

  

给定 `Uint8Array` 数据并[反序列化为内存数据库](https://sqlite.org/c3ref/deserialize.html)。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteDatabase`

### `SQLite.openDatabaseAsync(databaseName, options, directory)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName` | `string` | 要打开的数据库文件名。 |
| `options`(optional) | [SQLiteOpenOptions](./sqlite.md#sqliteopenoptions) | 打开选项。 |
| `directory`(optional) | `string` | 数据库文件所在的目录。默认值为 `defaultDatabaseDirectory`。该参数在 web 上不受支持。 |

  

打开一个数据库。

返回：`Promise<SQLiteDatabase>`

### `SQLite.openDatabaseSync(databaseName, options, directory)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `databaseName` | `string` | 要打开的数据库文件名。 |
| `options`(optional) | [SQLiteOpenOptions](./sqlite.md#sqliteopenoptions) | 打开选项。 |
| `directory`(optional) | `string` | 数据库文件所在的目录。默认值为 `defaultDatabaseDirectory`。该参数在 web 上不受支持。 |

  

打开一个数据库。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

返回：`SQLiteDatabase`

## 事件订阅

### `SQLite.addDatabaseChangeListener(listener)`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [DatabaseChangeEvent](./sqlite.md#databasechangeevent)) => void | 接收被修改数据的 `databaseName`、`databaseFilePath`、`tableName` 和 `rowId` 的函数。 |

  

添加数据库更改的监听器。

> 注意：要启用该功能，必须在打开数据库时[把 `enableChangeListener` 设为 `true`](./sqlite.md#sqliteopenoptions)。

返回：`EventSubscription`

一个 `Subscription` 对象，你可以在想取消订阅该监听器时对它调用 `remove()`。

## 接口

### `SQLiteExecuteAsyncResult`

支持的平台：Android、iOS、macOS、tvOS、Web。

继承：[AsyncIterableIterator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator)<T\>

由 [`SQLiteStatement.executeAsync()`](./sqlite.md#executeasyncparams) 返回的结果。

示例

该结果包含 [`lastInsertRowId`](https://www.sqlite.org/c3ref/last_insert_rowid.html) 和 [`changes`](https://www.sqlite.org/c3ref/changes.html) 属性。你可以从中获取写操作的信息。

```ts
const statement = await db.prepareAsync('INSERT INTO test (value) VALUES (?)');
try {
  const result = await statement.executeAsync(101);
  console.log('lastInsertRowId:', result.lastInsertRowId);
  console.log('changes:', result.changes);
} finally {
  await statement.finalizeAsync();
}
```

示例

该结果实现了 [`AsyncIterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/asyncIterator) 接口，因此可以在 `for await...of` 循环中使用。

```ts
const statement = await db.prepareAsync('SELECT value FROM test WHERE value > ?');
try {
  const result = await statement.executeAsync<{ value: number }>(100);
  for await (const row of result) {
    console.log('row value:', row.value);
  }
} finally {
  await statement.finalizeAsync();
}
```

示例

如果你的写操作也会返回结果行，可以把它们混合在一起使用。

```ts
const statement = await db.prepareAsync('INSERT INTO test (name, value) VALUES (?, ?) RETURNING name');
try {
  const result = await statement.executeAsync<{ name: string }>('John Doe', 101);
  console.log('lastInsertRowId:', result.lastInsertRowId);
  console.log('changes:', result.changes);
  for await (const row of result) {
    console.log('name:', row.name);
  }
} finally {
  await statement.finalizeAsync();
}
```

| Property | Type | Description |
| --- | --- | --- |
| changes | `number` | 受影响的行数。来自 [`sqlite3_changes()`](https://www.sqlite.org/c3ref/changes.html) 函数。 |
| lastInsertRowId | `number` | 最后插入的行 ID。来自 [`sqlite3_last_insert_rowid()`](https://www.sqlite.org/c3ref/last_insert_rowid.html) 函数。 |

SQLiteExecuteAsyncResult 方法

### `getAllAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取结果集的所有行。这要求 SQLite 游标处于初始状态。如果你已经从结果集中取过行，需要先调用 [`resetAsync()`](./sqlite.md#resetasync) 重置游标。否则会抛错。

返回：`Promise<T[]>`

### `getFirstAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取结果集的第一行。这要求 SQLite 游标处于初始状态。如果你已经从结果集中取过行，需要先调用 [`resetAsync()`](./sqlite.md#resetasync) 重置游标。否则会抛错。

返回：`Promise<T | null>`

### `resetAsync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

重置预处理语句游标。底层会调用 [`sqlite3_reset()`](https://www.sqlite.org/c3ref/reset.html) C 函数。

返回：`Promise<void>`

### `SQLiteExecuteSyncResult`

支持的平台：Android、iOS、macOS、tvOS、Web。

继承：[IterableIterator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator)<T\>

由 [`SQLiteStatement.executeSync()`](./sqlite.md#executesyncparams) 返回的结果。

> **Note：** 用该函数执行繁重任务可能阻塞 JavaScript 线程并影响性能。

示例

该结果包含 [`lastInsertRowId`](https://www.sqlite.org/c3ref/last_insert_rowid.html) 和 [`changes`](https://www.sqlite.org/c3ref/changes.html) 属性。你可以从中获取写操作的信息。

```ts
const statement = db.prepareSync('INSERT INTO test (value) VALUES (?)');
try {
  const result = statement.executeSync(101);
  console.log('lastInsertRowId:', result.lastInsertRowId);
  console.log('changes:', result.changes);
} finally {
  statement.finalizeSync();
}
```

示例

该结果实现了 [`Iterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator) 接口，因此可以在 `for...of` 循环中使用。

```ts
const statement = db.prepareSync('SELECT value FROM test WHERE value > ?');
try {
  const result = statement.executeSync<{ value: number }>(100);
  for (const row of result) {
    console.log('row value:', row.value);
  }
} finally {
  statement.finalizeSync();
}
```

示例

如果你的写操作也会返回结果行，可以把它们混合在一起使用。

```ts
const statement = db.prepareSync('INSERT INTO test (name, value) VALUES (?, ?) RETURNING name');
try {
  const result = statement.executeSync<{ name: string }>('John Doe', 101);
  console.log('lastInsertRowId:', result.lastInsertRowId);
  console.log('changes:', result.changes);
  for (const row of result) {
    console.log('name:', row.name);
  }
} finally {
  statement.finalizeSync();
}
```

| Property | Type | Description |
| --- | --- | --- |
| changes | `number` | 受影响的行数。来自 [`sqlite3_changes()`](https://www.sqlite.org/c3ref/changes.html) 函数。 |
| lastInsertRowId | `number` | 最后插入的行 ID。来自 [`sqlite3_last_insert_rowid()`](https://www.sqlite.org/c3ref/last_insert_rowid.html) 函数。 |

SQLiteExecuteSyncResult 方法

### `getAllSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取结果集的所有行。这要求 SQLite 游标处于初始状态。如果你已经从结果集中取过行，需要先调用 [`resetSync()`](./sqlite.md#resetsync) 重置游标。否则会抛错。

返回：`T[]`

### `getFirstSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

获取结果集的第一行。这要求 SQLite 游标处于初始状态。如果你已经从结果集中取过行，需要先调用 [`resetSync()`](./sqlite.md#resetsync) 重置游标。否则会抛错。

返回：`T | null`

### `resetSync()`

支持的平台：Android、iOS、macOS、tvOS、Web。

重置预处理语句游标。底层会调用 [`sqlite3_reset()`](https://www.sqlite.org/c3ref/reset.html) C 函数。

返回：`void`

### `SQLiteOpenOptions`

支持的平台：Android、iOS、macOS、tvOS、Web。

打开数据库的选项。

| Property | Type | Description |
| --- | --- | --- |
| enableChangeListener(optional) | `boolean` | 是否调用 [`sqlite3_update_hook()`](https://www.sqlite.org/c3ref/update_hook.html) 函数并启用 `onDatabaseChange` 事件。之后可以通过 [`addDatabaseChangeListener`](./sqlite.md#sqliteadddatabasechangelistenerlistener) 订阅更改事件。Default: `false` |
| useNewConnection(optional) | `boolean` | 即使缓存中已存在同名数据库的连接，是否也创建新连接。Default: `false` |

### `SQLiteProviderAssetSource`

支持的平台：Android、iOS、macOS、tvOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| assetId | `number` | `require()` 调用返回的 asset ID。 |
| forceOverwrite(optional) | `boolean` | 即使本地数据库文件已存在，也强制覆盖它。Default: `false` |

### `SQLiteRunResult`

支持的平台：Android、iOS、macOS、tvOS、Web。

由 [`SQLiteDatabase.runAsync`](./sqlite.md#runasyncsource-params) 或 [`SQLiteDatabase.runSync`](./sqlite.md#runsyncsource-params) 返回的结果。

| Property | Type | Description |
| --- | --- | --- |
| changes | `number` | 受影响的行数。来自 [`sqlite3_changes()`](https://www.sqlite.org/c3ref/changes.html) 函数。 |
| lastInsertRowId | `number` | 最后插入的行 ID。来自 [`sqlite3_last_insert_rowid()`](https://www.sqlite.org/c3ref/last_insert_rowid.html) 函数。 |

### `SQLiteWebOptions`

支持的平台：Web。

[`configureWeb()`](./sqlite.md#sqliteconfigureweboptions) 的选项。

| Property | Type | Description |
| --- | --- | --- |
| wasmURL(optional) | `string` | 自定义 wa-sqlite WebAssembly 构建的 URL，例如启用了 FTS 的构建。省略时，`expo-sqlite` 使用其自带的构建。该构建必须来自与你的 `expo-sqlite` 版本匹配的 [`expo/wa-sqlite`](https://github.com/expo/wa-sqlite) revision。其他 revision 的构建可能无法加载。 |

## 类型

### `Changeset`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[Uint8Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)

表示 changeset 的类型。

### `DatabaseChangeEvent`

支持的平台：Android、iOS、macOS、tvOS、Web。

[`addDatabaseChangeListener`](./sqlite.md#sqliteadddatabasechangelistenerlistener) 监听器的事件载荷

| Property | Type | Description |
| --- | --- | --- |
| databaseFilePath | `string` | 数据库的绝对文件路径。 |
| databaseName | `string` | 数据库名称。默认情况下该值为 `main`；如果你使用 `ATTACH DATABASE` 语句，则为其他数据库名。 |
| rowId | `number` | 被更改的行 ID。 |
| tableName | `string` | 表名。 |

### `SQLiteBindParams`

支持的平台：Android、iOS、macOS、tvOS、Web。

字面量类型：`Record`

可接受的值为：Record<string, [SQLiteBindValue](./sqlite.md#sqlitebindvalue)\>

### `SQLiteBindValue`

支持的平台：Android、iOS、macOS、tvOS、Web。

字面量类型：`union`

绑定参数到预处理语句。你可以按以下形式传递参数：

示例

用于未命名参数的单个数组。

```ts
const statement = await db.prepareAsync('SELECT * FROM test WHERE value = ? AND intValue = ?');
const result = await statement.executeAsync(['test1', 789]);
const firstRow = await result.getFirstAsync();
```

示例

用于未命名参数的可变参数。

```ts
const statement = await db.prepareAsync('SELECT * FROM test WHERE value = ? AND intValue = ?');
const result = await statement.executeAsync('test1', 789);
const firstRow = await result.getFirstAsync();
```

示例

用于[命名参数](https://www.sqlite.org/lang_expr.html)的单个对象

我们支持多种命名参数形式，例如 `:VVV`、`@VVV` 和 `$VVV`。推荐使用 `$VVV`，因为 JavaScript 允许在标识符中使用 `$` 而无需转义。

```ts
const statement = await db.prepareAsync('SELECT * FROM test WHERE value = $value AND intValue = $intValue');
const result = await statement.executeAsync({ $value: 'test1', $intValue: 789 });
const firstRow = await result.getFirstAsync();
```

可接受的值为：`string` | `number` | `null` | `boolean` | `SQLiteBindBlobValue`

### `SQLiteStorageSetItemUpdateFunction(prevValue)`

支持的平台：Android、iOS、macOS、tvOS、Web。

[`setItemAsync()`](./sqlite.md#setitemasynckey-value) 或 [`setItemSync()`](./sqlite.md#setitemsynckey-value) 方法的更新函数。它基于之前的值计算新值。该函数返回要为该键设置的新值。

| Parameter | Type | Description |
| --- | --- | --- |
| `prevValue` | `string \| null` | 与该键关联的之前的值；如果该键未设置，则为 `null`。 |

返回：

`string`

### `SQLiteVariadicBindParams`

支持的平台：Android、iOS、macOS、tvOS、Web。

类型：[SQLiteBindValue[]](https://docs.expo.dev/versions/latest/sdk/sqlite.md#sqlitebindvalue)
