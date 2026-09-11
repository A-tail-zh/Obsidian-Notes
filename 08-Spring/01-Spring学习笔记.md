---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_715a592ea50c11f1903b525400f8a581
    ReservedCode1: /oWQJnsYiF2OKvUC00xppt3wEpP3XSXB0Y828A2iZEproAd41PJsmjJsyWeEk/RG4uan2qE0eVq8U3InRQwihJImAxGi1xtY4SvSoU5wHUMbHyhASVYyKyGndS1bvlzLFT0/4EMCrKKCqoI0DRXY9u5pt203gCJQZj3Oi7qv7+3lWBeyu945/bwiObw=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_715a592ea50c11f1903b525400f8a581
    ReservedCode2: /oWQJnsYiF2OKvUC00xppt3wEpP3XSXB0Y828A2iZEproAd41PJsmjJsyWeEk/RG4uan2qE0eVq8U3InRQwihJImAxGi1xtY4SvSoU5wHUMbHyhASVYyKyGndS1bvlzLFT0/4EMCrKKCqoI0DRXY9u5pt203gCJQZj3Oi7qv7+3lWBeyu945/bwiObw=
---

# 01 - Spring 学习笔记

> 来源：[CSDN【狂神说】Spring学习笔记（全）](https://blog.csdn.net/li643937579/article/details/109569887)

---

## 1、Spring

### 1.1 简介

Spring：春天——给软件行业带来了春天！

- 2002 年，首次推出了 Spring 框架的雏形：interface21 框架
- Spring 框架即以 interface21 框架为基础，经过重新设计，并不断丰富其内涵，于 2004 年 3 月 24 日发布了 1.0 正式版
- Rod Johnson，Spring Framework 创始人，著名作者。很难想象 Rod Johnson 的学历，真的让好多人大吃一惊，他是悉尼大学的博士，然而他的专业不是计算机，而是音乐学

Spring 理念：使现有的技术更加容易使用，本身是一个大杂烩，整合了现有的技术框架！

- SSH：Struct2 + Spring + Hibernate
- SSM：SpringMVC + Spring + Mybatis

**相关链接**：
- 官网：https://spring.io/projects/spring-framework#overview
- 官方下载地址：https://repo.spring.io/release/org/springframework/spring/
- GitHub：https://github.com/spring-projects/spring-framework

**Maven 依赖**：

```xml
<!-- https://mvnrepository.com/artifact/org.springframework/spring-webmvc -->
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-webmvc</artifactId>
    <version>5.2.0.RELEASE</version>
</dependency>

<!-- https://mvnrepository.com/artifact/org.springframework/spring-webmvc -->
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-jdbc</artifactId>
    <version>5.2.0.RELEASE</version>
</dependency>
```

### 1.2 优点

- Spring 是一个开源的免费的框架（容器）！
- Spring 是一个轻量级的、非入侵式的框架！
- 控制反转（IOC），面向切面编程（AOP）！
- 支持事务的处理，对框架整合的支持！

> 总结一句话：Spring 就是一个轻量级的控制反转（IOC）和面向切面编程（AOP）的框架！

### 1.3 组成

Spring 框架由多个模块组成（核心容器、AOP 与支持、数据访问/集成、Web、测试等），各模块共同构成了完整的 Spring 生态。

### 1.4 拓展

现代化的 Java 开发！说白就是基于 Spring 的开发！

- **Spring Boot**
  - 一个快速开发的脚手架
  - 基于 SpringBoot 可以快速的开发单个微服务
  - 约定大于配置
- **Spring Cloud**
  - SpringCloud 是基于 SpringBoot 实现的

因为现在大多数公司都在使用 SpringBoot 进行快速开发，学习 SpringBoot 的前提，需要完全掌握 Spring 及 SpringMVC！承上启下的作用！

> 弊端：发展了太久之后，违背了原来的理念！配置十分繁琐，人称："配置地狱！"

## 2、IOC 理论推导

**UserDao 接口**：

```java
public interface UserDao {
    void getUser();
}
```

**UserDaoImpl 实现类**：

```java
public class UserDaoImpl implements UserDao {
    public void getUser() {
        System.out.println("默认获取用户数据");
    }
}
```

**UserService 业务接口**：

```java
public interface UserService {
    void getUser();
}
```

**UserServiceImpl 业务实现类**：

```java
public class UserServiceImpl implements UserService {

    private UserDao userDao = new UserDaoImpl();

    public void getUser() {
        userDao.getUser();
    }
}
```

**测试**：

```java
public class MyTest {
    public static void main(String[] args) {

        // 用户实际调用的是业务层，dao 层他们不需要接触！
        UserService userService = new UserServiceImpl();
        userService.getUser();
    }
}
```

在我们之前的业务中，用户的需求可能会影响我们原来的代码，我们需要根据用户的需求去修改原代码！如果程序代码量十分大，修改一次的成本代价十分昂贵！

我们使用一个 Set 接口实现，已经发生了革命性的变化！

```java
private UserDao userDao;

// 利用 set 进行动态实现值的注入！
public void setUserDao(UserDao userDao) {
    this.userDao = userDao;
}
```

- 之前，程序是主动创建对象！控制权在程序员手上！
- 使用了 set 注入后，程序不再具有主动性，而是变成了被动的接收对象！

这种思想，从本质上解决了问题，我们程序员不用再去管理对象的创建了。系统的耦合性大大降低，可以更加专注的在业务的实现上！**这是 IOC 的原型！**

### IOC 本质

控制反转 IoC（Inversion of Control），是一种设计思想，**DI（依赖注入）是实现 IoC 的一种方法**，也有人认为 DI 只是 IoC 的另一种说法。没有 IoC 的程序中，我们使用面向对象编程，对象的创建与对象间的依赖关系完全硬编码在程序中，对象的创建由程序自己控制，控制反转后将对象的创建转移给第三方，个人认为所谓控制反转就是：**获得依赖对象的方式反转了**。

- 采用 XML 方式配置 Bean 的时候，Bean 的定义信息是和实现分离的，而采用注解的方式可以把两者合为一体，Bean 的定义信息直接以注解的形式定义在实现类中，从而达到了零配置的目的
- 控制反转是一种通过描述（XML 或注解）并通过第三方去生产或获取特定对象的方式。在 Spring 中实现控制反转的是 IoC 容器，其实现方法是依赖注入（Dependency Injection，DI）

## 3、HelloSpring

**新建一个 maven 项目，编写实体类**：

```java
public class Hello {
    private String str;

    public String getStr() {
        return str;
    }

    public void setStr(String str) {
        this.str = str;
    }

    @Override
    public String toString() {
        return "Hello{" +
                "str='" + str + '\'' +
                '}';
    }
}
```

**编写 xml 配置文件**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        https://www.springframework.org/schema/beans/spring-beans.xsd">

    <!--使用Spring来创建对象，在Spring这些都称为Bean
    类型 变量名 = new 类型();
    Hello hello = new Hello();

    id = 变量名
    class = new的对象
    property 相当于给对象中的属性设置一个值！
        -->
    <bean id="hello" class="com.kuang.pojo.Hello">
        <property name="str" value="Spring"/>
    </bean>
</beans>
```

**测试**：

```java
public class MyTest {
    public static void main(String[] args) {
        // 获取Spring的上下文对象！
        ApplicationContext context = new ClassPathXmlApplicationContext("beans.xml");

        // 我们的对象现在都在Spring中的管理了，我们需要使用，直接去里面取出来就可以！
        Hello hello = (Hello) context.getBean("hello");
        System.out.println(hello.toString());
    }
}
```

**思考问题？**

- Hello 对象是谁创建的？
  - Hello 对象是由 Spring 创建的
- Hello 对象的属性是怎么设置的？
  - Hello 对象的属性是由 Spring 容器设置的

这个过程就叫控制反转：

- **控制**：谁来控制对象的创建，传统应用程序的对象是由程序本身控制创建的，使用 Spring 后，对象是由 Spring 来创建的
- **反转**：程序本身不创建对象，而变成被动的接收对象
- **依赖注入**：就是利用 set 方法来进行注入的

IOC 是一种编程思想，由主动的编程变成被动的接收。

可以通过 `new ClassPathXmlApplicationContext` 去浏览一下底层源码。

> OK，到了现在，我们彻底不用在程序中去改动了，要实现不同的操作，只需要在 xml 配置文件中进行修改，所谓的 IOC，一句话搞定：**对象由 Spring 来创建，管理，装配！**

## 4、IOC 创建对象的方式

使用无参构造创建对象，默认！

假设我们要使用有参构造创建对象：

**下标赋值**：

```xml
<!--第一种方式：下标赋值    -->
<bean id="user" class="com.kuang.pojo.User">
    <constructor-arg index="0" value="狂神说Java"/>
</bean>
```

**类型**：

```xml
<!--第二种方式：通过类型的创建，不建议使用    -->
<bean id="user" class="com.kuang.pojo.User">
    <constructor-arg type="java.lang.String" value="lifa"/>
</bean>
```

**参数名**：

```xml
<!--第三种方式：直接通过参数名来设置    -->
<bean id="user" class="com.kuang.pojo.User">
    <constructor-arg name="name" value="李发"/>
</bean>
```

> 总结：在配置文件加载的时候，容器中管理的对象就已经初始化了！

## 5、Spring 配置

### 5.1 别名

```xml
<!--别名，如果添加了别名，我们也可以使用别名获取到这个对象-->
<alias name="user" alias="userNew"/>
```

### 5.2 Bean 的配置

```xml
<!--
id：bean的唯一标识符，也就是相当于我们学的对象名
class：bean对象所对应的全限定名：包名+类名
name：也是别名，而且name可以同时取多个别名
    -->
<bean id="userT" class="com.kuang.pojo.UserT" name="user2 u2,u3;u4">
    <property name="name" value="黑心白莲"/>
</bean>
```

### 5.3 import

这个 import，一般用于团队开发使用，它可以将多个配置文件，导入合并为一个。

假设，现在项目中有多个人开发，这三个人负责不同的类开发，不同的类需要注册在不同的 bean 中，我们可以利用 import 将所有人的 beans.xml 合并为一个总的！

- 张三
- 李四
- 王五

**applicationContext.xml**：

```xml
<import resource="bean.xml"/>
<import resource="bean2.xml"/>
<import resource="bean3.xml"/>
```

使用的时候，直接使用总的配置就可以了。

## 6、依赖注入

### 6.1 构造器注入

前面已经介绍过，参考「4、IOC 创建对象的方式」。

### 6.2 Set 方式注入【重点】

依赖注入：Set 注入

- **依赖**：bean 对象的创建依赖于容器！
- **注入**：bean 对象中的所有属性，由容器来注入！

**【环境搭建】**

**复杂类型**：

```java
public class Address {
    private String address;

    public String getAddress() {
        return address;
    }

    public void setAddress(String address) {
        this.address = address;
    }
}
```

**真实测试对象**：

```java
public class Student {

    private String name;
    private Address address;
    private String[] books;
    private List<String> hobbies;
    private Map<String, String> card;
    private Set<String> games;
    private String wife;
    private Properties info;
}
```

**beans.xml**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        https://www.springframework.org/schema/beans/spring-beans.xsd">

    <bean id="student" class="com.kuang.pojo.Student">
        <!--第一种：普通值注入，value        -->
        <property name="name" value="黑心白莲"/>
    </bean>
</beans>
```

**测试类**：

```java
public class MyTest {
    public static void main(String[] args) {
        ApplicationContext context = new ClassPathXmlApplicationContext("beans.xml");

        Student student = (Student) context.getBean("student");
        System.out.println(student.getName());
    }
}
```

**完善注入信息**：

```xml
<bean id="address" class="com.kuang.pojo.Address">
    <property name="address" value="西安"/>
</bean>

<bean id="student" class="com.kuang.pojo.Student">
    <!--第一种：普通值注入，value        -->
    <property name="name" value="黑心白莲"/>

    <!--第二种：Bean 注入，ref        -->
    <property name="address" ref="address"/>

    <!--数组        -->
    <property name="books">
        <array>
            <value>红楼梦</value>
            <value>西游记</value>
            <value>水浒传</value>
            <value>三国演义</value>
        </array>
    </property>

    <!--List        -->
    <property name="hobbies">
        <list>
            <value>打篮球</value>
            <value>看电影</value>
            <value>敲代码</value>
        </list>
    </property>

    <!--Map        -->
    <property name="card">
        <map>
            <entry key="身份证" value="123456789987456321"/>
            <entry key="银行卡" value="359419496419481649"/>
        </map>
    </property>

    <!--Set        -->
    <property name="games">
        <set>
            <value>LOL</value>
            <value>COC</value>
            <value>BOB</value>
        </set>
    </property>

    <!--NULL        -->
    <property name="wife">
        <null/>
    </property>

    <!--Properties        -->
    <property name="info">
        <props>
            <prop key="driver">20191029</prop>
            <prop key="url">102.0913.524.4585</prop>
            <prop key="user">黑心白莲</prop>
            <prop key="password">123456</prop>
        </props>
    </property>
</bean>
```

### 6.3 拓展方式注入

我们可以使用 **p 命名空间**和 **c 命名空间**进行注入。

**使用**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:p="http://www.springframework.org/schema/p"
       xmlns:c="http://www.springframework.org/schema/c"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        https://www.springframework.org/schema/beans/spring-beans.xsd">

    <!--p命名空间注入，可以直接注入属性的值：property-->
    <bean id="user" class="com.kuang.pojo.User" p:name="黑心白莲" p:age="20"/>

    <!--c命名空间注入，通过构造器注入：constructor-args-->
    <bean id="user2" class="com.kuang.pojo.User" c:name="狂神" c:age="22"/>

</beans>
```

**测试**：

```java
@Test
public void test2() {
    ApplicationContext context = new ClassPathXmlApplicationContext("userbeans.xml");

    User user = context.getBean("user", User.class);
    System.out.println(user);

    User user2 = context.getBean("user2", User.class);
    System.out.println(user2);
}
```

> 注意点：p 命名和 c 命名空间不能直接使用，需要导入 xml 约束！

```xml
xmlns:p="http://www.springframework.org/schema/p"
xmlns:c="http://www.springframework.org/schema/c"
```

### 6.4 bean 的作用域

**单例模式（Spring 默认机制）**：

```xml
<bean id="user2" class="com.kuang.pojo.User" c:name="狂神" c:age="22" scope="singleton"/>
```

**原型模式**：每次从容器中 get 的时候，都会产生一个新对象！

```xml
<bean id="user2" class="com.kuang.pojo.User" c:name="狂神" c:age="22" scope="prototype"/>
```

> 其余的 request、session、application 这些只能在 web 开发中使用到！

## 7、Bean 的自动装配

自动装配是 Spring 满足 bean 依赖一种方式！Spring 会在上下文中自动寻找，并自动给 bean 装配属性！

在 Spring 中有三种装配的方式：

1. 在 xml 中显式的配置
2. 在 java 中显式配置
3. **隐式的自动装配 bean【重要】**

### 7.1 测试

环境搭建：创建项目，一个人有两个宠物！

```xml
<bean id="cat" class="com.kuang.pojo.Cat"/>
<bean id="dog" class="com.kuang.pojo.Dog"/>

<bean id="people" class="com.kuang.pojo.People">
    <property name="name" value="小白莲"/>
    <property name="cat" ref="cat"/>
    <property name="dog" ref="dog"/>
</bean>
```

### 7.2 ByName 自动装配

```xml
<!--
byName：会自动在容器上下文中查找，和自己对象set方法后面的值对应的bean id！
    -->
<bean id="people" class="com.kuang.pojo.People" autowire="byName">
    <property name="name" value="小白莲"/>
</bean>
```

### 7.3 ByType 自动装配

```xml
<!--
byType：会自动在容器上下文中查找，和自己对象属性类型相同的bean！
    -->
<bean id="people" class="com.kuang.pojo.People" autowire="byType">
    <property name="name" value="小白莲"/>
</bean>
```

**小结**：

- ByName 的时候，需要保证所有 bean 的 id 唯一，并且这个 bean 需要和自动注入的属性的 set 方法的值一致！
- ByType 的时候，需要保证所有 bean 的 class 唯一，并且这个 bean 需要和自动注入的属性的类型一致！

### 7.4 使用注解实现自动装配

jdk1.5 支持的注解，Spring2.5 就支持注解了！

要使用注解须知：

1. 导入约束
2. 配置注解的支持

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:context="http://www.springframework.org/schema/context"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
	        https://www.springframework.org/schema/beans/spring-beans.xsd
	        http://www.springframework.org/schema/context
	        https://www.springframework.org/schema/context/spring-context.xsd">

    <!--开启注解的支持    -->
    <context:annotation-config/>
</beans>
```

**@Autowired**

直接在属性上使用即可！也可以在 set 方法上使用！

使用 Autowired 我们就可以不用编写 set 方法了，前提是你这个自动配置的属性在 IOC（Spring）容器中存在，且符合名字 ByName！

科普：

- `@Nullable` 字段标记了了这个注解，说明这个字段可以为 null

```java
public @interface Autowired {
    boolean required() default true;
}
```

测试代码：

```java
public class People {
    // 如果显式定义了 Autowired 的 required 属性为 false，说明这个对象可以为 null，否则不允许为空
    @Autowired(required = false)
    private Cat cat;
    @Autowired
    private Dog dog;
    private String name;
}
```

如果 @Autowired 自动装配的环境比较复杂，自动装配无法通过一个注解【@Autowired】完成的时候，我们可以使用 `@Qualifier(value = "xxx")` 去配置 @Autowired 的使用，指定一个唯一的 bean 对象注入！

```java
public class People {
    @Autowired
    @Qualifier(value = "cat111")
    private Cat cat;
    @Autowired
    @Qualifier(value = "dog222")
    private Dog dog;
    private String name;
}
```

**@Resource**

```java
public class People {

    @Resource
    private Cat cat;

    @Resource
    private Dog dog;
}
```

**小结：@Resource 和 @Autowired 的区别**：

| 对比项 | @Autowired | @Resource |
|--------|-----------|-----------|
| 实现方式 | 通过 byType 的方式实现，而且必须要求这个对象存在 | 默认通过 byName 的方式实现，如果找不到名字，则通过 byType 实现；如果两个都找不到的情况下，就报错 |
| 使用场景 | 常用 | 常用 |

## 8、使用注解开发

在 Spring4 之后，要使用注解开发，必须要保证 aop 的包导入了。

使用注解需要导入约束，配置注解的支持：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:context="http://www.springframework.org/schema/context"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
	        https://www.springframework.org/schema/beans/spring-beans.xsd
	        http://www.springframework.org/schema/context
	        https://www.springframework.org/schema/context/spring-context.xsd">

    <!--开启注解的支持    -->
    <context:annotation-config/>
</beans>
```

**bean**

属性如何注入：

```java
// 等价于 <bean id="user" class="com.kuang.pojo.User"/>
// @Component 组件
@Component
public class User {

    // 相当于  <property name="name" value="白莲"/>
    @Value("白莲")
    public String name;
}
```

**衍生的注解**

@Component 有几个衍生注解，我们在 web 开发中，会按照 mvc 三层架构分层：

- dao：【@Repository】
- service：【@Service】
- controller：【@Controller】

这四个注解功能都是一样的，都是代表将某个类注册到 Spring 中，装配 Bean。

**自动装配**

- `@Autowired`：自动装配通过类型、名字。如果 Autowired 不能唯一自动装配上属性，则需要通过 `@Qualifier(value = "xxx")` 去配置
- `@Nullable`：字段标记了了这个注解，说明这个字段可以为 null
- `@Resource`：自动装配通过名字、类型

**作用域**

```java
@Component
@Scope("singleton")
public class User {

    // 相当于  <property name="name" value="白莲"/>
    @Value("白莲")
    public String name;
}
```

**小结**

xml 与注解：

- xml 更加万能，适用于任何场合！维护简单方便
- 注解不是自己类使用不了，维护相对复杂！

xml 与注解最佳实践：

- xml 用来管理 bean
- 注解只负责完成属性的注入

我们在使用的过程中，只需要注意一个问题：必须让注解生效，就需要开启注解的支持：

```xml
<!--指定要扫描的包，这个包下的注解就会生效-->
<context:component-scan base-package="com.kuang"/>
<!--开启注解的支持    -->
<context:annotation-config/>
```

## 9、使用 Java 的方式配置 Spring

我们现在要完全不使用 Spring 的 xml 配置了，全权交给 Java 来做！

JavaConfig 是 Spring 的一个子项目，在 Spring4 之后，它成为了一个核心功能！

**实体类**：

```java
// 这里这个注解的意思，就是说明这个类被 Spring 接管了，注册到了容器中
@Component
public class User {
    private String name;

    public String getName() {
        return name;
    }

    @Value("黑心白莲") // 属性注入值
    public void setName(String name) {
        this.name = name;
    }

    @Override
    public String toString() {
        return "User{" +
                "name='" + name + '\'' +
                '}';
    }
}
```

**配置文件**：

```java
// 这个也会 Spring 容器托管，注册到容器中，因为它本来就是一个 @Component
// @Configuration 代表这是一个配置类，就和我们之前看的 beans.xml
@Configuration
@ComponentScan("com.kuang.pojo")
@Import(KuangConfig2.class)
public class KuangConfig {

    // 注册一个 bean，就相当于我们之前写的一个 bean 标签
    // 这个方法的名字，就相当于 bean 标签中 id 属性
    // 这个方法的返回值，就相当于 bean 标签中的 class 属性
    @Bean
    public User user() {
        return new User(); // 就是返回要注入到 bean 的对象！
    }
}
```

**测试类**：

```java
public class MyTest {
    public static void main(String[] args) {

        // 如果完全使用了配置类方式去做，我们就只能通过 AnnotationConfig 上下文来获取容器，通过配置类的 class 对象加载！
        ApplicationContext context = new AnnotationConfigApplicationContext(KuangConfig.class);

        User user = context.getBean("user", User.class);
        System.out.println(user.getName());
    }
}
```

> 这种纯 Java 的配置方式，在 SpringBoot 中随处可见！

## 10、代理模式

为什么要学习代理模式？因为这就是 SpringAOP 的底层！【SpringAOP 和 SpringMVC】

代理模式的分类：

- 静态代理
- 动态代理

### 10.1 静态代理

**角色分析**：

- 抽象角色：一般会使用接口或者抽象类来解决
- 真实角色：被代理的角色
- 代理角色：代理真实角色，代理真实角色后，我们一般会做一些附属操作
- 客户：访问代理对象的人！

**代码步骤**：

**接口**：

```java
// 租房
public interface Rent {
    public void rent();
}
```

**真实角色**：

```java
// 房东
public class Host implements Rent {
    public void rent() {
        System.out.println("房东出租房子！");
    }
}
```

**代理角色**：

```java
public class Proxy implements Rent {
    private Host host;

    public Proxy() {
    }

    public Proxy(Host host) {
        this.host = host;
    }

    public void rent() {
        host.rent();
        seeHouse();
        sign();
        fee();
    }

    // 看房
    public void seeHouse() {
        System.out.println("中介带着看房子！");
    }

    // 签合同
    public void sign() {
        System.out.println("和中介签署租赁合同！");
    }

    // 收费用
    public void fee() {
        System.out.println("中介收取费用！");
    }
}
```

**客户端访问代理角色**：

```java
public class Client {
    public static void main(String[] args) {
        // 房东要出租房子
        Host host = new Host();
//        host.rent();

        // 代理，中介帮房东出租房子，并且代理角色一般会有一些附属操作！
        Proxy proxy = new Proxy(host);

        // 不用面对房东，直接找中介租房即可！
        proxy.rent();
    }
}
```

**代理模式的好处**：

- 可以使真实角色的操作更加纯粹！不用去关注一些公共的业务
- 公共角色就交给代理角色！实现了业务的分工！
- 公共业务发生扩展的时候，方便集中管理！

**缺点**：

- 一个真实角色就会产生一个代理角色，代码量会翻倍，开发效率会变低

### 10.2 加深理解

**代码步骤**：

**接口**：

```java
public interface UserService {
    public void add();
    public void delete();
    public void update();
    public void query();
}
```

**真实角色**：

```java
// 真实角色
public class UserServiceImpl implements UserService {
    public void add() {
        System.out.println("增加了一个用户！");
    }

    public void delete() {
        System.out.println("删除了一个用户！");
    }

    public void update() {
        System.out.println("修改了一个用户！");
    }

    public void query() {
        System.out.println("查询了一个用户！");
    }
}
```

**代理角色**：

```java
public class UserServiceProxy implements UserService {
    private UserServiceImpl userService;

    public void setUserService(UserServiceImpl userService) {
        this.userService = userService;
    }

    public void add() {
        log("add");
        userService.add();
    }

    public void delete() {
        log("delete");
        userService.delete();
    }

    public void update() {
        log("update");
        userService.update();
    }

    public void query() {
        log("query");
        userService.query();
    }

    public void log(String msg) {
        System.out.println("[Debug] 使用了一个" + msg + "方法");
    }
}
```

**客户端访问代理角色**：

```java
public class Client {
    public static void main(String[] args) {
        UserServiceImpl userService = new UserServiceImpl();

        UserServiceProxy proxy = new UserServiceProxy();
        proxy.setUserService(userService);

        proxy.delete();
    }
}
```

### 10.3 动态代理

- 动态代理和静态代理角色一样
- 动态代理的代理类是动态生成的，不是我们直接写好的！
- 动态代理分为两大类：基于接口的动态代理，基于类的动态代理
  - 基于接口——JDK 动态代理【我们在这里使用】
  - 基于类：cglib
  - java 字节码实现：javassist

需要了解两个类：**Proxy**（代理）、**InvocationHandler**（调用处理程序）。

**代码步骤**：

**接口**：

```java
public interface Rent {
    public void rent();
}
```

**真实角色**：

```java
public class Host implements Rent {
    public void rent() {
        System.out.println("房东要出租房子！");
    }
}
```

**ProxyInvocationHandler 类**：

```java
// 我们会用这个类，自动生成代理类！
public class ProxyInvocationHandler implements InvocationHandler {
    // 被代理的接口
    private Rent rent;

    public void setRent(Rent rent) {
        this.rent = rent;
    }

    // 生成得到代理类
    public Object getProxy() {
        return Proxy.newProxyInstance(this.getClass().getClassLoader(),
                rent.getClass().getInterfaces(), this);
    }

    // 处理代理实例，并返回结果
    public Object invoke(Object proxy, Method method, Object[] args) throws Throwable {
        // 动态代理的本质，就是使用反射机制实现！
        Object result = method.invoke(rent, args);
        seeHose();
        fee();
        return result;
    }

    public void seeHose() {
        System.out.println("中介带着看房子！");
    }

    public void fee() {
        System.out.println("中介收取费用！");
    }
}
```

**测试**：

```java
public class Client {
    public static void main(String[] args) {
        // 真实角色
        Host host = new Host();

        // 代理角色：现在没有
        ProxyInvocationHandler pih = new ProxyInvocationHandler();

        // 通过调用程序处理角色来处理我们要调用的接口对象！
        pih.setRent(host);
        Rent proxy = (Rent) pih.getProxy(); // 这里的proxy就是动态生成的，我们并没有写
        proxy.rent();
    }
}
```

**在此，我们可以提炼出 ProxyInvocationHandler 作为工具类**：

```java
// 用这个类自动生成代理类！
public class ProxyInvocationHandler implements InvocationHandler {

    // 被代理的接口
    private Object target;

    public void setTarget(Object target) {
        this.target = target;
    }

    // 生成得到代理类
    public Object getProxy() {
        return Proxy.newProxyInstance(this.getClass().getClassLoader(),
                target.getClass().getInterfaces(), this);
    }

    // 处理代理实例，并返回结果
    public Object invoke(Object proxy, Method method, Object[] args) throws Throwable {
        log(method.getName());
        Object result = method.invoke(target, args);
        return result;
    }

    public void log(String msg) {
        System.out.println("[Debug] 使用了一个" + msg + "方法");
    }
}
```

**动态代理的好处**：

- 可以使真实角色的操作更加纯粹！不用去关注一些公共的业务
- 公共角色就交给代理角色！实现了业务的分工！
- 公共业务发生扩展的时候，方便集中管理！
- 一个动态代理类代理的是一个接口，一般就是对应的一类业务
- 一个动态代理类可以代理多个类，只要是实现了同一个接口即可！

## 11、AOP

### 11.1 什么是 AOP

AOP（Aspect Oriented Programming）意为：**面向切面编程**，通过预编译方式和运行期动态代理实现程序功能的统一维护的一种技术。AOP 是 OOP 的延续，是软件开发中的一个热点，也是 Spring 框架中的一个重要内容，是函数式编程的一种衍生范型。利用 AOP 可以对业务逻辑的各个部分进行隔离，从而使得业务逻辑各部分之间的耦合度降低，提高程序的可重用性，同时提高了开发的效率。

### 11.2 AOP 在 Spring 中的作用

提供声明式事务；允许用户自定义切面。

**核心概念**：

- **横切关注点**：跨越应用程序多个模块的方法或功能。即是，与我们业务逻辑无关的，但是我们需要关注的部分，就是横切关注点。如日志、安全、缓存、事务等等
- **切面（ASPECT）**：横切关注点被模块化的特殊对象。即，它是一个类，切入点 + 通知的组合，即"拦哪些方法 + 干什么事"的类，LogAspect 类 
- **通知（Advice）**：切面必须要完成的工作。即，它是类中的一个方法，时机 + 动作：在切入点选中的连接点上，什么时机干什么事，@Before、@Around 等方法
- **目标（Target）**：被通知对象，被织入的原始业务对象，UserService 
- **代理（Proxy）**：向目标对象应用通知之后创建的对象
- **切入点（PointCut）**：切面通知执行的"地点"的定义 ，筛选规则，从连接点中挑出真正要拦截的方法（切入点 ⊆ 连接点） execution(* com.heima.aop.service.UserService.*(..))
- **连接点（JointPoint）**：与切入点匹配的执行点，程序执行中所有可能被拦截的点（Spring AOP 中 = 目标对象的方法），是客观存在的候选全集 ，add、delete 方法  

SpringAOP 中，通过 Advice 定义横切逻辑，Spring 中支持 5 种类型的 Advice（前置、后置、返回、异常、环绕通知）。

即 AOP 在不改变原有代码的情况下，去增加新的功能。

### 11.3 使用 Spring 实现 AOP

**【重点】使用 AOP 织入，需要导入一个依赖包**：

```xml
<!-- https://mvnrepository.com/artifact/org.aspectj/aspectjweaver -->
<dependency>
    <groupId>org.aspectj</groupId>
    <artifactId>aspectjweaver</artifactId>
    <version>1.9.4</version>
</dependency>
```

**方式一：使用 Spring 的 API 接口【主要是 SpringAPI 接口实现】**

在 service 包下，定义 UserService 业务接口和 UserServiceImpl 实现类：

```java
public interface UserService {
    public void add();
    public void delete();
    public void update();
    public void select();
}

public class UserServiceImpl implements UserService {
    public void add() {
        System.out.println("增加了一个用户！");
    }

    public void delete() {
        System.out.println("删除了一个用户！");
    }

    public void update() {
        System.out.println("更新了一个用户！");
    }

    public void select() {
        System.out.println("查询了一个用户！");
    }
}
```

在 log 包下，定义我们的增强类，一个 Log 前置增强和一个 AfterLog 后置增强类：

```java
public class Log implements MethodBeforeAdvice {

    // method: 要执行的目标对象的方法
    // args：参数
    // target：目标对象
    public void before(Method method, Object[] agrs, Object target) throws Throwable {
        System.out.println(target.getClass().getName() + "的" + method.getName() + "被执行了");
    }
}

public class AfterLog implements AfterReturningAdvice {

    // returnValue：返回值
    public void afterReturning(Object returnValue, Method method, Object[] args, Object target) throws Throwable {
        System.out.println("执行了" + method.getName() + "方法，返回结果为：" + returnValue);
    }
}
```

最后去 spring 的文件中注册，并实现 aop 切入实现，注意导入约束，配置 applicationContext.xml 文件：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:aop="http://www.springframework.org/schema/aop"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        https://www.springframework.org/schema/beans/spring-beans.xsd
        http://www.springframework.org/schema/aop
        https://www.springframework.org/schema/aop/spring-aop.xsd">

    <!--注册bean-->
    <bean id="userService" class="com.kuang.service.UserServiceImpl"/>
    <bean id="log" class="com.kuang.log.Log"/>
    <bean id="afterLog" class="com.kuang.log.AfterLog"/>

    <!--方式一：使用原生Spring API接口-->
    <!--配置aop:需要导入aop的约束-->
    <aop:config>
        <!--切入点：expression：表达式，execution(要执行的位置！* * * * *)-->
        <aop:pointcut id="pointcut" expression="execution(* com.kuang.service.UserServiceImpl.*(..))"/>

        <!--执行环绕增加！-->
        <aop:advisor advice-ref="log" pointcut-ref="pointcut"/>
        <aop:advisor advice-ref="afterLog" pointcut-ref="pointcut"/>
    </aop:config>

</beans>
```

**测试**：

```java
public class MyTest {
    public static void main(String[] args) {
        ApplicationContext context = new ClassPathXmlApplicationContext("applicationContext.xml");

        // 动态代理代理的是接口：注意点
        UserService userService = (UserService) context.getBean("userService");

        userService.add();
//        userService.select();
    }
}
```

**方式二：自定义类来实现 AOP【主要是切面定义】**

在 diy 包下定义自己的 DiyPointCut 切入类：

```java
public class DiyPointCut {
    public void before() {
        System.out.println("======方法执行前======");
    }

    public void after() {
        System.out.println("======方法执行后======");
    }
}
```

去 spring 中配置文件：

```xml
<!--方式二：自定义类-->
<bean id="diy" class="com.kuang.diy.DiyPointCut"/>

<aop:config>
    <!--自定义切面，ref 要引用的类-->
    <aop:aspect ref="diy">
        <!--切入点-->
        <aop:pointcut id="point" expression="execution(* com.kuang.service.UserServiceImpl.*(..))"/>
        <!--通知-->
        <aop:before method="before" pointcut-ref="point"/>
        <aop:after method="after" pointcut-ref="point"/>
    </aop:aspect>
</aop:config>
```

**方式三：使用注解实现**

在 diy 包下定义注解实现的 AnnotationPointCut 增强类：

```java
// 声明式事务！
@Aspect // 标注这个类是一个切面
public class AnnotationPointCut {

    @Before("execution(* com.kuang.service.UserServiceImpl.*(..))")
    public void before() {
        System.out.println("====方法执行前====");
    }

    @After("execution(* com.kuang.service.UserServiceImpl.*(..))")
    public void after() {
        System.out.println("====方法执行后====");
    }

    // 在环绕增强中，我们可以给定一个参数，代表我们要获取处理切入的点；
    @Around("execution(* com.kuang.service.UserServiceImpl.*(..))")
    public void around(ProceedingJoinPoint jp) throws Throwable {
        System.out.println("环绕前");

        Signature signature = jp.getSignature(); // 获得签名
        System.out.println("signature:" + signature);

        Object proceed = jp.proceed(); // 执行方法

        System.out.println("环绕后");

        System.out.println(proceed);
    }
}
```

在 Spring 配置文件中，注册 bean，并增加支持注解的配置：

```xml
<!--方式三：使用注解-->
<bean id="annotationPointCut" class="com.kuang.diy.AnnotationPointCut"/>
<!--开启注解支持！ JDK(默认是 proxy-target-class="false")  cglib（proxy-target-class="true"）-->
<aop:aspectj-autoproxy/>
```

## 12、整合 Mybatis

**步骤**：

1. 导入相关 jar 包：junit、mybatis、mysql 数据库、spring 相关、aop 织入器、mybatis-spring 整合包【重点】、lombok 包
2. 配置 Maven 静态资源过滤问题！

```xml
<dependencies>
    <dependency>
        <groupId>junit</groupId>
        <artifactId>junit</artifactId>
        <version>4.12</version>
    </dependency>
    <dependency>
        <groupId>org.mybatis</groupId>
        <artifactId>mybatis</artifactId>
        <version>3.5.6</version>
    </dependency>
    <dependency>
        <groupId>mysql</groupId>
        <artifactId>mysql-connector-java</artifactId>
        <version>5.1.47</version>
    </dependency>
    <dependency>
        <groupId>org.springframework</groupId>
        <artifactId>spring-webmvc</artifactId>
        <version>5.2.0.RELEASE</version>
    </dependency>
    <!--Spring操作数据库的话，还需要一个spring-jdbc-->
    <!-- https://mvnrepository.com/artifact/org.springframework/spring-jdbc -->
    <dependency>
        <groupId>org.springframework</groupId>
        <artifactId>spring-jdbc</artifactId>
        <version>5.2.0.RELEASE</version>
    </dependency>
    <dependency>
        <groupId>org.aspectj</groupId>
        <artifactId>aspectjweaver</artifactId>
        <version>1.8.13</version>
    </dependency>
    <!-- https://mvnrepository.com/artifact/org.mybatis/mybatis-spring -->
    <dependency>
        <groupId>org.mybatis</groupId>
        <artifactId>mybatis-spring</artifactId>
        <version>2.0.2</version>
    </dependency>
    <dependency>
        <groupId>org.projectlombok</groupId>
        <artifactId>lombok</artifactId>
        <version>1.18.10</version>
    </dependency>
</dependencies>

<build>
    <resources>
        <resource>
            <directory>src/main/java</directory>
            <includes>
                <include>**/*.properties</include>
                <include>**/*.xml</include>
            </includes>
            <filtering>true</filtering>
        </resource>
    </build>
```

### 12.1 回忆 mybatis

**编写 pojo 实体类**：

```java
@Data
public class User {
    private int id;
    private String name;
    private String pwd;
}
```

**编写实现 mybatis 的配置文件**：

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE configuration
       PUBLIC "-//mybatis.org//DTD Config 3.0//EN"
       "http://mybatis.org/dtd/mybatis-3-config.dtd">
<configuration>

   <typeAliases>
       <package name="com.kuang.pojo"/>
   </typeAliases>

   <environments default="development">
       <environment id="development">
           <transactionManager type="JDBC"/>
           <dataSource type="POOLED">
               <property name="driver" value="com.mysql.jdbc.Driver"/>
               <property name="url" value="jdbc:mysql://localhost:3306/mybatis?useSSL=false&amp;useUnicode=true&amp;characterEncoding=utf8"/>
               <property name="username" value="root"/>
               <property name="password" value="123456"/>
           </dataSource>
       </environment>
   </environments>

   <mappers>
       <package name="com.kuang.dao"/>
   </mappers>
</configuration>
```

**编写 UserMapper 接口**：

```java
public interface UserMapper {
    public List<User> selectUser();
}
```

**编写 UserMapper.xml 文件**：

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE mapper
        PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
        "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="com.kuang.mapper.UserMapper">

    <!--sql-->
    <select id="selectUser" resultType="user">
        select * from mybatis.user
    </select>
</mapper>
```

**测试**：

```java
@Test
public void selectUser() throws IOException {

   String resource = "mybatis-config.xml";
   InputStream inputStream = Resources.getResourceAsStream(resource);
   SqlSessionFactory sqlSessionFactory = new SqlSessionFactoryBuilder().build(inputStream);
   SqlSession sqlSession = sqlSessionFactory.openSession();

   UserMapper mapper = sqlSession.getMapper(UserMapper.class);

   List<User> userList = mapper.selectUser();
   for (User user : userList) {
       System.out.println(user);
   }

   sqlSession.close();
}
```

### 12.2 Mybatis-Spring

**什么是 MyBatis-Spring？**

MyBatis-Spring 会帮助你将 MyBatis 代码无缝地整合到 Spring 中。

- 文档链接：http://mybatis.org/spring/zh/index.html

如果使用 Maven 作为构建工具，仅需要在 pom.xml 中加入以下代码即可：

```xml
<!-- https://mvnrepository.com/artifact/org.mybatis/mybatis-spring -->
<dependency>
    <groupId>org.mybatis</groupId>
    <artifactId>mybatis-spring</artifactId>
    <version>2.0.2</version>
</dependency>
```

**整合实现一**：

引入 Spring 配置文件 spring-dao.xml：

```xml
<?xml version="1.0" encoding="GBK"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        https://www.springframework.org/schema/beans/spring-beans.xsd

</beans>
```

配置数据源替换 mybatis 的数据源：

```xml
<!--DataSource:使用Spring的数据源替换Mybatis的配置 c3p0 dbcp druid
我们这里使用Spring提供的JDBC：-->
<bean id="dataSource" class="org.springframework.jdbc.datasource.DriverManagerDataSource">
    <property name="driverClassName" value="com.mysql.jdbc.Driver"/>
    <property name="url" value="jdbc:mysql://localhost:3306/mybatis?useSSL=false&amp;useUnicode=true&amp;characterEncoding=UTF-8"/>
    <property name="username" value="root"/>
    <property name="password" value="123456"/>
</bean>
```

配置 SqlSessionFactory，关联 MyBatis：

```xml
<!--sqlSessionFactory-->
<bean id="sqlSessionFactory" class="org.mybatis.spring.SqlSessionFactoryBean">
    <property name="dataSource" ref="dataSource" />
    <!--关联mybatis配置文件-->
    <property name="configLocation" value="classpath:mybatis-config.xml"/>
    <property name="mapperLocations" value="classpath:com/kuang/mapper/*.xml"/>
</bean>
```

注册 sqlSessionTemplate，关联 sqlSessionFactory：

```xml
<!--SqlSessionTemplate:就是我们使用的sqlSession-->
<bean id="sqlSession" class="org.mybatis.spring.SqlSessionTemplate">
    <!--只能使用构造器注入sqlSessionFactory，因为它没有set方法-->
    <constructor-arg index="0" ref="sqlSessionFactory" />
</bean>
```

需要 UserMapper 接口的 UserMapperImpl 实现类，私有化 sqlSessionTemplate：

```java
public class UserMapperImpl implements UserMapper {

    // 我们的所有操作，都使用 sqlSession 来执行，在原来，现在都使用 SqlsessionTemplate
    private SqlSessionTemplate sqlSession;

    public void setSqlSession(SqlSessionTemplate sqlSession) {
        this.sqlSession = sqlSession;
    }

    public List<User> selectUser() {
        UserMapper mapper = sqlSession.getMapper(UserMapper.class);
        return mapper.selectUser();
    }
}
```

将自己写的实现类，注入到 Spring 配置文件中：

```xml
<bean id="userMapper" class="com.kuang.mapper.UserMapperImpl">
    <property name="sqlSession" ref="sqlSession"/>
</bean>
```

测试使用即可：

```java
@Test
public void test() throws IOException {

    ApplicationContext context = new ClassPathXmlApplicationContext("spring-dao.xml");

    UserMapper userMapper = context.getBean("userMapper", UserMapper.class);
    for (User user : userMapper.selectUser()) {
        System.out.println(user);
    }
}
```

结果成功输出！现在我们的 Mybatis 配置文件的状态！发现都可以被 Spring 整合：

```xml
<?xml version="1.0" encoding="GBK" ?>
<!DOCTYPE configuration
        PUBLIC "-//mybatis.org//DTD Config 3.0//EN"
        "http://mybatis.org/dtd/mybatis-3-config.dtd">
<!--configuration core file-->
<configuration>

    <typeAliases>
        <package name="com.kuang.pojo"/>
    </typeAliases>

</configuration>
```

**整合实现二**：

mybatis-spring 1.2.3 版以上的才有这个（官方文档截图说明）。

dao 继承 Support 类，直接利用 `getSqlSession()` 获得，然后直接注入 SqlSessionFactory。比起整合方式一，不需要管理 SqlSessionTemplate，而且对事务的支持更加友好。可跟踪源码查看。

将我们上面写的 UserMapperImpl 修改一下：

```java
public class UserMapperImpl extends SqlSessionDaoSupport implements UserMapper {

    public List<User> selectUser() {

        return getSqlSession().getMapper(UserMapper.class).selectUser();
    }
}
```

注入到 Spring 配置文件中：

```xml
<bean id="userMapper" class="com.kuang.mapper.UserMapperImpl">
    <property name="sqlSessionFactory" ref="sqlSessionFactory" />
</bean>
```

测试：

```java
@Test
public void test() throws IOException {

    ApplicationContext context = new ClassPathXmlApplicationContext("spring-dao.xml");

    UserMapper userMapper = context.getBean("userMapper", UserMapper.class);
    for (User user : userMapper.selectUser()) {
        System.out.println(user);
    }
}
```

## 13、声明式事务

### 13.1 回顾事务

把一组业务当成一个业务来做；要么都成功，要么都失败！

- 事务在项目开发中，十分的重要，涉及到数据的一致性问题，不能马虎！
- 确保完整性和一致性

**事务 ACID 原则**：

| 特性 | 说明 |
|------|------|
| 原子性（atomicity） | 事务是原子性操作，由一系列动作组成，事务的原子性确保动作要么全部完成，要么完全不起作用 |
| 一致性（consistency） | 一旦所有事务动作完成，事务就要被提交。数据和资源处于一种满足业务规则的一致性状态中 |
| 隔离性（isolation） | 可能多个事务会同时处理相同的数据，因此每个事务都应该与其他事务隔离开来，防止数据损坏 |
| 持久性（durability） | 事务一旦完成，无论系统发生什么错误，结果都不会受到影响。通常情况下，事务的结果被写到持久化存储器中 |

**测试**：

将上面的代码拷贝到一个新项目中。在之前的案例中，我们给 userMapper 接口新增两个方法，删除和增加用户：

```java
// 添加一个用户
int addUser(User user);

// 根据id删除用户
int deleteUser(int id);
```

UserMapper 文件，我们故意把 deletes 写错，测试：

```xml
<insert id="addUser" parameterType="com.kuang.pojo.User">
insert into user (id,name,pwd) values (#{id},#{name},#{pwd})
</insert>

<delete id="deleteUser" parameterType="int">
deletes from user where id = #{id}
</delete>
```

编写接口的 UserMapperImpl 实现类，在实现类中，我们去操作一波：

```java
public class UserMapperImpl extends SqlSessionDaoSupport implements UserMapper {

    // 增加一些操作
    public List<User> selectUser() {
        User user = new User(5, "小王", "185161");
        UserMapper mapper = getSqlSession().getMapper(UserMapper.class);
        mapper.addUser(user);
        mapper.deleteUser(5);

        return mapper.selectUser();
    }

    // 新增
    public int addUser(User user) {
        return getSqlSession().getMapper(UserMapper.class).addUser(user);
    }

    // 删除
    public int deleteUser(int id) {
        return getSqlSession().getMapper(UserMapper.class).deleteUser(id);
    }
}
```

测试：

```java
@Test
public void test() {
    ApplicationContext context = new ClassPathXmlApplicationContext("applicationContext.xml");

    UserMapper userMapper = context.getBean("userMapper", UserMapper.class);

    for (User user : userMapper.selectUser()) {
        System.out.println(user);
    }
}
```

**报错**：sql 异常，delete 写错了。

**结果**：数据库结果显示插入成功！

没有进行事务的管理；我们想让他们都成功才成功，有一个失败，就都失败，我们就应该需要事务！

以前我们都需要自己手动管理事务，十分麻烦！但是 Spring 给我们提供了事务管理，我们只需要配置即可。

### 13.2 Spring 中的事务管理

Spring 在不同的事务管理 API 之上定义了一个抽象层，使得开发人员不必了解底层的事务管理 API 就可以使用 Spring 的事务管理机制。Spring 支持**编程式事务管理**和**声明式的事务管理**。

**编程式事务管理**：

- 将事务管理代码嵌到业务方法中来控制事务的提交和回滚
- 缺点：必须在每个事务操作业务逻辑中包含额外的事务管理代码

**声明式事务管理**：

- 一般情况下比编程式事务好用
- 将事务管理代码从业务方法中分离出来，以声明的方式来实现事务管理
- 将事务管理作为横切关注点，通过 aop 方法模块化。Spring 中通过 Spring AOP 框架支持声明式事务管理

**1. 使用 Spring 管理事务，注意头文件的约束导入：tx**

```xml
xmlns:tx="http://www.springframework.org/schema/tx"

http://www.springframework.org/schema/tx
http://www.springframework.org/schema/tx/spring-tx.xsd">
```

**2. JDBC 事务**

```xml
<bean id="transactionManager" class="org.springframework.jdbc.datasource.DataSourceTransactionManager">
    <property name="dataSource" ref="dataSource"/>
</bean>
```

**3. 配置好事务管理器后我们需要去配置事务的通知**

```xml
<!--结合AOP实现事务的织入-->
<!--配置事务通知-->
<tx:advice id="txAdvice" transaction-manager="transactionManager">
    <!--给那些方法配置事务-->
    <!--配置事务的传播特性： new -->
    <tx:attributes>
        <tx:method name="add" propagation="REQUIRED"/>
        <tx:method name="delete" propagation="REQUIRED"/>
        <tx:method name="update" propagation="REQUIRED"/>
        <tx:method name="query" read-only="true"/>
        <tx:method name="*" propagation="REQUIRED"/>
    </tx:attributes>
</tx:advice>
```

**spring 事务传播特性**：

事务传播行为就是多个事务方法相互调用时，事务如何在这些方法间传播。spring 支持 7 种事务传播行为：

| 传播行为 | 说明 |
|----------|------|
| PROPAGATION_REQUIRED | 如果当前没有事务，就新建一个事务，如果已存在一个事务中，加入到这个事务中，这是最常见的选择 |
| PROPAGATION_SUPPORTS | 支持当前事务，如果没有当前事务，就以非事务方法执行 |
| PROPAGATION_MANDATORY | 使用当前事务，如果没有当前事务，就抛出异常 |
| PROPAGATION_REQUIRES_NEW | 新建事务，如果当前存在事务，把当前事务挂起 |
| PROPAGATION_NOT_SUPPORTED | 以非事务方式执行操作，如果当前存在事务，就把当前事务挂起 |
| PROPAGATION_NEVER | 以非事务方式执行操作，如果当前事务存在则抛出异常 |
| PROPAGATION_NESTED | 如果当前存在事务，则在嵌套事务内执行。如果当前没有事务，则执行与 PROPAGATION_REQUIRED 类似的操作 |

> Spring 默认的事务传播行为是 PROPAGATION_REQUIRED，它适合于绝大多数的情况。
>
> 就好比，我们刚才的几个方法存在调用，所以会被放在一组事务当中！

**4. 配置 AOP，导入 aop 的头文件**

```xml
<!--配置事务切入-->
<aop:config>
    <aop:pointcut id="txPointCut" expression="execution(* com.kuang.mapper.*.*(..))"/>
    <aop:advisor advice-ref="txAdvice" pointcut-ref="txPointCut"/>
</aop:config>
```

**5. 删掉刚才插入的数据，再次测试！**

```java
@Test
public void test() {
    ApplicationContext context = new ClassPathXmlApplicationContext("applicationContext.xml");

    UserMapper userMapper = context.getBean("userMapper", UserMapper.class);

    for (User user : userMapper.selectUser()) {
        System.out.println(user);
    }
}
```

**思考：为什么需要事务？**

- 如果不配置事务，可能存在数据提交不一致的情况
- 如果我们不在 Spring 中去配置声明式事务，我们就需要在代码中手动配置事务
- 事务在项目的开发中十分重要，涉及到数据的一致性和完整性问题，不容马虎！

---

## 写给自己的话

一方面，跟着视频学习，并记录下学习笔记，方便以后复习回顾。另一方面，标注时间只为了解自己的学习进度，宁保质量不比速度，学习路程还很遥远，继续加油坚持！
*（内容由AI生成，仅供参考）*
