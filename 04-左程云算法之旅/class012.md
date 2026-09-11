# Class 012 - 链表分隔

## 课程主旨

LeetCode题**分隔链表**：将链表按值x分为左右两个区域（< x 和 >= x），保持相对顺序不变。

## 知识点

### 解题思路

1. **双区维护**：用 leftHead/leftTail 和 rightHead/rightTail 分别维护两个分区
2. **节点摘除**：遍历原链表时，先取 `next = head.next`，再将 `head.next = null` 切断
3. **分区拼接**：遍历完成后，leftTail.next = rightHead

### 关键技巧：节点摘除

```java
next = head.next;   // 保存下一个
head.next = null;   // 摘除当前节点
// 然后将head挂到对应分区尾部
```

### 边界处理

- 左侧为空：直接返回rightHead
- 右侧为空：leftTail.next = null（但rightHead已经是null，拼接无影响）

## 左程云心法要点

1. **节点摘除是链表操作的重要技巧**：先保存next，再切断当前节点，避免污染
2. **双区维护法很实用**：比在原链表上交换值更优雅，而且保持稳定性
3. **拼接前注意判空**：左侧为空直接返回右侧

## 核心代码

```java
public static ListNode partition(ListNode head, int x) {
    ListNode leftHead = null, leftTail = null;   // < x
    ListNode rightHead = null, rightTail = null; // >= x
    ListNode next = null;
    while (head != null) {
        next = head.next;
        head.next = null;  // 摘除
        if (head.val < x) {
            if (leftHead == null) leftHead = head;
            else leftTail.next = head;
            leftTail = head;
        } else {
            if (rightHead == null) rightHead = head;
            else rightTail.next = head;
            rightTail = head;
        }
        head = next;
    }
    if (leftHead == null) return rightHead;
    leftTail.next = rightHead;
    return leftHead;
}
```
