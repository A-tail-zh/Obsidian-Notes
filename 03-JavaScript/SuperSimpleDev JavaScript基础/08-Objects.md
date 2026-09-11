# **8.Objects**

> 视频时间：04:15:45 - 章节结束

在写代码时，我们经常需要把一些相关的数据放在一起。比如一个商品有名字、价格、数量，如果把它们存成单独的变量，不仅麻烦，而且不好管理。JavaScript 中的 **对象 (Object)** 就是用来解决这个问题的。

通过今天的学习，我们要达成下面的目标：

- 理解对象的概念，能创建对象存储数据

- 会用点号和方括号访问、修改对象的属性

- 会用对象的方法处理数据

- 会使用 ES6 简写语法和解构

- 理解引用类型的特点，能正确复制对象

视频课程：[SuperSimpleDev - JavaScript Full Course (Beginner to Pro)](https://www.youtube.com/watch?v=EerdGm-ehJQ) | [课后练习及答案](https://github.com/SuperSimpleDev/javascript-course)

## **8.1.对象基础**

### **8.1.1.什么是对象**

**对象**是用 `{ }` 包裹的一组键值对，用来把相关数据组织在一起。

```javascript
// 不用对象：变量很散乱
const productName = 'T-shirt';
const productPrice = 15.99;
const productQuantity = 3;

// 用对象：数据集中在一个变量里
const product = {
  name: 'T-shirt',
  price: 15.99,
  quantity: 3
};
```

**对象 vs 数组：**
- **数组**：有序列表，通过索引 `[0]`、`[1]` 访问
- **对象**：无序键值对，通过键名 `.name` 或 `['name']` 访问

### **8.1.2.创建对象**

最常用的是**对象字面量**：

```javascript
const person = {
  name: 'Simon',
  age: 28,
  isStudent: false
};
```

不推荐的方式（了解即可）：

```javascript
const obj = new Object(); // 不推荐
```

### **8.1.3.访问属性**

#### 点号表示法

```javascript
const person = { name: 'Simon', age: 28 };
console.log(person.name); // 'Simon'
console.log(person.age);  // 28
```

> 点号最常用，但要求属性名是合法标识符（不含空格、连接符，不以数字开头）

#### 方括号表示法

```javascript
const person = { name: 'Simon', age: 28 };
console.log(person['name']); // 'Simon'

// 属性名含空格或特殊字符时，必须用方括号
const obj = {
  'my name': 'Simon',
  'product-1': 'T-shirt'
};
console.log(obj['my name']);   // 'Simon'
console.log(obj['product-1']); // 'T-shirt'
```

#### 使用变量访问

```javascript
const key = 'name';
console.log(person[key]); // 'Simon'

// 实际应用：根据传入的字段名动态获取值
function getProperty(obj, prop) {
  return obj[prop];
}
```

#### 计算属性名

```javascript
const fruit = 'apple';
const basket = {
  [fruit]: 5,           // apple: 5
  [fruit + 'Color']: 'red' // appleColor: 'red'
};
```

### **8.1.4.修改与新增属性**

```javascript
const person = { name: 'Simon', age: 28 };

// 修改已有
person.age = 29;

// 新增属性
person.city = 'Beijing';
person['job'] = 'Engineer';

console.log(person);
// { name: 'Simon', age: 29, city: 'Beijing', job: 'Engineer' }
```

> **注意**：用 `const` 声明对象，**对象的内容仍可修改**。`const` 只阻止变量重新赋值。

### **8.1.5.删除属性**

```javascript
const person = { name: 'Simon', age: 28, job: 'Engineer' };
delete person.job;
console.log(person); // { name: 'Simon', age: 28 }
```

### **8.1.6.检查属性是否存在**

```javascript
const person = { name: 'Simon', age: 28 };

// 方法一：in 操作符
console.log('name' in person); // true
console.log('job' in person);  // false

// 方法二：判断是否为 undefined
console.log(person.name !== undefined); // true

// 方法三：先检查父对象再访问子属性（避免报错）
if (person.job && person.job.title) {
  console.log(person.job.title);
}
```

## **8.2.对象的方法**

### **8.2.1.定义方法**

函数作为对象的属性，就叫**方法**：

```javascript
const person = {
  name: 'Simon',
  age: 28,
  // 传统写法
  sayHello: function() {
    console.log('Hello!');
  },
  // 简写（推荐）
  greet() {
    console.log(`Hi, I'm ${this.name}`);
  }
};

person.sayHello(); // 'Hello!'
person.greet();    // "Hi, I'm Simon"
```

### **8.2.2.this 关键字**

在方法中，`this` 指向调用该方法的对象：

```javascript
const product = {
  name: 'T-shirt',
  price: 15.99,
  quantity: 3,
  getTotal() {
    return this.price * this.quantity;
  }
  // ❌ 箭头函数没有自己的 this
  // getTotalBad: () => this.price * this.quantity
};

console.log(product.getTotal()); // 47.97
```

> **常见坑**：方法中不要使用箭头函数，因为它没有自己的 `this`，会从外部作用域继承。

### **8.2.3.ES6 简写语法**

属性名和变量名一样时，可以简写：

```javascript
const name = 'Simon';
const age = 28;

