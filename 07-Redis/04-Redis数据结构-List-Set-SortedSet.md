# 04 - Redis 数据结构：List、Set、SortedSet

## 1. List 类型

Redis 中的 List 类型与 Java 中的 LinkedList 类似，可看作一个**双向链表**结构。既支持正向检索也支持反向检索。

**特征**：
- 有序
- 元素可重复
- 插入和删除快
- 查询速度一般

常用来存储有序数据，比如朋友圈点赞列表、评论列表等。

### 1.1 List 常用命令

| 命令 | 说明 |
|------|------|
| `LPUSH key element [element ...]` | 左侧插入（头插） |
| `LPOP key [count]` | 移除并返回左侧第一个元素 |
| `RPUSH key element [element ...]` | 右侧插入（尾插，顺序与写入一致） |
| `RPOP key [count]` | 移除并返回右侧第一个元素 |
| `LRANGE key start stop` | 返回指定范围内元素（0,-1 获取全部） |
| `BLPOP key [key ...] timeout` | 阻塞式弹出（超时秒数），阻塞获取 |
| `BRPOP key [key ...] timeout` | 同上，右侧阻塞弹出 |
| `LINDEX key index` | 按索引获取元素 |
| `LLEN key` | 获取列表长度 |

### 1.2 List 命令示例

```sh
# LPUSH / RPUSH 插入
127.0.0.1:6379> LPUSH users e1 e2 e3
(integer) 3
127.0.0.1:6379> RPUSH users e4 e5
(integer) 5

# LRANGE 遍历
127.0.0.1:6379> LRANGE users 0 -1
1) "e3"    # LPUSH 从左侧进 e1→e2→e3，head 是 e3
2) "e2"
3) "e1"
4) "e4"    # RPUSH 从右侧进
5) "e5"

# LPOP / RPOP 弹出
127.0.0.1:6379> LPOP users         # 弹出左侧第一个
"e3"
127.0.0.1:6379> LPOP users 2       # 弹出2个
1) "e2"
2) "e1"
127.0.0.1:6379> RPOP users
"e5"

# BLPOP / BRPOP 阻塞弹出
# 新开窗口输入，等待60秒，内部相当于 while(true) + pop
127.0.0.1:6379> BLPOP users 60
```

> **思考题**：如何利用 List 结构模拟 Stack（栈）和 Queue（队列）？
> - **Stack**：入口出口同侧 — 用 `LPUSH + LPOP` 或 `RPUSH + RPOP`
> - **Queue**：入口出口异侧 — 用 `LPUSH + RPOP` 或 `RPUSH + LPOP`

---

## 2. Set 类型

Set 结构与 Java 中的 HashSet 类似，可看作一个 value 为 null 的 HashMap。

**特征**：
- 无序
- 元素不可重复
- 查找快
- 支持交集、并集、差集等功能

### 2.1 Set 常用命令

| 命令 | 说明 |
|------|------|
| `SADD key member [member ...]` | 添加元素，重复添加自动去重 |
| `SREM key member [member ...]` | 移除元素 |
| `SCARD key` | 获取元素个数 |
| `SISMEMBER key member` | 判断某元素是否存在 |
| `SMEMBERS key` | 获取所有元素 |
| `SINTER key [key ...]` | 求交集 |
| `SDIFF key [key ...]` | 求差集 |
| `SUNION key [key ...]` | 求并集 |

### 2.2 Set 命令示例

```sh
# SADD / SMEMBERS
127.0.0.1:6379> SADD s1 a b c
(integer) 3
127.0.0.1:6379> SMEMBERS s1
1) "a"
2) "b"
3) "c"

# SREM 移除
127.0.0.1:6379> SREM s1 a
(integer) 1

# SCARD 元素个数
127.0.0.1:6379> SCARD s1
(integer) 2

# SISMEMBER 判断存在
127.0.0.1:6379> SISMEMBER s1 a
(integer) 0
127.0.0.1:6379> SISMEMBER s1 b
(integer) 1
```

