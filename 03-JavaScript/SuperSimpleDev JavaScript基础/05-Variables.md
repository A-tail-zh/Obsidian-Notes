# **5.Variables**

> 视频时间：01:51:06 - 02:32:55

变量是用来**存储数据**的容器。写程序时几乎所有操作都离不开变量——存储用户名、记录得分、保存计算结果等等。

通过今天的学习，我们要达成下面的目标：

- 理解 `let`、`const`、`var` 的区别

- 知道变量命名的规范

- 理解变量的作用域

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **5.1.声明变量**

### **5.1.1.三种声明方式**

```javascript
let name = 'Simon';     // 可变变量（推荐）
const PI = 3.14;        // 常量（推荐）
var oldWay = 'Hello';   // 旧方式（不推荐）
```

> **基本原则**：
> - 默认用 `const`，除非你需要重新赋值（改用 `let`）
> - **永远不要用 `var`**（它有奇怪的 scope 行为）

### **5.1.2.let 与 const 的区别**

```javascript
// let — 可以重新赋值
let score = 0;
score = 10;     // ✅
score += 5;     // ✅
console.log(score); // 15

// const — 不能重新赋值
const PI = 3.14;
PI = 3;         // ❌ 报错！

// 但是 const 对象的属性可以改
const user = { name: 'Simon' };
user.name = 'John';  // ✅ 可以改属性
user = {};           // ❌ 不能重新赋值
```

## **5.2.变量命名规范**

### **5.2.1.命名规则**

- 只能包含**字母、数字、下划线 `_`、美元符 `$`**
- **不能以数字开头**
- **区分大小写**（`name` 和 `Name` 是两个变量）
- 不能是**保留关键字**（如 `let`、`const`、`if`、`for` 等）

```javascript
// ✅ 合法
let myName;
let my_name;
let $element;
let _private;
let camelCase;  // 推荐风格

// ❌ 不合法
// let 1stPlace;  // 不能以数字开头
// let my-name;   // 不能有连字符
// let let;       // 不能是关键字
// let class;     // class 也是关键字

// ✅ 建议：用驼峰命名法（camelCase）
let firstName;
let totalPrice;
let userAge;
```

### **5.2.2.好的命名习惯**

变量名应该**表意清晰**：

```javascript
// ❌ 不好的命名
let a = 'Simon';
let x = 28;
let d = new Date();

// ✅ 好的命名
let userName = 'Simon';
let userAge = 28;
let currentDate = new Date();
```

> 好的命名让代码像**读英文句子**一样容易理解。

## **5.3.声明 vs 赋值**

```javascript
// 声明（Declare）— 创建一个变量
let message;

// 赋值（Assign）— 给变量一个值
message = 'Hello';

// 声明并赋值（最常用）
let greeting = 'Hello';

// 声明多个变量
let a, b, c;
let x = 1, y = 2, z = 3;
```

## **5.4.变量作用域 (Scope)**

### **5.4.1.全局 vs 局部**

```javascript
let global = '全局'; // 全局变量（任何地方都可访问）

function test() {
  let local = '局部'; // 局部变量（只能在函数内访问）
  console.log(global); // ✅ 能访问
  console.log(local);  // ✅ 能访问
}

test();
console.log(global); // ✅ 能访问
// console.log(local); // ❌ 报错！（外部访问不到）
```

### **5.4.2.块级作用域**

`let` 和 `const` 有块级作用域（`{ }` 包裹的范围）：

```javascript
let x = 10;
{
  let y = 20;
  const z = 30;
  console.log(x); // ✅ 10
  console.log(y); // ✅ 20
}
console.log(x); // ✅ 10
// console.log(y); // ❌ 报错（y 只在块内有效）
// console.log(z); // ❌ 报错（z 只在块内有效）
```

> `var` 没有块级作用域，这就是不要用 `var` 的主要原因之一。

## **5.5.常见的命名风格对照**

| **不推荐** | **推荐** | **说明** |
| --- | --- | --- |
| `myvar` | `myVar` | 驼峰命名 |
| `totalprice` | `totalPrice` / `total_price` | 清晰隔开单词 |
| `data` | `userData` / `productData` | 具体化 |
| `func` | `calculateTotal` | 动词开头表明功能 |

## **5.6.速查表**

| **概念** | **代码** | **说明** |
| --- | --- | --- |
| 常量 | `const x = 10;` | 不能重新赋值 |
| 变量 | `let x = 10;` | 可以重新赋值 |
| 不推荐 | `var x = 10;` | 旧语法，有奇怪行为 |
| 命名风格 | `myVariableName` | 驼峰命名法 |
| 查看类型 | `typeof x` | 返回变量类型字符串 |
