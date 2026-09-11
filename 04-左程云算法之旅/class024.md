# Class 024 - 随机选择算法

## 课程主旨

利用**荷兰国旗划分**实现 O(n) 时间复杂度的随机选择算法，解决"无序数组中第K大元素"问题。

## 知识点

### 1. 随机选择算法（Randomized Select）

**核心思想**：利用快排的partition，随机选pivot，根据==x区域的位置判断目标在左半还是右半，**只走一侧**。

```
随机选pivot → 荷兰国旗划分 → 判断目标在哪一侧 → 只递归一侧
```

### 2. 时间复杂度分析

- 每次期望排除约一半数据
- 期望时间复杂度 O(n)
- 最坏 O(n²)（概率极低）

### 3. 第K大转换为第i小

```java
// 第K大 → 排序后下标 nums.length - k 的元素
public static int findKthLargest(int[] nums, int k) {
    return randomizedSelect(nums, nums.length - k);
}
```

### 4. 迭代写法

```java
for (int l = 0, r = arr.length - 1; l <= r;) {
    partition(arr, l, r, arr[l + (int)(Math.random() * (r - l + 1))]);
    if (i < first)        r = first - 1;     // 在左侧
    else if (i > last)    l = last + 1;      // 在右侧
    else { ans = arr[i]; break; }            // 命中
}
```

## 左程云心法要点

1. **O(n)时间选择算法**：面试常问，务必掌握
2. **只走一侧是O(n)的关键**：如果两侧都走就退化为O(n log n)
3. **迭代写法比递归更安全**：不会爆栈，且可以直接使用全局first/last无需拷贝
4. **虽然期望O(n)但常数项较大**：随机那一下代价不小

## 核心代码

```java
public static int randomizedSelect(int[] arr, int i) {
    int ans = 0;
    for (int l = 0, r = arr.length - 1; l <= r;) {
        partition(arr, l, r, arr[l + (int)(Math.random() * (r - l + 1))]);
        if (i < first)       r = first - 1;
        else if (i > last)   l = last + 1;
        else { ans = arr[i]; break; }
    }
    return ans;
}

// 荷兰国旗（复用）
public static int first, last;
public static void partition(int[] arr, int l, int r, int x) {
    first = l; last = r; int i = l;
    while (i <= last) {
        if (arr[i] == x) i++;
        else if (arr[i] < x) swap(arr, first++, i++);
        else swap(arr, i, last--);
    }
}
```
