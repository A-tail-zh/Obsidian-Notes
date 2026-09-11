# 11 - Redisson 分布式锁

## 1. Redisson 简介

**Redisson** 是一个在 Redis 基础上实现的 Java 驻内存数据网格（In-Memory Data Grid）。它不仅提供了一系列分布式的 Java 常用对象，还提供了许多分布式服务，其中包含各种分布式锁的实现。

**官网**：https://redisson.org/

### 1.1 快速入门

Maven 依赖：

```xml
<dependency>
    <groupId>org.redisson</groupId>
    <artifactId>redisson</artifactId>
    <version>3.13.6</version>
</dependency>
```

配置类：

```java
@Configuration
public class RedissonConfig {

    @Bean
    public RedissonClient redissonClient() {
        Config config = new Config();
        config.useSingleServer()
            .setAddress("redis://192.168.150.101:6379")
            .setPassword("123321");
        return Redisson.create(config);
    }
}
```

使用：

```java
@Resource
private RedissonClient redissonClient;

void testRedisson() {
    RLock lock = redissonClient.getLock("anyLock");
    try {
        boolean isLock = lock.tryLock(1, 10, TimeUnit.SECONDS);
        if (isLock) {
            // 执行业务
        }
    } finally {
        lock.unlock();
    }
}
```

---

## 2. 可重入锁

### 2.1 概念

可重入锁：一个线程可以多次获取同一把锁，避免死锁。

### 2.2 Redisson 实现原理

利用 Hash 结构：

- **key**：锁名称
- **field**：线程标识
- **value**：重入次数

加锁时，判断 key 是否存在：
- 不存在：HSET 设置 field 为线程ID，value 为 1
- 存在且 field 为本线程：value + 1
- 存在但 field 不是本线程：获取失败

解锁时，value - 1，value 为 0 则删除 key。

**加锁 Lua 脚本**：

```lua
if (redis.call('exists', KEYS[1]) == 0) then
    redis.call('hincrby', KEYS[1], ARGV[2], 1);
    redis.call('pexpire', KEYS[1], ARGV[1]);
    return nil;
end;
if (redis.call('hexists', KEYS[1], ARGV[2]) == 1) then
    redis.call('hincrby', KEYS[1], ARGV[2], 1);
    redis.call('pexpire', KEYS[1], ARGV[1]);
    return nil;
end;
return redis.call('pttl', KEYS[1]);
```

- `KEYS[1]`：锁名称
- `ARGV[1]`：锁的过期时间（毫秒）
- `ARGV[2]`：线程标识（UUID:ThreadId）

---

## 3. Watch Dog（锁续期）

### 3.1 问题

业务执行时间超过锁的过期时间时，锁自动释放导致问题。

### 3.2 Watch Dog 机制

- 默认 leaseTime = -1 时，Redisson 自动开启 WatchDog
- WatchDog 默认每 10 秒检查一次，如果 key 还在，将过期时间重置为 30 秒
- 通过 `Config.lockWatchdogTimeout` 可以修改续期周期

> 如果 `tryLock` 显式指定了 leaseTime，则不启用 WatchDog!

---

## 4. 重试机制

`tryLock` 支持 3 个参数：

```java
boolean tryLock(long waitTime, long leaseTime, TimeUnit unit)
```

- `waitTime`：获取锁的最大等待时间，在此时间内循环重试
- `leaseTime`：锁的过期时间，设为 -1 时启用 WatchDog
- 内部通过**信号量 + 消息订阅**实现重试（释放锁时发布消息，等待线程收到后再次尝试）

### 4.1 重试流程

1. 获取锁失败，返回锁的剩余 TTL
2. 订阅释放锁的消息
3. 在 waitTime 内，收到消息或被 TTL 超时唤醒 → 重试获取锁
4. waitTime 耗尽仍未获取到 → 返回 false

```java
// 等待 1 秒，锁过期时间 10 秒
lock.tryLock(1, 10, TimeUnit.SECONDS);
```

---

## 5. Redisson MultiLock（联锁）

### 5.1 场景

多 Redis 节点部署时（主从/哨兵/集群），主节点宕机从节点晋升，主从同步可能存在延迟，导致锁丢失。

### 5.2 解决方案

**MultiLock 联锁**：不再使用单个 Redis 节点，而是多个独立的 Redis 节点（无主从关系），所有节点都加锁成功才算成功。

```java
RLock lock1 = redissonClient1.getLock("order");
RLock lock2 = redissonClient2.getLock("order");
RLock lock3 = redissonClient3.getLock("order");
RLock multiLock = redissonClient1.getMultiLock(lock1, lock2, lock3);

multiLock.tryLock(1, 10, TimeUnit.SECONDS);
// ... 执行业务 ...
multiLock.unlock();
```

---

## 6. Redisson 分布式锁总结

| 特性 | SETNX | Redisson |
|------|-------|----------|
| 互斥 | ✅ | ✅ |
| 可重入 | ❌ | ✅（Hash 结构计数） |
| 重试 | ❌ | ✅（信号量 + 消息订阅） |
| 超时释放 | 基础 | ✅（WatchDog 续期） |
| 主从一致 | ❌ | ✅（MultiLock 联锁） |
| 原子性 | 需 Lua | ✅（内置 Lua） |
