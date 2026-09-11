# Class 013 - 队列、栈与循环队列

## 课程主旨

讲解**队列和栈**的基本结构，从Java内置实现到数组手动实现。重点介绍**循环队列**的设计，这是面试高频题。

## 知识点

### 1. 队列（Queue）

- **FIFO**：先进先出
- Java内置：`LinkedList` 实现（双向链表，常数操作慢）
- 数组实现：`l` 和 `r` 指针，`[l, r)` 区间，常数时间好

```java
// 数组队列 - 确定总操作次数不超过n
public void offer(int num) { queue[r++] = num; }
public int poll() { return queue[l++]; }
public boolean isEmpty() { return l == r; }
public int size() { return r - l; }
```

### 2. 栈（Stack）

- **LIFO**：后进先出
- Java内置：`Stack` 类（动态数组，常数时间不好）
- 数组实现：`size` 指针，空间可复用

```java
// 数组栈 - 同时在栈内元素不超过n
public void push(int num) { stack[size++] = num; }
public int pop() { return stack[--size]; }
public int peek() { return stack[size - 1]; }
```

### 3. 循环队列

**核心设计**：用数组 + `l`, `r`, `size`, `limit` 四个变量。

| 变量 | 含义 |
|------|------|
| `limit` | 队列容量上限k |
| `size` | 当前元素个数 |
| `l` | 队头位置 |
| `r` | 下一个入队位置 |

**关键技巧**：下标循环
```java
r = r == limit - 1 ? 0 : (r + 1);  // r后移，到头则回0
l = l == limit - 1 ? 0 : (l + 1);  // l后移，到头则回0
```

## 左程云心法要点

1. **笔试用数组实现队列/栈**：常数时间好，前提是数据量明确
2. **`size` 变量是循环队列的灵魂**：有了size就不用浪费一个位置来区分空/满
3. **循环队列的Rear()**：尾部是 `r == 0 ? limit-1 : r-1`，注意处理r在0的情况
4. **实际刷题优先数组版**：性能好、思路清晰

## 核心代码

```java
// 循环队列
class MyCircularQueue {
    public int[] queue;
    public int l, r, size, limit;

    public MyCircularQueue(int k) {
        queue = new int[k];
        l = r = size = 0;
        limit = k;
    }

    public boolean enQueue(int value) {
        if (isFull()) return false;
        queue[r] = value;
        r = r == limit - 1 ? 0 : (r + 1);
        size++;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) return false;
        l = l == limit - 1 ? 0 : (l + 1);
        size--;
        return true;
    }

    public int Front() { return isEmpty() ? -1 : queue[l]; }
    public int Rear() {
        if (isEmpty()) return -1;
        int last = r == 0 ? (limit - 1) : (r - 1);
        return queue[last];
    }
    public boolean isEmpty() { return size == 0; }
    public boolean isFull() { return size == limit; }
}
```
