---
source_url: https://reactnative.dev/docs/layout-props
source_hash: sha256:f8d108359c27bb55488a24ab630a2e40fa9c8df56244a7ca5fed5552d25dfca4
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 布局属性

:::info
关于这些属性的更详细示例可以在[使用 Flexbox 布局](./flexbox.md)页面找到。
:::

### 示例

下面的示例展示了不同属性如何影响或塑造 React Native 的布局。例如，你可以试着在改变 `flexWrap` 属性值的同时向 UI 中添加或移除方块。

#### JavaScript

```tsx
import {useState} from 'react';
import {Button, ScrollView, StyleSheet, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [flexDirection, setFlexDirection] = useState(0);
  const [justifyContent, setJustifyContent] = useState(0);
  const [alignItems, setAlignItems] = useState(0);
  const [direction, setDirection] = useState(0);
  const [wrap, setWrap] = useState(0);

  const [squares, setSquares] = useState([<Square />, <Square />, <Square />]);

  const hookedStyles = {
    flexDirection: flexDirections[flexDirection],
    justifyContent: justifyContents[justifyContent],
    alignItems: alignItemsArr[alignItems],
    direction: directions[direction],
    flexWrap: wraps[wrap],
  };

  const changeSetting = (value, options, setterFunction) => {
    if (value === options.length - 1) {
      setterFunction(0);
      return;
    }
    setterFunction(value + 1);
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={[styles.container, styles.playingSpace, hookedStyles]}>
          {squares.map(elem => elem)}
        </View>
        <ScrollView style={styles.layoutContainer}>
          <View style={styles.controlSpace}>
            <View style={styles.buttonView}>
              <Button
                title="Change Flex Direction"
                onPress={() =>
                  changeSetting(flexDirection, flexDirections, setFlexDirection)
                }
              />
              <Text style={styles.text}>{flexDirections[flexDirection]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Justify Content"
                onPress={() =>
                  changeSetting(
                    justifyContent,
                    justifyContents,
                    setJustifyContent,
                  )
                }
              />
              <Text style={styles.text}>{justifyContents[justifyContent]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Align Items"
                onPress={() =>
                  changeSetting(alignItems, alignItemsArr, setAlignItems)
                }
              />
              <Text style={styles.text}>{alignItemsArr[alignItems]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Direction"
                onPress={() =>
                  changeSetting(direction, directions, setDirection)
                }
              />
              <Text style={styles.text}>{directions[direction]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Flex Wrap"
                onPress={() => changeSetting(wrap, wraps, setWrap)}
              />
              <Text style={styles.text}>{wraps[wrap]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Add Square"
                onPress={() => setSquares([...squares, <Square />])}
              />
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Delete Square"
                onPress={() =>
                  setSquares(squares.filter((v, i) => i !== squares.length - 1))
                }
              />
            </View>
          </View>
        </ScrollView>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const flexDirections = ['row', 'row-reverse', 'column', 'column-reverse'];
const justifyContents = [
  'flex-start',
  'flex-end',
  'center',
  'space-between',
  'space-around',
  'space-evenly',
];
const alignItemsArr = [
  'flex-start',
  'flex-end',
  'center',
  'stretch',
  'baseline',
];
const wraps = ['nowrap', 'wrap', 'wrap-reverse'];
const directions = ['inherit', 'ltr', 'rtl'];

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  layoutContainer: {
    flex: 0.5,
  },
  playingSpace: {
    backgroundColor: 'white',
    borderColor: 'blue',
    borderWidth: 3,
    overflow: 'hidden',
  },
  controlSpace: {
    flexDirection: 'row',
    flexWrap: 'wrap',
  },
  buttonView: {
    width: '50%',
    padding: 10,
  },
  text: {
    textAlign: 'center',
  },
});

const Square = () => (
  <View
    style={{
      width: 50,
      height: 50,
      backgroundColor: randomHexColor(),
    }}
  />
);

const randomHexColor = () => {
  return '#000000'.replace(/0/g, () => {
    return Math.round(Math.random() * 14).toString(16);
  });
};

export default App;
```

