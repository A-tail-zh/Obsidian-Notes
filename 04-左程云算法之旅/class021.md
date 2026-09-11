# Class 021 - 归并排序

## 课程主旨

正式讲解**归并排序**的递归版和非递归版，包括ACM和LeetCode两种实现风格。Master公式分析复杂度为 O(n log n)。

## 知识点

### 1. 归并排序核心思想

**分治**：将数组一分为二，左右分别排序，然后合并两个有序数组。

### 2. 递归版

```java
public static void mergeSort1(int l, int r) {
    if (l == r) return;           // base case
    int m = (l + r) / 2;
    mergeSort1(l, m);             // 左半排序
    mergeSort1(m + 1, r);         // 右半排序
    merge(l, m, r);               // 合并
}
// T(n) = 2 * T(n/2) + O(n)
// a=2, b=2, c=1 → O(n log n)
```

### 3. 非递归版

自底向上，步长倍增：step从1开始，每次翻倍，合并相邻两个长度为step的有序段。

```java
for (int step = 1; step < n; step <<= 1) {
    // l: 左组起点, m: 左组终点, r: 右组终点
    l = 0;
    while (l < n) {
        m = l + step - 1;
        if (m + 1 >= n) break;       // 没有右组了
        r = Math.min(l + (step << 1) - 1, n - 1);
        merge(l, m, r);
        l = r + 1;
    }
}
```

### 4. merge过程

双指针合并两个有序数组，用help辅助数组暂存。

```
a从左往右，b从左往右，谁小拷贝谁
```

## 左程云心法要点

1. **归并排序空间复杂度O(n)**：需要help数组辅助
2. **非递归版比递归版常数时间好**：递归调用有栈开销
3. **`<=`确保稳定性**：`arr[a] <= arr[b]` 用等于号保证先拷贝左边的
4. **非递归版step翻倍**：`step <<= 1` 每次乘2
5. **merge前判断m+1>=n**：防止只有左组没有右组

## 核心代码

```java
public static void merge(int l, int m, int r) {
    int i = l, a = l, b = m + 1;
    while (a <= m && b <= r) {
        help[i++] = arr[a] <= arr[b] ? arr[a++] : arr[b++];
    }
    while (a <= m) help[i++] = arr[a++];
    while (b <= r) help[i++] = arr[b++];
    for (i = l; i <= r; i++) arr[i] = help[i];
}
```
