# Class 020 - 递归与Master公式

## 课程主旨

通过"求数组最大值"问题，深入讲解**递归的执行过程**和**Master公式**用于分析递归时间复杂度。

## 知识点

### 1. 递归求数组最大值

```java
// 分治思想：左边最大值 与 右边最大值 取max
public static int f(int[] arr, int l, int r) {
    if (l == r) return arr[l];   // base case
    int m = (l + r) / 2;
    int lmax = f(arr, l, m);
    int rmax = f(arr, m + 1, r);
    return Math.max(lmax, rmax);
}
```

递归过程类似二叉树后序遍历：先得到左子树结果，再得到右子树结果，最后汇总。

### 2. Master公式

对于形如 `T(n) = a * T(n/b) + O(n^c)` 的递归，复杂度为：

| 条件 | 复杂度 |
|------|--------|
| log_b(a) > c | O(n^{log_b(a)}) |
| log_b(a) < c | O(n^c) |
| log_b(a) = c | O(n^c * log n) |

**参数含义**：
- a：子问题调用次数
- n/b：子问题规模
- O(n^c)：除递归外的处理复杂度

### 3. 求最大值的Master分析

`T(n) = 2 * T(n/2) + O(1)`
- a=2, b=2, c=0
- log_2(2) = 1 > 0
- 复杂度：O(n¹) = O(n)

## 左程云心法要点

1. **递归基于是分治思想**：把大问题拆成小问题，分别解决后合并结果
2. **Master公式是分析递归复杂度的利器**：只要子问题规模相同（n/b），就能套公式
3. **递归画图理解**：用递归树理解递归展开和合并的过程
4. **Math.max 是O(1)**：合并两个结果的开销是常数

## 核心代码

```java
public static int maxValue(int[] arr) {
    return f(arr, 0, arr.length - 1);
}

public static int f(int[] arr, int l, int r) {
    if (l == r) return arr[l];  // base case：只剩下一个数
    int m = (l + r) / 2;
    int lmax = f(arr, l, m);      // 左半部分最大值
    int rmax = f(arr, m + 1, r);  // 右半部分最大值
    return Math.max(lmax, rmax);  // 合并
}
```
