# Class 016 - 循环双端队列

## 课程主旨

设计**循环双端队列（Circular Deque）**，支持头尾插入删除。分别用Java内置Deque和数组手动实现。

## 知识点

### 循环双端队列设计

支持操作：`insertFront`、`insertLast`、`deleteFront`、`deleteLast`、`getFront`、`getRear`、`isEmpty`、`isFull`

### 数组实现关键

相比循环队列，双端队列的头插入和尾删除更复杂：

```java
// 头插入：l前移
l = l == 0 ? (limit - 1) : (l - 1);
deque[l] = value;

// 尾插入：r后移
r = r == limit - 1 ? 0 : (r + 1);
deque[r] = value;

// 头删除：l后移
l = (l == limit - 1) ? 0 : (l + 1);

// 尾删除：r前移
r = r == 0 ? (limit - 1) : (r - 1);
```

### 空队列的初始化

当队列为空时插入元素，需要将 l 和 r 都重置为0：
```java
if (isEmpty()) { l = r = 0; deque[0] = value; }
```

### 两种实现对比

| 实现 | 方式 | 性能 |
|------|------|------|
| MyCircularDeque1 | Java Deque(LinkedList) | 常数操作慢 |
| MyCircularDeque2 | 数组手动实现 | 常数操作快 |

## 左程云心法要点

1. **数组版常数时间好**：虽然leetcode数据量小看不出差异，但大厂笔试用数组版是更好的选择
2. **l和r的循环移动要写熟**：`(l == limit-1) ? 0 : (l+1)` 是循环队列的经典写法
3. **初始化空队列时要重置l和r**：防止历史数据干扰
4. **getFront和getRear直接从数组读**：头部是deque[l]，尾部是deque[r]

## 核心代码

```java
class MyCircularDeque2 {
    public int[] deque;
    public int l, r, size, limit;

    public MyCircularDeque2(int k) {
        deque = new int[k];
        l = r = size = 0;
        limit = k;
    }

    public boolean insertFront(int value) {
        if (isFull()) return false;
        if (isEmpty()) { l = r = 0; deque[0] = value; }
        else { l = l == 0 ? (limit - 1) : (l - 1); deque[l] = value; }
        size++; return true;
    }

    public boolean insertLast(int value) {
        if (isFull()) return false;
        if (isEmpty()) { l = r = 0; deque[0] = value; }
        else { r = r == limit - 1 ? 0 : (r + 1); deque[r] = value; }
        size++; return true;
    }

    public boolean deleteFront() {
        if (isEmpty()) return false;
        l = (l == limit - 1) ? 0 : (l + 1);
        size--; return true;
    }

    public boolean deleteLast() {
        if (isEmpty()) return false;
        r = r == 0 ? (limit - 1) : (r - 1);
        size--; return true;
    }

    public int getFront() { return isEmpty() ? -1 : deque[l]; }
    public int getRear() { return isEmpty() ? -1 : deque[r]; }
    public boolean isEmpty() { return size == 0; }
    public boolean isFull() { return size == limit; }
}
```
