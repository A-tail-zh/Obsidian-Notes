# 05.JWT（JSON Web Token）

> 学习来源：[jwt.io - Introduction](https://www.jwt.io/introduction#what-is-json-web-token)

## 1.什么是 JWT

JWT 是一个开放标准（RFC 7519），定义了一种紧凑且自包含的方式，以 JSON 对象在各方之间安全传输信息。信息经过数字签名，可验证和信任。

- **签名方式**：HMAC（共享密钥）或 RSA/ECDSA（公私钥对）
- **签名令牌**：验证 claims 的完整性，防止篡改
- **加密令牌**：隐藏 claims，提供机密性

## 2.使用场景

| 场景 | 说明 |
| --- | --- |
| **授权（Authorization）** | 最常见场景。登录后每次请求携带 JWT，访问有权限的路由、服务和资源。SSO 单点登录广泛使用 JWT |
| **信息交换** | 签名可验证发送方身份，并确保内容未被篡改 |

## 3.JWT 结构

JWT 由三部分组成，用 `.` 分隔：

```
xxxxx.yyyyy.zzzzz
```

### 3.1.Header（头部）

通常包含两部分：令牌类型（JWT）和签名算法。

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

该 JSON 经过 **Base64URL** 编码，形成 JWT 的第一部分。

### 3.2.Payload（载荷）

包含 claims（声明），有三种类型：

| 类型 | 说明 |
| --- | --- |
| **Registered claims** | 预定义的推荐声明，如 `iss`（签发者）、`exp`（过期时间）、`sub`（主题）、`aud`（受众）。注意名称只有三个字符，保持紧凑 |
| **Public claims** | 自定义声明，应在 IANA JWT Registry 注册或使用防冲突 URI 命名空间 |
| **Private claims** | 双方私下约定的自定义声明 |

```json
{
  "sub": "1234567890",
  "name": "John Doe",
  "admin": true
}
```

> ⚠️ 签名令牌的 Payload 仅防篡改，任何人可读。**不要将敏感信息放入 Payload 或 Header，除非经过加密。**

### 3.3.Signature（签名）

签名使用编码后的 Header、Payload、密钥和 Header 中指定的算法生成：

```
HMACSHA256(
  base64UrlEncode(header) + "." + base64UrlEncode(payload),
  secret
)
```

签名用于：
- 验证消息在传输过程中未被篡改
- 使用私钥签名时，可验证发送方身份

## 4.工作流程

```
客户端                                授权服务器                资源服务器
  │                                      │                        │
  │  1. 请求授权（如 OAuth 授权码流程）     │                        │
  │─────────────────────────────────────▶│                        │
  │                                      │                        │
  │  2. 返回 Access Token (JWT)          │                        │
  │◀─────────────────────────────────────│                        │
  │                                      │                        │
  │  3. 请求资源（Authorization: Bearer <token>）                 │
  │─────────────────────────────────────────────────────────────▶│
  │                                      │                        │
  │  4. 返回受保护资源                    │                        │
  │◀─────────────────────────────────────────────────────────────│
```

### 4.1.Authorization Header

```http
Authorization: Bearer <token>
```

- 这是**无状态**授权机制
- 服务端检查 Header 中的 JWT 有效性即可
- JWT 中包含必要数据时，可减少数据库查询
- ⚠️ 有些服务器不接受超过 8KB 的 Header，不要让 JWT 过大
- 因为不依赖 Cookie，CORS 不是问题

## 5.为什么选择 JWT

| 对比维度 | JWT | SAML | SWT |
| --- | --- | --- | --- |
| 编码格式 | JSON | XML | JSON |
| 体积 | 小（JSON 更精简） | 大 | 小 |
| 签名方式 | HMAC / RSA / ECDSA | XML 数字签名 | 仅 HMAC |
| 解析难度 | 简单（语言原生支持 JSON） | 复杂（XML 无自然文档-对象映射） | 简单 |
| 移动端兼容 | 好 | 差 | 好 |

## 6.验证 vs 校验

| 概念 | 关注点 | 具体操作 |
| --- | --- | --- |
| **Validation（校验）** | 结构、格式、内容 | 检查三部分结构、Base64URL 编码正确性、`exp`/`iat`/`nbf` 等 claims 是否合理 |
| **Verification（验证）** | 真实性、完整性 | 签名验证、`iss` 签发者检查、`aud` 受众匹配 |

实际应用中，两者通常合并为「JWT 验证」。

## 7.编码 vs 解码

- **编码**：Header 和 Payload 的 JSON → Base64URL → 拼接 → 生成签名 → 最终 JWT 字符串
- **解码**：Base64URL 还原为 JSON（任何人可读，无需密钥）。完整的「解码」通常包含签名验证：用相同算法和密钥重新签名并比对

## 8.安全注意事项

1. **不要存储敏感数据**：签名令牌的 Header 和 Payload 任何人可解码阅读
2. **不要在浏览器存储中放敏感会话数据**（localStorage 不安全）
3. **令牌有效期尽量短**：Token 即凭证，不宜长期有效
4. **Header 大小限制**：部分服务器限制 Header 不超过 8KB
5. **使用 HTTPS**：防止 Token 在传输中被截获

## 9.速查表

| 项目 | 说明 |
| --- | --- |
| 格式 | `Header.Payload.Signature` |
| 编码 | Base64URL（非标准 Base64） |
| 常用签名算法 | HS256、RS256、ES256 |
| 常用 Registered Claim | `iss`、`sub`、`aud`、`exp`、`iat`、`nbf` |
| 传输方式 | `Authorization: Bearer <token>` |
