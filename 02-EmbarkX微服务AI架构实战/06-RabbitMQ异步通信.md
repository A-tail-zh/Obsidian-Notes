# **7.RabbitMQ 异步通信（03:44:03）**

## **7.1.什么是 RabbitMQ**

RabbitMQ 是一个消息代理（Message Broker），负责接收、存储、转发消息。

核心模型：

```
Producer（生产者）→ Exchange（交换机）→ Queue（队列）→ Consumer（消费者）
```

## **7.2.为什么这里需要 RabbitMQ**

Activity Service 创建活动后，需要通知 AI Service 去生成推荐。有两种方案：

**方案一：同步 HTTP 调用**
```
Activity Service 创建活动 → 调用 AI Service API → AI Service 调 Gemini API → 返回结果
```
缺点：Gemini API 可能需要几秒甚至十几秒，Activity Service 要一直等待。如果 Gemini 超时，整个请求失败。

**方案二：异步 RabbitMQ**
```
Activity Service 创建活动 → 发消息到 RabbitMQ → 立即返回「成功」（不等待 AI）
                                                  AI Service 消费消息 → 调 Gemini（慢慢处理）
```
优点：用户创建活动后立刻得到响应。AI 推荐后台慢慢生成，几分钟后刷新页面就能看到。

## **7.3.RabbitMQ 部署（03:54:30）**

```yaml
services:
  rabbitmq:
    image: rabbitmq:3-management       # management 版本带 Web 管理界面
    ports:
      - "5672:5672"                    # AMQP 协议端口（应用程序使用）
      - "15672:15672"                  # 管理控制台端口（浏览器使用）
    environment:
      RABBITMQ_DEFAULT_USER: guest
      RABBITMQ_DEFAULT_PASS: guest
```

**两个端口的区别**：
- **5672**：应用通信端口——Java 代码通过这个端口收发消息
- **15672**：管理端口——浏览器打开 `http://localhost:15672` 可以看到队列、消息数、消费者状态

## **7.4.配置类详解**

```java
package com.embarkx.activity.config;

import org.springframework.amqp.core.*;
import org.springframework.amqp.rabbit.connection.ConnectionFactory;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.amqp.support.converter.Jackson2JsonMessageConverter;
import org.springframework.amqp.support.converter.MessageConverter;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class RabbitMQConfig {

    public static final String EXCHANGE = "activity-exchange";
    public static final String QUEUE = "activity-queue";
    public static final String ROUTING_KEY = "activity-routing-key";

    // 1. 创建 Topic 类型交换机
    @Bean
    public TopicExchange exchange() {
        return new TopicExchange(EXCHANGE);
    }

    // 2. 创建消息队列
    @Bean
    public Queue queue() {
        return new Queue(QUEUE);
    }

    // 3. 把队列绑定到交换机，指定路由键
    @Bean
    public Binding binding(Queue queue, TopicExchange exchange) {
        return BindingBuilder
                .bind(queue)
                .to(exchange)
                .with(ROUTING_KEY);
    }

    // 4. 配置 JSON 序列化（重要！）
    @Bean
    public MessageConverter messageConverter() {
        return new Jackson2JsonMessageConverter();
    }

    // 5. 配置 RabbitTemplate，使用 JSON 消息转换器
    @Bean
    public AmqpTemplate template(ConnectionFactory connectionFactory) {
        RabbitTemplate template = new RabbitTemplate(connectionFactory);
        template.setMessageConverter(messageConverter());
        return template;
    }
}
```

**为什么用 `Jackson2JsonMessageConverter`？**
默认 RabbitMQ 用 Java 序列化（二进制），消息在管理界面里是乱码。JSON 序列化后：
- 消息在管理界面中可读
- 其他语言的服务也能消费
- 便于调试和排查问题

## **7.5.RabbitMQ 的三种交换机类型**

| **类型** | **路由规则** | **适用场景** |
|---|---|---|
| **Direct Exchange** | 路由键精确匹配 | 点对点 |
| **Topic Exchange** | 路由键通配符匹配 | 按主题分发（课程使用） |
| **Fanout Exchange** | 广播到所有队列 | 广播通知 |

课程使用 **Topic Exchange**，因为它支持通配符路由（`activity.*`），未来可以灵活扩展。

