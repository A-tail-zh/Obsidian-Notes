# Class 030 - 异或运算的奇技淫巧

## 课程主旨

深入讲解**异或运算（XOR）**的性质及其在算法题中的巧妙应用，包括交换、找缺失数字、找出现奇数次的数等。

## 知识点

### 1. 异或运算性质

| 性质 | 表达式 |
|------|--------|
| 交换律 | a ^ b = b ^ a |
| 结合律 | (a ^ b) ^ c = a ^ (b ^ c) |
| 自反性 | a ^ a = 0 |
| 0的性质 | a ^ 0 = a |
| 一堆数异或 | 偶数次的数抵消，奇数次的留下 |

### 2. 异或交换（不推荐）

```java
a = a ^ b;
b = a ^ b;  // b = (a^b)^b = a
a = a ^ b;  // a = (a^b)^a = b
// 注意：i==j时会出错(arr[i]变成0)
```

### 3. 找缺失数字

```
0到n中缺失一个数，用异或：
eorAll = 0^1^2^...^n
eorHas = 数组中所有数的异或
缺失 = eorAll ^ eorHas
```

### 4. 数组中一种数出现奇数次

```java
int eor = 0;
for (int num : nums) eor ^= num;
return eor; // 偶数次抵消，只剩奇数次的那个数
```

### 5. 数组中两种数出现奇数次（DoubleNumber）

```
1. eor1 = 所有数异或 → a ^ b
2. rightOne = eor1 & (-eor1) → 提取最右侧的1
3. 根据rightOne分组异或 → 得到a
4. b = eor1 ^ a
```

### 6. 通用方法：一种数出现少于m次

```java
// 所有数其他数都出现m次，只有一种出现少于m次
// 统计每一位上1的个数 % m != 0 的位组合起来就是答案
int[] cnts = new int[32];
for (int num : arr)
    for (int i = 0; i < 32; i++)
        cnts[i] += (num >> i) & 1;
int ans = 0;
for (int i = 0; i < 32; i++)
    if (cnts[i] % m != 0) ans |= 1 << i;
```

## 左程云心法要点

1. **异或交换知道即可，不推荐使用**：i==j会出错，且可读性差
2. **`n & (-n)` 提取最右侧的1**：这是异或题目最核心的技巧
3. **通用方法的本质**：统计每个二进制位，利用"出现m次抵消"的性质
4. **`>>`和`>>>`的区别**：对负数>>保留符号位，但这里`(num >> i) & 1`只关注某一位，所以无影响

## 核心代码

```java
// 提取最右侧的1
int rightOne = eor & (-eor);

// 两种奇数次的数
int eor1 = 0;
for (int num : nums) eor1 ^= num;
int rightOne = eor1 & (-eor1);
int eor2 = 0;
for (int num : nums)
    if ((num & rightOne) != 0) eor2 ^= num;
// eor2是其中一个，eor1 ^ eor2是另一个
```
