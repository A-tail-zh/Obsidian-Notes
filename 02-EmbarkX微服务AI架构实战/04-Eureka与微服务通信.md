# **4.Eureka 服务注册与发现（02:24:22）**

## **4.1.为什么要用 Eureka**

微服务之间的核心问题：**服务 A 怎么找到服务 B？**

在单体架构中，所有代码在同一个进程里，方法直接调用。微服务架构中，服务分散在不同的进程和机器上，需要通过 HTTP 或消息队列通信。

**不优雅的方案**：
```java
// 硬编码 IP 和端口
restTemplate.getForObject("http://192.168.1.5:8082/api/users/1", ...);
```
问题——IP 变了、端口改了、服务扩容了，都要改代码。

**Eureka 的解决方案**：
每个服务启动时去 Eureka 注册自己的 IP 和端口。调用方用「服务名」代替 IP。所有通信细节交给 Eureka 处理。

```java
restTemplate.getForObject("http://user-service/api/users/1", ...);
// user-service 自动解析为实际的 IP:端口
```

## **4.2.搭建 Eureka Server**

```java
package com.embarkx.eureka;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.netflix.eureka.server.EnableEurekaServer;

@SpringBootApplication
@EnableEurekaServer
public class EurekaServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(EurekaServerApplication.class, args);
    }
}
```

```yaml
# application.yml
server:
  port: 8761

spring:
  application:
    name: eureka-server

eureka:
  instance:
    hostname: localhost
  client:
    register-with-eureka: false    # 自己就是注册中心，不注册
    fetch-registry: false           # 自己就是注册中心，不需要拉取别人的注册表
  server:
    enable-self-preservation: false # 开发环境关闭自我保护
```

**`register-with-eureka: false` 的含义**：
Eureka Server 本身也是一个 Spring Boot 应用，如果不关掉，它会试图把自己注册到自己身上。虽然不会报错，但没必要。

**自我保护模式（Self Preservation）**：
- Eureka 的设计假设：网络分区是正常的，服务不一定是真的挂了
- 如果短时间内大量实例同时失去心跳，Eureka 默认是「保护」——不剔除实例
- 开发环境中关掉（`enable-self-preservation: false`）方便测试
- 生产环境中建议开启——防止网络波动导致服务被误清除

## **4.3.服务注册到 Eureka（02:35:19）**

每个微服务加上依赖：

```xml
<dependency>
    <groupId>org.springframework.cloud</groupId>
    <artifactId>spring-cloud-starter-netflix-eureka-client</artifactId>
</dependency>
```

```yaml
eureka:
  client:
    service-url:
      defaultZone: http://localhost:8761/eureka/
  instance:
    prefer-ip-address: true        # 注册 IP 而不是 hostname
    lease-renewal-interval-in-seconds: 10    # 心跳频率（默认 30 秒）
    lease-expiration-duration-in-seconds: 30 # 过期时间（默认 90 秒）
```

**`prefer-ip-address: true`**：默认 Eureka 注册主机名。在 Docker 容器中，主机名可能解析不到正确的 IP。设为 true 后注册 IP，更可靠。

**心跳机制**：
- 服务每 10 秒向 Eureka 发一次心跳（`lease-renewal-interval-in-seconds`）
- 如果 Eureka 30 秒没收到心跳（`lease-expiration-duration-in-seconds`）
- 将该实例从注册表中移除
- 其他服务从 Eureka 拉取最新地址列表，不再向这个实例发请求

启动后访问 `http://localhost:8761` 查看 Eureka Dashboard：
- 可以看到所有已注册的服务
- 每个服务有几个实例
- 实例的健康状态

---

# **5.服务间通信（02:44:23）**

## **5.1.RestTemplate + @LoadBalanced 配置**

```java
package com.embarkx.activity.config;

import org.springframework.cloud.client.loadbalancer.LoadBalanced;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.client.RestTemplate;

@Configuration
public class AppConfig {

    @Bean
    @LoadBalanced               // 关键注解：启用 Eureka 负载均衡
    public RestTemplate restTemplate() {
        return new RestTemplate();
    }
}
```

**`@LoadBalanced` 的工作原理**：

