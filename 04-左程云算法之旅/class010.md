# Class 010 - 合并两个有序链表

## 课程主旨

讲解LeetCode经典题**合并两个有序链表**，这是链表操作的基础题型，也是后续合并K个有序链表的前置知识。

## 知识点

### 解题思路

1. **选取头节点**：两个链表头中较小的作为新链表头
2. **双指针遍历**：cur1、cur2 分别指向两个链表的当前节点
3. **pre指针串联**：每次选较小的节点接在pre后面
4. **处理剩余**：一个链表遍历完后，直接把另一个链表剩余部分接上

```
head1: 1 → 3 → 5
head2: 2 → 4 → 6
结果:   1 → 2 → 3 → 4 → 5 → 6
```

### 边界处理

- 任一链表为空，直接返回另一个
- 头节点的选择决定了cur1和cur2的初始指向

## 左程云心法要点

1. **头节点先取下来**：`ListNode head = head1.val <= head2.val ? head1 : head2;`，简化后续逻辑
2. **pre指针跟踪末尾**：始终保持pre指向已合并部分的最后一个节点
3. **最后别忘了接剩余部分**：`pre.next = cur1 != null ? cur1 : cur2;`

## 核心代码

```java
public static ListNode mergeTwoLists(ListNode head1, ListNode head2) {
    if (head1 == null || head2 == null) {
        return head1 == null ? head2 : head1;
    }
    ListNode head = head1.val <= head2.val ? head1 : head2;
    ListNode cur1 = head.next;
    ListNode cur2 = head == head1 ? head2 : head1;
    ListNode pre = head;
    while (cur1 != null && cur2 != null) {
        if (cur1.val <= cur2.val) {
            pre.next = cur1;
            cur1 = cur1.next;
        } else {
            pre.next = cur2;
            cur2 = cur2.next;
        }
        pre = pre.next;
    }
    pre.next = cur1 != null ? cur1 : cur2;
    return head;
}
```
