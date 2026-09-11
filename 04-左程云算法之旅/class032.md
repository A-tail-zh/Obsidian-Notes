# Class 032 - 位图的实现

## 课程主旨

实现**位图（Bitset）**数据结构，用int数组的每一位表示一个数字的存在状态，实现常数时间的add/remove/reverse/contains。

## 知识点

### 1. 位图原理

用一个int数组，每个int有32位，第 `num / 32` 个int的第 `num % 32` 位表示num是否存在。

```
set = new int[(n + 31) / 32];  // 向上取整
```

### 2. 核心操作

```java
// 添加：对应位设为1
set[num / 32] |= 1 << (num % 32);

// 删除：对应位设为0
set[num / 32] &= ~(1 << (num % 32));

// 反转：对应位取反
set[num / 32] ^= 1 << (num % 32);

// 查询：检查对应位是否为1
return ((set[num / 32] >> (num % 32)) & 1) == 1;
```

### 3. 空间效率

- n个数字只需要 `(n+31)/32` 个int，约 `n/8` 字节
- 非常适合范围固定、数量大的去重/标记场景

### 4. 向上取整

```java
// a/b向上取整： (a + b - 1) / b
// 前提：a和b非负
set = new int[(n + 31) / 32];
```

## 左程云心法要点

1. **位图是去重和存在的极致优化**：Bloom Filter的基础
2. **`(n+31)/32`向上取整是常用写法**：确保空间够用
3. **位操作要写熟练**：`set[num/32] |= 1 << (num%32)` 是基本功
4. **删除操作用 `&= ~(1 << ...)`**：先把对应位变0，其他位不变

## 核心代码

```java
public static class Bitset {
    public int[] set;

    public Bitset(int n) {
        set = new int[(n + 31) / 32];
    }

    public void add(int num)    { set[num / 32] |= 1 << (num % 32); }
    public void remove(int num) { set[num / 32] &= ~(1 << (num % 32)); }
    public void reverse(int num){ set[num / 32] ^= 1 << (num % 32); }

    public boolean contains(int num) {
        return ((set[num / 32] >> (num % 32)) & 1) == 1;
    }
}
```
