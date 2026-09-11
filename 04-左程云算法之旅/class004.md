# Class 004 - 选择/冒泡/插入排序

## 课程主旨

讲解三种基础 O(n²) 排序算法：选择排序、冒泡排序、插入排序。虽时间复杂度不优，却是理解排序思想、建立算法直觉的必经之路。

## 知识点

### 1. 选择排序

**思路**：i 从 0 到 n-2，每次在 `i~n-1` 范围内找最小值的下标，与 i 位置交换。

**复杂度**：时间 O(n²)，空间 O(1)，**不稳定**

```
每轮确定一个位置的最小值 → 与当前位置交换
```

### 2. 冒泡排序

**思路**：end 从 n-1 到 1，每次 0~end 范围内两两比较，大的往后冒。

**复杂度**：时间 O(n²)，空间 O(1)，**稳定**（相等不交换）

```
每轮把最大值"冒"到最后 → end 前移
```

### 3. 插入排序

**思路**：i 从 1 到 n-1，将 arr[i] 插入前方已有序区间中的正确位置。

**复杂度**：时间 O(n²)，空间 O(1)，**稳定**；最好情况（已有序）O(n)

```
类似打牌时整理手牌：新牌向前找到合适位置插入
```

### 三种排序对比

| 排序 | 最好 | 最坏 | 平均 | 稳定 | 核心操作 |
|------|------|------|------|------|---------|
| 选择 | O(n²) | O(n²) | O(n²) | 否 | 选最小 |
| 冒泡 | O(n) | O(n²) | O(n²) | 是 | 两两交换 |
| 插入 | O(n) | O(n²) | O(n²) | 是 | 向前插入 |

## 左程云心法要点

1. **插入排序是三者中最重要的**：虽然都是O(n²)，但插入排序常数项最小，且在小数据量或基本有序时表现优秀
2. **稳定性理解**：冒泡和插入是稳定的（相等不交换），选择是不稳定的
3. **这些排序为后续高级排序打基础**：归并、快排、堆排都建立在这些基本操作之上

## 核心代码

```java
// 选择排序
public static void selectionSort(int[] arr) {
    if (arr == null || arr.length < 2) return;
    for (int minIndex, i = 0; i < arr.length - 1; i++) {
        minIndex = i;
        for (int j = i + 1; j < arr.length; j++)
            if (arr[j] < arr[minIndex]) minIndex = j;
        swap(arr, i, minIndex);
    }
}

// 冒泡排序
public static void bubbleSort(int[] arr) {
    if (arr == null || arr.length < 2) return;
    for (int end = arr.length - 1; end > 0; end--)
        for (int i = 0; i < end; i++)
            if (arr[i] > arr[i + 1]) swap(arr, i, i + 1);
}

// 插入排序
public static void insertionSort(int[] arr) {
    if (arr == null || arr.length < 2) return;
    for (int i = 1; i < arr.length; i++)
        for (int j = i - 1; j >= 0 && arr[j] > arr[j + 1]; j--)
            swap(arr, j, j + 1);
}
```
