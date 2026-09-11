# 06 - 短信登录与 Session 共享

## 1. 短信登录流程

### 1.1 传统 Session 实现

1. 用户输入手机号，点击发送验证码
2. 校验手机号格式，生成验证码
3. 保存验证码到 Session
4. 发送短信验证码
5. 用户输入验证码，点击登录
6. 从 Session 取出验证码校验
7. 查询数据库用户信息
8. 保存用户信息到 Session

```java
@PostMapping("/code")
public Result sendCode(@RequestParam("phone") String phone, HttpSession session) {
    // 1. 校验手机号
    if (RegexUtils.isPhoneInvalid(phone)) {
        return Result.fail("手机号格式错误");
    }
    // 2. 生成验证码
    String code = RandomUtil.randomNumbers(6);
    // 3. 保存到 Session
    session.setAttribute("code", code);
    // 4. 发送短信
    log.info("发送短信验证码成功，验证码：{}", code);
    return Result.ok();
}

@PostMapping("/login")
public Result login(@RequestBody LoginFormDTO loginForm, HttpSession session) {
    String phone = loginForm.getPhone();
    String code = loginForm.getCode();
    // 校验验证码
    String cacheCode = (String) session.getAttribute("code");
    if (cacheCode == null || !cacheCode.equals(code)) {
        return Result.fail("验证码错误");
    }
    // 查询用户
    User user = query().eq("phone", phone).one();
    if (user == null) {
        user = createUserWithPhone(phone);
    }
    // 保存到 Session
    session.setAttribute("user", user);
    return Result.ok();
}
```

### 1.2 Session 集群共享问题

多台 Tomcat 之间并不共享 Session 存储空间。当请求切换到不同 Tomcat 服务时，导致数据丢失。

![Session 共享问题]

**问题原因**：Session 保存在 Tomcat 内存中，Tomcat 之间不互通。

**替代方案**：Redis 替代 Session — Redis 满足数据共享、内存存储、key-value 结构的需求。

### 1.3 基于 Redis 实现共享 Session 登录

**设计**：

| key | value |
|-----|-------|
| `login:code:手机号` | 验证码（有效期 2 分钟） |
| `login:token:随机token` | 用户信息（有效期 30 分钟） |

**流程图**：

**发送验证码**：
1. 校验手机号
2. 生成验证码
3. 保存验证码到 Redis：`SET login:code:手机号 验证码 EX 120`
4. 发送短信

**登录/注册**：
1. 校验手机号和验证码
2. 从 Redis 获取验证码：`GET login:code:手机号`
3. 比对验证码
4. 查询用户，不存在则创建新用户
5. 随机生成 Token -> UUID
6. User 转 HashMap 存入 Redis
7. 设置有效期 30 分钟 + 每次访问刷新有效期
8. 返回 Token

**实现代码**：

```java
@Service
public class UserServiceImpl extends ServiceImpl<UserMapper, User> 
    implements IUserService {

    @Resource
    private StringRedisTemplate stringRedisTemplate;

    @Override
    public Result sendCode(String phone, HttpSession session) {
        if (RegexUtils.isPhoneInvalid(phone)) {
            return Result.fail("手机号格式错误");
        }
        String code = RandomUtil.randomNumbers(6);
        // 保存验证码到 Redis，2 分钟有效期
        stringRedisTemplate.opsForValue().set(
            "login:code:" + phone, code, 2, TimeUnit.MINUTES);
        log.info("发送短信验证码成功，验证码: {}", code);
        return Result.ok();
    }

    @Override
    public Result login(LoginFormDTO loginForm, HttpSession session) {
        String phone = loginForm.getPhone();
        String code = loginForm.getCode();
        // 从 Redis 获取验证码
        String cacheCode = stringRedisTemplate.opsForValue()
            .get("login:code:" + phone);
        if (cacheCode == null || !cacheCode.equals(code)) {
            return Result.fail("验证码错误");
        }
        // 查询用户
        User user = query().eq("phone", phone).one();
        if (user == null) {
            user = createUserWithPhone(phone);
        }
        // 生成 Token
        String token = UUID.randomUUID().toString(true);
        // User 转为 HashMap
        UserDTO userDTO = BeanUtil.copyProperties(user, UserDTO.class);
        Map<String, Object> userMap = BeanUtil.beanToMap(userDTO, 
            new HashMap<>(),
            CopyOptions.create()
                .setIgnoreNullValue(true)
                .setFieldValueEditor((fieldName, fieldValue) -> 
                    fieldValue.toString()));
        // 存入 Redis，30 分钟有效期
        stringRedisTemplate.opsForHash().putAll(
            "login:token:" + token, userMap);
        stringRedisTemplate.expire("login:token:" + token, 30, TimeUnit.MINUTES);
        return Result.ok(token);
    }
}
```

---

## 2. 登录拦截器优化

### 2.1 两层拦截器设计

**拦截器1（RefreshTokenInterceptor）**：负责刷新 Token 有效期

```java
public class RefreshTokenInterceptor implements HandlerInterceptor {

    private StringRedisTemplate stringRedisTemplate;

    public RefreshTokenInterceptor(StringRedisTemplate stringRedisTemplate) {
        this.stringRedisTemplate = stringRedisTemplate;
    }

    @Override
    public boolean preHandle(HttpServletRequest request, 
            HttpServletResponse response, Object handler) {
        // 1. 获取请求头中的 Token
        String token = request.getHeader("authorization");
        if (StrUtil.isBlank(token)) {
            return true; // 不存在，放行给登录拦截器处理
        }
        // 2. 基于 Token 获取 Redis 中的用户
        Map<Object, Object> userMap = stringRedisTemplate.opsForHash()
            .entries("login:token:" + token);
        if (userMap.isEmpty()) {
            return true;
        }
        // 3. 将查询到的 Hash 数据转为 UserDTO
        UserDTO userDTO = BeanUtil.fillBeanWithMap(userMap, 
            new UserDTO(), false);
        // 4. 保存到 ThreadLocal
        UserHolder.saveUser(userDTO);
        // 5. 刷新有效期
        stringRedisTemplate.expire("login:token:" + token, 30, TimeUnit.MINUTES);
        return true;
    }
}
```

**拦截器2（LoginInterceptor）**：负责拦截未登录请求

```java
public class LoginInterceptor implements HandlerInterceptor {
    @Override
    public boolean preHandle(HttpServletRequest request, 
            HttpServletResponse response, Object handler) {
        // 判断 ThreadLocal 中是否有用户
        if (UserHolder.getUser() == null) {
            response.setStatus(401);
            return false;
        }
        return true;
    }
}
```

**WebMvcConfig** 配置拦截器执行顺序：

```java
@Configuration
public class WebMvcConfig implements WebMvcConfigurer {

    @Resource
    private StringRedisTemplate stringRedisTemplate;

    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        // 拦截器1（order 0）：刷新 Token，拦截所有路径
        registry.addInterceptor(new RefreshTokenInterceptor(stringRedisTemplate))
            .addPathPatterns("/**").order(0);
        // 拦截器2（order 1）：登录校验
        registry.addInterceptor(new LoginInterceptor())
            .excludePathPatterns(
                "/user/login", "/user/code",
                "/blog/hot", "/shop/**", "/voucher/**"
            ).order(1);
    }
}
```
