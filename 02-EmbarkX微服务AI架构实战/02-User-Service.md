# **2.User Service（00:38:46）**

## **2.1.项目创建与依赖**

创建 Spring Boot 项目时选择的依赖：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0
         https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.2.5</version>
        <relativePath/>
    </parent>

    <groupId>com.embarkx</groupId>
    <artifactId>user-service</artifactId>
    <version>1.0.0</version>
    <name>user-service</name>

    <properties>
        <java.version>17</java.version>
        <spring-cloud.version>2023.0.1</spring-cloud.version>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>org.postgresql</groupId>
            <artifactId>postgresql</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <optional>true</optional>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-dependencies</artifactId>
                <version>${spring-cloud.version}</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
                <configuration>
                    <excludes>
                        <exclude>
                            <groupId>org.projectlombok</groupId>
                            <artifactId>lombok</artifactId>
                        </exclude>
                    </excludes>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

每个依赖的作用：
- **spring-boot-starter-web**：提供 `@RestController`、`@GetMapping`、`Tomcat` 嵌入式容器等
- **spring-boot-starter-data-jpa**：提供 JPA / Hibernate，通过 Repository 接口自动实现 CRUD
- **postgresql**：PostgreSQL 的 JDBC 驱动
- **lombok**：编译期生成 getter/setter/toString/equals/hashCode，减少样板代码
- **spring-cloud-dependencies**：后续集成 Eureka、Gateway 时需要

## **2.2.配置数据库（00:46:27）**

```yaml
# application.yml
server:
  port: 0          # 随机端口（配合 Eureka）

spring:
  application:
    name: user-service
  datasource:
    url: jdbc:postgresql://localhost:5432/user_service_db
    username: postgres
    password: postgres
  jpa:
    hibernate:
      ddl-auto: create-drop
    show-sql: true
    properties:
      hibernate:
        format_sql: true
        dialect: org.hibernate.dialect.PostgreSQLDialect
```

**配置项详解：**

`server.port: 0`：让 Spring Boot 在启动时自动寻找空闲端口。当部署多个实例在同一台机器时，写死端口会冲突。后续 Eureka 会记录这个随机端口。

`spring.application.name: user-service`：
- 这是服务在 Eureka 中注册的名字
- 其他服务调用时使用这个名字：`http://user-service/api/users/1`
- 名字全局唯一，不可重复

`ddl-auto: create-drop`：
- `create-drop`：启动创建表，关闭删表
- 只适合开发调试
- 生产环境应使用 `validate`（验证实体和表的映射）或 Flyway / Liquibase 做版本迁移

`show-sql: true` + `format_sql: true`：
- 打印 JPA 生成的 SQL 到控制台
- 方便调试和学习——你可以看到 Hibernate 实际执行的 SQL

`dialect`：告诉 Hibernate 用的是 PostgreSQL，让其生成符合 PostgreSQL 语法的 SQL。

## **2.3.Entity 定义**

```java
package com.embarkx.user.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity                          // 声明这是一个 JPA 实体
@Table(name = "users")           // 映射到数据库的 users 表
@Data                            // 自动生成 getter/setter/toString/equals/hashCode
@NoArgsConstructor               // 无参构造器（JPA 需要）
@AllArgsConstructor              // 全参构造器（Builder 需要）
@Builder                         // 提供链式构造
public class User {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true)
    private String username;

    @Column(nullable = false)
    private String password;

    @Column(nullable = false, unique = true)
    private String email;

    @Column(name = "full_name")
    private String fullName;

    // Keycloak 用户 ID（后续章节关联）
    @Column(name = "keycloak_id")
    private String keycloakId;
}
```

**设计要点：**

**为什么表名叫 `users` 而不是 `user`？**
`user` 是 SQL 的保留关键字（`SELECT * FROM user` 不合法）。加 s 变成 `users` 是最简单的规避方式。这是行业常见做法。

**`GenerationType.IDENTITY` 做了什么？**
依赖数据库的自增主键。插入数据时 JPA 不会设置 `id` 字段，PostgreSQL 自动生成并回写到实体对象中。

**`@Column(nullable = false, unique = true)`**
- `nullable = false`：数据库层面 NOT NULL 约束
- `unique = true`：UNIQUE 约束，防止用户名和邮箱重复

**`keycloakId` 字段为什么提前加上？**
Faisal 提了「前瞻性设计」——知道后面的章节需要集成 Keycloak，提前在实体中预留字段。这样后面添加功能时不需要改表结构。

## **2.4.Repository**