## **7.6.发送消息（03:59:26）**

在 Activity Service 中，创建活动后发送消息到 RabbitMQ：

```java
// 1. 定义消息事件对象
package com.embarkx.activity.event;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ActivityEvent {

    private Long activityId;
    private Long userId;
    private String activityType;
    private String description;
    private Integer duration;
    private Double distance;
}
```

```java
// 2. 在 Service 中发送消息
@Service
@RequiredArgsConstructor
@Slf4j
public class ActivityService {

    private final ActivityRepository activityRepository;
    private final RabbitTemplate rabbitTemplate;

    @Transactional
    public ActivityResponse createActivity(ActivityRequest request) {
        // 验证用户（同步）
        String url = "http://user-service/api/users/" + request.getUserId();
        try {
            restTemplate.getForEntity(url, Object.class);
        } catch (Exception e) {
            throw new RuntimeException("User not found: " + request.getUserId());
        }

        // 保存活动到数据库
        Activity activity = Activity.builder()
                .description(request.getDescription())
                .duration(request.getDuration())
                .distance(request.getDistance())
                .activityType(request.getActivityType())
                .userId(request.getUserId())
                .build();

        Activity saved = activityRepository.save(activity);

        // 发送消息到 RabbitMQ（异步通知 AI Service）
        ActivityEvent event = ActivityEvent.builder()
                .activityId(saved.getId())
                .userId(saved.getUserId())
                .activityType(saved.getActivityType())
                .description(saved.getDescription())
                .duration(saved.getDuration())
                .distance(saved.getDistance())
                .build();

        rabbitTemplate.convertAndSend(
                RabbitMQConfig.EXCHANGE,
                RabbitMQConfig.ROUTING_KEY,
                event
        );

        log.info("Activity created and event sent: id={}", saved.getId());
        return mapToResponse(saved);
    }
}
```

**`@Transactional` 的作用**：数据库保存和消息发送在同一个事务中。如果 RabbitMQ 发送失败，事务回滚，数据库操作也撤销。保证了「要么都成功，要么都失败」。

**`convertAndSend` 的三个参数**：
1. Exchange 名称：`activity-exchange`
2. Routing Key：`activity-routing-key`
3. 消息对象：自动被 `Jackson2JsonMessageConverter` 序列化为 JSON

## **7.7.消费消息（04:24:20）**

在 AI Service 中接收消息：

```yaml
# ai-service 的 application.yml
spring:
  rabbitmq:
    host: localhost
    port: 5672
    username: guest
    password: guest
```

```java
package com.embarkx.ai.consumer;

import com.embarkx.ai.dto.ActivityEvent;
import com.embarkx.ai.service.RecommendationService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.amqp.rabbit.annotation.RabbitListener;
import org.springframework.stereotype.Component;

@Component
@RequiredArgsConstructor
@Slf4j
public class ActivityConsumer {

    private final RecommendationService recommendationService;

    @RabbitListener(queues = "activity-queue")
    public void consumeActivity(ActivityEvent event) {
        log.info("Received activity event: activityId={}, userId={}, type={}",
                event.getActivityId(), event.getUserId(), event.getActivityType());

        try {
            // 异步处理——调用 Gemini API 生成推荐
            recommendationService.generateRecommendation(event);
        } catch (Exception e) {
            log.error("Failed to process activity event: activityId={}",
                    event.getActivityId(), e);
            // 异常抛出后，RabbitMQ 会重试消息
        }
    }
}
```

**`@RabbitListener` 的工作机制**：
1. Spring Boot 启动时，自动创建队列的消费者
2. 当队列有新消息时，自动触发 `consumeActivity` 方法
3. 消息自动反序列化为 `ActivityEvent`（JSON → Java 对象）
4. 方法执行成功后自动确认消息（ACK），RabbitMQ 删除消息
5. 方法抛异常时，消息不会确认，RabbitMQ 重新投递

**重试问题**：Gemini API 调用失败时，`consumeActivity` 抛出异常，消息回到队列。如果不加限制，会无限重试。生产环境应该配置死信队列（DLQ）：

```yaml
spring:
  rabbitmq:
    listener:
      simple:
        retry:
          enabled: true
          max-attempts: 3
          initial-interval: 3000
```

---

