# **8.Gemini API 与 AI 推荐（04:34:07）**

## **8.1.Gemini API 简介**

Faisal 介绍了 Google Gemini API 的基本概念：

| **概念** | **说明** |
|---|---|
| **Gemini** | Google 的大语言模型（LLM） |
| **gemini-pro** | 纯文本输入输出的模型 |
| **generateContent** | 文本生成接口 |
| **API Key** | 访问 API 的密钥，从 Google AI Studio 获取 |

**为什么选 Gemini 而不是 OpenAI？**
- Gemini 有免费额度，适合学习和开发测试
- REST API 风格简单，直接用 HTTP 请求就能调用
- 不需要额外 SDK，Spring 的 RestTemplate 就能对接
- Faisal 演示时使用 Gemini，但课程内容同样适用于 OpenAI

## **8.2.Gemini API 请求格式**

```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=YOUR_API_KEY

Request Body:
{
  "contents": [
    {
      "parts": [
        { "text": "用户的提示词" }
      ]
    }
  ]
}

Response:
{
  "candidates": [
    {
      "content": {
        "parts": [
          { "text": "AI 的回复" }
        ]
      },
      "finishReason": "STOP"
    }
  ]
}
```

## **8.3.配置**

```yaml
gemini:
  api:
    key: ${GEMINI_API_KEY}       # 从环境变量读取（不要硬编码）
    url: https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent
```

**`${GEMINI_API_KEY}`**：从环境变量读取，而不是直接写在配置文件中。这样 API Key 不会泄露到代码仓库。

## **8.4.Gemini API DTO**

```java
package com.embarkx.ai.dto;

import lombok.AllArgsConstructor;
import lombok.Data;

import java.util.List;

@Data
public class GeminiRequest {

    private List<Content> contents;

    public GeminiRequest(String prompt) {
        this.contents = List.of(new Content(List.of(new Part(prompt))));
    }

    @Data
    @AllArgsConstructor
    public static class Content {
        private List<Part> parts;
    }

    @Data
    @AllArgsConstructor
    public static class Part {
        private String text;
    }
}
```

```java
package com.embarkx.ai.dto;

import lombok.Data;
import java.util.List;

@Data
public class GeminiResponse {

    private List<Candidate> candidates;

    @Data
    public static class Candidate {
        private Content content;
        private String finishReason;
    }

    @Data
    public static class Content {
        private List<Part> parts;
        private String role;
    }

    @Data
    public static class Part {
        private String text;
    }
}
```

**DTO 设计思路**：Gemini API 返回的 JSON 结构嵌套较深（`candidates[0].content.parts[0].text`），需要多层 DTO 来映射解析。

## **8.5.Prompt 设计与推荐生成（04:44:31）**

```java
package com.embarkx.ai.service;

import com.embarkx.ai.dto.ActivityEvent;
import com.embarkx.ai.dto.GeminiRequest;
import com.embarkx.ai.dto.GeminiResponse;
import com.embarkx.ai.dto.RecommendationResponse;
import com.embarkx.ai.entity.Recommendation;
import com.embarkx.ai.repository.RecommendationRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.client.RestTemplate;

@Service
@RequiredArgsConstructor
@Slf4j
public class RecommendationService {

    private final RecommendationRepository recommendationRepository;
    private final RestTemplate restTemplate;

    @Value("${gemini.api.key}")
    private String geminiApiKey;

    @Value("${gemini.api.url}")
    private String geminiApiUrl;

    @Transactional
    public void generateRecommendation(ActivityEvent event) {
        // 1. 构建 Prompt
        String prompt = buildPrompt(event);
        log.info("Sending prompt to Gemini API...");

        // 2. 构造 Gemini 请求
        GeminiRequest request = new GeminiRequest(prompt);

        // 3. 调用 Gemini API
        String url = geminiApiUrl + "?key=" + geminiApiKey;
        try {
            GeminiResponse response = restTemplate.postForObject(
                    url, request, GeminiResponse.class);

            // 4. 解析返回结果
            String content = extractContent(response);
            log.info("Gemini response received, length: {}", content.length());

            // 5. 保存推荐
            Recommendation recommendation = Recommendation.builder()
                    .userId(event.getUserId())
                    .content(content)
                    .activityType(event.getActivityType())
                    .build();

            recommendationRepository.save(recommendation);
            log.info("Recommendation saved for user: {}", event.getUserId());

        } catch (Exception e) {
            log.error("Failed to call Gemini API for activity: {}",
                    event.getActivityId(), e);
            throw new RuntimeException("Gemini API call failed", e);
        }
    }

    /**
     * 构建 Prompt——这是关键！Prompt 的质量决定了 AI 回复的质量。
     */
    private String buildPrompt(ActivityEvent event) {
        return String.format("""
                You are a professional fitness trainer. Based on the following
                activity data, provide a personalized fitness recommendation.

                Activity Data:
                - Type: %s
                - Duration: %d minutes
                - Distance: %.2f km
                - Description: %s

                Please provide:
                1. Performance Analysis: Evaluate the activity performance
                2. Improvement Tips: 2-3 specific tips for improvement
                3. Next Workout Suggestion: What to do next
                4. Safety Notes: Important safety recommendations

                Keep the response encouraging and constructive.
                """,
                event.getActivityType(),
                event.getDuration(),
                event.getDistance(),
                event.getDescription()
        );
    }

    /**
     * 从 Gemini 返回的嵌套 JSON 中提取文本内容
     */
    private String extractContent(GeminiResponse response) {
        if (response != null
                && response.getCandidates() != null
                && !response.getCandidates().isEmpty()) {

            GeminiResponse.Candidate candidate = response.getCandidates().get(0);

            if (candidate.getContent() != null
                    && candidate.getContent().getParts() != null
                    && !candidate.getContent().getParts().isEmpty()) {

                return candidate.getContent().getParts().get(0).getText();
            }
        }
        return "Unable to generate recommendation at this time.";
    }

    public List<RecommendationResponse> getByUserId(Long userId) {
        return recommendationRepository
                .findByUserIdOrderByCreatedAtDesc(userId)
                .stream()
                .map(this::mapToResponse)
                .toList();
    }

    private RecommendationResponse mapToResponse(Recommendation rec) {
        return RecommendationResponse.builder()
                .id(rec.getId())
                .userId(rec.getUserId())
                .content(rec.getContent())
                .activityType(rec.getActivityType())
                .createdAt(rec.getCreatedAt().toString())
                .build();
    }
}
```

**Prompt 设计要点**（Faisal 花时间讲解了这部分）：

1. **设定角色**：`You are a professional fitness trainer` ——给 AI 一个身份，让它知道应该以什么角色回答
2. **提供上下文**：给出活动数据（类型、时长、距离、描述）
3. **结构化输出要求**：要求分四个部分回答——分析、改进、建议、安全
4. **语气指导**：`Keep the response encouraging and constructive` ——让 AI 的语气更积极

同一个数据，Prompt 写得好坏直接影响推荐质量。

## **8.6.处理推荐结果（05:05:34）**

AI Service 的完整消费链路：

```
1. RabbitMQ 收到消息
       │
       ▼
2. @RabbitListener 触发 consumeActivity()
       │
       ▼
3. recommendationService.generateRecommendation(event)
       │
       ├── 构建 Prompt
       ├── 调用 Gemini API（可能耗时 2-10 秒）
       ├── 解析返回结果
       └── 保存到 recommendations 表
       │
       ▼
4. 前端刷新页面，GET /api/recommendations/user/{userId}
   可以看到新的推荐内容
```

---

