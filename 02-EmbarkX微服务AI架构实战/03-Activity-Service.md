# **3.Activity Service（01:25:30）**

## **3.1.项目创建与数据库配置（01:29:48）**

```yaml
# application.yml
server:
  port: 0

spring:
  application:
    name: activity-service
  datasource:
    url: jdbc:postgresql://localhost:5432/activity_service_db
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

**注意数据库名不同**：Activity Service 用的是 `activity_service_db`，不和 User Service 共用数据库。这是微服务的核心原则——每个服务有自己的数据存储。

```xml
<!-- 额外依赖：Eureka Client + RestTemplate 通信 -->
<dependency>
    <groupId>org.springframework.cloud</groupId>
    <artifactId>spring-cloud-starter-netflix-eureka-client</artifactId>
</dependency>
```

## **3.2.Entity**

```java
package com.embarkx.activity.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Entity
@Table(name = "activities")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Activity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String description;

    @Column(nullable = false)
    private Integer duration;         // 持续时间（分钟）

    @Column(nullable = false)
    private Double distance;          // 距离（公里）

    @Column(name = "activity_type", nullable = false)
    private String activityType;      // 活动类型：running, cycling, swimming...

    @Column(name = "user_id", nullable = false)
    private Long userId;              // 关联 User Service 的用户 ID

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    @PrePersist                        // JPA 生命周期回调
    protected void onCreate() {
        createdAt = LocalDateTime.now();
    }
}
```

**`@PrePersist` 的生命周期**：在 JPA 执行 `save()` 的 INSERT 语句之前自动调用 `onCreate()`。这样就不需要每次创建活动时手动设置时间。类似的回调还有：
- `@PrePersist`：插入前
- `@PostPersist`：插入后
- `@PreUpdate`：更新前
- `@PostUpdate`：更新后
- `@PreRemove`：删除前

**为什么 `userId` 是 Long 而不是 User 对象？**
两个服务的数据在不同数据库，不能设置外键约束。`userId` 只是业务上的关联 ID，不是数据库的外键。Activity Service 通过调用 User Service 的 API 来验证用户是否存在。

**`activityType` 为什么用 String 不用 Enum？**
用 String 更灵活。未来可以动态添加新的活动类型（比如瑜伽、跳绳），不需要改代码和重新部署。

## **3.3.Repository**

```java
package com.embarkx.activity.repository;

import com.embarkx.activity.entity.Activity;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ActivityRepository extends JpaRepository<Activity, Long> {

    // 按用户 ID 查询该用户的所有活动
    List<Activity> findByUserId(Long userId);

    // 按活动类型查询
    List<Activity> findByActivityType(String activityType);

    // 按用户 + 活动类型组合查询
    List<Activity> findByUserIdAndActivityType(Long userId, String activityType);
}
```

## **3.4.DTO**

```java
package com.embarkx.activity.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ActivityRequest {

    private String description;
    private Integer duration;
    private Double distance;
    private String activityType;
    private Long userId;                   // 谁的活动
}
```

```java
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ActivityResponse {

    private Long id;
    private String description;
    private Integer duration;
    private Double distance;
    private String activityType;
    private Long userId;
    private String createdAt;              // 格式化的时间字符串
}
```

## **3.5.Service**

```java
package com.embarkx.activity.service;

import com.embarkx.activity.dto.ActivityRequest;
import com.embarkx.activity.dto.ActivityResponse;
import com.embarkx.activity.entity.Activity;
import com.embarkx.activity.repository.ActivityRepository;
import jakarta.persistence.EntityNotFoundException;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.client.RestTemplate;

import java.time.format.DateTimeFormatter;
import java.util.List;

@Service
@RequiredArgsConstructor
@Slf4j
public class ActivityService {

    private final ActivityRepository activityRepository;
    private final RestTemplate restTemplate;          // 用于调用 User Service

