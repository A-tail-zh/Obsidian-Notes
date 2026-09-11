# **11.Keycloak 认证与授权（06:14:47）**

## **11.1.OAuth 2.0 核心概念（06:19:12）**

| **角色** | **本课程中的对应** | **职责** |
|---|---|---|
| **Resource Owner** | 用户 | 拥有数据的人 |
| **Client** | 前端 React SPA | 需要访问用户数据的应用 |
| **Authorization Server** | Keycloak | 验证身份、发放 Token |
| **Resource Server** | 后端 API 服务 | 验证 Token、提供数据 |

**Token 的类型**：
- **Access Token**：JWT 格式，调用 API 时携带，有效期短（如 5 分钟）
- **Refresh Token**：Access Token 过期后用来换新的，有效期长
- **ID Token**：JWT 格式的用户身份信息

## **11.2.OAuth 2.0 的授权模式（06:35:00）**

**Authorization Code + PKCE（课程使用）**：
```
前端 → 生成 Code Verifier（随机字符串）
     → SHA256 哈希 → Code Challenge
     → 跳转到 Keycloak 登录页（带 code_challenge）
     → 用户登录
     → Keycloak 返回 Authorization Code
     → 前端用 Code + Code Verifier 换 Token
     → 得到 Access Token → 调用后端 API
```

**为什么必须用 PKCE？**
SPA（单页应用）不能安全存储 Client Secret。PKCE 用动态生成的 Code Verifier 替代静态密钥，即使授权码被拦截，没有原始的 Verifier 也换不到 Token。

**其他模式对比**：

| **模式** | **密钥需求** | **安全性** | **适用场景** |
|---|---|---|---|
| Authorization Code + PKCE | 无密钥 | 高 ✅ | SPA、移动端 |
| Authorization Code | 需 Client Secret | 高 | 有后端的 Web 应用 |
| Implicit | 无密钥 | 低 ❌ | 已废弃 |

## **11.3.PKCE 流程详解（06:40:23）**

```
                 Frontend (SPA)                Keycloak
                      │                           │
                      │  1. 生成随机字符串          │
                      │     (Code Verifier)        │
                      │  2. SHA256 哈希            │
                      │     (Code Challenge)       │
                      │                           │
                      │  3. 跳转登录页              │
                      │  ?response_type=code       │
                      │  &code_challenge=xxx       │
                      │  &code_challenge_method=S256│
                      │──────────────────────────▶│
                      │                           │
                      │  4. 用户输入用户名密码       │
                      │                           │
                      │  5. 返回 Authorization Code │
                      │  302 redirect?code=abc123  │
                      │◀──────────────────────────│
                      │                           │
                      │  6. 用 Code 换 Token       │
                      │  POST /token              │
                      │  grant_type=authorization_code│
                      │  code=abc123              │
                      │  code_verifier=原始随机串   │
                      │──────────────────────────▶│
                      │                           │
                      │  7. 验证 Code Verifier      │
                      │  SHA256(verifier) == challenge? │
                      │  匹配 → 发放 Token          │
                      │◀──────────────────────────│
                      │  {access_token, refresh_token, id_token} │
                      │                           │
```

## **11.4.Keycloak 服务端配置（06:46:33）**

**Docker 部署**：
```yaml
services:
  keycloak:
    image: quay.io/keycloak/keycloak:23.0
    ports:
      - "8081:8080"
    environment:
      KEYCLOAK_ADMIN: admin
      KEYCLOAK_ADMIN_PASSWORD: admin
    command: start-dev
```

**控制台配置步骤**：

1. 创建 Realm：`embarkx-realm`
2. 创建前端 Client（SPA）：
   - Client ID: `embarkx-spa`
   - Standard Flow: ON
   - PKCE: S256
3. 创建后端 Client：
   - Client ID: `backend-service`
   - Client Authentication: ON
4. 创建 User + 设置密码 + 分配角色

## **11.5.微服务集成 Keycloak（06:55:02）**

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
</dependency>
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-security</artifactId>
</dependency>
```

```yaml
spring:
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: http://localhost:8081/realms/embarkx-realm
          jwk-set-uri: http://localhost:8081/realms/embarkx-realm/protocol/openid-connect/certs
```

**`issuer-uri`**：指定 Token 的签发方，Spring Security 用这个地址验证 Token 的 `iss` 声明。

**`jwk-set-uri`**：Keycloak 暴露的公钥地址。Spring Security 用公钥验证 JWT 签名，确保 Token 没有被篡改。

```java
@Configuration
@EnableWebSecurity
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http
            .csrf(csrf -> csrf.disable())
            .sessionManagement(session ->
                session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/api/public/**").permitAll()
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 ->
                oauth2.jwt(Customizer.withDefaults()));

        return http.build();
    }

    @Bean
    public JwtAuthenticationConverter jwtAuthenticationConverter() {
        JwtGrantedAuthoritiesConverter converter = new JwtGrantedAuthoritiesConverter();
        converter.setAuthorityPrefix("ROLE_");
        converter.setAuthoritiesClaimName("roles");
        JwtAuthenticationConverter jwtConverter = new JwtAuthenticationConverter();
        jwtConverter.setJwtGrantedAuthoritiesConverter(converter);
        return jwtConverter;
    }
}
```

**`SessionCreationPolicy.STATELESS`**：微服务是 RESTful 架构，不应该依赖 HTTP Session。每次请求都携带 JWT，服务端无状态。

## **11.6.Keycloak 与 User Service 同步（07:15:30 + 07:29:53）**

这是一个容易混淆的点。Faisal 花时间详细解释：

**问题**：
- Keycloak 管理认证（用户登录）
- User Service 管理业务数据（用户资料、关联的活动）
- 用户注册时，Keycloak 创建了用户，但 User Service 数据库还没有这个用户

**解决方案**：

```
1. 用户通过 Keycloak 登录
2. 前端拿到 JWT Token（包含 sub = Keycloak 用户 ID）
3. 前端调后端 API 时携带 Token
4. Gateway 验证 Token 是否有效
5. User Service 从 JWT 中提取 sub
6. User Service 查本地数据库：
   - keycloak_id 存在 → 返回已有用户
   - keycloak_id 不存在 → 创建新用户并保存 keycloak_id
```

**代码实现**：

```java
@PostMapping("/sync")
public ResponseEntity<UserResponse> syncUser(@RequestBody SyncUserRequest request) {
    return ResponseEntity.ok(
            userService.syncKeycloakUser(
                    request.getKeycloakId(),
                    request.getUsername(),
                    request.getEmail()));
}
```

**`findByKeycloakId()` 方法**：

```java
// 在 UserRepository 中
Optional<User> findByKeycloakId(String keycloakId);
```

**同步的时机**：
不是实时的，而是「按需同步」——用户第一次请求后端 API 时自动同步。设计上属于「最终一致性」。

---

