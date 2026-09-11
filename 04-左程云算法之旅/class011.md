# Class 011 - 两数相加（链表）

## 课程主旨

LeetCode经典题**链表两数相加**。两个数字以逆序链表存储，每位一个节点，求和的链表。

## 知识点

### 解题思路

1. **模拟加法**：同时遍历两个链表，逐位相加
2. **进位处理**：`carry = sum / 10`，当前位 `val = sum % 10`
3. **不等长处理**：短的链表后续视为0
4. **最后进位**：如果遍历完carry=1，补一个节点

```
输入: 2→4→3 (342)  +  5→6→4 (465)
输出: 7→0→8 (807)
```

### 技巧：for循环的灵活用法

```java
for (int sum, val;
     h1 != null || h2 != null;      // 终止条件
     h1 = h1 == null ? null : h1.next,  // 步进
     h2 = h2 == null ? null : h2.next)  // 步进
```

## 左程云心法要点

1. **for循环的步进可以很灵活**：可以在for的第三部分写多个步进语句
2. **教学用新节点**：实际可以复用老链表节省空间，但为了教学清晰使用新节点
3. **空指针安全**：`h1 == null ? 0 : h1.val` 是处理不等长链表的惯用写法

## 核心代码

```java
public static ListNode addTwoNumbers(ListNode h1, ListNode h2) {
    ListNode ans = null, cur = null;
    int carry = 0;
    for (int sum, val;
         h1 != null || h2 != null;
         h1 = h1 == null ? null : h1.next,
         h2 = h2 == null ? null : h2.next) {
        sum = (h1 == null ? 0 : h1.val) + (h2 == null ? 0 : h2.val) + carry;
        val = sum % 10;
        carry = sum / 10;
        if (ans == null) {
            ans = new ListNode(val);
            cur = ans;
        } else {
            cur.next = new ListNode(val);
            cur = cur.next;
        }
    }
    if (carry == 1) {
        cur.next = new ListNode(1);
    }
    return ans;
}
```
