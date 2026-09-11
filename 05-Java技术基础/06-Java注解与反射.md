# 06 - Java 注解与反射

> 来源：[CSDN《Java注解与反射学习笔记---狂神说（全）》](https://blog.csdn.net/ProGram_Java521/article/details/127733167)

---

# 一、注解

## 1、什么是注解

Annotation 是从 JDK5.0 开始引入的新技术。

**Annotation 的作用**：
- 不是程序本身，可以对程序做出解释（这一点和注释 comment 没什么区别）
- 可以被其他程序（比如：编译器等）读取

**Annotation 的格式**：
- 注解是以 `@注释名` 在代码中存在的，还可以添加一些参数值，例如：`@SuppressWarnings(value="unchecked")`

**Annotation 在哪里使用？**
- 可以附加在 package、class、method、field 等上面，相当于给他们添加了额外的辅助信息，我们可以通过反射机制实现对这些元数据的访问

```java
package com.kuang.annotation;

// 什么是注解
public class Test01 extends Object {
    public static void main(String[] args) {
    }

    // @Override 重写的注解
    @Override
    public String toString() {
        return super.toString();
    }
}
```

## 2、内置注解

- **@Override**：定义在 `java.lang.Override` 中，此注释只适用于修饰方法，表示一个方法声明打算重写超类中的另一个方法声明。
- **@Deprecated**：定义在 `java.lang.Deprecated` 中，此注释可以用于修饰方法、属性、类，表示不鼓励程序员使用这样的元素，通常是因为它很危险或者存在更好的选择。
- **@SuppressWarnings**：定义在 `java.lang.SuppressWarnings` 中，用来抑制编译时的警告信息。与前两个注释有所不同，你需要添加一个参数才能正确使用，这些参数都是已经定义好了的，我们选择性的使用就好了：

```java
@SuppressWarnings("all")
@SuppressWarnings("unchecked")
@SuppressWarnings(value={"unchecked","deprecation"})
```

```java
package java.guocl.com.annotation;

import java.util.ArrayList;
import java.util.List;

public class Test1 extends Object {

    // @Override 重写的注解
    @Override
    public String toString() {
        return super.toString();
    }

    // @Deprecated 不推荐程序员使用，但可以使用，或者存在更好的方式
    @Deprecated
    public static void test() {
        System.out.println("Deprecated");
    }

    // @SuppressWarnings("all") 抑制编译警告注解
    @SuppressWarnings("all")
    public void test2() {
        List list = new ArrayList();
    }

    public static void main(String[] args) {
        test();
    }
}
```

## 3、元注解

元注解的作用就是负责注解其他注解，Java 定义了 4 个标准的 meta-annotation 类型，它们被用来对其他 annotation 类型作说明。

这些类型和它们所支持的类在 `java.lang.annotation` 包中可以找到（@Target、@Retention、@Documented、@Inherited）。

| 元注解 | 作用 |
|--------|------|
| `@Target` | 用于描述注解的适用范围（即：被描述的注解可以用在什么地方） |
| `@Retention` | 表示需要在什么级别保存该注释信息，用于描述注解的生命周期（SOURCE(源码中) < CLASS(类中) < RUNTIME(运行时)） |
| `@Documented` | 说明该注解即将被包含在 javadoc 中 |
| `@Inherited` | 说明子类可以继承父类中的该注解 |

```java
package java.guocl.com.annotation;

import java.lang.annotation.*;

public class Test2 {

    @MyAnnotation
    public void test() {

    }
}

// 定义一个注解
// Target 表示我们的注解可以用到哪些地方
@Target(value = {ElementType.METHOD, ElementType.TYPE})

// Retention 表示我们的注解在什么地方还有效
// runtime > class > sources
@Retention(value = RetentionPolicy.RUNTIME)

// Documented 表示是否将我们的注解生成在 Javadoc 中
@Documented

// Inherited 子类可以继承父类的注解
@Inherited
@interface MyAnnotation {

}
```

## 4、自定义注解

使用 `@interface` 自定义注解时，自动继承了 `java.lang.annotation.Annotation` 接口。

**分析**：
- `@interface` 用来声明一个注解，格式：`public @interface 注解名 { 定义内容 }`
- 其中的每一个方法实际上是声明了一个配置参数
- 方法的名称就是参数的名称
- 返回值类型就是参数的类型（返回值只能是基本类型、Class、String、enum）
- 可以通过 `default` 来声明参数的默认值
- 如果只有一个参数成员，一般参数名为 `value`
- 注解元素必须要有值，我们定义注解元素时，经常使用空字符串、0 作为默认值

```java
package java.guocl.com.annotation;

import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

// 自定义注解
public class Test3 {

    @MyAnnotation2()
    public void test() {

    }

    @MyAnnotation3("1")
    public void test2() {

    }
}

@Target(value = {ElementType.TYPE, ElementType.METHOD})
@Retention(RetentionPolicy.RUNTIME)
@interface MyAnnotation2 {
    // 注解参数：参数类型 + 参数名();
    String name() default "";

    int age() default 0;

    int id() default -1;  // 如果默认值为 -1，代表不存在

    String[] schools() default {"西部开源", "清华大学"};
}

@Target(value = {ElementType.TYPE, ElementType.METHOD})
@Retention(RetentionPolicy.RUNTIME)
@interface MyAnnotation3 {
    // 注解参数：参数类型 + 参数名();
    String value();  // 当注解只有一个参数，并且参数名为 value 时，使用注解的地方可以不用 value = ""
}
```

---

# 二、反射机制

## 1、静态 VS 动态语言

**动态语言**：是一类在运行时可以改变其结构的语言，例如新的函数、对象、甚至代码可以被引进，已有的函数可以被删除或是其他结构上的变化。通俗点说就是在运行时代码可以根据某些条件改变自身结构。
- 主要动态语言：Object-C、C#、JavaScript、PHP、Python 等

**静态语言**：与动态语言相对应的，运行时结构不可改变的语言就是静态语言。如 Java、C、C++。

> Java 不是动态语言。但是 Java 可以称之为"准动态语言"。即 Java 有一定的动态性，我们可以利用反射机制获得类似动态语言的特性。Java 的动态性让编程的时候更加灵活！

## 2、Java Reflection

Reflection（反射）是 Java 被视为动态语言的关键，反射机制允许程序在执行期间借助 Reflection API 取得任何类的内部信息，并能直接操作任意对象的内部属性及方法。

```java
Class c = Class.forName("java.lang.String")
```

加载完类之后，在堆内存的方法区中就产生了一个 Class 类型的对象（一个类只有一个 Class 对象），这个对象就包含了完整的类的结构信息。我们可以通过这个对象看到类的结构。这个对象就像一面镜子，透过这个镜子看到类的结构，所以我们形象的称之为：**反射**。

## 3、Java 反射机制研究及应用

**Java 反射机制提供的功能**：
- 在运行时判断任意一个对象所属的类
- 在运行时构造任意一个类的对象
- 在运行时判断任意一个类所具有的成员变量和方法
- 在运行时获取泛型信息
- 在运行时调用任意一个对象的成员变量和方法
- 在运行时处理注解
- 生成动态代理
- ......

## 4、Java 反射优点和缺点

**优点**：
- 可以实现动态创建对象和编译，体现出很大的灵活性

**缺点**：
- 对性能有影响，使用反射基本上是一种解释操作，我们可以告诉 JVM 我们希望做什么并且它满足我们的要求，这类操作总是慢于直接执行相同的操作

## 5、反射相关的主要 API

- `java.lang.Class`：代表一个类
- `java.lang.reflect.Method`：代表类的方法
- `java.lang.reflect.Field`：代表类的成员变量
- `java.lang.reflect.Constructor`：代表类的构造器
- ......

```java
package com.guocl.reflectionDemo;

public class Test1 {

    public static void main(String[] args) throws ClassNotFoundException {
        // 通过反射获取类的 class 对象
        Class c1 = Class.forName("com.guocl.reflectionDemo.User");
        System.out.println(c1.hashCode());

        Class c2 = Class.forName("com.guocl.reflectionDemo.User");
        Class c3 = Class.forName("com.guocl.reflectionDemo.User");
        Class c4 = Class.forName("com.guocl.reflectionDemo.User");
        // 一个类在内存中只有一个 class 对象
        // 一个类被加载后，类的整个结构都会被封装在 Class 对象中
        System.out.println(c2.hashCode());
        System.out.println(c3.hashCode());
        System.out.println(c4.hashCode());

        User user = new User();
        System.out.println(user.hashCode());
        User user1 = new User();
        System.out.println(user1.hashCode());
    }
}

class User {
    private String name;
    private int id;
    private int age;

    public User() {

    }

    public User(String name, int id, int age) {
        this.name = name;
        this.id = id;
        this.age = age;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }

    @Override
    public String toString() {
        return "User{" +
                "name='" + name + '\'' +
                ", id=" + id +
                ", age=" + age +
                '}';
    }
}
```

执行结果：

```text
356573597
356573597
356573597
356573597
1735600054
21685669
```

## 6、Class 类

在 Object 类中定义了以下的方法，此方法将被所有子类继承：

```java
public final Class getClass()
```

以上方法的返回值类型就是一个 Class 类，此类是 Java 反射的源头。实际上所谓反射从程序运行结果来看也是很好理解，即：可以通过对象反射求出类的名称。

**对象照镜子后可以得到的信息**：某个类的属性、方法和构造器、某个类到底实现了哪些接口。对于每个类而言，JRE 都为其保留一个不变的 Class 类型的对象。一个 Class 对象包含了特定某个结构（class/interface/enum/annotation/primitive type/void/[]）的有关信息。

**Class 类的特点**：
- Class 本身也是一个类
- Class 对象只能由系统建立对象
- 一个加载的类在 JVM 中只会有一个 Class 实例
- 一个 Class 对象对应的是一个加载到 JVM 中的一个 .class 文件
- 每个类的实例都会记得自己是由哪个 Class 实例所生成
- 通过 Class 可以完整地得到一个类中的所有被加载的结构
- Class 类是 Reflection 的根源，针对任何你想动态加载、运行的类，唯有先获得相应的 Class 对象

## 7、Class 类的常用方法

常用方法（如 `getName()` / `getSimpleName()` / `newInstance()` 等）详见下文各示例中的实际用法。

## 8、获取 Class 类的实例

1. **若已知具体的类**，通过类的 `class` 获取，该方法最为安全可靠，程序性能最高：

```java
Class clazz = Person.class;
```

2. **已知某个类的实例**，调用该实例的 `getClass()` 方法获取 Class 对象：

```java
Class clazz = person.getClass();
```

3. **已知一个类的全类名**，且该类在类路径下，可通过 Class 类的静态方法 `forName()` 获取，可能抛出 ClassNotFoundException：

```java
Class clazz = Class.forName("demo01.Student");
```

4. **内置基本数据类型**可以直接用类名 `.Type`：

```java
Class clazz = Integer.TYPE;
```

5. 还可以利用 **ClassLoader**（我们之后讲解）。

```java
package com.guocl.reflectionDemo;

// 测试 class 类的创建方式有哪些
public class Test2 {
    public static void main(String[] args) throws ClassNotFoundException {
        Person person = new Person();
        System.out.println("这个人是:" + person);
        System.out.println("通过NEW:" + person.hashCode());

        // 方式一：通过对象获得
        Class c1 = person.getClass();
        System.out.println("通过对象获得:" + c1.hashCode());

        // 方式二：forName 获得
        Class c2 = Class.forName("com.guocl.reflectionDemo.Person");
        System.out.println("通过forName()获得:" + c2.hashCode());

        // 方式三：通过类名.class 获得
        Class c3 = Person.class;
        System.out.println("通过类名.class获得:" + c3.hashCode());

        // 方式四：基本类的包装类都有一个 Type 属性
        Class c4 = Integer.TYPE;
        System.out.println(c4);

        // 获得父类类型
        Class c5 = c1.getSuperclass();
        System.out.println("获取父类：" + c5);
        System.out.println("获取父类：" + c5.hashCode());
    }
}

class Person {
    public String name;

    public Person() {

    }

    public Person(String name) {
        this.name = name;
    }

    @Override
    public String toString() {
        return "Person{" +
                "name='" + name + '\'' +
                '}';
    }
}

class Student extends Person {
    public Student() {
        this.name = "学生";
    }
}

class Teacher extends Person {
    public Teacher() {
        this.name = "老师";
    }
}
```

执行结果：

```text
这个人是:Person{name='null'}
通过NEW:356573597
通过对象获得:1735600054
通过forName()获得:1735600054
通过类名.class获得:1735600054
int
获取父类：class java.lang.Object
获取父类：21685669
```

## 9、哪些类型可以有 Class 对象？

- **class**：外部类，成员（成员内部类、静态内部类），局部内部类，匿名内部类
- **interface**：接口
- **[]**：数组
- **enum**：枚举
- **annotation**：注解 @interface
- **primitive type**：基本数据类型
- **void**

```java
package com.kuang.reflection;

import java.lang.annotation.ElementType;

// 所有类型的 Class
public class Test04 {
    public static void main(String[] args) {
        Class c1 = Object.class;          // 类
        Class c2 = Comparable.class;      // 接口
        Class c3 = String[].class;        // 一维数组
        Class c4 = int[][].class;         // 二维数组
        Class c5 = Override.class;        // 注解
        Class c6 = ElementType.class;     // 枚举
        Class c7 = Integer.class;         // 基本数据类型
        Class c8 = void.class;            // void
        Class c9 = Class.class;           // Class
        System.out.println(c1);
        System.out.println(c2);
        System.out.println(c3);
        System.out.println(c4);
        System.out.println(c5);
        System.out.println(c6);
        System.out.println(c7);
        System.out.println(c8);
        System.out.println(c9);
        // 只要元素类型与维度一样，就是同一个 Class
        int[] a = new int[10];
        int[] b = new int[100];
        System.out.println(a.getClass().hashCode());
        System.out.println(b.getClass().hashCode());
    }
}
```

## 10、Java 内存分析

### 10.1、了解类的加载过程

当程序主动使用某个类时，如果该类还未被加载到内存中，则系统会通过如下三个步骤来对类进行初始化：

1. **加载**：将 class 文件字节码内容加载到内存中，并将这些静态数据转换成方法区的运行时数据结构，然后生成一个代表这个类的 `java.lang.Class` 对象。
2. **链接**：将 java 类的二进制代码合并到 JVM 的运行状态之中的过程。
   - **验证**：确保加载的类信息符合 JVM 规范，没有安全方面的问题
   - **准备**：正式为类变量（static）分配内存并设置变量默认初始值的阶段，这些内存都将在方法区中进行分配
   - **解析**：虚拟机常量内存池内的符号引用（常量名）替换为直接引用（地址）的过程
3. **初始化**：
   - 执行类构造器 `<clinit>()` 方法的过程，类构造器方法是由编译器自动收集类中所有类变量的赋值动作和静态代码块中的语句合并产生的（类构造器是构造类信息的，不是构造该类对象的构造器）
   - 当初始化一个类的时候，如果发现其父类还没有进行初始化，则需要先触发其父类的初始化
   - 虚拟机会保证一个类的 `<clinit>()` 方法在多线程环境中被正确加锁和同步

```java
package com.guocl.reflectionDemo;

public class Test3 {

    public static void main(String[] args) {
        A a = new A();
        System.out.println(A.m);
        /*
        1.加载到内存，会产生一个类对应 class 对象
        2.链接，链接结束后 m=0
        3.初始化
        <clinit>(){
            System.out.println("A类静态代码块初始化");
            m = 300;
            m=100
        }
        m=100
        */
    }
}

class A {

    public A() {
        System.out.println("A类的无参构造初始化");
    }

    static {
        System.out.println("静态代码块初始化");
        m = 300;
    }

    static int m = 100;
}
```

执行结果：

```text
静态代码块初始化
A类的无参构造初始化
100
```

### 10.2、类的加载与 ClassLoader 的理解

- **加载**：将 class 文件字节码内容加载到内存中，并将这些静态数据转换成方法区的运行时数据结构，然后生成一个代表这个类的 java.lang.Class 对象。
- **链接**：将 java 类的二进制代码合并到 JVM 的运行状态之中的过程。
- **初始化**：执行类构造器 `<clinit>()` 方法的过程。

### 10.3、什么时候会发生类的初始化？

**类的主动引用（一定会发生类的初始化）**：
- 当虚拟机启动，先初始化 main 方法所在的类
- new 一个类的对象
- 调用类的静态成员（除了 final 常量）和静态方法
- 使用 `java.lang.reflect` 包的方法对类进行反射调用
- 当初始化一个类，如果其父类没有被初始化，则先会初始化它的父类

**类的被动引用（不会发生类的初始化）**：
- 当访问一个静态域时，只有真正声明这个域的类才会被初始化。如：当通过子类引用父类的静态变量，不会导致子类初始化
- 通过数组定义类引用，不会触发此类的初始化
- 引用常量不会触发此类的初始化（常量在链接阶段就存入调用类的常量池中了）

```java
package com.guocl.reflectionDemo;

// 测试类什么时候会初始化
public class Test4 {
    static {
        System.out.println("Main类被加载");
    }

    public static void main(String[] args) throws ClassNotFoundException {
        // 1.主动引用
//        Son son = new Son();

        // 2.反射也会产生主动引用
//        Class.forName("com.guocl.reflectionDemo.Son");

        // 不会产生类的引用的方法
//        System.out.println(Son.b);

//        Son[] array = new Son[5];

        System.out.println(Son.M);
    }
}

class Father {

    static int b = 2;

    static {
        System.out.println("父类被加载");
    }
}

class Son extends Father {
    static {
        System.out.println("子类被加载");
        m = 300;
    }

    static int m = 100;
    static final int M = 1;
}
```

执行结果：

```text
Main类被加载
1
```

### 10.4、类加载器的作用

类加载器的作用：将 class 文件字节码内容加载到内存中，并将这些静态数据转换成方法区的运行时数据结构，然后在堆中生成一个代表这个类的 java.lang.Class 对象，作为方法区中类数据的访问入口。

**类缓存**：标准的 javaSE 类加载器可以按照要求查找类，一旦某个类被加载到加载器中，它将维持加载（缓存）一段时间。不过 JVM 垃圾回收机制可以回收这些 Class 对象。

类加载器作用是用来把类（Class）装载进内存的。JVM 规范定义了如下类型的类的加载器：

```java
package com.guocl.reflectionDemo;

public class Test5 {

    public static void main(String[] args) throws ClassNotFoundException {
        // 获取系统类的加载器
        ClassLoader systemClassLoader = ClassLoader.getSystemClassLoader();
        System.out.println(systemClassLoader);

        // 获取系统类加载器的父类加载器 --> 扩展类加载器
        ClassLoader parent = systemClassLoader.getParent();
        System.out.println(parent);

        // 获取扩展类加载器的父类加载器 --> 根加载器(c/c++)
        ClassLoader parent1 = parent.getParent();
        System.out.println(parent1);

        // 测试当前类是哪个加载器加载
        ClassLoader classLoader = Class.forName("com.guocl.reflectionDemo.Test1").getClassLoader();
        System.out.println(classLoader);
        // 测试 JDK 内部类是哪个加载器加载的
        classLoader = Class.forName("java.lang.Object").getClassLoader();
        System.out.println(classLoader);
        // 如何获得系统类加载器可以加载的路径
        System.out.println(System.getProperty("java.class.path"));
        // 双亲委派机制，保证安全性
    }
}
```

执行结果：

```text
sun.misc.Launcher$AppClassLoader@18b4aac2
sun.misc.Launcher$ExtClassLoader@1540e19d
null  -----> 因为根加载器是 C++ java 调不到所以是 null
sun.misc.Launcher$AppClassLoader@18b4aac2
null
C:\Program Files\Java\jdk1.8.0_121\jre\lib\charsets.jar;...（classpath 环境路径）
```

## 11、创建运行时类的对象

### 11.1、获取运行时类的完整结构

通过反射获取运行时类的完整结构：**Field、Method、Constructor、Superclass、Interface、Annotation**

- 实现的全部接口
- 所继承的父类
- 全部的构造器
- 全部的方法
- 全部的 Field
- 注解
- ......

```java
package com.guocl.reflectionDemo;

import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;

public class Test6 {

    public static void main(String[] args) throws ClassNotFoundException, NoSuchFieldException, NoSuchMethodException {
        Class c1 = Class.forName("com.guocl.reflectionDemo.User");

        // 获得类的名字
        System.out.println(c1.getName());       // 获得包名 + 类名
        System.out.println(c1.getSimpleName()); // 获得类名

        // 获得类的属性
        System.out.println("======================");
        Field[] fields = c1.getFields();        // 只能找到 public 属性
        fields = c1.getDeclaredFields();        // 找到全部的属性
        for (Field field : fields) {
            System.out.println(field);
        }

        Field name = c1.getDeclaredField("name");
        System.out.println(name);

        // 获得类的方法
        System.out.println("=====================");
        Method[] methods = c1.getMethods();     // 获得本类及其父类的全部 public 方法
        for (Method method : methods) {
            System.out.println("正常的：" + method);
        }

        // 获得本类的所有方法
        methods = c1.getDeclaredMethods();
        for (Method method : methods) {
            System.out.println("getDeclaredMethods:" + method);
        }

        // 获得指定方法（重载）
        Method getName = c1.getMethod("getName", null);
        Method setName = c1.getMethod("setName", String.class);
        System.out.println(getName);
        System.out.println(setName);

        // 获得指定的构造器
        System.out.println("==================");
        Constructor[] constructors = c1.getConstructors();
        for (Constructor constructor : constructors) {
            System.out.println(constructor);
        }
        constructors = c1.getDeclaredConstructors();
        for (Constructor constructor : constructors) {
            System.out.println(constructor);
        }

        // 获得指定的构造器
        Constructor declaredConstructor = c1.getDeclaredConstructor(String.class, int.class, int.class);
        System.out.println("指定：" + declaredConstructor);
    }
}
```

执行结果：

```text
com.guocl.reflectionDemo.User
User
======================
private java.lang.String com.guocl.reflectionDemo.User.name
private int com.guocl.reflectionDemo.User.id
private int com.guocl.reflectionDemo.User.age
private java.lang.String com.guocl.reflectionDemo.User.name
=====================
正常的：public java.lang.String com.guocl.reflectionDemo.User.toString()
正常的：public java.lang.String com.guocl.reflectionDemo.User.getName()
正常的：public int com.guocl.reflectionDemo.User.getId()
正常的：public void com.guocl.reflectionDemo.User.setName(java.lang.String)
正常的：public void com.guocl.reflectionDemo.User.setId(int)
正常的：public int com.guocl.reflectionDemo.User.getAge()
正常的：public void com.guocl.reflectionDemo.User.setAge(int)
正常的：public final void java.lang.Object.wait() throws java.lang.InterruptedException
正常的：public final void java.lang.Object.wait(long,int) throws java.lang.InterruptedException
正常的：public final native void java.lang.Object.wait(long) throws java.lang.InterruptedException
正常的：public boolean java.lang.Object.equals(java.lang.Object)
正常的：public native int java.lang.Object.hashCode()
正常的：public final native java.lang.Class java.lang.Object.getClass()
正常的：public final native void java.lang.Object.notify()
正常的：public final native void java.lang.Object.notifyAll()
getDeclaredMethods:public java.lang.String com.guocl.reflectionDemo.User.toString()
getDeclaredMethods:public java.lang.String com.guocl.reflectionDemo.User.getName()
getDeclaredMethods:public int com.guocl.reflectionDemo.User.getId()
getDeclaredMethods:public void com.guocl.reflectionDemo.User.setName(java.lang.String)
getDeclaredMethods:public void com.guocl.reflectionDemo.User.setId(int)
getDeclaredMethods:public int com.guocl.reflectionDemo.User.getAge()
getDeclaredMethods:public void com.guocl.reflectionDemo.User.setAge(int)
public java.lang.String com.guocl.reflectionDemo.User.getName()
public void com.guocl.reflectionDemo.User.setName(java.lang.String)
==================
public com.guocl.reflectionDemo.User()
public com.guocl.reflectionDemo.User(java.lang.String,int,int)
public com.guocl.reflectionDemo.User()
public com.guocl.reflectionDemo.User(java.lang.String,int,int)
指定：public com.guocl.reflectionDemo.User(java.lang.String,int,int)
```

### 11.2、小结

- 在实际的操作中，取得类的信息的操作代码，并不会经常开发
- 一定要熟悉 `java.lang.reflect` 包的作用、反射机制
- 熟练取得属性、方法、构造器的名称和修饰符等

### 11.3、有了 class 对象，能做什么？

**创建类的对象**：调用 Class 对象的 `newInstance()` 方法
- 类必须有一个无参数的构造器
- 类的构造器的访问权限需要足够

> 思考：难道没有无参的构造器就不能创建对象了吗？
> 只要在操作的时候明确的调用类中的构造器，并将参数传递进去之后，才可以实例化操作。

步骤如下：
1. 通过 Class 对象的 `getDeclaredConstructor(Class... parameterTypes)` 获取本类的形参类型的构造器
2. 向构造器中的形参传递一个对象数组进去，里面包含了构造器中所需的各个参数
3. 通过 Constructor 实例化对象

```java
package com.guocl.reflectionDemo;

import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;

public class Test7 {

    public static void main(String[] args) throws ClassNotFoundException, IllegalAccessException, InstantiationException, NoSuchMethodException, InvocationTargetException, NoSuchFieldException {
        Class c1 = Class.forName("com.guocl.reflectionDemo.User");

        // 构造一个对象（本质上是调用了类的无参构造器）
        User user = (User) c1.newInstance();
        System.out.println(user);

        // 通过构造器创建对象
        Constructor constructor = c1.getDeclaredConstructor(String.class, int.class, int.class);
        User user2 = (User) constructor.newInstance("秦疆", 001, 18);
        System.out.println(user2);

        // 通过反射调用普通方法
        User user3 = (User) c1.newInstance();
        // 通过反射获取一个方法
        Method setName = c1.getDeclaredMethod("setName", String.class);

        // invoke 激活的意思
        // （对象，"方法的值"）
        setName.invoke(user3, "狂神");
        System.out.println(user3.getName());

        // 通过反射操作属性
        User user4 = (User) c1.newInstance();
        Field name = c1.getDeclaredField("name");
        // 不能直接操作私有属性，我们需要关闭程序的安全检测，属性或者方法的 setAccessible(true)
        name.setAccessible(true);

        name.set(user4, "狂神");
        System.out.println(user4.getName());
    }
}
```

执行结果：

```text
User{name='null', id=0, age=0}
User{name='秦疆', id=1, age=18}
狂神
狂神
```

### 11.4、调用指定的方法

通过反射，调用类中的方法，通过 Method 类完成。

1. 通过 Class 类的 `getMethod(String name, Class... parameterTypes)` 方法取得一个 Method 对象，并设置此方法操作时所需要的参数类型
2. 之后使用 `Object invoke(Object obj, Object[] args)` 进行调用，并向方法中传递要设置的 obj 对象的参数信息

```java
Object invoke(Object obj, Object... args)
```

**invoke 方法说明**：
- Object 对应原方法的返回值，若原方法无返回值，此时返回 null
- 若原方法为静态方法，此时形参 Object obj 可为 null
- 若原方法形参列表为空，则 Object[] args 为 null
- 若原方法声明为 private，则需要在调用此 invoke() 方法前，显式调用方法对象的 `setAccessible(true)` 方法，将可访问 private 的方法

**setAccessible**：
- Method 和 Field、Constructor 对象都有 `setAccessible()` 方法
- setAccessible 作用是启动和禁用访问安全检查的开关
- 参数值为 **true** 则指示反射的对象在使用时应该取消 Java 语言访问检查
  - 提高反射的效率。如果代码中必须用反射，而该句代码需要频繁的被调用，那么请设置为 true
  - 使得原本无法访问的私有成员也可以访问
- 参数值为 **false** 则指示反射的对象应该实施 Java 语言访问检查

```java
package com.guocl.reflectionDemo;

import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;

// 分析性能问题
public class Test8 {

    // 普通方式调用
    public static void test1() {
        User user = new User();
        long startTime = System.currentTimeMillis();

        for (int i = 0; i < 10000000; i++) {
            user.getName();
        }

        long endTime = System.currentTimeMillis();
        System.out.println("普通方法执行：" + (endTime - startTime) + "ms");
    }

    // 反射方式调用
    public static void test2() throws NoSuchMethodException, InvocationTargetException, IllegalAccessException {
        User user = new User();
        Class c1 = user.getClass();
        Method getName = c1.getDeclaredMethod("getName", null);

        long startTime = System.currentTimeMillis();

        for (int i = 0; i < 10000000; i++) {
            getName.invoke(user, null);
        }

        long endTime = System.currentTimeMillis();
        System.out.println("反射方式调用执行：" + (endTime - startTime) + "ms");
    }

    // 反射方法调用，关闭检测
    public static void test3() throws NoSuchMethodException, InvocationTargetException, IllegalAccessException {
        User user = new User();
        Class c1 = user.getClass();
        Method getName = c1.getDeclaredMethod("getName", null);
        getName.setAccessible(true);
        long startTime = System.currentTimeMillis();

        for (int i = 0; i < 10000000; i++) {
            getName.invoke(user, null);
        }

        long endTime = System.currentTimeMillis();
        System.out.println("反射方法调用  关闭检测：" + (endTime - startTime) + "ms");
    }

    public static void main(String[] args) throws NoSuchMethodException, IllegalAccessException, InvocationTargetException {
        test1();
        test2();
        test3();
    }
}
```

执行结果：

```text
普通方法执行：6ms
反射方式调用执行：103ms
反射方法调用  关闭检测：31ms
```

### 11.5、反射操作泛型

Java 采用泛型擦除的机制来引入泛型，Java 中的泛型仅仅是给编译器 javac 使用的，确保数据的安全性和免去强制类型转换的问题，但是一旦编译完成，所有和泛型有关的类型全部擦除。

为了通过反射操作这些类型，Java 新增了几种类型来代表不能被归到 Class 类中的类型但是又和原始类型齐名的类型：

| 类型 | 说明 |
|------|------|
| `ParameterizedType` | 表示一种参数化类型，比如 `Collection<String>` |
| `GenericArrayType` | 表示一种元素类型是参数化类型或者类型变量的数组类型 |
| `TypeVariable` | 是各种类型变量的公共父接口 |
| `WildcardType` | 代表一种通配符类型表达式 |

```java
package com.kuang.reflection;

import java.lang.reflect.Method;
import java.lang.reflect.ParameterizedType;
import java.lang.reflect.Type;
import java.util.List;
import java.util.Map;

// 通过反射获取泛型
public class Test11 {
    public void test01(Map<String, User> map, List<User> list) {
        System.out.println("test01");
    }

    public Map<String, User> test02() {
        System.out.println("test02");
        return null;
    }

    public static void main(String[] args) throws NoSuchMethodException {
        Method method = Test11.class.getMethod("test01", Map.class, List.class);
        Type[] genericParameterTypes = method.getGenericParameterTypes();

        for (Type genericParameterType : genericParameterTypes) {
            System.out.println("#" + genericParameterType);
            if (genericParameterType instanceof ParameterizedType) {
                Type[] actualTypeArguments = ((ParameterizedType) genericParameterType).getActualTypeArguments();
                for (Type actualTypeArgument : actualTypeArguments) {
                    System.out.println(actualTypeArgument);
                }
            }
        }

        method = Test11.class.getMethod("test02", null);
        Type genericReturnType = method.getGenericReturnType();
        if (genericReturnType instanceof ParameterizedType) {
            Type[] actualTypeArguments = ((ParameterizedType) genericReturnType).getActualTypeArguments();
            for (Type actualTypeArgument : actualTypeArguments) {
                System.out.println(actualTypeArgument);
            }
        }
    }
}
```

### 11.6、反射操作注解

通过反射获取注解信息，常用方法：

```java
getAnnotations()
getAnnotation(Class<T> annotationClass)
```

**练习：ORM（Object Relationship Mapping）**

了解什么是 ORM？
- **对象关系映射**：Object relationship Mapping
- 类和表结构对应
- 属性和字段对应
- 对象和记录对应

要求：利用注解和反射完成类和表结构的映射关系。

```java
package com.guocl.reflectionDemo;

import java.lang.annotation.*;
import java.lang.reflect.Field;

public class Test9 {

    public static void main(String[] args) throws ClassNotFoundException, NoSuchFieldException {
        Class c1 = Class.forName("com.guocl.reflectionDemo.Student2");

        // 通过反射获得注解
        Annotation[] annotations = c1.getAnnotations();
        for (Annotation annotation : annotations) {
            System.out.println(annotation);
        }

        // 获得注解的 value 的值
        Tablekuang tablekuang = (Tablekuang) c1.getAnnotation(Tablekuang.class);
        String value = tablekuang.value();
        System.out.println(value);

        // 获得类指定注解
        Field f = c1.getDeclaredField("id");
        Fieldkuang annotation = f.getAnnotation(Fieldkuang.class);
        System.out.println(annotation.columnName());
        System.out.println(annotation.length());
        System.out.println(annotation.type());
    }
}

@Tablekuang("db_student")
class Student2 {

    @Fieldkuang(columnName = "db.id", type = "int", length = 10)
    private int id;

    @Fieldkuang(columnName = "db.age", type = "int", length = 10)
    private int age;

    @Fieldkuang(columnName = "db.name", type = "varchar", length = 3)
    private String name;

    public Student2() {

    }

    public Student2(int id, int age, String name) {
        this.id = id;
        this.age = age;
        this.name = name;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    @Override
    public String toString() {
        return "Student2{" +
                "id=" + id +
                ", age=" + age +
                ", name='" + name + '\'' +
                '}';
    }
}

// 类名注解
@Target(ElementType.TYPE)
@Retention(RetentionPolicy.RUNTIME)
@interface Tablekuang {
    String value();
}

// 属性的注解
@Target(ElementType.FIELD)
@Retention(RetentionPolicy.RUNTIME)
@interface Fieldkuang {
    String columnName();
    String type();
    int length();
}
```

执行结果：

```text
@com.guocl.reflectionDemo.Tablekuang(value=db_student)
db_student
db.id
10
int
```