#### TypeScript

```tsx
import {useState} from 'react';
import {
  Button,
  ScrollView,
  StyleSheet,
  Text,
  View,
  ViewStyle,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [flexDirection, setFlexDirection] = useState(0);
  const [justifyContent, setJustifyContent] = useState(0);
  const [alignItems, setAlignItems] = useState(0);
  const [direction, setDirection] = useState(0);
  const [wrap, setWrap] = useState(0);

  const [squares, setSquares] = useState([<Square />, <Square />, <Square />]);

  const hookedStyles = {
    flexDirection: flexDirections[flexDirection],
    justifyContent: justifyContents[justifyContent],
    alignItems: alignItemsArr[alignItems],
    direction: directions[direction],
    flexWrap: wraps[wrap],
  };

  const changeSetting = (
    value: number,
    options: any[],
    setterFunction: (index: number) => void,
  ) => {
    if (value === options.length - 1) {
      setterFunction(0);
      return;
    }
    setterFunction(value + 1);
  };

  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.container}>
        <View style={[styles.container, styles.playingSpace, hookedStyles]}>
          {squares.map(elem => elem)}
        </View>
        <ScrollView style={styles.layoutContainer}>
          <View style={styles.controlSpace}>
            <View style={styles.buttonView}>
              <Button
                title="Change Flex Direction"
                onPress={() =>
                  changeSetting(flexDirection, flexDirections, setFlexDirection)
                }
              />
              <Text style={styles.text}>{flexDirections[flexDirection]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Justify Content"
                onPress={() =>
                  changeSetting(
                    justifyContent,
                    justifyContents,
                    setJustifyContent,
                  )
                }
              />
              <Text style={styles.text}>{justifyContents[justifyContent]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Align Items"
                onPress={() =>
                  changeSetting(alignItems, alignItemsArr, setAlignItems)
                }
              />
              <Text style={styles.text}>{alignItemsArr[alignItems]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Direction"
                onPress={() =>
                  changeSetting(direction, directions, setDirection)
                }
              />
              <Text style={styles.text}>{directions[direction]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Change Flex Wrap"
                onPress={() => changeSetting(wrap, wraps, setWrap)}
              />
              <Text style={styles.text}>{wraps[wrap]}</Text>
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Add Square"
                onPress={() => setSquares([...squares, <Square />])}
              />
            </View>
            <View style={styles.buttonView}>
              <Button
                title="Delete Square"
                onPress={() =>
                  setSquares(squares.filter((v, i) => i !== squares.length - 1))
                }
              />
            </View>
          </View>
        </ScrollView>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const flexDirections: ViewStyle['flexDirection'][] = [
  'row',
  'row-reverse',
  'column',
  'column-reverse',
];
const justifyContents: ViewStyle['justifyContent'][] = [
  'flex-start',
  'flex-end',
  'center',
  'space-between',
  'space-around',
  'space-evenly',
];
const alignItemsArr: ViewStyle['alignItems'][] = [
  'flex-start',
  'flex-end',
  'center',
  'stretch',
  'baseline',
];
const wraps: ViewStyle['flexWrap'][] = ['nowrap', 'wrap', 'wrap-reverse'];
const directions: ViewStyle['direction'][] = ['inherit', 'ltr', 'rtl'];

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  layoutContainer: {
    flex: 0.5,
  },
  playingSpace: {
    backgroundColor: 'white',
    borderColor: 'blue',
    borderWidth: 3,
    overflow: 'hidden',
  },
  controlSpace: {
    flexDirection: 'row',
    flexWrap: 'wrap',
  },
  buttonView: {
    width: '50%',
    padding: 10,
  },
  text: {
    textAlign: 'center',
  },
});

const Square = () => (
  <View
    style={{
      width: 50,
      height: 50,
      backgroundColor: randomHexColor(),
    }}
  />
);

const randomHexColor = () => {
  return '#000000'.replace(/0/g, () => {
    return Math.round(Math.random() * 14).toString(16);
  });
};

export default App;
```

