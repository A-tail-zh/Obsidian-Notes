# Class 037 - 二叉树高频题集（二）

## 课程主旨

继续二叉树进阶题目：最近公共祖先、二叉树路径和、平衡二叉树判断、二叉搜索树验证与修剪、打家劫舍III。

## 知识点

### 1. 二叉树的最近公共祖先（LCA）

**递归思路**：后序遍历，遇到p返回p，遇到q返回q。如果左右子树都有返回值，当前节点就是LCA；否则返回非null的一侧。

### 2. 二叉搜索树的最近公共祖先

**利用BST性质**：如果p、q的值都小于当前节点 → 去左子树；都大于 → 去右子树；一个小于一个大于 → 当前节点就是LCA。

### 3. 路径总和 II

**回溯法**：DFS遍历，维护当前路径列表。到达叶子节点时判断和是否等于target，等于则加入结果。

### 4. 平衡二叉树判断

**后序遍历**：返回子树高度，同时判断左右子树高度差是否 > 1。用-1表示"已经不平衡"。

### 5. 验证二叉搜索树

**中序遍历**：BST的中序遍历是严格递增序列。也可以递归传递[min, max]范围。

### 6. 修剪二叉搜索树

**递归**：如果当前节点 < low → 修剪右子树并返回；如果 > high → 修剪左子树并返回；否则同时修剪左右子树。

### 7. 打家劫舍 III

**树形DP**：每个节点返回两个值——偷当前节点的最大收益、不偷当前节点的最大收益。

```java
// 状态转移
int rob = node.val + left[1] + right[1];    // 偷当前：子节点不能偷
int notRob = max(left[0], left[1]) + max(right[0], right[1]); // 不偷：子节点可偷可不偷
```

## 左程云心法要点

1. **LCA问题用后序遍历**：左右子树都返回信息，在父节点汇总
2. **BST的LCA更简单**：利用有序性质，一次遍历即可
3. **平衡二叉树用-1标记**：子树不平衡返回-1，逐层传递
4. **树形DP是二叉树难题的主流解法**：每个节点返回一个"信息体"，父节点汇总

## 核心代码

```java
// LCA通用解法
public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
    if (root == null || root == p || root == q) return root;
    TreeNode left = lowestCommonAncestor(root.left, p, q);
    TreeNode right = lowestCommonAncestor(root.right, p, q);
    if (left != null && right != null) return root;
    return left != null ? left : right;
}

// 平衡二叉树判断
public int height(TreeNode root) {
    if (root == null) return 0;
    int lh = height(root.left);
    int rh = height(root.right);
    if (lh == -1 || rh == -1 || Math.abs(lh - rh) > 1) return -1;
    return Math.max(lh, rh) + 1;
}
```
