# **1.JavaScript Basics**

> 视频时间：00:02:01 - 00:14:48

JavaScript 是网页的编程语言，让网页不只是静态的展示，还能响应用户的操作、处理数据、修改页面内容。这门课从零开始，不需要任何编程基础。

通过今天的学习，我们要达成下面的目标：

- 知道 JavaScript 是什么、能做什么

- 能在浏览器控制台和 HTML 中运行 JavaScript

- 会写基本的语句和注释

- 理解值、表达式和变量的概念

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **1.1.什么是 JavaScript**

- **JavaScript（简称 JS）** 是让网页有交互能力的编程语言
- 和 HTML（结构）、CSS（样式）并称 Web 三件套
- 可以运行在**浏览器端**（前端）和**服务端**（Node.js）

## **1.2.如何运行 JavaScript**

### **1.2.1.浏览器控制台**

最简单的方式——在浏览器中直接运行：

1. 打开任意网页（比如 `about:blank` 空白页）
2. 按 `F12` 或右键 → **检查 (Inspect)** → 点 **Console（控制台）**
3. 在 `>` 提示符后输入代码，按回车运行

```javascript
console.log('Hello World!');
// 控制台会显示：Hello World!
```

> 控制台适合快速测试小段代码，是学习阶段最好的练习场所。

### **1.2.2.HTML 中使用 `<script>` 标签**

```html
<!DOCTYPE html>
<html>
  <head>
    <title>My Page</title>
  </head>
  <body>
    <h1>Hello!</h1>

    <!-- 方式一：直接在 HTML 中写 JS -->
    <script>
      console.log('Hello from HTML!');
    </script>

    <!-- 方式二：引入外部 JS 文件（推荐） -->
    <script src="script.js"></script>
  </body>
</html>
```

> 推荐把 `<script>` 标签放在 `</body>` 之前，这样 HTML 先渲染完再执行 JS。

## **1.3.基本语法**

### **1.3.1.语句 (Statements)**

语句是执行某个操作的完整指令，每条语句通常以分号结尾：

```javascript
console.log('Hello');
console.log('World');
```

分号可以省略，但**建议加上**，避免某些特殊情况出错。

### **1.3.2.注释 (Comments)**

```javascript
// 单行注释：对代码的解释说明

/*
  多行注释：
  可以写多行文字
*/

console.log('这段代码会执行'); // 行尾也可以加注释
// console.log('这行被注释了，不会执行');
```

> 注释是写给**人**看的，浏览器会忽略它们。善用注释能让代码更容易理解。

## **1.4.值 (Values) 与表达式 (Expressions)**

### **1.4.1.值**

值是程序中最基本的数据，例如：

```javascript
console.log('hello'); // 字符串
console.log(42);      // 数字
console.log(true);    // 布尔值
```

### **1.4.2.表达式**

表达式是**可以计算出结果**的代码片段：

```javascript
console.log(2 + 3);     // 5（数学运算）
console.log('Hello ' + 'World'); // 'Hello World'（字符串拼接）
```

> 表达式**有值**，语句**执行操作**。

## **1.5.变量 (Variables)**

变量用来存储数据，方便重复使用：

```javascript
let name = 'Simon';
let age = 28;

console.log(name); // 'Simon'
console.log(age);  // 28

name = 'John';     // 可以改变值
console.log(name); // 'John'
```

> 变量是编程中最基础的概念，后面有专门的一节课来详细讲解。

## **1.6.基本数据类型**

JavaScript 中的基本数据类型：

| **类型** | **示例** | **说明** |
| --- | --- | --- |
| String（字符串） | `'hello'`、`"hello"` | 文本内容 |
| Number（数字） | `42`、`3.14` | 整数和小数 |
| Boolean（布尔） | `true`、`false` | 真或假 |
| Undefined | `undefined` | 变量未赋值 |
| Null | `null` | 空值（主动设置） |

```javascript
console.log(typeof 'hello'); // 'string'
console.log(typeof 42);      // 'number'
console.log(typeof true);    // 'boolean'
console.log(typeof undefined); // 'undefined'
console.log(typeof null);    // 'object'（这是 JS 的一个历史遗留 bug）
```

## **1.7.速查表**

| **概念** | **示例** |
| --- | --- |
| 控制台输出 | `console.log('Hi');` |
| 单行注释 | `// 注释内容` |
| 多行注释 | `/* 注释 */` |
| 声明变量 | `let x = 10;` |
| 查看类型 | `typeof 值` |