# 参考

## Props

### `alignContent`

`alignContent` 控制各行在交叉轴方向上的对齐方式，会覆盖父元素的 `alignContent`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/align-content)。

| 类型                                                                                                 | 是否必填 |
| ---------------------------------------------------------------------------------------------------- | -------- |
| enum('flex-start', 'flex-end', 'center', 'stretch', 'space-between', 'space-around', 'space-evenly') | 否       |

### `alignItems`

`alignItems` 在交叉轴方向上对齐子元素。例如，如果子元素是垂直流布的，`alignItems` 控制它们如何水平对齐。它的行为类似 CSS 中的 `align-items`（默认：stretch）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/align-items)。

| 类型                                                            | 是否必填 |
| --------------------------------------------------------------- | -------- |
| enum('flex-start', 'flex-end', 'center', 'stretch', 'baseline') | 否       |

### `alignSelf`

`alignSelf` 控制某个子元素在交叉轴方向上的对齐方式，会覆盖父元素的 `alignItems`。它的行为类似 CSS 中的 `align-self`（默认：auto）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/align-self)。

| 类型                                                                    | 是否必填 |
| ----------------------------------------------------------------------- | -------- |
| enum('auto', 'flex-start', 'flex-end', 'center', 'stretch', 'baseline') | 否       |

### `aspectRatio`

宽高比控制节点未定义维度的尺寸。

- 在设置了宽度/高度的节点上，宽高比控制未设置的那个维度的尺寸
- 在设置了 flex basis 的节点上，如果交叉轴方向的尺寸未设置，宽高比控制该节点在该轴上的尺寸
- 在带有 measure 函数的节点上，宽高比的效果如同 measure 函数测量的是 flex basis
- 在设置了 flex grow/shrink 的节点上，如果交叉轴方向的尺寸未设置，宽高比控制该节点在该轴上的尺寸
- 宽高比会把最小/最大尺寸考虑在内

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `borderBottomWidth`

`borderBottomWidth` 的行为类似 CSS 中的 `border-bottom-width`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderEndWidth`

当方向为 `ltr` 时，`borderEndWidth` 等价于 `borderRightWidth`。当方向为 `rtl` 时，`borderEndWidth` 等价于 `borderLeftWidth`。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderLeftWidth`

`borderLeftWidth` 的行为类似 CSS 中的 `border-left-width`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderRightWidth`

`borderRightWidth` 的行为类似 CSS 中的 `border-right-width`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderStartWidth`