    @Transactional
    public ActivityResponse createActivity(ActivityRequest request) {
        // 1. 调用 User Service 验证用户是否存在
        String userServiceUrl = "http://user-service/api/users/" + request.getUserId();
        try {
            restTemplate.getForEntity(userServiceUrl, Object.class);
        } catch (Exception e) {
            log.error("Failed to verify user: {}", request.getUserId(), e);
            throw new RuntimeException("User not found: " + request.getUserId());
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
        log.info("Activity created: id={}, type={}, userId={}",
                saved.getId(), saved.getActivityType(), saved.getUserId());

        return mapToResponse(saved);
    }

    public ActivityResponse getActivityById(Long id) {
        Activity activity = activityRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException(
                        "Activity not found: " + id));
        return mapToResponse(activity);
    }

    public List<ActivityResponse> getAllActivities() {
        return activityRepository.findAll()
                .stream()
                .map(this::mapToResponse)
                .toList();
    }

    public List<ActivityResponse> getActivitiesByUserId(Long userId) {
        return activityRepository.findByUserId(userId)
                .stream()
                .map(this::mapToResponse)
                .toList();
    }

    @Transactional
    public ActivityResponse updateActivity(Long id, ActivityRequest request) {
        Activity activity = activityRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException(
                        "Activity not found: " + id));

        activity.setDescription(request.getDescription());
        activity.setDuration(request.getDuration());
        activity.setDistance(request.getDistance());
        activity.setActivityType(request.getActivityType());

        Activity saved = activityRepository.save(activity);
        log.info("Activity updated: id={}", saved.getId());
        return mapToResponse(saved);
    }

    @Transactional
    public void deleteActivity(Long id) {
        if (!activityRepository.existsById(id)) {
            throw new EntityNotFoundException("Activity not found: " + id);
        }
        activityRepository.deleteById(id);
        log.info("Activity deleted: id={}", id);
    }

    private ActivityResponse mapToResponse(Activity activity) {
        return ActivityResponse.builder()
                .id(activity.getId())
                .description(activity.getDescription())
                .duration(activity.getDuration())
                .distance(activity.getDistance())
                .activityType(activity.getActivityType())
                .userId(activity.getUserId())
                .createdAt(activity.getCreatedAt() != null
                        ? activity.getCreatedAt().format(DateTimeFormatter.ISO_LOCAL_DATE_TIME)
                        : null)
                .build();
    }
}
```

**验证用户的设计**：
`restTemplate.getForEntity(userServiceUrl, Object.class)` 只是「检查用户是否存在」——如果返回 200 说明存在，如果抛出异常说明不存在。

这里有个问题：User Service 可能在网络故障时超时，导致 Activity Service 的请求也变慢。后面 RabbitMQ 章节会解决这个问题——不紧急的调用走异步。

## **3.6.Controller —— Activity Endpoints（01:45:35 + 02:12:33）**

```java
package com.embarkx.activity.controller;

import com.embarkx.activity.dto.ActivityRequest;
import com.embarkx.activity.dto.ActivityResponse;
import com.embarkx.activity.service.ActivityService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/activities")
@RequiredArgsConstructor
public class ActivityController {

    private final ActivityService activityService;

    @PostMapping
    public ResponseEntity<ActivityResponse> createActivity(
            @RequestBody ActivityRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED)
                .body(activityService.createActivity(request));
    }

    @GetMapping
    public ResponseEntity<List<ActivityResponse>> getAllActivities() {
        return ResponseEntity.ok(activityService.getAllActivities());
    }

    @GetMapping("/{id}")
    public ResponseEntity<ActivityResponse> getActivityById(@PathVariable Long id) {
        return ResponseEntity.ok(activityService.getActivityById(id));
    }

    @GetMapping("/user/{userId}")
    public ResponseEntity<List<ActivityResponse>> getActivitiesByUserId(
            @PathVariable Long userId) {
        return ResponseEntity.ok(activityService.getActivitiesByUserId(userId));
    }

    @PutMapping("/{id}")
    public ResponseEntity<ActivityResponse> updateActivity(
            @PathVariable Long id,
            @RequestBody ActivityRequest request) {
        return ResponseEntity.ok(activityService.updateActivity(id, request));
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteActivity(@PathVariable Long id) {
        activityService.deleteActivity(id);
        return ResponseEntity.noContent().build();
    }
}
```

---

