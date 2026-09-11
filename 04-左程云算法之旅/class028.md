# Class 028 - 基数排序

## 课程主旨

讲解**基数排序（Radix Sort）**——一种非比较型排序算法，时间复杂度 O(n)，空间复杂度 O(n + BASE)。

## 知识点

### 1. 基数排序原理

按数字的每一位（个位→十位→百位...）依次进行**稳定排序**。

```
核心步骤（每轮）:
1. 统计每个数字出现的次数 → cnts
2. cnts处理为前缀和 → 确定每个数字的最终位置
3. 从右往左遍历arr，根据cnts放入help对应位置
4. 将help拷回arr
```

### 2. 处理负数

```java
// 所有数减去最小值 → 转成非负数组
int min = arr[0];
for (int i = 1; i < n; i++) min = Math.min(min, arr[i]);
for (int i = 0; i < n; i++) arr[i] -= min;
// 排完序后再加回来
for (int i = 0; i < n; i++) arr[i] += min;
```

### 3. 关键技巧

**数字提取某一位**：`(arr[i] / offset) % BASE`

**前缀次数分区**：
```java
// cnts[i] 变成 <=i 的个数
for (int i = 1; i < BASE; i++)
    cnts[i] = cnts[i] + cnts[i - 1];
// 从右往左放置（保证稳定性）
help[--cnts[(arr[i] / offset) % BASE]] = arr[i];
```

### 4. 复杂度分析

| 指标 | 值 |
|------|-----|
| 时间 | O(n × 位数) ≈ O(n) |
| 空间 | O(n + BASE) |
| 稳定性 | 稳定 |

### 5. BASE可以自定义

不一定是10进制，可以设置 `BASE = 10` 或 `BASE = 1000` 等。BASE越大轮数越少但cnts数组越大。

## 左程云心法要点

1. **基数排序是非比较排序**：突破了比较排序 O(n log n) 的下界
2. **必须从右往左遍历**：保证稳定性，否则排序不一定正确
3. **负数处理：整体平移**：减最小值转非负，排完再加回来
4. **进制可以调**：在数据范围大、数据量也大时，增大BASE可减少轮数
5. **`--cnts[...]` 的前缀分区法**：经典技巧，计数排序也用

## 核心代码

```java
public static void radixSort(int[] arr, int n, int bits) {
    for (int offset = 1; bits > 0; offset *= BASE, bits--) {
        Arrays.fill(cnts, 0);
        for (int i = 0; i < n; i++)
            cnts[(arr[i] / offset) % BASE]++;
        for (int i = 1; i < BASE; i++)
            cnts[i] = cnts[i] + cnts[i - 1];
        for (int i = n - 1; i >= 0; i--)
            help[--cnts[(arr[i] / offset) % BASE]] = arr[i];
        for (int i = 0; i < n; i++)
            arr[i] = help[i];
    }
}
```
