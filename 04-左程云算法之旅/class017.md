# Class 017 - 二叉树与递归序

## 课程主旨

引入**二叉树**概念，通过**递归序**解释二叉树遍历的本质，并实现递归版的先序、中序、后序遍历。

## 知识点

### 1. 递归序（Recursive Order）

每个节点在递归过程中会被访问**三次**：

```
f(head) {
    if (head == null) return;
    // 1. 第一次访问
    f(head.left);
    // 2. 第二次访问
    f(head.right);
    // 3. 第三次访问
}
```

### 2. 三种遍历的本质

| 遍历 | 打印时机 | 简称 | 规律 |
|------|---------|------|------|
| 先序 | 第1次访问时 | 头-左-右 | 1→2→4→5→3→6→7 |
| 中序 | 第2次访问时 | 左-头-右 | 4→2→5→1→6→3→7 |
| 后序 | 第3次访问时 | 左-右-头 | 4→5→2→6→7→3→1 |

### 3. 二叉树节点定义

```java
public static class TreeNode {
    public int val;
    public TreeNode left;
    public TreeNode right;
}
```

## 左程云心法要点

1. **递归序是理解二叉树遍历的钥匙**：每个节点被访问三次，在不同时机打印得到不同遍历结果
2. **先/中/后序遍历本质上只差一行打印的位置**
3. **前中后序的命名**：先=头在最先，中=头在中间，后=头在最后
4. **递归函数是不断压栈弹栈的过程**：理解递归要从栈的角度去思考

## 核心代码

```java
// 递归序框架
public static void f(TreeNode head) {
    if (head == null) return;
    // 1 - 先序位置
    f(head.left);
    // 2 - 中序位置
    f(head.right);
    // 3 - 后序位置
}

// 先序遍历递归版
public static void preOrder(TreeNode head) {
    if (head == null) return;
    System.out.print(head.val + " ");
    preOrder(head.left);
    preOrder(head.right);
}

// 中序遍历递归版
public static void inOrder(TreeNode head) {
    if (head == null) return;
    inOrder(head.left);
    System.out.print(head.val + " ");
    inOrder(head.right);
}

// 后序遍历递归版
public static void posOrder(TreeNode head) {
    if (head == null) return;
    posOrder(head.left);
    posOrder(head.right);
    System.out.print(head.val + " ");
}
```
