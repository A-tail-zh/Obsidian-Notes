# Class 035 - 数据结构设计题

## 课程主旨

讲解**高级数据结构设计题**：带setAll的哈希表、LRU缓存、O(1)插入删除随机获取、数据流中位数、最大频率栈、全O(1)数据结构。

## 知识点

### 1. 带 setAll 的哈希表

**需求**：支持put/get/setAll操作，且setAll必须是O(1)。

**思路**：加一个全局时间戳。setAll时记录全局值和当前时间戳。get时比较put时间和setAll时间，返回更晚的那个。

### 2. LRU 缓存

**需求**：get和put都是O(1)，容量满时淘汰最久未使用的。

**思路**：双向链表 + HashMap。链表维护访问顺序，Map支持O(1)定位。

### 3. O(1) 插入删除随机获取

**思路**：HashMap + ArrayList。insert时同时更新两个结构；remove时用最后一个元素替换被删元素（保证ArrayList O(1)删除）；random直接ArrayList随机索引。

### 4. 数据流中位数

**思路**：大根堆（存较小一半）+ 小根堆（存较大一半）。保持两个堆的大小差≤1，中位数从堆顶获取。

### 5. 最大频率栈

**思路**：HashMap记录频率，HashMap<Integer, Stack> 按频率存储元素。

### 6. 全O(1)数据结构（All O'one）

**需求**：inc(key)/dec(key)/getMaxKey()/getMinKey() 全O(1)。

**思路**：双向链表节点代表一个频率值，每个节点挂一个HashSet存储该频率的所有key。

## 左程云心法要点

1. **时间戳是setAll的标准解法**：避免真实修改所有值
2. **LRU是面试最高频设计题**：双向链表+HashMap必须刻在脑子里
3. **ArrayList尾部替换实现O(1)删除**：这是"O(1)插入删除随机"的核心技巧
4. **双堆维护中位数**：大小根堆各维护一半数据

## 核心代码

```java
// LRU核心结构
class LRUCache {
    class Node { int key, val; Node prev, next; }
    Map<Integer, Node> map;
    Node head, tail; // 头尾哨兵
    int capacity;
}

// 双堆中位数
PriorityQueue<Integer> maxHeap; // 较小一半，大根堆
PriorityQueue<Integer> minHeap; // 较大一半，小根堆
```
