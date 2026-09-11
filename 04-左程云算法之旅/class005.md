# Class 005 - 对数器与算法验证

## 课程主旨

介绍**对数器（Validator）**的概念和使用方法。对数器是验证算法正确性的利器——用暴力但正确的方法和优化算法对比大量随机测试用例，确保算法正确。

## 知识点

### 1. 对数器的工作流程

```
1. 生成随机数据（randomArray）
2. 拷贝多份数据（copyArray）
3. 用你的算法排序一份
4. 用暴力/已验证算法排序另一份
5. 比对结果是否相同（sameArray）
6. 重复大量测试（testTimes）
```

### 2. 随机数组生成

```java
// Math.random() * v → [0, v) 等概率小数
// (int)(Math.random() * v) → 0 ~ v-1 等概率
// (int)(Math.random() * v) + 1 → 1 ~ v 等概率
arr[i] = (int) (Math.random() * v) + 1;
```

### 3. 验证框架关键方法

| 方法 | 作用 |
|------|------|
| `randomArray(n, v)` | 生成长度n、值1~v的随机数组 |
| `copyArray(arr)` | 深拷贝数组 |
| `sameArray(arr1, arr2)` | 逐个比对数组是否相同 |

### 4. 测试参数

- N=200：随机数组最大长度
- V=1000：数字范围
- testTimes=50000：测试次数

## 左程云心法要点

1. **对数器是算法学习的核武器**：与其花大量时间在OJ上调试，不如自己写对数器快速验证
2. **随机范围要大、测试次数要多**：50000次测试才能有效覆盖各种边界
3. **出错时打印完整用例**：方便debug，把出错的例子带入每个方法逐行调试
4. **对数器是面试利器**：面试时现场写对数器展示你的工程素养

## 核心代码

```java
// 对数器主流程
for (int i = 0; i < testTimes; i++) {
    int n = (int) (Math.random() * N);
    int[] arr = randomArray(n, V);
    int[] arr1 = copyArray(arr);
    int[] arr2 = copyArray(arr);
    int[] arr3 = copyArray(arr);
    selectionSort(arr1);
    bubbleSort(arr2);
    insertionSort(arr3);
    if (!sameArray(arr1, arr2) || !sameArray(arr1, arr3)) {
        System.out.println("出错了!");
        // 打印出错用例，方便debug
    }
}

// 随机数组生成
public static int[] randomArray(int n, int v) {
    int[] arr = new int[n];
    for (int i = 0; i < n; i++)
        arr[i] = (int) (Math.random() * v) + 1;
    return arr;
}
```
