# **6.Booleans and If-Statements**

> 视频时间：02:32:55 - 03:34:12

程序经常需要根据不同的条件做不同的事情——比如判断用户是否登录、检查分数是否及格、验证输入是否合法。这就用到了布尔值和条件判断。

通过今天的学习，我们要达成下面的目标：

- 理解布尔值（true / false）

- 会使用比较运算符

- 会使用逻辑运算符（&&、||、!）

- 会用 if / else if / else 做条件判断

- 理解 Truthy 和 Falsy 的概念

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **6.1.布尔值 (Boolean)**

布尔值只有两个：`true`（真）和 `false`（假）。

```javascript
const isLoggedIn = true;
const isExpired = false;

console.log(typeof true);  // 'boolean'
```

## **6.2.比较运算符**

比较运算符的结果是一个布尔值：

```javascript
console.log(5 === 5);   // true（严格相等，推荐）
console.log(5 === '5'); // false（数字和字符串不等）
console.log(5 !== 5);   // false（不相等？不，它们相等）
console.log(5 !== 4);   // true

console.log(5 > 3);     // true
console.log(5 < 3);     // false
console.log(5 >= 5);    // true
console.log(5 <= 4);    // false
```

### **6.2.1.=== vs == 的区别**

```javascript
// === 严格相等（推荐）— 比较值和类型
console.log(5 === '5'); // false ✅

// == 宽松相等（不推荐）— 会做类型转换
console.log(5 == '5');  // true ❌ JS 把字符串 '5' 转成数字再比较
console.log(0 == false); // true ❌
console.log('' == false); // true ❌
```

> **黄金法则**：始终用 `===` 和 `!==`，不用 `==` 和 `!=`。

## **6.3.逻辑运算符**

| **运算符** | **名称** | **说明** |
| --- | --- | --- |
| `&&` | AND（与） | 两边都为 true，结果才为 true |
| `||` | OR（或） | 任意一边为 true，结果就为 true |
| `!` | NOT（非） | 取反 |

```javascript
const age = 20;
const hasTicket = true;

// AND（&&）
console.log(age >= 18 && hasTicket); // true（成年 且有票）
console.log(age >= 18 && !hasTicket); // false

// OR（||）
console.log(age >= 18 || hasTicket); // true（满足一个即可）

// NOT（!）
console.log(!true);  // false
console.log(!false); // true
console.log(!(5 > 3)); // false（5 > 3 是 true，取反为 false）
```

### **6.3.1.短路求值**

```javascript
// &&：左边是 false 时，右边不再执行
false && console.log('不会执行'); // 左边 false，直接结束

// ||：左边是 true 时，右边不再执行
true || console.log('不会执行');  // 左边 true，直接结束

// 实用场景：提供默认值
const userName = userInput || '默认用户';
```

## **6.4.if / else if / else**

### **6.4.1.基本用法**

```javascript
const score = 85;

if (score >= 90) {
  console.log('优秀');
} else if (score >= 70) {
  console.log('良好'); // ← 走这里
} else if (score >= 60) {
  console.log('及格');
} else {
  console.log('不及格');
}
```

> 条件判断从上到下，满足一个就**退出**，不会继续往下走。

### **6.4.2.可以省略大括号（但推荐都加上）**

当代码块只有一条语句时，可以省略大括号：

```javascript
if (true) console.log('只有一行');

// 但推荐始终加 {}，避免以后添加代码时出错
if (true) {
  console.log('始终用大括号');
}
```

## **6.5.Truthy 和 Falsy**

在 JavaScript 中，每个值都可以转成布尔值：

### **6.5.1.Falsy 值（会被当成 false）**

| **值** | **说明** |
| --- | --- |
| `false` | 布尔值 false |
| `0` | 数字零 |
| `''`（空字符串） | 空字符串 |
| `undefined` | 未定义 |
| `null` | 空值 |
| `NaN` | 非数字 |

```javascript
// 这些值在 if 中都会被当作 false
if (!0) console.log('0 是 falsy');
if (!'') console.log('空字符串是 falsy');
if (!undefined) console.log('undefined 是 falsy');
if (!null) console.log('null 是 falsy');
if (!NaN) console.log('NaN 是 falsy');
```

### **6.5.2.Truthy 值（其他所有值）**

```javascript
// 这些值在 if 中都会被当作 true
if ('hello') console.log('非空字符串是 truthy');
if (42) console.log('非零数字是 truthy');
if ([]) console.log('空数组是 truthy');
if ({}) console.log('空对象是 truthy');
```

### **6.5.3.实用场景：安全取值**

```javascript
// 如果 name 是 undefined 或空字符串，给默认值
const displayName = userName || '访客';

// 访问深层属性前先判断（后续课程会讲到可选链 ?. 更简洁的写法）
if (config && config.debug) {
  console.log('Debug 模式已开启');
}
```

## **6.6.三元运算符 (Ternary)**

简洁的 if/else 写法：

```javascript
const age = 20;

// 传统 if/else
let status;
if (age >= 18) {
  status = '成年';
} else {
  status = '未成年';
}

// 三元运算符（一行搞定）
const status2 = age >= 18 ? '成年' : '未成年';
```

> 格式：`条件 ? 值1 : 值2`（条件为 true 返回值1，否则返回值2）。

## **6.7.速查表**

| **操作** | **代码** | **说明** |
| --- | --- | --- |
| 严格相等 | `a === b` | 值和类型都相等 |
| 严格不等 | `a !== b` | 值和类型不相等 |
| 大于 | `a > b` | — |
| 小于 | `a < b` | — |
| 与 | `a && b` | 两边都 true |
| 或 | `a || b` | 一边 true 即可 |
| 非 | `!a` | 取反 |
| if 语句 | `if (条件) { }` | 条件成立时执行 |
| if/else | `if (a) {} else {}` | 二选一 |
| 三元 | `a ? b : c` | 简洁版 if/else |
