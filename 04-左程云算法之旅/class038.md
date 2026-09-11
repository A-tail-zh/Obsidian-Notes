# Class 038 - 递归与回溯经典题

## 课程主旨

讲解**递归与回溯**的经典题目：子集、组合、排列（含去重）、递归逆序栈、递归排序栈、汉诺塔问题。

## 知识点

### 1. 子集（Subsequences）

**思路**：每个元素选/不选，递归生成所有子集。

### 2. 组合（Combinations）

**思路**：从1~n中选k个数。回溯，每次选择后缩小可选范围。

```java
// 回溯模板
void backtrack(int start, List<Integer> path) {
    if (path.size() == k) { result.add(new ArrayList<>(path)); return; }
    for (int i = start; i <= n; i++) {
        path.add(i);
        backtrack(i + 1, path);
        path.remove(path.size() - 1);
    }
}
```

### 3. 全排列（Permutations）

**思路**：回溯，用visited数组标记已使用的元素。

### 4. 全排列去重

**思路**：先排序，然后在同一层递归中跳过重复元素。

```java
if (i > 0 && nums[i] == nums[i-1] && !visited[i-1]) continue;
```

### 5. 递归逆序栈

**思路**：递归弹出栈底元素，逆序后再压入。

```
1. 递归拿到栈底元素
2. 递归逆序剩余栈
3. 将栈底元素压入栈顶
```

### 6. 递归排序栈

**思路**：类似插入排序。递归弹出栈顶，排序剩余栈，再将弹出的元素插入到正确位置。

### 7. 汉诺塔

**递归本质**：n个盘从A→C，借助B：
1. n-1个盘：A→B（借助C）
2. 第n个盘：A→C
3. n-1个盘：B→C（借助A）

**最优步数**：2^n - 1

## 左程云心法要点

1. **回溯法的本质是DFS + 状态恢复**：递归前做选择，递归后撤销选择
2. **排列去重先排序**：同层跳过 `nums[i] == nums[i-1]`
3. **递归操作栈展示了递归的威力**：可以在递归过程中"暂存"元素
4. **汉诺塔是递归思想的巅峰**：把n的问题转化为n-1的问题

## 核心代码

```java
// 全排列回溯模板
void backtrack(int[] nums, boolean[] used, List<Integer> path) {
    if (path.size() == nums.length) {
        result.add(new ArrayList<>(path));
        return;
    }
    for (int i = 0; i < nums.length; i++) {
        if (used[i]) continue;
        // 去重：if (i>0 && nums[i]==nums[i-1] && !used[i-1]) continue;
        used[i] = true;
        path.add(nums[i]);
        backtrack(nums, used, path);
        path.remove(path.size() - 1);
        used[i] = false;
    }
}

// 汉诺塔
void hanoi(int n, char a, char b, char c) {
    if (n == 1) { move(a, c); return; }
    hanoi(n - 1, a, c, b);
    move(a, c);
    hanoi(n - 1, b, a, c);
}
```
