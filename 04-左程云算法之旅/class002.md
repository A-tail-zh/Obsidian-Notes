# Class 002 - 随机函数与基尼系数实验

## 课程主旨

通过一个社会财富模拟实验，展示随机函数 `Math.random()` 的使用，同时引入**基尼系数**概念，让学员直观感受随机模拟的力量。

## 知识点

### 1. Math.random() 使用技巧

```java
// Math.random() → double → [0, 1) 等概率
// (int)(Math.random() * n) → 0 ~ n-1，等概率随机
// (int)(Math.random() * v) + 1 → 1 ~ v，等概率随机
other = (int) (Math.random() * n);
```

### 2. 实验描述

- 100人，每人初始100元
- 每轮每人拿出1元随机给一位其他人
- 没钱可以不给，但可以接收
- 运行100万轮后观察财富分布

### 3. 基尼系数

**定义**：衡量社会财富分配不均程度的指标，范围0~1。
- 0：完全平均
- 1：1人掌握全部财富
- 0.44：2022年世界平均水平
- 0.5以上：贫富差距极大，可能引发社会危机

**计算公式**：所有两两财富差的绝对值之和 ÷ (2 × 人数 × 总财富)

## 左程云心法要点

1. **随机函数是模拟利器**：通过大量随机模拟可以发现隐藏规律
2. **留出时间让学生跑实验**：培养对系统输出的敏感度
3. **等概率随机的写法要熟记**：`(int)(Math.random() * n)` 得到 0~n-1

## 核心代码

```java
// 随机给钱实验主逻辑
public static void experiment(int n, int t) {
    double[] wealth = new double[n];
    Arrays.fill(wealth, 100);
    boolean[] hasMoney = new boolean[n];
    for (int i = 0; i < t; i++) {
        Arrays.fill(hasMoney, false);
        for (int j = 0; j < n; j++) {
            if (wealth[j] > 0) hasMoney[j] = true;
        }
        for (int j = 0; j < n; j++) {
            if (hasMoney[j]) {
                int other = j;
                do {
                    other = (int) (Math.random() * n);
                } while (other == j);
                wealth[j]--;
                wealth[other]++;
            }
        }
    }
    // 排序后输出 + 计算基尼系数
}

// 基尼系数计算
public static double calculateGini(double[] wealth) {
    double sumOfAbsoluteDifferences = 0, sumOfWealth = 0;
    int n = wealth.length;
    for (int i = 0; i < n; i++) {
        sumOfWealth += wealth[i];
        for (int j = 0; j < n; j++) {
            sumOfAbsoluteDifferences += Math.abs(wealth[i] - wealth[j]);
        }
    }
    return sumOfAbsoluteDifferences / (2 * n * sumOfWealth);
}
```
