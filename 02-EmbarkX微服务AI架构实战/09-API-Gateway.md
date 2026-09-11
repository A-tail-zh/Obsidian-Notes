# **10.API Gateway（05:54:58）**

## **10.1.为什么需要 Gateway**

没有 Gateway 的问题：

1. **前端需要知道多个地址**：`http://user-service:8082`、`http://activity-service:8083`、`http://ai-service:8084`
2. **CORS 需要每个服务单独配置**
3. **认证逻辑每个服务都要重复实现**
4. **内部服务地址暴露给前端**——有安全隐患

Gateway 的解决方案：前端只认一个入口（`http://gateway:8080`），Gateway 负责路由转发。

## **10.2.Gateway 项目配置**

```java
package com.embarkx.gateway;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class GatewayApplication {
    public static void main(String[] args) {
        SpringApplication.run(GatewayApplication.class, args);
    }
}
```

```yaml
server:
  port: 8080

spring:
  application:
    name: api-gateway
  cloud:
    gateway:
      routes:
        - id: user-service
          uri: lb://user-service
          predicates:
            - Path=/api/users/**

        - id: activity-service
          uri: lb://activity-service
          predicates:
            - Path=/api/activities/**

        - id: ai-service
          uri: lb://ai-service
          predicates:
            - Path=/api/recommendations/**
```

**`lb://` 前缀**：不是 `http://`，而是 Spring Cloud 自定义的协议。表示「从 Eureka 发现服务，并轮询负载均衡」。

---