// 传统
const person1 = { name: name, age: age };

// 简写
const person2 = { name, age };

console.log(person2); // { name: 'Simon', age: 28 }
```

方法也可以简写：

```javascript
// 传统
const obj1 = {
  sayHi: function() { console.log('Hi'); }
};

// 简写
const obj2 = {
  sayHi() { console.log('Hi'); }
};
```

## **8.3.引用类型**

### **8.3.1.值类型 vs 引用类型**

```javascript
// 原始类型（Primitive）— 按值存储
let a = 10;
let b = a;
b = 20;
console.log(a); // 10（不受影响）

// 引用类型（Reference）— 按引用存储
const obj1 = { value: 10 };
const obj2 = obj1;
obj2.value = 20;
console.log(obj1.value); // 20（被改了！）
```

### **8.3.2.比较对象**

```javascript
const obj1 = { name: 'Simon' };
const obj2 = { name: 'Simon' };
const obj3 = obj1;

console.log(obj1 === obj2); // false（不同引用）
console.log(obj1 === obj3); // true（同一引用）
```

### **8.3.3.复制对象**

```javascript
const original = { name: 'Simon', age: 28 };

// 方法一：Object.assign
const copy1 = Object.assign({}, original);

// 方法二：展开运算符（推荐）
const copy2 = { ...original };

// 浅拷贝 vs 深拷贝
const user = { name: 'Simon', address: { city: 'Beijing' } };
const shallowCopy = { ...user };
shallowCopy.address.city = 'Shanghai';
console.log(user.address.city); // 'Shanghai'（浅拷贝，嵌套对象被改了）

// 深拷贝（简单做法）
const deepCopy = JSON.parse(JSON.stringify(user));
```

## **8.4.解构对象**

快速从对象中提取属性：

```javascript
const person = { name: 'Simon', age: 28, city: 'Beijing' };

// 传统方式
// const name = person.name;
// const age = person.age;

// 解构
const { name, age } = person;
console.log(name); // 'Simon'
console.log(age);  // 28

// 取别名
const { name: personName, age: personAge } = person;
console.log(personName); // 'Simon'

// 默认值
const { job = 'Unemployed' } = person;
console.log(job); // 'Unemployed'

// 函数参数中解构（最常见用法）
function printPerson({ name, age }) {
  console.log(`${name} is ${age} years old`);
}
printPerson(person); // 'Simon is 28 years old'
```

## **8.5.常用内置对象**

```javascript
// Math
Math.random();    // 0～1 随机数
Math.round(4.7);  // 5
Math.floor(4.7);  // 4
Math.ceil(4.3);   // 5
Math.max(1, 5, 3); // 5

// JSON
JSON.stringify({ name: 'Simon' }); // '{"name":"Simon"}'
JSON.parse('{"name":"Simon"}');    // { name: 'Simon' }

// console
console.log('message');
console.error('error');
console.warn('warning');
```

## **8.6.常见模式与练习**

### **8.6.1.对象作为配置参数**

不传多个参数，而是传一个对象：

```javascript
function createUser({ name, age, role = 'user', isActive = true }) {
  return { name, age, role, isActive };
}

const user = createUser({ name: 'Simon', age: 28 });
// { name: 'Simon', age: 28, role: 'user', isActive: true }
```

### **8.6.2.计数器对象**

```javascript
const score = {
  wins: 0,
  losses: 0,
  ties: 0,

  addWin() { this.wins++; },
  addLoss() { this.losses++; },
  addTie() { this.ties++; },

  reset() { this.wins = this.losses = this.ties = 0; },

  display() {
    return `W: ${this.wins} L: ${this.losses} T: ${this.ties}`;
  }
};
```

### **8.6.3.对象与数组结合**

购物车就是对象数组的典型应用：

```javascript
const cart = [
  { product: 'T-shirt', price: 15.99, quantity: 2 },
  { product: 'Jeans', price: 49.99, quantity: 1 },
  { product: 'Socks', price: 4.99, quantity: 3 }
];

// 计算总价
let total = 0;
for (const item of cart) {
  total += item.price * item.quantity;
}
console.log(`Total: $${total}`);
```

### **8.6.4.练习对照**

视频中的练习题对应 GitHub 仓库的文件如下：

```
javascript-course/
└── lesson-08-objects/
    ├── exercises/
    │   ├── 8a.html ～ 8h.html
    └── solutions/
        ├── 8a.html ～ 8h.html
```

> **建议**：先自己尝试写一遍，再对照答案。

## **8.7.速查表**

| **操作** | **代码** |
| --- | --- |
| 创建对象 | `const obj = { key: value };` |
| 访问属性（点号） | `obj.key` |
| 访问属性（方括号） | `obj['key']` |
| 修改属性 | `obj.key = newValue;` |
| 新增属性 | `obj.newKey = value;` |
| 删除属性 | `delete obj.key;` |
| 检查属性是否存在 | `'key' in obj` |
| 浅拷贝对象 | `{ ...obj }` |
| 提取属性 | `const { key } = obj;` |
| 方法调用 | `obj.method()` |
