# Class 023 - 随机快速排序

## 课程主旨

正式讲解**快速排序**，包括经典版（两区域）和改进版（三区域/荷兰国旗）。重点强调**随机选取pivot**的重要性。

## 知识点

### 1. 经典快排（不推荐）

**划分**：`<=x` 放左边，`>x` 放右边。返回等于x区域的最后一个位置。

```java
// 划分为 <=x | >x 两个区域
public static int partition1(int l, int r, int x) {
    int a = l, xi = 0;
    for (int i = l; i <= r; i++) {
        if (arr[i] <= x) {
            swap(a, i);
            if (arr[a] == x) xi = a;  // 记录x的位置
            a++;
        }
    }
    swap(xi, a - 1);  // 确保<=x区域最后一个数是x
    return a - 1;
}
```

### 2. 改进版快排 - 荷兰国旗（推荐）

**划分**：`<x` 放左边，`==x` 放中间，`>x` 放右边。

```java
public static void partition2(int l, int r, int x) {
    first = l; last = r; int i = l;
    while (i <= last) {
        if (arr[i] == x) i++;
        else if (arr[i] < x) swap(first++, i++);
        else swap(i, last--);
    }
}
// 结果：first ~ last 是 ==x 区域
```

### 3. 为什么必须随机

- 不随机：每次选最后一个元素作为pivot，已有序数组退化为 O(n²)
- 随机后：概率上收敛到 O(n log n)
- **代价**：随机这一次常数时间较大，但值得

### 4. 全局变量问题

```java
// 防止递归覆盖全局变量
int left = first;
int right = last;
quickSort2(l, left - 1);
quickSort2(right + 1, r);
```

## 左程云心法要点

1. **经典版不推荐**：容易爆栈（洛谷测试会出错），且不能处理大量重复元素
2. **改进版是面试标准答案**：荷兰国旗三路划分
3. **随机是快排的灵魂**：`arr[l + (int)(Math.random() * (r - l + 1))]`
4. **用临时变量保护全局变量**：递归底层会覆盖first/last
5. **荷兰国旗的while条件**：`i <= last`，不是 `i <= r`

## 核心代码

```java
// 改进版快排
public static void quickSort2(int l, int r) {
    if (l >= r) return;
    int x = arr[l + (int)(Math.random() * (r - l + 1))];
    partition2(l, r, x);
    int left = first, right = last;
    quickSort2(l, left - 1);
    quickSort2(right + 1, r);
}

// 荷兰国旗划分
public static int first, last;
public static void partition2(int l, int r, int x) {
    first = l; last = r; int i = l;
    while (i <= last) {
        if (arr[i] == x) i++;
        else if (arr[i] < x) swap(first++, i++);
        else swap(i, last--);
    }
}
```