```java
package com.embarkx.user.repository;

import com.embarkx.user.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface UserRepository extends JpaRepository<User, Long> {

    // 根据用户名查询——JPA 自动解析方法名生成 SQL
    Optional<User> findByUsername(String username);

    // 根据邮箱查询
    Optional<User> findByEmail(String email);

    // JpaRepository 自带的方法（无需实现）：
    // save(user)           —— 插入或更新
    // findById(id)         —— 按主键查询
    // findAll()            —— 查询全部
    // deleteById(id)       —— 按主键删除
    // count()              —— 统计数量
}
```

**Spring Data JPA 的方法命名规则：**

| **方法名** | **生成的 SQL** |
|---|---|
| `findByUsername(String username)` | `WHERE username = ?` |
| `findByEmail(String email)` | `WHERE email = ?` |
| `findByUsernameAndEmail(String u, String e)` | `WHERE username = ? AND email = ?` |
| `findByFullNameContaining(String name)` | `WHERE full_name LIKE %?%` |
| `findByCreatedAtAfter(LocalDateTime date)` | `WHERE created_at > ?` |

**为什么返回值是 `Optional<User>` 而不是 `User`？**
`Optional` 强制调用方处理「查不到」的情况。如果返回 `User`，调用方容易忘记判空，可能遇到 `NullPointerException`。

## **2.5.DTO（数据传输对象）**

Faisal 讲解了为什么需要 DTO：

1. **安全**：Entity 中有 password 字段，不应该暴露给前端
2. **解耦**：数据库结构变了（比如改了字段名），只要 DTO 不变，API 契约就不变
3. **控制**：可以只返回需要的字段，而不是整个实体

```java
package com.embarkx.user.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class UserRequest {

    private String username;
    private String password;
    private String email;
    private String fullName;
}
```

```java
package com.embarkx.user.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class UserResponse {

    private Long id;
    private String username;
    private String email;
    private String fullName;
    private String keycloakId;
    // 注意：没有 password！
}
```

**Request vs Response 分离的好处：**
- 创建用户时需要传 `password`，但查询时绝不返回密码
- 未来新增字段（比如头像、手机号）可以只加到 Response 中，不影响 Request

## **2.6.Service 层**

```java
package com.embarkx.user.service;

import com.embarkx.user.dto.UserRequest;
import com.embarkx.user.dto.UserResponse;
import com.embarkx.user.entity.User;
import com.embarkx.user.repository.UserRepository;
import jakarta.persistence.EntityNotFoundException;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@RequiredArgsConstructor          // 为 final 字段生成构造器注入
@Slf4j                           // 提供 log 对象
public class UserService {

    private final UserRepository userRepository;

    @Transactional
    public UserResponse createUser(UserRequest request) {
        // 检查用户名是否已存在
        if (userRepository.findByUsername(request.getUsername()).isPresent()) {
            throw new IllegalArgumentException("Username already exists: "
                    + request.getUsername());
        }

        // 检查邮箱是否已存在
        if (userRepository.findByEmail(request.getEmail()).isPresent()) {
            throw new IllegalArgumentException("Email already exists: "
                    + request.getEmail());
        }

        // Builder 模式创建实体
        User user = User.builder()
                .username(request.getUsername())
                .password(request.getPassword())     // 课程中未加密（生产应加密）
                .email(request.getEmail())
                .fullName(request.getFullName())
                .build();

        User saved = userRepository.save(user);
        log.info("User created: id={}, username={}", saved.getId(), saved.getUsername());
        return mapToResponse(saved);
    }

    public UserResponse getUserById(Long id) {
        User user = userRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException(
                        "User not found with id: " + id));
        return mapToResponse(user);
    }

    public List<UserResponse> getAllUsers() {
        return userRepository.findAll()
                .stream()
                .map(this::mapToResponse)
                .toList();
    }

    @Transactional
    public UserResponse updateUser(Long id, UserRequest request) {
        User user = userRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException(
                        "User not found with id: " + id));

        // 更新字段
        user.setUsername(request.getUsername());
        user.setPassword(request.getPassword());
        user.setEmail(request.getEmail());
        user.setFullName(request.getFullName());

        User saved = userRepository.save(user);
        log.info("User updated: id={}", saved.getId());
        return mapToResponse(saved);
    }

    @Transactional
    public void deleteUser(Long id) {
        if (!userRepository.existsById(id)) {
            throw new EntityNotFoundException("User not found with id: " + id);
        }
        userRepository.deleteById(id);
        log.info("User deleted: id={}", id);
    }

    // ---- 同步 Keycloak 用户（后面章节用到） ----
    @Transactional
    public UserResponse syncKeycloakUser(String keycloakId, String username, String email) {
        User user = userRepository.findByKeycloakId(keycloakId).orElse(null);

        if (user == null) {
            // 新用户——创建本地记录
            user = User.builder()
                    .username(username)
                    .email(email)
                    .keycloakId(keycloakId)
                    .build();
        } else {
            // 已有用户——更新信息
            user.setUsername(username);
            user.setEmail(email);
        }

        User saved = userRepository.save(user);
        log.info("Keycloak user synced: keycloakId={}, userId={}",
                keycloakId, saved.getId());
        return mapToResponse(saved);
    }

    // ---- Entity → DTO 转换 ----
    private UserResponse mapToResponse(User user) {
        return UserResponse.builder()
                .id(user.getId())
                .username(user.getUsername())
                .email(user.getEmail())
                .fullName(user.getFullName())
                .keycloakId(user.getKeycloakId())
                .build();
    }
}
```

