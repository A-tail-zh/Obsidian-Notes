# Class 001 - 语言转换与排序概览

## 课程主旨

本节并非正式讲解排序算法，而是展示**代码语言转换并不困难**。左老师用Java教学，但不同语言的学员理解思路后完全可以看懂代码。配合AI工具，语言障碍更不是问题。

## 知识点：排序算法全景预览

通过归并排序、随机快速排序、堆排序三种O(n log n)排序的Java实现，展示经典排序核心逻辑。后续课程会逐一深入讲解。

### 1. 归并排序（非递归版）

**核心思想**：自底向上，步长倍增。step从1开始，每次翻倍，将相邻两个长度为step的有序段合并。

**复杂度**：时间 O(n log n)，空间 O(n)（help数组）

### 2. 随机快速排序

**核心思想**：随机选取pivot进行划分，避免最坏情况。使用三路划分（荷兰国旗）：
- `< x` 放左边
- `== x` 放中间  
- `> x` 放右边

**关键心法**：随机这一下常数时间较大，但只有这一下随机，才能在概率上把快排复杂度收敛到 O(n log n)。

### 3. 堆排序

**核心思想**：从底到顶建堆O(n)，然后反复交换堆顶与末尾并heapify。

## 左程云心法要点

1. **语言不是障碍**：听懂思路之后，代码语言转换很简单；有了AI工具更不是问题
2. **随机的重要性**：快速排序必须随机选pivot，否则可能退化为O(n²)
3. **从底到顶建堆是O(n)**：比从顶到底O(n log n)更优

## 核心代码

```java
// 归并排序核心 - merge
public static void merge(int[] nums, int l, int m, int r) {
    int p1 = l, p2 = m + 1, i = l;
    while (p1 <= m && p2 <= r) {
        help[i++] = nums[p1] <= nums[p2] ? nums[p1++] : nums[p2++];
    }
    while (p1 <= m) help[i++] = nums[p1++];
    while (p2 <= r) help[i++] = nums[p2++];
    for (i = l; i <= r; i++) nums[i] = help[i];
}

// 快排三路划分（荷兰国旗）
public static void partition(int[] nums, int l, int r, int x) {
    first = l; last = r; int i = l;
    while (i <= last) {
        if (nums[i] == x) i++;
        else if (nums[i] < x) swap(nums, first++, i++);
        else swap(nums, i, last--);
    }
}

// 堆排序 - heapify
public static void heapify(int[] nums, int i, int s) {
    int l = i * 2 + 1;
    while (l < s) {
        int best = l + 1 < s && nums[l + 1] > nums[l] ? l + 1 : l;
        best = nums[best] > nums[i] ? best : i;
        if (best == i) break;
        swap(nums, best, i);
        i = best; l = i * 2 + 1;
    }
}
```
