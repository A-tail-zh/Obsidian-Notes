# Class 025 - 堆结构与堆排序

## 课程主旨

深入讲解**堆结构（大根堆）**和**堆排序**，包括两种建堆方式（O(n log n) vs O(n)）以及heapInsert和heapify操作。

## 知识点

### 1. 堆结构基础

**大根堆**：每个节点的值 ≥ 子节点的值。

- 父节点下标：`(i - 1) / 2`
- 左孩子：`i * 2 + 1`
- 右孩子：`i * 2 + 2`

### 2. heapInsert（向上调整）

新来的数放在末尾，不断与父节点比较，比父大就交换。

```java
// i位置的数向上调整
public static void heapInsert(int i) {
    while (arr[i] > arr[(i - 1) / 2]) {
        swap(i, (i - 1) / 2);
        i = (i - 1) / 2;
    }
}
```

### 3. heapify（向下调整）

i位置的数变小了，需要向下与最大孩子交换，直到恢复堆性质。

```java
public static void heapify(int i, int size) {
    int l = i * 2 + 1;
    while (l < size) {
        int best = l + 1 < size && arr[l + 1] > arr[l] ? l + 1 : l;
        best = arr[best] > arr[i] ? best : i;
        if (best == i) break;
        swap(best, i);
        i = best; l = i * 2 + 1;
    }
}
```

### 4. 两种建堆方式

| 方式 | 操作 | 复杂度 |
|------|------|--------|
| 从顶到底 | 逐一heapInsert | O(n log n) |
| 从底到顶 | 从n-1到0逐一heapify | O(n) |

### 5. 堆排序流程

```
1. 建堆（从底到顶 O(n)）
2. while (size > 1):
   - swap(0, --size)  // 把堆顶最大值移到末尾
   - heapify(0, size) // 调整剩余部分
3. 数组变为升序
```

## 左程云心法要点

1. **从底到顶建堆是O(n)**：这是堆结构最重要的性质之一，面试必考
2. **heapify选最大孩子**：先比左右孩子谁大，再和孩子中的胜者比
3. **堆排序空间O(1)**：原地排序，不需要额外数组
4. **虽然堆排序O(n log n)，但常数项比快排大**：因为每次heapify都要和两个子节点比较
5. **`(i - 1) / 2`求父节点**：整数除法自动向下取整

## 核心代码

```java
// 从底到顶建堆 + 排序
public static void heapSort2() {
    for (int i = n - 1; i >= 0; i--) heapify(i, n); // O(n)建堆
    int size = n;
    while (size > 1) {
        swap(0, --size);       // 最大值移到末尾
        heapify(0, size);      // 调整
    }
}
```
