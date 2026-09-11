# **9.Config Server（05:41:22）**

## **9.1.问题：配置分散在每个服务中**

随着服务增多，配置文件的问题：

1. 重复：每个服务都写相同的 Eureka 地址、数据库配置
2. 修改麻烦：改一个配置要逐个修改、逐个重启
3. 安全：API Key、密码等敏感信息不应放在代码仓库

## **9.2.Config Server 搭建**

```java
package com.embarkx.config;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.config.server.EnableConfigServer;

@SpringBootApplication
@EnableConfigServer
public class ConfigServerApplication {
    public static void main(String[] args) {
        SpringApplication.run(ConfigServerApplication.class, args);
    }
}
```

```yaml
server:
  port: 8888

spring:
  application:
    name: config-server
  cloud:
    config:
      server:
        git:
          uri: https://github.com/your-org/config-repo
          default-label: main
```

## **9.3.Git 仓库的配置结构**

```
config-repo/
├── application.yml           # 所有服务共享的公共配置
├── user-service.yml          # User Service 专用配置
├── activity-service.yml      # Activity Service 专用配置
└── ai-service.yml            # AI Service 专用配置
```

**application.yml（共享）**：
```yaml
eureka:
  client:
    service-url:
      defaultZone: http://localhost:8761/eureka/

spring:
  rabbitmq:
    host: localhost
    port: 5672
```

**user-service.yml（专用）**：
```yaml
server:
  port: 0

spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/user_service_db
    username: postgres
    password: postgres
```

## **9.4.微服务指向 Config Server（05:50:06）**

```yaml
spring:
  application:
    name: user-service
  config:
    import: configserver:http://localhost:8888
```

**配置加载顺序**：
1. 应用启动
2. 读取 `application.yml` 中的 `config.import`——指向 Config Server
3. 连接 Config Server（`http://localhost:8888`）
4. Config Server 根据 `spring.application.name`（`user-service`）从 Git 拉取对应配置文件
5. 将远程配置合并到本地配置
6. 继续启动

**命名规则**：`{spring.application.name}.yml` = Config Server 自动匹配的配置文件。

---

