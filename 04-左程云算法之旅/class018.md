# Class 018 - 二叉树非递归遍历

## 课程主旨

用**迭代（非递归）方式**实现二叉树的先序、中序、后序遍历。后序遍历特别给出两种方法：双栈法和单栈法。

## 知识点

### 1. 先序遍历（非递归）

**思路**：栈模拟递归。先将头压栈，每次弹出后按"先右后左"顺序压入子节点。

```
stack.push(head)
while stack非空:
    cur = stack.pop()
    处理cur
    if cur.right != null: stack.push(cur.right)
    if cur.left != null:  stack.push(cur.left)
```

### 2. 中序遍历（非递归）

**思路**：一路向左压栈，弹出一个处理后转向右子树。

```
while stack非空或head非空:
    if head != null:
        stack.push(head)
        head = head.left   // 一路向左
    else:
        head = stack.pop()
        处理head
        head = head.right  // 转向右子树
```

### 3. 后序遍历（非递归）- 双栈法

先序是"头-左-右"，只需改为"头-右-左"入collect栈，再从collect弹出就是"左-右-头"。

```
stack.push(head)
while stack非空:
    cur = stack.pop()
    collect.push(cur)        // 不打印，入收集栈
    if cur.left != null:  stack.push(cur.left)
    if cur.right != null: stack.push(cur.right)
// 最后从collect弹出打印
```

### 4. 后序遍历（非递归）- 单栈法

用 h 记录上一次打印的节点，根据 h 与栈顶左右子节点关系判断能否打印。

## 左程云心法要点

1. **先序遍历压栈顺序是"先右后左"**：因为栈是后进先出
2. **中序遍历需要"一路向左"**：这是面试高频手写题
3. **后序双栈法本质是"修改先序+反转"**：先序变"头-右-左"，收集后反转得"左-右-头"
4. **单栈后序用h标记上次打印节点**：判断左右子树是否已处理

## 核心代码

```java
// 先序非递归
public static void preOrder(TreeNode head) {
    if (head != null) {
        Stack<TreeNode> stack = new Stack<>();
        stack.push(head);
        while (!stack.isEmpty()) {
            head = stack.pop();
            System.out.print(head.val + " ");
            if (head.right != null) stack.push(head.right);
            if (head.left != null) stack.push(head.left);
        }
    }
}

// 中序非递归
public static void inOrder(TreeNode head) {
    if (head != null) {
        Stack<TreeNode> stack = new Stack<>();
        while (!stack.isEmpty() || head != null) {
            if (head != null) {
                stack.push(head);
                head = head.left;
            } else {
                head = stack.pop();
                System.out.print(head.val + " ");
                head = head.right;
            }
        }
    }
}

// 后序双栈法
public static void posOrderTwoStacks(TreeNode head) {
    if (head != null) {
        Stack<TreeNode> stack = new Stack<>();
        Stack<TreeNode> collect = new Stack<>();
        stack.push(head);
        while (!stack.isEmpty()) {
            head = stack.pop();
            collect.push(head);
            if (head.left != null) stack.push(head.left);
            if (head.right != null) stack.push(head.right);
        }
        while (!collect.isEmpty())
            System.out.print(collect.pop().val + " ");
    }
}
```