1. 普通的 `RestTemplate`：`restTemplate.getForObject("http://localhost:8082/api/users/1")` —— 直接发 HTTP 请求
2. `@LoadBalanced` 的 RestTemplate：
   - Spring Cloud 在这个 RestTemplate 上添加了一个 `LoadBalancerInterceptor`
   - 当你写 `http://user-service/api/users/1`
   - 拦截器发现 `user-service` 不是合法域名（没有 `user-service.com`）
   - 去 Eureka 查询 `user-service` 的可用实例列表
   - 用 Round Robin（轮询）策略选一个实例
   - 把 URL 替换成 `http://192.168.1.5:8082/api/users/1`
   - 发起真正的 HTTP 请求

整个过程对开发者透明——你只需要写服务名。

## **5.2.Activity Service 调用 User Service**

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ActivityService {

    private final ActivityRepository activityRepository;
    private final RestTemplate restTemplate;

    @Transactional
    public ActivityResponse createActivity(ActivityRequest request) {
        // 1. 调用 User Service 验证用户
        String url = "http://user-service/api/users/" + request.getUserId();
        log.info("Verifying user via: {}", url);

        try {
            ResponseEntity<UserResponse> response = restTemplate.getForEntity(
                    url, UserResponse.class);

            if (response.getStatusCode() != HttpStatus.OK) {
                throw new RuntimeException("User service returned: "
                        + response.getStatusCode());
            }
        } catch (RestClientException e) {
            log.error("Failed to call user-service for userId: {}",
                    request.getUserId(), e);
            throw new RuntimeException("User service unavailable", e);
        }

        // 2. 创建活动
        Activity activity = Activity.builder()
                .description(request.getDescription())
                .duration(request.getDuration())
                .distance(request.getDistance())
                .activityType(request.getActivityType())
                .userId(request.getUserId())
                .build();

        Activity saved = activityRepository.save(activity);
        log.info("Activity created: id={}, type={}", saved.getId(), saved.getActivityType());
        return mapToResponse(saved);
    }
}
```

**为什么创建活动前要验证用户？**
防止垃圾数据。如果 `userId = 9999` 在 User Service 中不存在，创建的活动就关联到了一个不存在的用户，成了僵尸数据。

**`RestClientException` 捕获什么？**
- 网络超时（TimeoutException）
- 服务不可用（ConnectException）
- HTTP 错误状态码（如 500）

**同步通信的问题（引子）**：
如果 User Service 响应慢或挂了，Activity Service 也会卡住等待。这就是为什么后面要引入 RabbitMQ 做异步通信——但不是所有场景都适合异步。需要即时数据的场景（如验证用户是否存在）仍需同步调用。

## **5.3.Behind the Scenes of Eureka（03:12:59）**

Faisal 在这一节深入讲解了 Eureka 的内部机制。

**Eureka 的三层缓存架构**：

```
服务 A 调用服务 B
       │
       ▼
  1. 检查 Ribbon 本地缓存（LoadBalancer 的缓存）
       │ 命中 → 直接用
       │ 未命中
       ▼
  2. 从 Eureka Client 缓存中查找
       │ 命中 → 返回
       │ 未命中
       ▼
  3. 从 Eureka Server 拉取最新注册表
       │ 返回 → 更新本地缓存
       ▼
  4. 选择目标实例并发起请求
```

**心跳续约**：
- 服务每 30 秒向 Eureka 发一次心跳（renew）
- Eureka 期望 90 秒内收到
- 超时 → 标记为 DOWN → 从注册表移除
- 这是「lease expiration」——租约过期

**服务下线**：
- 服务正常关闭时调用 Eureka 的 DELETE 接口
- Eureka 立即移除该实例
- 这是优雅下线。如果不是正常关闭（进程被 kill -9），Eureka 只能等待租约过期

**自我保护模式**：
- Eureka 的设计者认为：网络分区比服务宕机更常见
- 如果 15 分钟内超过 85% 的实例失去心跳
- Eureka 进入自我保护模式——不再剔除实例
- 网络恢复后自动退出保护模式
- 生产环境建议开启保护模式，开发环境可以关闭

---

