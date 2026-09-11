# Class 031 - 位运算技巧集锦

## 课程主旨

收集一系列**位运算经典技巧**：Brian Kernighan算法、判断幂次、位图操作、二进制逆序、汉明距离等。

## 知识点

### 1. Brian Kernighan算法

提取二进制中最右侧的1：
```java
int rightOne = n & (-n);
```

判断2的幂：`n > 0 && n == (n & -n)` （只有最高位是1）

### 2. 判断3的幂

若n是3的幂，在int范围内最大的3的幂 `1162261467` 一定能整除n：
```java
return n > 0 && 1162261467 % n == 0;
```

### 3. 返回 >= n 的最小2的某次方

```java
public static final int near2power(int n) {
    if (n <= 0) return 1;
    n--;
    n |= n >>> 1;
    n |= n >>> 2;
    n |= n >>> 4;
    n |= n >>> 8;
    n |= n >>> 16;
    return n + 1;
}
// 原理：将n-1的所有低位变成1，然后+1得到最近的2次幂
```

### 4. 范围内按位与（LeftToRightAnd）

求 `[left, right]` 所有数的按位与结果，本质是找公共前缀：
```java
while (left < right) {
    right -= right & -right;  // 去掉最右侧的1
}
return right;
```

### 5. 逆序二进制

```java
public static int reverseBits(int n) {
    n = ((n & 0xaaaaaaaa) >>> 1) | ((n & 0x55555555) << 1);
    n = ((n & 0xcccccccc) >>> 2) | ((n & 0x33333333) << 2);
    n = ((n & 0xf0f0f0f0) >>> 4) | ((n & 0x0f0f0f0f) << 4);
    n = ((n & 0xff00ff00) >>> 8) | ((n & 0x00ff00ff) << 8);
    n = (n >>> 16) | (n << 16);
    return n;
}
// 分治思想：先交换相邻1位→2位→4位→8位→16位
```

### 6. 统计二进制中1的个数（汉明距离）

```java
public static int cntOnes(int n) {
    n = (n & 0x55555555) + ((n >>> 1) & 0x55555555);
    n = (n & 0x33333333) + ((n >>> 2) & 0x33333333);
    n = (n & 0x0f0f0f0f) + ((n >>> 4) & 0x0f0f0f0f);
    n = (n & 0x00ff00ff) + ((n >>> 8) & 0x00ff00ff);
    n = (n & 0x0000ffff) + ((n >>> 16) & 0x0000ffff);
    return n;
}
// 分治：相邻1位→2位→4位→8位→16位的1的个数累加
```

## 左程云心法要点

1. **Brian Kernighan是位运算基本功**：`n & -n` 提取最右侧1
2. **分治思想在位运算中大放异彩**：逆序、统计1的个数都用分治
3. **near2power的巧妙**：`n--` 后把低位全变1，`n+1` 得到答案
4. **这些技巧不需要死记**：理解分治原理，面试时能推导出来即可

## 核心代码

```java
// 判断2的幂
public static boolean isPowerOfTwo(int n) {
    return n > 0 && n == (n & -n);
}

// >= n的最小2次方
public static int near2power(int n) {
    if (n <= 0) return 1;
    n--;
    n |= n >>> 1;  n |= n >>> 2;
    n |= n >>> 4;  n |= n >>> 8;
    n |= n >>> 16;
    return n + 1;
}
```
