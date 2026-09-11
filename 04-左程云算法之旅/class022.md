# Class 022 - 归并分治：小和问题与翻转对

## 课程主旨

利用**归并排序的分治过程**，在merge时顺便统计信息，解决小和问题和翻转对问题。展示"归并分治"的通用思想。

## 知识点

### 1. 小和问题

**定义**：数组中每个数左边比它小的数的累加和的总和。

```
数组 [1, 3, 4, 2, 5]
1左边没有 → 0
3左边比3小的: 1 → 1
4左边比4小的: 1,3 → 1+3=4
2左边比2小的: 1 → 1
5左边比5小的: 1,3,4,2 → 1+3+4+2=10
小和 = 0+1+4+1+10 = 16
```

**归并解法**：在merge时，对于右组的每个数，累加左组中 `<=` 它的所有数之和。

```java
// 跨左右产生的小和
for (int j = m + 1, i = l, sum = 0; j <= r; j++) {
    while (i <= m && arr[i] <= arr[j]) sum += arr[i++];
    ans += sum;
}
```

### 2. 翻转对问题

**定义**：如果 `i < j` 且 `nums[i] > 2 * nums[j]`，则称(i, j)为一个翻转对。

**归并解法**：在merge前先遍历左组，统计每个左组元素能产生多少翻转对。

```java
for (int i = l, j = m + 1; i <= m; i++) {
    while (j <= r && (long) arr[i] > (long) arr[j] * 2) j++;
    ans += j - m - 1;
}
```

### 3. 归并分治通用模式

```
1. 左半部分递归统计
2. 右半部分递归统计
3. 跨左右统计（merge过程中）
4. 正常merge保持有序
```

## 左程云心法要点

1. **小和问题注意溢出**：结果用long类型
2. **翻转对注意long转换**：`(long) arr[i] > (long) arr[j] * 2` 防止溢出
3. **统计和merge不要耦合太紧**：先统计、再merge，思路清晰
4. **归并分治的核心**：左有序、右有序 → 跨左右的信息可以O(n)统计

## 核心代码

```java
// 小和 - 递归+merge统计
public static long smallSum(int l, int r) {
    if (l == r) return 0;
    int m = (l + r) / 2;
    return smallSum(l, m) + smallSum(m + 1, r) + merge(l, m, r);
}

// 翻转对 - 递归+merge统计
public static int counts(int[] arr, int l, int r) {
    if (l == r) return 0;
    int m = (l + r) / 2;
    return counts(arr, l, m) + counts(arr, m + 1, r) + merge(arr, l, m, r);
}
```