### 2.3 交集、差集、并集练习

```sh
127.0.0.1:6379> SADD s1 a b c
(integer) 3
127.0.0.1:6379> SADD s2 b c d
(integer) 3
```

```sh
# SINTER 交集（共同好友）
127.0.0.1:6379> SINTER s1 s2
1) "b"
2) "c"

# SDIFF 差集（s1中有、s2中没有）
127.0.0.1:6379> SDIFF s1 s2
1) "a"

# SUNION 并集（全部去重）
127.0.0.1:6379> SUNION s1 s2
1) "a"
2) "b"
3) "c"
4) "d"
```

---

## 3. SortedSet 类型

SortedSet 是一个**可排序的 set 集合**。与 Java 中的 TreeSet 类似，但底层实现差别很大。SortedSet 中每一个元素都带有一个 score 属性，基于 score 对元素排序，底层是 SkipList（跳表）+ HashTable。

**特征**：
- 可排序
- 元素不重复
- 查询速度快

常用来实现排行榜功能。

### 3.1 SortedSet 常用命令

| 命令 | 说明 |
|------|------|
| `ZADD key score member [score member ...]` | 添加 |
| `ZREM key member [member ...]` | 移除 |
| `ZSCORE key member` | 获取指定元素分值 |
| `ZRANK key member` | 获取排名（正序，0开始） |
| `ZREVRANK key member` | 获取反向排名 |
| `ZCARD key` | 元素个数 |
| `ZCOUNT key min max` | score 在 min~max 的元素数 |
| `ZINCRBY key increment member` | score 自增 |
| `ZRANGE key min max` | 按 score 排序获取范围 |
| `ZRANGEBYSCORE key min max` | 按 score 值范围获取 |
| `ZDIFF` / `ZINTER` / `ZUNION` | 差集/交集/并集 |

### 3.2 SortedSet 练习

将班级下列学生存入 Redis 的 SortedSet 中：

| 姓名 | 分数 |
|------|------|
| Jack | 85 |
| Lucy | 89 |
| Rose | 82 |
| Tom  | 95 |
| Jerry| 78 |
| Amy  | 92 |
| Miles| 76 |

```sh
# 添加全部同学
127.0.0.1:6379> ZADD stus 85 Jack 89 Lucy 82 Rose 95 Tom 78 Jerry 92 Amy 76 Miles
(integer) 7
```

实现以下功能：

```sh
# 1. 删除 Tom
127.0.0.1:6379> ZREM stus Tom
(integer) 1

# 2. Jerry 加 4 分
127.0.0.1:6379> ZINCRBY stus 4 Jerry
"82"

# 3. 查看 Amy 的分数
127.0.0.1:6379> ZSCORE stus Amy
"92"

# 4. 获取 Rose 的排名
127.0.0.1:6379> ZRANK stus Rose    # 正序，最低0
(integer) 2   # 第3名
127.0.0.1:6379> ZREVRANK stus Rose # 倒序，最高0
(integer) 3   # 倒数第4名

# 5. 80 分以下有几个
127.0.0.1:6379> ZCOUNT stus 0 80
(integer) 2

# 6. 查询排名前 3（分数最高3人）
127.0.0.1:6379> ZREVRANGE stus 0 2 WITHSCORES
1) "Amy"
2) "92"
3) "Lucy"
4) "89"
5) "Jack"
6) "85"
```

### 3.3 三个成员排序规则

ZADD 同时指定三个成员（Tom 90、Jack 85、Rose 82），排序结果如下：

```sh
127.0.0.1:6379> ZADD stus2 90 Tom 85 Jack 82 Rose
127.0.0.1:6379> ZREVRANGE stus2 0 -1 WITHSCORES
1) "Tom"    # 90
2) "Jack"   # 85
3) "Rose"   # 82
```
