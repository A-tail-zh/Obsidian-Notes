# **6.AI Service（03:17:00）**

## **6.1.项目创建与数据库配置（03:22:50）**

```yaml
server:
  port: 0

spring:
  application:
    name: ai-service
  datasource:
    url: jdbc:postgresql://localhost:5432/ai_service_db
    username: postgres
    password: postgres
  jpa:
    hibernate:
      ddl-auto: create-drop
```

**AI Service 也有自己的数据库**：`ai_service_db`。生成的 AI 推荐结果存在这里，不和其他服务共享。

## **6.2.Entity**

```java
package com.embarkx.ai.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Entity
@Table(name = "recommendations")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Recommendation {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "user_id", nullable = false)
    private Long userId;

    @Column(columnDefinition = "TEXT", nullable = false)
    private String content;           // AI 推荐内容（可能很长）

    @Column(name = "activity_type")
    private String activityType;      // 关联的活动类型

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
    }
}
```

**`@Column(columnDefinition = "TEXT")`**：AI 生成的内容可能很长（几百到几千字），默认 `VARCHAR(255)` 不够用。PostgreSQL 的 `TEXT` 无长度限制。

## **6.3.Repository**

```java
package com.embarkx.ai.repository;

import com.embarkx.ai.entity.Recommendation;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface RecommendationRepository extends JpaRepository<Recommendation, Long> {
    List<Recommendation> findByUserIdOrderByCreatedAtDesc(Long userId);
}
```

**`OrderByCreatedAtDesc`**：按时间倒序排列，最新的推荐在最前面。

## **6.4.Controller —— AI Service Endpoints（03:30:18）**

```java
package com.embarkx.ai.controller;

import com.embarkx.ai.dto.RecommendationRequest;
import com.embarkx.ai.dto.RecommendationResponse;
import com.embarkx.ai.service.RecommendationService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/recommendations")
@RequiredArgsConstructor
public class RecommendationController {

    private final RecommendationService recommendationService;

    @PostMapping
    public ResponseEntity<RecommendationResponse> createRecommendation(
            @RequestBody RecommendationRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED)
                .body(recommendationService.createRecommendation(request));
    }

    @GetMapping("/user/{userId}")
    public ResponseEntity<List<RecommendationResponse>> getRecommendationsByUserId(
            @PathVariable Long userId) {
        return ResponseEntity.ok(
                recommendationService.getByUserId(userId));
    }
}
```

**注意**：`@PostMapping` 主要用于测试。生产环境中，推荐是通过 RabbitMQ 消费活动消息自动触发的，不需要手动调用。

---

