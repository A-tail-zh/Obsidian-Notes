# **7.Functions**

> 视频时间：03:34:12 - 04:15:45

函数是 JavaScript 中最核心的概念之一。函数让你把一段代码**包装起来**，给它取个名字，然后在需要的时候**反复调用**。没有函数，代码就会到处重复，难以维护。

通过今天的学习，我们要达成下面的目标：

- 会声明和调用函数

- 理解参数和返回值

- 理解变量的作用域

- 会使用箭头函数

- 了解回调函数的基本概念

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **7.1.为什么需要函数**

```javascript
// 没有函数：重复代码
console.log('Hello, Simon!');
console.log('Hello, John!');
console.log('Hello, Sarah!');

// 有函数：写一次，用多次
function sayHello(name) {
  console.log(`Hello, ${name}!`);
}

sayHello('Simon'); // Hello, Simon!
sayHello('John');  // Hello, John!
sayHello('Sarah'); // Hello, Sarah!
```

> **函数的优点**：
> - 避免重复代码（DRY 原则：Don't Repeat Yourself）
> - 代码更容易维护（改一处即可）
> - 代码更容易阅读和理解

## **7.2.函数声明与调用**

### **7.2.1.基本语法**

```javascript
// 声明（定义）函数
function greet() {
  console.log('Hi there!');
}

// 调用（执行）函数
greet(); // 'Hi there!'
greet(); // 可以反复调用
```

### **7.2.2.带参数的函数**

参数（Parameters）就像函数的"输入"：

```javascript
function greet(name) {
  console.log(`Hi, ${name}!`);
}

greet('Simon'); // 'Hi, Simon!'
greet('John');  // 'Hi, John!'

// 多个参数
function showInfo(name, age) {
  console.log(`${name} is ${age} years old.`);
}

showInfo('Simon', 28); // 'Simon is 28 years old.'
```

### **7.2.3.默认参数**

```javascript
function greet(name = '访客') {
  console.log(`Hi, ${name}!`);
}

greet('Simon'); // 'Hi, Simon!'
greet();        // 'Hi, 访客!'（没有传入参数时使用默认值）
```

## **7.3.返回值 (Return)**

函数可以用 `return` 返回一个结果：

```javascript
function add(a, b) {
  return a + b;
  console.log('这行不会执行'); // return 之后的代码不会执行
}

const result = add(3, 5);
console.log(result); // 8
console.log(add(10, 20)); // 30
```

### **7.3.1.有返回值 vs 没有返回值**

```javascript
// 有返回值：调用后可以继续使用结果
function double(x) {
  return x * 2;
}
const doubled = double(5); // doubled = 10

// 没有返回值（返回 undefined）
function logDouble(x) {
  console.log(x * 2);
}
const result2 = logDouble(5); // 打印 10
console.log(result2); // undefined（没有 return）
```

> **核心区别**：`return` 是把值"交出来"继续用；无 return 只是"做点事"。

## **7.4.变量的作用域 (Scope)**

### **7.4.1.局部变量 vs 全局变量**

```javascript
const globalVar = '我是全局的'; // 全局变量

function test() {
  const localVar = '我是局部的'; // 局部变量
  console.log(globalVar); // ✅ 能访问全局变量
  console.log(localVar);  // ✅ 能访问局部变量
}

test();
console.log(globalVar);   // ✅ 能访问
// console.log(localVar); // ❌ 报错（访问不到局部变量）
```

### **7.4.2.函数参数也是局部变量**

```javascript
function double(x) {
  // x 就是这个函数的局部变量
  return x * 2;
}

double(5);
// console.log(x); // ❌ 报错（x 只在函数内有效）
```

## **7.5.函数表达式**

除了声明函数，还可以把函数赋值给变量：

```javascript
// 函数声明（hoisting 会提升）
function greet1(name) {
  return `Hi, ${name}`;
}

// 函数表达式（不会提升）
const greet2 = function(name) {
  return `Hi, ${name}`;
};

console.log(greet1('Simon')); // 'Hi, Simon'
console.log(greet2('Simon')); // 'Hi, Simon'
```

> **函数声明**可以在定义之前调用（hoisting），**函数表达式**不行。

## **7.6.箭头函数 (Arrow Functions)**

ES6 引入的更简洁的函数写法：

```javascript
// 传统函数
function add1(a, b) {
  return a + b;
}

// 箭头函数
const add2 = (a, b) => {
  return a + b;
};

// 箭头函数简写（如果只有一行 return，可以省略 {} 和 return）
const add3 = (a, b) => a + b;

// 只有一个参数时，可以省略 ()
const double = x => x * 2;

// 没有参数时，必须写 ()
const hello = () => console.log('Hello');

console.log(add1(3, 5)); // 8
console.log(add2(3, 5)); // 8
console.log(add3(3, 5)); // 8
console.log(double(10)); // 20
```

> **箭头函数 vs 传统函数**：箭头函数更简洁，但它没有自己的 `this`（后面 Objects 章节会讲到）。

## **7.7.回调函数 (Callback Functions)**

函数可以作为参数传递给另一个函数：

```javascript
// setTimeout 接受一个函数作为参数
function sayHi() {
  console.log('Hi!');
}

// 1 秒后执行 sayHi
setTimeout(sayHi, 1000);

// 也可以直接写匿名函数
setTimeout(function() {
  console.log('1 秒后执行');
}, 1000);

// 箭头函数版本
setTimeout(() => {
  console.log('1 秒后执行');
}, 1000);

// 事件监听也是回调
// button.addEventListener('click', () => {
//   console.log('按钮被点击了！');
// });
```

> 回调函数是 JavaScript **异步编程**的基础，后面会有专门的课程深入讲解。

## **7.8.函数是值**

在 JavaScript 中，函数也是一种**值**，可以像变量一样传递：

```javascript
// 函数可以存储在变量中
const myFunc = function() {
  console.log('我是一个函数');
};

// 函数可以存储在数组中
const funcs = [
  function() { console.log('函数1'); },
  function() { console.log('函数2'); }
];
funcs[0](); // '函数1'

// 函数可以作为参数
function runFunction(fn) {
  fn();
}
runFunction(() => console.log('作为参数传递'));
```

## **7.9.速查表**

| **概念** | **代码** | **说明** |
| --- | --- | --- |
| 函数声明 | `function fn() {}` | 推荐方式，会提升 |
| 函数表达式 | `const fn = function() {}` | 不会提升 |
| 箭头函数 | `const fn = () => {}` | 简洁语法 |
| 箭头简写 | `const fn = x => x * 2` | 一行 return 可省略 |
| 参数 | `function fn(a, b) {}` | 调用时传参 |
| 默认参数 | `function fn(a = 1) {}` | 不传时使用默认值 |
| 返回值 | `return 值;` | 返回结果，函数结束 |
| 回调函数 | `setTimeout(fn, 1000)` | 函数作为参数传递 |
