# **3.Strings**

> 视频时间：00:43:26 - 01:07:32

字符串就是文本。不管是显示用户名、拼接消息、从服务器获取数据，绝大部分程序都离不开字符串处理。

通过今天的学习，我们要达成下面的目标：

- 会创建字符串（三种引号的区别）

- 会拼接字符串

- 会使用模板字面量（Template Literals）嵌入变量

- 会使用字符串的常用属性和方法

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **3.1.创建字符串**

有三种方式：

```javascript
// 单引号
const str1 = 'Hello';

// 双引号
const str2 = "Hello";

// 反引号（模板字面量）
const str3 = `Hello`;
```

> 单引号和双引号功能完全一样，**选一种风格保持一致即可**。这个课程用的是单引号。

## **3.2.转义字符**

当字符串里需要包含引号时，用反斜杠 `\` 转义：

```javascript
console.log("I'm Simon");       // ❌ 报错（引号冲突）
console.log('I\'m Simon');      // ✅ 用反斜杠转义
console.log("He said \"Hi\"");  // ✅

// 其他常用转义
console.log('第一行\n第二行');      // \n = 换行
console.log('前面加一个\t制表符');  // \t = 制表符
console.log('反斜杠本身：\\');     // \\ = 输出一个 \
```

## **3.3.字符串拼接**

用 `+` 连接字符串：

```javascript
const name = 'Simon';
console.log('Hi, ' + name + '! You have ' + 3 + ' messages.');
// 'Hi, Simon! You have 3 messages.'

// 数字 + 字符串 → 数字自动转成字符串
console.log('Age: ' + 28); // 'Age: 28'
console.log('5' + 3);      // '53'（字符串拼接，不是加法）
```

> **常见坑**：`'5' + 3` 是 `'53'` 不是 `8`。加号两边只要有一个字符串，就变成拼接操作。

## **3.4.模板字面量（Template Literals）**

用反引号 `` ` `` 创建，可以直接嵌入变量和表达式：

```javascript
const name = 'Simon';
const age = 28;

// 传统拼接
console.log('Hi, ' + name + '! You are ' + age + '.');

// 模板字面量（推荐 👍）
console.log(`Hi, ${name}! You are ${age}.`);
// 'Hi, Simon! You are 28.'

// 可以放表达式
console.log(`明年你 ${age + 1} 岁`);
// '明年你 29 岁'

// 支持换行（不用写 \n）
const message = `
  你好，${name}！
  你的年龄是 ${age}。
`;
```

> **模板字面量**是 ES6 引入的，现在写 JavaScript 基本上都用它来拼接字符串。

## **3.5.字符串的属性和方法**

### **3.5.1.属性**

```javascript
const str = 'JavaScript';
console.log(str.length); // 10（字符串长度）
console.log(str[0]);     // 'J'（索引从 0 开始）
console.log(str[str.length - 1]); // 't'（最后一个字符）
```

> 字符串不可变——不能通过 `str[0] = 'X'` 来修改字符，需要重新赋值。

### **3.5.2.常用方法**

```javascript
const msg = 'Hello World';

// 大小写转换
console.log(msg.toUpperCase()); // 'HELLO WORLD'
console.log(msg.toLowerCase()); // 'hello world'

// 查找
console.log(msg.indexOf('World')); // 6（位置从 0 开始）
console.log(msg.indexOf('JavaScript')); // -1（没找到）

// 判断是否包含
console.log(msg.includes('World')); // true
console.log(msg.startsWith('Hello')); // true
console.log(msg.endsWith('!')); // false

// 截取
console.log(msg.slice(0, 5));   // 'Hello'（从 0 到 5，不包含第 5 位）
console.log(msg.slice(6));      // 'World'（从 6 到末尾）

// 替换
console.log(msg.replace('World', 'JavaScript')); // 'Hello JavaScript'

// 去除首尾空格
const input = '  hello  ';
console.log(input.trim()); // 'hello'

// 分割
console.log('a,b,c'.split(',')); // ['a', 'b', 'c']

// 重复
console.log('Hi! '.repeat(3)); // 'Hi! Hi! Hi! '
```

> 方法不会改变原字符串，而是**返回一个新字符串**。字符串是不可变的。

## **3.6.字符串与数字的转换**

```javascript
// 字符串 → 数字
const str = '42';
console.log(Number(str));     // 42
console.log(+str);            // 42（快捷写法）
console.log(parseInt('42px')); // 42
console.log(parseFloat('3.14')); // 3.14

// 数字 → 字符串
const num = 42;
console.log(String(num));     // '42'
console.log(num.toString());  // '42'
console.log(num + '');        // '42'（快捷写法）
```

## **3.7.速查表**

| **操作** | **代码** |
| --- | --- |
| 字符串长度 | `str.length` |
| 访问某个字符 | `str[0]` |
| 转大写 | `str.toUpperCase()` |
| 转小写 | `str.toLowerCase()` |
| 查找位置 | `str.indexOf('x')` |
| 检查是否包含 | `str.includes('x')` |
| 截取 | `str.slice(0, 5)` |
| 替换 | `str.replace('a', 'b')` |
| 去空格 | `str.trim()` |
| 分割 | `str.split(',')` |
| 数字转字符串 | `String(num)` |
| 字符串转数字 | `Number(str)` |
