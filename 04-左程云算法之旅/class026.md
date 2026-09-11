# Class 026 - 哈希表、有序表与堆

## 课程主旨

讲解Java中**HashSet/HashMap**（哈希表）和**TreeSet/TreeMap**（有序表）的使用，以及**PriorityQueue**（堆）的基本操作。

## 知识点

### 1. HashSet/HashMap

- **增删改查 O(1)**（均摊）
- 基于 `hashCode()` 和 `equals()`
- 包装类（Integer/String等）重写了这两个方法，内容相同即视为相同

```java
// 核心操作
HashSet<String> set = new HashSet<>();
set.add(str); set.contains("Hello"); set.remove(str); set.clear();

HashMap<String, String> map = new HashMap<>();
map.put(key, val); map.containsKey(key); map.get(key); map.remove(key);
```

### 2. 自定义类与哈希表

```java
// 如果自定义类没有重写hashCode和equals
// 那么两个"内容相同"的对象会被视为不同key
Student s1 = new Student(17, "张三");
Student s2 = new Student(17, "张三");
map.put(s1, "这是张三");
map.containsKey(s2); // false! 因为是不同对象
```

### 3. 数组替代哈希表

笔试中如果key范围固定可控，用数组替代哈希表更快：

```java
// 哈希表做法
map.put(56, 7285);
// 数组替代
int[] arr = new int[100];
arr[56] = 7285;
```

### 4. TreeSet/TreeMap（有序表）

- 底层红黑树，增删改查 **O(log n)**
- 支持范围操作：`firstKey()`, `lastKey()`, `floorKey()`, `ceilingKey()`

### 5. PriorityQueue（堆）

```java
// 默认小根堆
PriorityQueue<Integer> heap = new PriorityQueue<>();
// 定制大根堆
PriorityQueue<Integer> maxHeap = new PriorityQueue<>((a, b) -> b - a);
```

## 左程云心法要点

1. **笔试中能用数组替代哈希表就用数组**：O(1)常数时间更小
2. **TreeMap的范围操作是O(log n)**：floorKey/ceilingKey是BST的经典操作
3. **PriorityQueue默认小根堆**：要最大堆用比较器 `(a, b) -> b - a`
4. **自定义类做HashMap的key要重写hashCode和equals**

## 核心代码

```java
// TreeMap 范围操作
TreeMap<Integer, String> treeMap = new TreeMap<>();
treeMap.floorKey(4);    // <=4的最近key
treeMap.ceilingKey(4);  // >=4的最近key
treeMap.firstKey();     // 最小key
treeMap.lastKey();      // 最大key

// 定制大根堆
PriorityQueue<Integer> maxHeap = new PriorityQueue<>((a, b) -> b - a);
```
