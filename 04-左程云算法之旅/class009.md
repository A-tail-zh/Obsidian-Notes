# Class 009 - 按值传递/按引用传递与链表反转

## 课程主旨

从**堆栈角度**解释Java中的按值传递与按引用传递，并基于此理解链表节点的操作。在此基础上讲解单链表和双链表的反转。

## 知识点

### 1. 按值传递 vs 按引用传递

| 类型 | 传递方式 | 示例 |
|------|---------|------|
| 基本类型（int/long/byte/...）| 按值传递 | `f(a)` 不改变外部的a |
| String | 按值传递 | 不可变 |
| 其他类型（数组/对象）| 按引用传递 | 传的是引用的拷贝，但指向同一对象 |

### 2. 关键区别

```java
// g1：修改了引用本身的指向 → 不影响外部
public static void g1(Number b) { b = null; }

// g2：通过引用修改了对象的内容 → 影响外部
public static void g2(Number b) { b.val = 6; }
```

### 3. 单链表反转

**核心逻辑**：三指针遍历
```
pre ← null
while (head != null):
    next = head.next   // 保存下一个
    head.next = pre    // 反转指针
    pre = head         // pre前移
    head = next        // head前移
return pre
```

### 4. 双链表反转

与单链表类似，但需要同时处理 `last` 指针：
```java
head.last = next;  // 原来的next变成last
head.next = pre;   // 原来的pre变成next
```

## 左程云心法要点

1. **从堆栈视角理解链表**：画堆栈图，每个节点是一个对象在堆上，引用变量在栈上
2. **引用传递的本质**：传的是引用的拷贝，所以 `b = null` 不影响外部，但 `b.val = 6` 影响
3. **链表反转是面试高频题**：必须在白板上闭眼写，随手写出
4. **反转链表的三指针法**：pre、head、next 三个指针接力，是经典模板

## 核心代码

```java
// 单链表反转
public static ListNode reverseList(ListNode head) {
    ListNode pre = null;
    ListNode next = null;
    while (head != null) {
        next = head.next;
        head.next = pre;
        pre = head;
        head = next;
    }
    return pre;
}

// 双链表反转
public static DoubleListNode reverseDoubleList(DoubleListNode head) {
    DoubleListNode pre = null, next = null;
    while (head != null) {
        next = head.next;
        head.next = pre;
        head.last = next;   // 关键：原来的next变成last
        pre = head;
        head = next;
    }
    return pre;
}
```
