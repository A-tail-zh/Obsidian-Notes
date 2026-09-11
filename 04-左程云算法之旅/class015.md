# Class 015 - 最小栈

## 课程主旨

设计一个支持 `push`、`pop`、`top`、`getMin`（常数时间获取最小值）的**最小栈**。

## 知识点

### 解题思路

**双栈/双数组**：一个存数据，一个同步存当前最小值。

```
push(3): data=[3], min=[3]
push(2): data=[3,2], min=[3,2]  ← min栈压入min(2, 3)=2
push(5): data=[3,2,5], min=[3,2,2] ← min栈压入min(5, 2)=2
getMin() → 2
pop(): data=[3,2], min=[3,2]
getMin() → 2
```

### 两种实现

| 实现 | 优点 | 缺点 |
|------|------|------|
| Stack版本 | 简洁，无容量限制 | 常数时间稍差 |
| 数组版本 | 常数时间好 | 需要预估最大容量 |

### 空间优化（数组版）

```java
if (size == 0 || val <= min[size - 1]) {
    min[size] = val;       // 新最小值
} else {
    min[size] = min[size - 1]; // 复用上一个最小值
}
```

## 左程云心法要点

1. **双栈/双数组同步维护**：data和min始终保持相同size，push和pop同步操作
2. **数组版需要预估容量**：通过几次提交实验出leetcode测试数据量
3. **getMin的核心思想**：空间换时间，用一个辅助结构记录每个状态下的最小值

## 核心代码

```java
// 数组版最小栈
class MinStack2 {
    public final int MAXN = 8001;
    public int[] data, min;
    int size;

    public MinStack2() {
        data = new int[MAXN]; min = new int[MAXN]; size = 0;
    }

    public void push(int val) {
        data[size] = val;
        if (size == 0 || val <= min[size - 1])
            min[size] = val;
        else
            min[size] = min[size - 1];
        size++;
    }

    public void pop() { size--; }
    public int top() { return data[size - 1]; }
    public int getMin() { return min[size - 1]; }
}
```
