# **2.Numbers and Math**

> 视频时间：00:14:48 - 00:43:26

处理数字是程序中最常见的操作之一。不管是计算购物车总价、做游戏得分统计，还是处理数据，都离不开数字和数学运算。

通过今天的学习，我们要达成下面的目标：

- 会用 JavaScript 进行基本的数学运算

- 理解运算符优先级

- 会使用快捷赋值运算符

- 知道 NaN 和 Infinity 是什么

- 会使用 Math 对象的基本方法

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **2.1.数字类型**

JavaScript 不区分整数和小数的类型，统一叫 `number`：

```javascript
console.log(typeof 42);    // 'number'
console.log(typeof 3.14);  // 'number'
console.log(typeof -10);   // 'number'
```

## **2.2.基本运算符**

| **运算符** | **含义** | **示例** | **结果** |
| --- | --- | --- | --- |
| `+` | 加法 | `5 + 3` | `8` |
| `-` | 减法 | `5 - 3` | `2` |
| `*` | 乘法 | `5 * 3` | `15` |
| `/` | 除法 | `5 / 2` | `2.5` |
| `%` | 取余（模运算） | `5 % 2` | `1` |

```javascript
console.log(10 + 5);  // 15
console.log(10 - 5);  // 5
console.log(10 * 5);  // 50
console.log(10 / 3);  // 3.3333333333333335
console.log(10 % 3);  // 1（10 ÷ 3 = 3 余 1）
```

> **取余 `%`** 的实用场景：判断奇偶（`num % 2 === 0` 为偶数）、取个位数等。

## **2.3.运算符优先级**

和数学一样，`*`、`/` 优先于 `+`、`-`，可以用 `()` 改变优先级：

```javascript
console.log(2 + 3 * 4);   // 14（先乘后加）
console.log((2 + 3) * 4); // 20（括号优先）
```

优先级顺序（从高到低）：
1. `()` 括号
2. `*` `/` `%` 乘除取余
3. `+` `-` 加减

## **2.4.快捷赋值运算符**

经常需要对变量做计算并重新赋值，有快捷写法：

```javascript
let score = 10;

score = score + 5;  // 15（传统写法）
score += 5;         // 20（快捷写法 👍）

score -= 3;         // 17（score = score - 3）
score *= 2;         // 34（score = score * 2）
score /= 2;         // 17（score = score / 2）

// 自增 / 自减（最常用）
let count = 0;
count++;  // count = count + 1，变成 1
count--;  // count = count - 1，变回 0
```

> `++` 和 `--` 在循环中非常常见。

## **2.5.NaN 与 Infinity**

### **2.5.1.NaN（Not a Number）**

当数学运算结果**不是有效数字**时，会得到 `NaN`：

```javascript
console.log(0 / 0);        // NaN
console.log('hello' * 3);  // NaN
console.log(NaN + 1);      // NaN（NaN 跟任何数运算还是 NaN）
console.log(typeof NaN);   // 'number'（NaN 的类型居然是 number）
```

> 检查一个值是不是 `NaN`：用 `Number.isNaN(x)`，不要用 `=== NaN`（NaN 不等于自身）。

### **2.5.2.Infinity**

数字太大超出上限时，得到 `Infinity`：

```javascript
console.log(1 / 0);      // Infinity
console.log(-1 / 0);     // -Infinity
console.log(typeof Infinity); // 'number'
```

## **2.6.Math 对象的基本方法**

JavaScript 内置了 `Math` 对象，提供常用的数学功能：

```javascript
// 四舍五入
Math.round(4.7);  // 5
Math.round(4.3);  // 4

// 向上取整 / 向下取整
Math.floor(4.7);  // 4（向下）
Math.ceil(4.3);   // 5（向上）

// 最大值 / 最小值
Math.max(10, 5, 8); // 10
Math.min(10, 5, 8); // 5

// 随机数（0～1 之间的小数，不包含 1）
Math.random(); // 比如 0.472836492...
```

用 `Math.random()` 生成某个范围的随机整数：

```javascript
// 生成 1～6 的随机整数（掷骰子）
Math.floor(Math.random() * 6) + 1;

// 公式：min～max 的随机整数
// Math.floor(Math.random() * (max - min + 1)) + min
```

> `Math.random()` 是写游戏和做测试数据时最常用的函数之一。

## **2.7.速查表**

| **操作** | **代码** | **结果** |
| --- | --- | --- |
| 加法 | `5 + 3` | `8` |
| 减法 | `5 - 3` | `2` |
| 乘法 | `5 * 3` | `15` |
| 除法 | `5 / 3` | `1.666...` |
| 取余 | `5 % 3` | `2` |
| 自增 | `x++` | `x` 加 1 |
| 快捷加 | `x += 5` | `x` 加 5 |
| 四舍五入 | `Math.round(x)` | 最接近的整数 |
| 向下取整 | `Math.floor(x)` | 不大于 x 的最大整数 |
| 随机数 | `Math.random()` | 0～1 之间的小数 |
