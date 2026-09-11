# 05 - Redis Java 客户端

## 1. 客户端对比

Redis 官方提供了各种语言的客户端：

| 客户端 | 语言 | 特点 |
|--------|------|------|
| Jedis | Java | 以 Redis 命令作为方法名，学习成本低，但实例线程不安全 |
| lettuce | Java | 基于 Netty，支持同步、异步和响应式，线程安全，SpringDataRedis 底层默认 |
| Redisson | Java | 在 Redis 基础上实现分布式工具集合，如分布式锁 |
| SpringDataRedis | Java | 对 Jedis / lettuce 高度封装，统一操作 API |

---

## 2. Jedis 客户端

### 2.1 快速入门

Maven 依赖：

```xml
<dependency>
    <groupId>redis.clients</groupId>
    <artifactId>jedis</artifactId>
    <version>3.7.0</version>
</dependency>
```

简单测试：

```java
private Jedis jedis;

@BeforeEach
void setUp() {
    jedis = new Jedis("192.168.150.101", 6379);
    jedis.auth("123321");
    jedis.select(0);
}

@Test
void testString() {
    String result = jedis.set("name", "李四");
    System.out.println("result = " + result);  // OK
    String name = jedis.get("name");
    System.out.println("name = " + name);      // 李四
}
```

Jedis 方法名与 Redis 命令完全一致，学习成本很低。

### 2.2 Jedis 连接池

Jedis 本身线程不安全，频繁创建和销毁连接会有性能损耗，推荐使用**连接池**来管理连接。

```java
public class JedisConnectionFactory {
    private static final JedisPool jedisPool;
    
    static {
        JedisPoolConfig config = new JedisPoolConfig();
        // 最大连接数
        config.setMaxTotal(8);
        // 最大空闲连接
        config.setMaxIdle(8);
        // 最小空闲连接
        config.setMinIdle(0);
        // 等待超时时间
        config.setMaxWaitMillis(200);
        
        jedisPool = new JedisPool(config,
                "192.168.150.101", 6379, 1000, "123321");
    }
    
    public static Jedis getJedis() {
        return jedisPool.getResource();
    }
}
```

使用：

```java
@Test
void testPool() {
    Jedis jedis = JedisConnectionFactory.getJedis();
    String result = jedis.set("name", "王五");
    jedis.close(); // 归还连接池
}
```

### 2.3 Jedis 连接池核心配置

配置基于 `commons-pool2` 连接池实现，核心参数继承自 `GenericObjectPoolConfig`：

```java
JedisPoolConfig poolConfig = new JedisPoolConfig();
poolConfig.setMaxTotal(8);      // 最大连接数
poolConfig.setMaxIdle(8);       // 最大空闲连接
poolConfig.setMinIdle(0);       // 最小空闲连接
poolConfig.setMaxWait(Duration.ofSeconds(1)); // 等待超时

JedisPool jedisPool = new JedisPool(poolConfig, host, port, 1000, password);
```

> 重要：生产环境绝对不要把 `bind` 设为 `0.0.0.0`！

---

## 3. SpringDataRedis

SpringData 是 Spring 中数据操作的模块，包含对各种数据库的集成，Redis 的模块是 **SpringDataRedis**。

**官网**：https://spring.io/projects/spring-data-redis

### 3.1 特点

- 提供了对不同 Redis 客户端的整合（Jedis 和 Lettuce 统一封装）
- 提供了 **RedisTemplate** 统一 API 来操作 Redis
- 支持 Redis 的发布订阅模型
- 支持 Redis 哨兵和集群
- 支持基于 Lettuce 的响应式编程
- 支持基于 JDK、JSON、字符串、Spring 对象的数据序列化及反序列化
- 支持基于 Redis 的 JDKCollection 实现

### 3.2 快速入门

SpringBoot 引入依赖：

```xml
<!-- Redis 依赖 -->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-redis</artifactId>
</dependency>
<!-- 连接池 -->
<dependency>
    <groupId>org.apache.commons</groupId>
    <artifactId>commons-pool2</artifactId>
</dependency>
```

配置 `application.yml`：

```yaml
spring:
  redis:
    host: 192.168.150.101
    port: 6379
    password: 123321
    lettuce:
      pool:
        max-active: 8       # 最大连接
        max-idle: 8         # 最大空闲连接
        min-idle: 0         # 最小空闲连接
        max-wait: 100ms     # 等待时间
```

注入 RedisTemplate：

```java
@Autowired
private RedisTemplate redisTemplate;

@Test
void testString() {
    redisTemplate.opsForValue().set("name", "hahachi");
    Object name = redisTemplate.opsForValue().get("name");
    System.out.println("name = " + name);
}
```

### 3.3 RedisTemplate 序列化机制

`RedisTemplate` 可以接收任意 Object 作为值写入 Redis，写入前会把 Object 序列化为字节形式。默认采用 **JDK 序列化**。

**JDK 序列化的缺点**：
- 可读性差（二进制数据）
- 内存占用较大

```java
// 自定义 RedisTemplate 序列化方式为 JSON
@Configuration
public class RedisConfig {

    @Bean
    public RedisTemplate<String, Object> redisTemplate(
            RedisConnectionFactory redisConnectionFactory) {
        // 1. 创建 RedisTemplate
        RedisTemplate<String, Object> template = new RedisTemplate<>();
        // 2. 设置连接工厂
        template.setConnectionFactory(redisConnectionFactory);
        // 3. 创建 JSON 序列化工具
        GenericJackson2JsonRedisSerializer jsonRedisSerializer = 
            new GenericJackson2JsonRedisSerializer();
        // 4. 设置 key 和 hashKey 采用 String 序列化
        template.setKeySerializer(RedisSerializer.string());
        template.setHashKeySerializer(RedisSerializer.string());
        // 5. 设置 value 和 hashValue 采用 JSON 序列化
        template.setValueSerializer(jsonRedisSerializer);
        template.setHashValueSerializer(jsonRedisSerializer);
        return template;
    }
}
```

虽然 JSON 序列化可以满足需求，但存在内存占用问题：`GenericJackson2JsonRedisSerializer` 会将类名写入 JSON 中，带来额外内存开销。

### 3.4 StringRedisTemplate

为了节省内存，推荐使用 **StringRedisTemplate** — 将 key 和 value 统一按 String 处理，手动序列化/反序列化。

```java
@Autowired
private StringRedisTemplate stringRedisTemplate;

// 操作 String
@Test
void testString2() {
    stringRedisTemplate.opsForValue().set("name", "李四");
    String name = stringRedisTemplate.opsForValue().get("name");
    System.out.println("name = " + name);
}
```

**序列化策略对比**：

| 方案 | 优点 | 缺点 |
|------|------|------|
| JDK 序列化 | 无需额外依赖 | 可读性差、内存占用大 |
| JSON 序列化 | 可读性好、通用强 | 序列化时额外写入类名 |
| StringRedisTemplate + 手动序列化 | 内存占用最小 | 需要手动序列化对象 |

**最佳实践**：使用 StringRedisTemplate + 手动 JSON 序列化（Jackson/Gson），兼顾可读性和内存效率。

### 3.5 Hash 操作

```java
@Test
void testHash() {
    // 存入
    stringRedisTemplate.opsForHash().put("user:400", "name", "Jack");
    stringRedisTemplate.opsForHash().put("user:400", "age", "21");
    
    // 读取
    Map<Object, Object> entries = stringRedisTemplate.opsForHash()
        .entries("user:400");
    System.out.println("entries = " + entries);
    // entries = {name=Jack, age=21}
}
```
