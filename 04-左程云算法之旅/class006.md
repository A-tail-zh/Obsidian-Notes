# Class 006 - 二分查找

## 课程主旨

系统讲解**二分查找及其变体**，包括有序数组中的存在性判断、找最左位置、找最右位置，以及无序数组的峰值元素问题。

## 知识点

### 1. 有序数组中是否存在某个数字

标准二分查找模板。核心：`while (l <= r)`，每次算中点，根据比较收缩边界。

### 2. 有序数组中找 >= num 的最左位置

**关键技巧**：用 `ans` 记录满足条件的位置，命中后继续向左搜索。

```java
// 中点计算三种写法
m = (l + r) / 2;           // 可能溢出
m = l + (r - l) / 2;       // 安全
m = l + ((r - l) >> 1);    // 安全+位运算优化
```

### 3. 有序数组中找 <= num 的最右位置

与最左对称：命中后 `ans = m; l = m + 1` 继续向右搜索。

### 4. 峰值元素（无序数组 O(log n)）

**题目**：相邻元素不相等，`nums[-1] = nums[n] = -∞`，找任意一个峰值。

**思路**：
- 先检查两端是否为峰值
- 中间二分：如果 `arr[m-1] > arr[m]`，峰值在左侧；如果 `arr[m] < arr[m+1]`，峰值在右侧；否则 m 就是峰值

### 四种二分模板对比

| 场景 | 条件 | 命中后操作 | 返回 |
|------|------|-----------|------|
| 存在性判断 | arr[m] == num | 直接返回true | bool |
| 找>=num最左 | arr[m] >= num | ans=m; r=m-1 | ans |
| 找<=num最右 | arr[m] <= num | ans=m; l=m+1 | ans |
| 找峰值 | arr[m]局部趋势 | 根据趋势收缩 | m |

## 左程云心法要点

1. **二分查找的核心不是具体写法，而是范围缩小的逻辑**：不同的条件/操作对应不同的二分变体
2. **中点计算用 `l + ((r - l) >> 1)`**：防溢出，位运算快
3. **峰值问题展示了"无序也能二分"**：只要有单调性趋势就能二分，不一定要求整体有序
4. **ans变量记录是二分变体的重要技巧**：边搜索边记录满足条件的最后一个位置

## 核心代码

```java
// 存在性判断
public static boolean exist(int[] arr, int num) {
    int l = 0, r = arr.length - 1, m;
    while (l <= r) {
        m = (l + r) / 2;
        if (arr[m] == num) return true;
        else if (arr[m] > num) r = m - 1;
        else l = m + 1;
    }
    return false;
}

// >=num的最左位置
public static int findLeft(int[] arr, int num) {
    int l = 0, r = arr.length - 1, m, ans = -1;
    while (l <= r) {
        m = l + ((r - l) >> 1);
        if (arr[m] >= num) { ans = m; r = m - 1; }
        else l = m + 1;
    }
    return ans;
}

// 峰值元素（无序二分）
public static int findPeakElement(int[] arr) {
    int n = arr.length;
    if (n == 1) return 0;
    if (arr[0] > arr[1]) return 0;
    if (arr[n-1] > arr[n-2]) return n-1;
    int l = 1, r = n - 2, m, ans = -1;
    while (l <= r) {
        m = (l + r) / 2;
        if (arr[m-1] > arr[m]) r = m - 1;
        else if (arr[m] < arr[m+1]) l = m + 1;
        else { ans = m; break; }
    }
    return ans;
}
```
