# 03 - Redis 数据结构：String 与 Hash

## 1. Redis 通用命令

通用指令不分数据类型，均可使用：

| 命令 | 说明 |
|------|------|
| `KEYS pattern` | 查看符合模板的所有 key |
| `DEL key [key ...]` | 删除指定的 key |
| `EXISTS key` | 判断 key 是否存在 |
| `EXPIRE key seconds` | 给 key 设置有效期，到期自动删除 |
| `TTL key` | 查看 key 的剩余有效期 |

> **注意**：生产环境不推荐使用 `KEYS` 命令（key 过多时效率低）。

通过 `help [command]` 可查看命令具体用法：

```sh
127.0.0.1:6379> help keys
KEYS pattern
summary: Find all keys matching the given pattern
since: 1.0.0
group: generic
```

**示例**：

```sh
# KEYS 命令
127.0.0.1:6379> keys *
1) "name"
2) "age"

127.0.0.1:6379> keys a*   # 查询以a开头的key
1) "age"

# DEL 命令
127.0.0.1:6379> del name             # 删除单个
(integer) 1
127.0.0.1:6379> MSET k1 v1 k2 v2 k3 v3  # 批量添加
OK
127.0.0.1:6379> del k1 k2 k3 k4      # 批量删除
(integer) 3   # 只成功删除了3个

# EXISTS 命令
127.0.0.1:6379> exists age
(integer) 1
127.0.0.1:6379> exists name
(integer) 0

# EXPIRE / TTL 命令
127.0.0.1:6379> expire age 10
(integer) 1
127.0.0.1:6379> ttl age
(integer) 8      # 剩余8秒
127.0.0.1:6379> ttl age
(integer) -2     # 已过期

127.0.0.1:6379> set age 10
OK
127.0.0.1:6379> ttl age
(integer) -1     # 未设置过期时间
```

---

## 2. String 类型

String 类型是 Redis 中最简单的存储类型。value 是字符串，按格式分为 3 类：

- **string**：普通字符串
- **int**：整数类型，可自增、自减
- **float**：浮点类型，可自增、自减

底层都是字节数组存储，编码方式不同，**最大空间不超过 512MB**。

### 2.1 String 常用命令

| 命令 | 说明 |
|------|------|
| `SET key value` | 添加或修改 String 键值对 |
| `GET key` | 获取 String 类型的 value |
| `MSET key value [key value ...]` | 批量添加 |
| `MGET key [key ...]` | 批量获取 |
| `INCR key` | 整型 key 自增 1 |
| `INCRBY key increment` | 整型 key 自增指定步长 |
| `INCRBYFLOAT key increment` | 浮点型自增指定步长 |
| `SETNX key value` | 仅当 key 不存在时添加 |
| `SETEX key seconds value` | 添加并指定有效期 |

### 2.2 常用命令示例

```sh
# SET / GET
127.0.0.1:6379> set name Rose     # 不存在则新增
OK
127.0.0.1:6379> get name 
"Rose"
127.0.0.1:6379> set name Jack     # 存在则修改
OK
127.0.0.1:6379> get name
"Jack"

# MSET / MGET
127.0.0.1:6379> MSET k1 v1 k2 v2 k3 v3
OK
127.0.0.1:6379> MGET name age k1 k2 k3
1) "Jack"
2) "10"
3) "v1"
4) "v2"
5) "v3"

# INCR / INCRBY / DECR
127.0.0.1:6379> get age 
"10"
127.0.0.1:6379> incr age            # +1
(integer) 11
127.0.0.1:6379> incrby age 2        # +2
(integer) 13
127.0.0.1:6379> incrby age -1       # -1
(integer) 12
127.0.0.1:6379> DECR age            # -1
(integer) 11

# SETNX
127.0.0.1:6379> set name Jack
OK
127.0.0.1:6379> setnx name lisi     # 因name已存在，失败
(integer) 0
127.0.0.1:6379> get name
"Jack"
127.0.0.1:6379> setnx name2 lisi    # name2不存在，成功
(integer) 1

# SETEX
127.0.0.1:6379> setex name 10 jack  # 10秒后过期
OK
127.0.0.1:6379> ttl name
(integer) 8
```

### 2.3 Key 层级结构

Redis 没有 Table 概念，通过给 key 添加前缀区分不同类型数据，格式如下：

```
项目名:业务名:类型:id
```

例如项目名 heima，存储 user 和 product 数据：

| KEY | VALUE |
|-----|-------|
| heima:user:1 | `{"id":1, "name": "Jack", "age": 21}` |
| heima:product:1 | `{"id":1, "name": "小米11", "price": 4999}` |

在 Redis 桌面客户端中，相同前缀会以层级结构展示，层次分明。

---

## 3. Hash 类型

Hash 类型也叫散列，value 是一个**无序字典**，类似于 Java 中的 HashMap。

- **String 结构的痛点**：将对象序列化为 JSON 存储，修改某个字段时很不方便
- **Hash 结构的优势**：对象每个字段独立存储，可针对单个字段做 CRUD

### 3.1 Hash 常用命令

| 命令 | 说明 |
|------|------|
| `HSET key field value` | 添加或修改 hash 的 field 值 |
| `HGET key field` | 获取 hash 的 field 值 |
| `HMSET key field value [field value ...]` | 批量添加 |
| `HMGET key field [field ...]` | 批量获取 |
| `HGETALL key` | 获取所有 field 和 value |
| `HKEYS key` | 获取所有 field |
| `HVALS key` | 获取所有 value |
| `HINCRBY key field increment` | 让 field 值自增并指定步长 |
| `HSETNX key field value` | 仅当 field 不存在时添加 |

### 3.2 Hash 命令示例

```sh
# HSET / HGET
127.0.0.1:6379> HSET heima:user:3 name Lucy   # 新增
(integer) 1
127.0.0.1:6379> HSET heima:user:3 age 21
(integer) 1
127.0.0.1:6379> HSET heima:user:3 age 17      # 修改
(integer) 0
127.0.0.1:6379> HGET heima:user:3 name 
"Lucy"
127.0.0.1:6379> HGET heima:user:3 age
"17"

# HGETALL
127.0.0.1:6379> HGETALL heima:user:4
1) "name"
2) "LiLei"
3) "age"
4) "20"
5) "sex"
6) "man"

# HKEYS / HVALS
127.0.0.1:6379> HKEYS heima:user:4
1) "name"
2) "age"
3) "sex"
127.0.0.1:6379> HVALS heima:user:4
1) "LiLei"
2) "20"
3) "man"

# HINCRBY
127.0.0.1:6379> HINCRBY heima:user:4 age 2
(integer) 22
127.0.0.1:6379> HINCRBY heima:user:4 age -2
(integer) 20

# HSETNX
127.0.0.1:6379> HSETNX heima:user:3 sex woman
(integer) 1
127.0.0.1:6379> HGETALL heima:user:3
1) "name"
2) "Lucy"
3) "age"
4) "17"
5) "sex"
6) "woman"
```