当方向为 `ltr` 时，`borderStartWidth` 等价于 `borderLeftWidth`。当方向为 `rtl` 时，`borderStartWidth` 等价于 `borderRightWidth`。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderTopWidth`

`borderTopWidth` 的行为类似 CSS 中的 `border-top-width`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `borderWidth`

`borderWidth` 的行为类似 CSS 中的 `border-width`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/border-width)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `bottom`

`bottom` 是从该组件底边偏移的逻辑像素数。

它的行为类似 CSS 中的 `bottom`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

关于 `bottom` 如何影响布局，更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/bottom)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `boxSizing`

`boxSizing` 定义元素的各种尺寸属性（`width`、`height`、`minWidth`、`minHeight` 等）如何计算。如果 `boxSizing` 为 `border-box`，这些尺寸应用于元素的边框盒。如果为 `content-box`，它们应用于元素的内容盒。默认值是 `border-box`。如果你想进一步了解这个 prop 的工作方式，[Web 文档](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing)是很好的信息来源。

| 类型                              | 是否必填 |
| --------------------------------- | -------- |
| enum('border-box', 'content-box') | 否       |

### `columnGap`

`columnGap` 的行为类似 CSS 中的 `column-gap`。它接受数字（以点为单位）或百分比字符串（例如 `'10%'`）。百分比值在[新架构](architecture/landing-page.md)上受支持。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/column-gap)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `direction`

`direction` 指定用户界面的方向流向。默认是 `inherit`，但根节点会根据当前区域设置取值。

更多细节见 [MDN CSS 参考](https://www.yogalayout.dev/docs/styling/layout-direction)。

| 类型                          | 是否必填 |
| ----------------------------- | -------- |
| enum('inherit', 'ltr', 'rtl') | 否       |

### `display`

`display` 设置该组件的显示类型。

它的行为类似 CSS 中的 `display`，但只支持 'flex'、'none' 和 'contents' 三个值。默认是 `flex`。

| 类型                             | 是否必填 |
| -------------------------------- | -------- |
| enum('none', 'flex', 'contents') | 否       |

### `end`

当方向为 `ltr` 时，`end` 等价于 `right`。当方向为 `rtl` 时，`end` 等价于 `left`。

该样式优先级高于 `left` 和 `right` 样式。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `flex`

在 React Native 中，`flex` 的工作方式与 CSS 中不同。`flex` 是一个数字而不是字符串，并且它遵循 [Yoga](https://github.com/react/yoga) 布局引擎的规则。

当 `flex` 为正数时，它使组件变得可伸缩，其尺寸会与它的 flex 值成比例。所以 `flex` 设为 `2` 的组件所占空间是 `flex` 设为 1 的组件的两倍。`flex: <正数>` 等价于 `flexGrow: <正数>, flexShrink: 1, flexBasis: 0`。

当 `flex` 为 `0` 时，组件按 `width` 和 `height` 定尺寸，是不可伸缩的。

当 `flex` 为 `-1` 时，组件通常按 `width` 和 `height` 定尺寸。但如果空间不够，组件会收缩到它的 `minWidth` 和 `minHeight`。

`flexGrow`、`flexShrink` 和 `flexBasis` 的行为与 CSS 中相同。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `flexBasis`

`flexBasis` 是一种与轴无关的方式，用于提供某个项在主轴上的默认尺寸。设置子元素的 `flexBasis` 类似于：如果其父元素是 `flexDirection: row` 的容器，则设置该子元素的 `width`；如果其父元素是 `flexDirection: column` 的容器，则设置该子元素的 `height`。项的 `flexBasis` 就是该项的默认尺寸，即在进行任何 `flexGrow` 和 `flexShrink` 计算之前的项尺寸。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `flexDirection`

`flexDirection` 控制容器子元素的排列方向。`row` 是从左到右，`column` 是从上到下，另外两个你大概能猜到。它的行为类似 CSS 中的 `flex-direction`，只是默认值是 `column`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/flex-direction)。

| 类型                                                   | 是否必填 |
| ------------------------------------------------------ | -------- |
| enum('row', 'row-reverse', 'column', 'column-reverse') | 否       |

### `flexGrow`

`flexGrow` 描述容器内的空间应如何在主轴上分配给它的子元素。布局完子元素后，容器会按照各子元素指定的 flex grow 值分配任何剩余空间。

`flexGrow` 接受任何 >= 0 的浮点值，默认值为 0。容器会按子元素 `flexGrow` 值的权重把任何剩余空间分配给它们。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `flexShrink`

[`flexShrink`](./layout-props.md#flexshrink) 描述当子元素的总尺寸在主轴上超出容器尺寸时，如何沿主轴收缩子元素。`flexShrink` 与 `flexGrow` 非常相似，如果把任何溢出尺寸视为负的剩余空间，可以用同样的方式理解它。这两个属性配合良好，可以让子元素按需要增大和收缩。

`flexShrink` 接受任何 >= 0 的浮点值，默认值为 0。容器会按子元素 `flexShrink` 值的权重收缩它们。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |

### `flexWrap`

`flexWrap` 控制子元素到达 flex 容器末尾后是否可以换行。它的行为类似 CSS 中的 `flex-wrap`（默认：nowrap）。

注意它与 `alignItems: stretch`（默认值）一起使用时不再生效，所以你可能想改用 `alignItems: flex-start`（破坏性变更详情：https://github.com/react/react-native/releases/tag/v0.28.0）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/flex-wrap)。

| 类型                                   | 是否必填 |
| -------------------------------------- | -------- |
| enum('wrap', 'nowrap', 'wrap-reverse') | 否       |

### `gap`

`gap` 的行为类似 CSS 中的 `gap`。它是 `rowGap` 和 `columnGap` 的简写。它接受数字（以点为单位）或百分比字符串（例如 `'10%'`）。百分比值在[新架构](architecture/landing-page.md)上受支持。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/gap)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `height`

`height` 设置该组件的高度。

它的行为类似 CSS 中的 `height`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/height)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `inset`

:::note
`inset` 仅在[新架构](architecture/landing-page.md)上可用
:::

设置 `inset` 的效果等同于分别设置 `top`、`bottom`、`right` 和 `left` 四个 prop。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/inset)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetBlock`