**`@Transactional` 的作用**：
- `createUser` 中有两个数据库操作（检查用户名 + 检查邮箱 + 保存）
- 用 `@Transactional` 包裹：任何一个操作失败，全部回滚
- 事务应该放在 Service 层，不是 Controller 层。Controller 只处理 HTTP，Service 处理业务

**`@RequiredArgsConstructor` 的注入方式**：
- Spring 推荐的构造器注入（替代 `@Autowired` 字段注入）
- `final` 字段会被自动注入
- 便于单元测试——可以直接用 `new UserService(mockRepo)` 构造

**为什么 password 没有加密？**
Faisal 提到课程中为了简单没有演示 BCrypt 加密，但生产环境中必须用 `BCryptPasswordEncoder` 加密存储密码。

## **2.7.Controller —— User Service Endpoints（00:58:26）**

```java
package com.embarkx.user.controller;

import com.embarkx.user.dto.UserRequest;
import com.embarkx.user.dto.UserResponse;
import com.embarkx.user.service.UserService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/users")
@RequiredArgsConstructor
public class UserController {

    private final UserService userService;

    // POST /api/users —— 创建用户
    @PostMapping
    public ResponseEntity<UserResponse> createUser(@RequestBody UserRequest request) {
        UserResponse response = userService.createUser(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(response);
    }

    // GET /api/users —— 查询所有用户
    @GetMapping
    public ResponseEntity<List<UserResponse>> getAllUsers() {
        return ResponseEntity.ok(userService.getAllUsers());
    }

    // GET /api/users/{id} —— 按 ID 查询用户
    @GetMapping("/{id}")
    public ResponseEntity<UserResponse> getUserById(@PathVariable Long id) {
        return ResponseEntity.ok(userService.getUserById(id));
    }

    // PUT /api/users/{id} —— 更新用户
    @PutMapping("/{id}")
    public ResponseEntity<UserResponse> updateUser(
            @PathVariable Long id,
            @RequestBody UserRequest request) {
        return ResponseEntity.ok(userService.updateUser(id, request));
    }

    // DELETE /api/users/{id} —— 删除用户
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteUser(@PathVariable Long id) {
        userService.deleteUser(id);
        return ResponseEntity.noContent().build();
    }

    // GET /api/users/sync —— 同步 Keycloak 用户（后续使用）
    @PostMapping("/sync")
    public ResponseEntity<UserResponse> syncUser(@RequestBody SyncUserRequest request) {
        return ResponseEntity.ok(
                userService.syncKeycloakUser(
                        request.getKeycloakId(),
                        request.getUsername(),
                        request.getEmail()));
    }
}
```

**HTTP 状态码使用规范：**

| **操作** | **状态码** | **说明** |
|---|---|---|
| 创建成功 | 201 Created | 有新资源产生 |
| 查询成功 | 200 OK | 正常返回数据 |
| 更新成功 | 200 OK | 返回更新后的数据 |
| 删除成功 | 204 No Content | 没有返回体 |
| 参数错误 | 400 Bad Request | 前端传参有问题 |
| 资源不存在 | 404 Not Found | 查无此人 |
| 服务器错误 | 500 Internal Server Error | 后端异常 |

**`@PathVariable` vs `@RequestParam` 的区别：**
- `@PathVariable`：从 URL 路径中取值，如 `/api/users/5` → `id = 5`
- `@RequestParam`：从查询参数取值，如 `/api/users?id=5` → `id = 5`

课程使用 `@PathVariable`，因为 `/api/users/{id}` 是 RESTful 风格——「用户的集合中找某个用户」，用路径表达资源层级关系。

---

