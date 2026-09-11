# **4.HTML CSS Review, console.log**

> 视频时间：01:07:32 - 01:51:06

在深入学习 JavaScript 之前，先复习一下 HTML 和 CSS 的基础知识，以及 `console.log` 的更多用法。JavaScript 就是用来操作 HTML 和 CSS 的，所以打好基础很重要。

通过今天的学习，我们要达成下面的目标：

- 掌握 HTML 的基本结构

- 掌握 CSS 的基本用法

- 会用 `console.log` 输出不同类型的数据

- 会在 HTML 中嵌入 JavaScript

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **4.1.HTML 复习**

### **4.1.1.基本结构**

```html
<!DOCTYPE html>
<html>
  <head>
    <title>页面标题</title>
  </head>
  <body>
    <h1>这是标题</h1>
    <p>这是段落</p>
  </body>
</html>
```

| **标签** | **作用** |
| --- | --- |
| `<!DOCTYPE html>` | 声明这是 HTML5 文档 |
| `<html>` | 根元素 |
| `<head>` | 元数据（标题、样式、编码等） |
| `<title>` | 浏览器标签栏显示的标题 |
| `<body>` | 页面可见内容 |

### **4.1.2.常用标签**

```html
<!-- 标题 -->
<h1>一级标题</h1>
<h2>二级标题</h2>
<h3>三级标题</h3>

<!-- 段落 -->
<p>这是一个段落。</p>

<!-- 按钮 -->
<button>Click me</button>

<!-- 输入框 -->
<input type="text" placeholder="请输入...">

<!-- 图片 -->
<img src="image.jpg" alt="描述文字">

<!-- 链接 -->
<a href="https://google.com">访问 Google</a>

<!-- 列表 -->
<ul>
  <li>无序列表项</li>
</ul>
<ol>
  <li>有序列表项</li>
</ol>
```

### **4.1.3.常用属性**

```html
<!-- class 和 id 是 JS 操作元素时最常用的属性 -->
<button class="btn-primary" id="submit-btn">提交</button>

<!-- onclick 可以直接绑定点击事件 -->
<button onclick="alert('Clicked!')">点我</button>
```

## **4.2.CSS 复习**

### **4.2.1.基础写法**

```html
<!-- 方式一：内联样式 -->
<button style="background-color: blue; color: white;">按钮</button>

<!-- 方式二：<style> 标签 -->
<style>
  .btn-primary {
    background-color: blue;
    color: white;
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
  }
</style>

<!-- 方式三：外部 CSS 文件 -->
<link rel="stylesheet" href="styles.css">
```

### **4.2.2.常用样式**

```css
/* 文本样式 */
color: red;              /* 文字颜色 */
font-size: 18px;         /* 字号 */
font-weight: bold;       /* 粗细 */
text-align: center;      /* 对齐 */

/* 盒子模型 */
width: 200px;            /* 宽度 */
height: 100px;           /* 高度 */
padding: 10px;           /* 内边距 */
margin: 10px;            /* 外边距 */
border: 1px solid black; /* 边框 */

/* 布局 */
display: flex;           /* 弹性布局 */
display: block;          /* 块级元素 */
display: inline-block;   /* 行内块元素 */

/* 背景 */
background-color: yellow;
background-image: url('bg.jpg');
```

### **4.2.3.CSS 选择器**

| **选择器** | **示例** | **说明** |
| --- | --- | --- |
| 标签 | `button { }` | 所有 button 元素 |
| class | `.btn { }` | class 为 `btn` 的元素 |
| id | `#submit { }` | id 为 `submit` 的元素 |
| 嵌套 | `div p { }` | div 中的 p 元素 |

## **4.3.console.log 详解**

### **4.3.1.输出多种类型**

```javascript
console.log('字符串');
console.log(123);
console.log(true);
console.log([1, 2, 3]);       // 数组
console.log({ name: 'Simon' }); // 对象
```

### **4.3.2.输出多条**

```javascript
console.log('A', 'B', 'C');      // A B C（逗号分隔）
console.log('值 =', 42);         // 值 = 42
```

### **4.3.3.其他 console 方法**

```javascript
console.log('普通信息');
console.warn('警告信息（黄色）');
console.error('错误信息（红色）');

console.group('分组标题');
console.log('在分组内');
console.log('也在分组内');
console.groupEnd();

console.table([
  { name: 'Simon', age: 28 },
  { name: 'John', age: 30 }
]);
// 在控制台以表格形式显示，很直观
```

> 实际调试时，`console.log` 是最常用的工具，比 `alert()` 好用得多。

## **4.4.速查表**

| **操作** | **代码** |
| --- | --- |
| 普通输出 | `console.log('xx')` |
| 警告输出 | `console.warn('xx')` |
| 错误输出 | `console.error('xx')` |
| 表格输出 | `console.table(arr)` |
| 分组输出 | `console.group()` / `console.groupEnd()` |