:::note
`insetBlock` 仅在[新架构](architecture/landing-page.md)上可用
:::

等价于 [`top`](./layout-props.md#top) 和 [`bottom`](./layout-props.md#bottom)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetBlockEnd`

:::note
`insetBlockEnd` 仅在[新架构](architecture/landing-page.md)上可用
:::

等价于 [`bottom`](./layout-props.md#bottom)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetBlockStart`

:::note
`insetBlockStart` 仅在[新架构](architecture/landing-page.md)上可用
:::

等价于 [`top`](./layout-props.md#top)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetInline`

:::note
`insetInline` 仅在[新架构](architecture/landing-page.md)上可用
:::

等价于 [`right`](./layout-props.md#right) 和 [`left`](./layout-props.md#left)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetInlineEnd`

:::note
`insetInlineEnd` 仅在[新架构](architecture/landing-page.md)上可用
:::

当方向为 `ltr` 时，`insetInlineEnd` 等价于 [`right`](./layout-props.md#right)。当方向为 `rtl` 时，`insetInlineEnd` 等价于 [`left`](./layout-props.md#left)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `insetInlineStart`

:::note
`insetInlineStart` 仅在[新架构](architecture/landing-page.md)上可用
:::

当方向为 `ltr` 时，`insetInlineStart` 等价于 [`left`](./layout-props.md#left)。当方向为 `rtl` 时，`insetInlineStart` 等价于 [`right`](./layout-props.md#right)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `isolation`

:::note
`isolation` 仅在[新架构](architecture/landing-page.md)上可用
:::

`isolation` 让你可以形成[层叠上下文](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_positioned_layout/Stacking_context)。

有两个取值：

- `auto`（默认）：什么也不做。
- `isolate`：形成层叠上下文。

| 类型                    | 是否必填 |
| ----------------------- | -------- |
| enum('auto', 'isolate') | 否       |

### `justifyContent`

`justifyContent` 在主方向上对齐子元素。例如，如果子元素是垂直流布的，`justifyContent` 控制它们如何垂直对齐。它的行为类似 CSS 中的 `justify-content`（默认：flex-start）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content)。

| 类型                                                                                      | 是否必填 |
| ----------------------------------------------------------------------------------------- | -------- |
| enum('flex-start', 'flex-end', 'center', 'space-between', 'space-around', 'space-evenly') | 否       |

### `left`

`left` 是从该组件左边偏移的逻辑像素数。

它的行为类似 CSS 中的 `left`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

关于 `left` 如何影响布局，更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/left)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `margin`

设置 `margin` 的效果等同于分别设置 `marginTop`、`marginLeft`、`marginBottom` 和 `marginRight`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/margin)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginBottom`

`marginBottom` 的行为类似 CSS 中的 `margin-bottom`。更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-bottom)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginBlock`

等价于 [`marginVertical`](./layout-props.md#marginvertical)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-block)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginBlockEnd`

等价于 [`marginBottom`](./layout-props.md#marginbottom)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-block-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginBlockStart`

等价于 [`marginTop`](./layout-props.md#margintop)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-block-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginEnd`

当方向为 `ltr` 时，`marginEnd` 等价于 `marginRight`。当方向为 `rtl` 时，`marginEnd` 等价于 `marginLeft`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginHorizontal`

设置 `marginHorizontal` 的效果等同于同时设置 `marginLeft` 和 `marginRight`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginInline`

等价于 [`marginHorizontal`](./layout-props.md#marginhorizontal)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-inline)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginInlineEnd`

当方向为 `ltr` 时，`marginInlineEnd` 等价于 [`marginEnd`](./layout-props.md#marginend)（即 `marginRight`）。当方向为 `rtl` 时，`marginInlineEnd` 等价于 [`marginEnd`](./layout-props.md#marginend)（即 `marginLeft`）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-inline-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginInlineStart`

当方向为 `ltr` 时，`marginInlineStart` 等价于 [`marginStart`](./layout-props.md#marginstart)（即 `marginLeft`）。当方向为 `rtl` 时，`marginInlineStart` 等价于 [`marginStart`](./layout-props.md#marginstart)（即 `marginRight`）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-inline-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginLeft`

`marginLeft` 的行为类似 CSS 中的 `margin-left`。更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-left)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginRight`

`marginRight` 的行为类似 CSS 中的 `margin-right`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-right)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginStart`

当方向为 `ltr` 时，`marginStart` 等价于 `marginLeft`。当方向为 `rtl` 时，`marginStart` 等价于 `marginRight`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginTop`

`marginTop` 的行为类似 CSS 中的 `margin-top`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-top)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `marginVertical`

设置 `marginVertical` 的效果等同于同时设置 `marginTop` 和 `marginBottom`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `maxHeight`

`maxHeight` 是该组件的最大高度，单位为逻辑像素。

它的行为类似 CSS 中的 `max-height`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/max-height)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `maxWidth`

`maxWidth` 是该组件的最大宽度，单位为逻辑像素。

它的行为类似 CSS 中的 `max-width`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/max-width)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `minHeight`

`minHeight` 是该组件的最小高度，单位为逻辑像素。

它的行为类似 CSS 中的 `min-height`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/min-height)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `minWidth`

`minWidth` 是该组件的最小宽度，单位为逻辑像素。

它的行为类似 CSS 中的 `min-width`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/min-width)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `overflow`

`overflow` 控制子元素如何被测量和显示。`overflow: hidden` 会让视图被裁剪，而 `overflow: scroll` 会让视图独立于父元素的主轴进行测量。它的行为类似 CSS 中的 `overflow`（默认：visible）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)。

| 类型                                | 是否必填 |
| ----------------------------------- | -------- |
| enum('visible', 'hidden', 'scroll') | 否       |

### `padding`

设置 `padding` 的效果等同于分别设置 `paddingTop`、`paddingBottom`、`paddingLeft` 和 `paddingRight`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingBottom`

`paddingBottom` 的行为类似 CSS 中的 `padding-bottom`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/padding-bottom)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingBlock`

等价于 [`paddingVertical`](./layout-props.md#paddingvertical)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-block)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingBlockEnd`

等价于 [`paddingBottom`](./layout-props.md#paddingbottom)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-block-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingBlockStart`

等价于 [`paddingTop`](./layout-props.md#paddingtop)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-block-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingEnd`

当方向为 `ltr` 时，`paddingEnd` 等价于 `paddingRight`。当方向为 `rtl` 时，`paddingEnd` 等价于 `paddingLeft`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingHorizontal`

设置 `paddingHorizontal` 就像同时设置 `paddingLeft` 和 `paddingRight`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingInline`

等价于 [`paddingHorizontal`](./layout-props.md#paddinghorizontal)。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingInlineEnd`

当方向为 `ltr` 时，`paddingInlineEnd` 等价于 [`paddingEnd`](./layout-props.md#paddingend)（即 `paddingRight`）。当方向为 `rtl` 时，`paddingInlineEnd` 等价于 [`paddingEnd`](./layout-props.md#paddingend)（即 `paddingLeft`）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-end)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingInlineStart`

当方向为 `ltr` 时，`paddingInlineStart` 等价于 [`paddingStart`](./layout-props.md#paddingstart)（即 `paddingLeft`）。当方向为 `rtl` 时，`paddingInlineStart` 等价于 [`paddingStart`](./layout-props.md#paddingstart)（即 `paddingRight`）。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingLeft`

`paddingLeft` 的行为类似 CSS 中的 `padding-left`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/padding-left)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingRight`

`paddingRight` 的行为类似 CSS 中的 `padding-right`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/padding-right)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingStart`

当方向为 `ltr` 时，`paddingStart` 等价于 `paddingLeft`。当方向为 `rtl` 时，`paddingStart` 等价于 `paddingRight`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingTop`

`paddingTop` 的行为类似 CSS 中的 `padding-top`。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/padding-top)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `paddingVertical`

设置 `paddingVertical` 就像同时设置 `paddingTop` 和 `paddingBottom`。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `position`

React Native 中的 `position` 类似[常规 CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/position)，但所有东西默认都是 `relative`。

`relative` 会按照布局的正常流来定位元素。内边距（`top`、`bottom`、`left`、`right`）会相对于该布局进行偏移。

`absolute` 把元素从布局的正常流中取出。内边距会相对于它的[包含块](./flexbox.md#the-containing-block)进行偏移。

`static` 会按照布局的正常流来定位元素。内边距不会生效。
`static` 元素不会为绝对定位的后代形成包含块。

更多信息见[使用 Flexbox 布局文档](./flexbox.md#position)。另外，[Yoga 文档](https://www.yogalayout.dev/docs/styling/position)对 React Native 与 CSS 中 `position` 的差异有更详细的说明。

| 类型                                   | 是否必填 |
| -------------------------------------- | -------- |
| enum('absolute', 'relative', 'static') | 否       |

### `right`

`right` 是从该组件右边偏移的逻辑像素数。

它的行为类似 CSS 中的 `right`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

关于 `right` 如何影响布局，更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/right)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `rowGap`

`rowGap` 的行为类似 CSS 中的 `row-gap`。它接受数字（以点为单位）或百分比字符串（例如 `'10%'`）。百分比值在[新架构](architecture/landing-page.md)上受支持。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/row-gap)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `start`

当方向为 `ltr` 时，`start` 等价于 `left`。当方向为 `rtl` 时，`start` 等价于 `right`。

该样式优先级高于 `left`、`right` 和 `end` 样式。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `top`

`top` 是从该组件上边偏移的逻辑像素数。

它的行为类似 CSS 中的 `top`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

关于 `top` 如何影响布局，更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/top)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `width`

`width` 设置该组件的宽度。

它的行为类似 CSS 中的 `width`，但在 React Native 中你必须使用点或百分比。不支持 em 及其他单位。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/width)。

| 类型           | 是否必填 |
| -------------- | -------- |
| number、string | 否       |

### `zIndex`

`zIndex` 控制哪些组件显示在其他组件之上。通常你不会用到 `zIndex`。组件按照它们在文档树中的顺序渲染，所以后面的组件会绘制在更早的组件之上。如果你有动画或自定义模态界面而不希望出现这种效果，`zIndex` 就可能有用。

它的行为类似 CSS 的 `z-index` 属性 —— `zIndex` 更大的组件会渲染在上层。你可以把 z 方向想象成从手机指向你的眼球。

在 iOS 上，`zIndex` 可能要求多个 `View` 互为兄弟节点才能按预期生效。

更多细节见 [MDN CSS 参考](https://developer.mozilla.org/en-US/docs/Web/CSS/z-index)。

| 类型   | 是否必填 |
| ------ | -------- |
| number | 否       |
