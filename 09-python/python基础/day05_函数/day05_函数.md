# day05_方法

```java
课前回顾:
 1.元组:元素不可变,有序,有索引,元素可重复,可以存储不同类型的数据
   a.创建:
     元组名 = (元素1,元素2...)
     元组名 = (元素1,)
     利用列表推导式创建  -> 需要用tuple()转一下
   b.访问元素:
     元组名[索引值]
     元组名[开始索引:结束索引]
   c.元组合并,复制指定份数
     合并:元组1+元组2
     复制指定份数:元组名*份数
   d.判断元组中是否包含指定的元素
     in
   e.获取元组长度
     len(元组名)
   f.元组最大值,最小值,求和
     max
     min
     sum
   g.遍历:
     元组名.for
     结合range,通过range生成索引数列,然后根据索引获取元素
     同时获取索引和元素
 2.集合:是一个容器
   a.特点:无序,无索引,元素可变,元素不能重复
   b.创建:
     集合名 = {元素1,元素2...}
     set()
     推导式
   c.添加元素:
     add方法
   d.删除元素:
     remove方法
   e.判断是否包含
     in
   f.获取长度
     len方法
   g.最大值,最小值,求和
     max min sum
   h.遍历
     集合名.for
   i.常用函数
     set.add(x)    添加元素
     set.update(x) 添加元素，x可以为列表、元组、字符串、字典等可迭代对象
     set.union(x)  添加元素后返回一个新的集合，x可以为列表、元组、字符串、字典等可迭代对象
     set.remove(x) 从集合中移除x，x不存在则报错
     set.discard(x)    从集合中移除x，x不存在也不报错
     set.clear()   清空集合
     set.difference(x1,...)    求set1和x1的差集，返回一个新的集合->所谓差集就是A集合有,但B集合没有的
     set.difference_update(x1,...) 求set1和x1的差集
     set.intersection(x1,...)  求set1和x1的交集，返回一个新的集合
     set.intersection_update(x1,...)   求set1和x1的交集
     set1 & set2   两集合求交集
     set1 | set2   两集合求并集
     set1 - set2   两集合求差集
     set1.isdisjoint(set2) 判断两集合是否没有交集
     set1.issubset(set2)   判断set1是否为set2的子集
     set1.issuperset(set2) 判断set2是否为set1的子集
     set1.symmetric_difference(set2)   求两集合中不重复的元素，返回一个新的集合
     set1.symmetric_difference_update(set2)    求两集合中不重复的元素
     set.copy()    拷贝集合       
   
 3.字典:元素都是key,value(键值对)形式
   a.特点:有序 无索引 key唯一,不可变,value可重复,可变
   b.创建:
     字典名 = {}
     字典名 = {key:value,key:value...}
     dict(key=value,key=value)
   c.获取元素
     字典名["key"]
     字典名.get("key")
   d.添加元素
     字典名["key"] = value
   e.修改:
     字典名["key"] = value
   f.删除:
     del 字典名["key"]
     clear()
     del 字典名 -> 将字典对象干掉,此字典对象就不能使用了
   g.判断是否包含指定的key
     in
   h.获取字典长度
     len方法
   i.遍历:
     keys()  -> 获取所有的key
     values() -> 获取所有的value
     items()  -> 同时获取key和value
   j.方法:
     dict.pop(key[,default])获取key所对应的value，同时删除该键值对，可设置默认值->如果key不存在在字典中,就可以设置默                             认值,否则会报错

     dict.popitem()	取出字典中的最后插入的键值对，字典为空则报错
     
     dict1.update(dict2)	将dict2中的键值对更新到dict1中
     
     dict.setdefault(key[,default])获取字典中key对应value，可设置默认值。若key不存在于字典中，将会添加key并将value                                    设为默认值
     
     dict.copy()	拷贝字典
         
今日重点:
  1.知道方法的四种定义方式
    a.无参无返回值方法定义和调用
    b.有参无返回值方法定义和调用
    c.无参有返回值方法定义和调用
    d.有参有返回值方法定义和调用
  2.会定义参数类型
    会使用位置参数
    会使用关键字参数
    会使用可变参数
```

# 第一章.方法的使用

```python
1.问题描述:
  将来我们不可能将所有功能的代码都耦合在一起,我们应该将每一个功能都独立放到一个方法中,到时候想执行哪个功能,就单独调用哪个方法
2.方法的概述:
  拥有功能性代码的代码块 -> 页面上的一个按钮就应该对应一个功能,那么一个功能就应该定义一个方法
```

<img src="image/image-20260603092007351.png" alt="image-20260603092007351" style="zoom:80%;" />

## 1.方法的定义

```python
1.定义格式:
  def 方法名(参数列表):
      方法体
      return 结果

2.定义格式的各部分解释:
  a.def :定义方法的关键字
  b.方法名: 给方法取个名字 -> 见名知意 -> 蛇形命名法
  c.参数列表:用于接收外部的数据,将接收到的数据传入到方法体内部进行操作
           在python中,参数名直接写一个变量名即可
  d.方法体:用于实现这个方法(功能)的具体代码
  e.return 结果:方法运行完毕之后,会产生一个结果,将这个结果返回出去

3.分类:
  a.无参无返回值方法
  b.有参无返回值方法
  c.无参有返回值方法
  d.有参有返回值方法
```

## 2.无参无返回值方法定义和调用

```python
1.定义格式:
  def 方法名():
    方法体
2.调用:方法不调用不执行的
  直接调用:方法名()
```

```python
需求:定义一个方法,实现两个整数相加
```

```python
def sum1():
    a = 10
    b = 20
    sum = a+b
    print(sum)


def sub():
    a = 10
    b = 20
    sub = a-b
    print(sub)

def mul():
    a = 10
    b = 20
    mul = a*b
    print(mul)

def div():
    a = 10
    b = 20
    div = a/b
    print(div)

sum1()
sub()
mul()
div()
```

## 3.有参无返回值方法定义和调用

```python
1.格式:
  def 方法名(参数1,参数2...):
    方法体
2.直接调用:
  方法名(具体的值)
```

```python
定义四个方法,实现两个整数的加减乘除
```

```python
def sum1(a, b):
    sum = a + b
    print(sum)


def sub(a, b):
    sub = a - b
    print(sub)


def mul(a, b):
    mul = a * b
    print(mul)


def div(a, b):
    div = a / b
    print(div)


sum1(10, 20)
sub(10, 20)
mul(10, 20)
div(10, 20)
```

## 4.无参有返回值方法定义和调用

```python
1.格式:
  def 方法名():
    方法体
    return 结果

2.调用:哪里调用方法,方法的返回值就给哪里
  a.打印调用:print(方法名())
  b.赋值调用:变量名 = 方法名()   -> 推荐使用
```

```python
定义四个方法,实现两个整数的加减乘除,将结果返回
```

```python
def sum1():
    a = 10
    b = 20
    sum = a+b
    return sum

def sub():
    a = 10
    b = 20
    sub = a - b
    return sub

def mul():
    a = 10
    b = 20
    mul = a * b
    return mul

def div():
    a = 10
    b = 20
    div = a / b
    return div

# 打印调用
print(sum1())
# 赋值调用
result1 = sub()
print(result1)
result2 = mul()
print(result2)
result3 = div()
print(result3)
```

<img src="image/image-20260603104413654.png" alt="image-20260603104413654" style="zoom:80%;" />

## 5.有参有返回值方法定义和调用

```python
1.格式:
  def 方法名(参数):
    方法体
    return 结果
2.调用:
  a.打印调用:print(方法名(具体的值))
  b.赋值调用:变量名 = 方法名(具体的值)
```

```java
定义四个方法,实现两个整数的加减乘除,将结果返回
```

```python
def sum1(a, b):
    sum = a + b
    return sum

def sub(a, b):
    sub = a - b
    return sub

def mul(a, b):
    mul = a * b
    return mul

def div(a, b):
    div = a / b
    return div

result1 = sum1(10, 20)
print(result1)
result2 = sub(10, 20)
print(result2)
result3 = mul(10, 20)
print(result3)
result4 = div(10, 20)
print(result4)

```

<img src="image/image-20260603105836889.png" alt="image-20260603105836889" style="zoom:80%;" />

## 6.形参和实参

```python
1.形参(形式参数):在定义方法的时候,仅仅是形式上定义了一下参数,没有给具体的值
2.实参(实际参数):在调用方法的时候,给形参赋的具体的值
```

<img src="image/image-20260603112727076.png" alt="image-20260603112727076" style="zoom:80%;" />

## 7.参数和返回值的使用时机

```java
1.总的来说:看需求  -> 看实际需求来决定啥时候定义带参数的方法,啥时候定义带返回值的方法
    
2.细分:
  a.什么时候定义带参数的方法:
    在某个位置,需要将数据传递给方法A,此时方法A就需要定义带参数的,等着别人调用方法A的时候,方法A的参数能接受到别人传递过来的数据
        
  b.什么时候定义带返回值的方法:
    在某个位置,调用完方法A之后,需要方法A的结果,拿到方法A的结果之后,我需要去做其他的操作,此时方法A就需要将自己的结果返回出去
```

```python
def method01(x,y):
    print(x+y)

a = 10
b = 20
method01(a,b)

print("==============================")

def method02(x,y):
    sum = x + y
    return sum

result = method02(80,20)

if result==100:
    print("结果为100")
else:
    print("结果不为100")
```

## 8.方法嵌套调用

```python
1.说白了就是不同方法之间调用
```

```python
def method01(x, y):
    return x + y

def method02():
    a = 10
    b = 20
    result01 = method01(a, b)
    print(result01)

method02()
```

## 9.练习

### 9.1.练习1

```java
需求:
   键盘录入一个整数,将整数传递到另外一个方法中,在此方法中判断这个整数的奇偶性
   如果是偶数,方法返回"偶数"  否则返回"奇数"
       
方法三要素:
  1.方法名-> 要
  2.参数 -> 要
  3.返回值 -> 要
```

```python
def method01(data):
    if data%2==0:
       return "偶数"
    else:
       return "奇数"


data = int(input("请输入数据："))
result01 = method01(data)
print(result01)
```

### 9.2.练习2

```java
需求:
   定义一个方法,给这个方法传几,就让这个方法循环打印几次"我是一个有经验的ai智能体开发工程师"
       
方法三要素:
   a.方法名:要
   b.参数:要
   c.返回值:不要
```

```python
def method01(n):
    for i in range(n):
        print("我是一个有经验的ai智能体开发工程师",i)


method01(10)
```

### 9.3.练习3

```java
需求:
  定义一个方法,参数为列表,实现求列表中的元素最大值
```

```python
def get_max(list1):
    return max(list1)

print(get_max([1,2,3,41,5]))
```

### 9.4.练习4

```java
列表作为返回值返回
```

```python
def method01():
    a = 10
    b = 20
    sum = a+b
    sub = a-b

    # 将sum和sub放列表中,将其返回
    list1 = [sum,sub]
    return list1
    # return sum,sub


list1 = method01()
print(list1)
# print(result01)
# print(result02)
```

# 第二章.方法中的参数

## 1.规定参数类型

```java
1.格式:
  def 方法名(变量名:类型,变量名:类型):
      方法体
      return 结果
```

```java
def sum1(a:int,b:int):
    sum = a+b
    return sum

print(sum1(10,20))
# print(sum1(10,"20"))
```

## 2.位置参数

```python
1.概述:
 调用方法的时候,将实参的值[依次]传递给方法中对应的形参  -> 其实位置参数主要指的就是传递实参的方式
2.注意:
  默认情况下,调用方法的时候,实参要和形参是一一对应的
```

<img src="image/image-20260603145249483.png" alt="image-20260603145249483" style="zoom:80%;" />

```py
def method01(a,b,c):
    print(a+b+c)

method01(1,2,3)

print("===========================")

def speak(name,age,sex):
    print(f"我叫{name},今年{age}岁,性别为{sex}")

speak("金莲",18,"女")
# speak("小王",20)报错,因为缺少参数 sex
# speak("小王","男",18) 不报错,因为参数顺序可以任意,但是数据会错乱
```

## 3.关键字参数

```py
1.概述:调用方法的时候,通过形参名 = 值 的形式传递实参
2.注意:
  a.使用关键字参数的时候,参数顺序可以不一致
  b.使用关键字参数的时候,可以和位置参数混合使用,但是位置参数必须要在关键字参数的前面
  c.形参名=值,等号之间不要有空格->官方要求
  d.使用关键字参数的时候,不要写重复的参数名或者形参中不存在的参数名
```

```py
def speak(name,age,sex):
    print(f"我叫{name},今年{age}岁,性别为{sex}")

speak(name="tom",age=18,sex="男")
print("=========================")
speak(name="tom",sex="男",age=18)
print("=========================")
# speak(name="tom",age=18)
# speak(name="tom",age=18,sex="男",hobby="烫头")
speak("张三",18,sex="男")
print("=========================")
# speak(name="tom",sex="男",age=18,name="jerry")
```

## 4.限制传参方式

```py
1.概述:说白了就是限制传递实参的时候只能用位置参数或者只能用关键字参数
2.规则:
  a.  /前面只能用位置参数
  b.  *后面只能用关键字参数
3.注意:如果/和*同时出现时,/必须在*的前面    
```

```python
def speak(name,/,age,*,sex):
    print(f"我叫{name},今年{age}岁,性别为{sex}")

speak("tom",18,sex="男")
speak("tom",age=18,sex="男")
# speak("tom",18,"男")报错,sex应该是关键字参数
# speak(name="tom",18,"男")报错,name应该是位置参数传递

print("=========================")
def speak1(name,age,*,/,sex):
    print(f"我叫{name},今年{age}岁,性别为{sex}")
# speak1("tom",18,sex="男")传参冲突了
```

## 5.默认值参数

```python
1.概述:定义方法的时候,通过形参名 = 值的形式,为参数指定一个默认值
2.注意:
  a.默认值参数在调用方法,传递实参的时候可以不用单独赋值,如果需要改值,可以直接给默认值参数重新赋值
  b.默认值参数要放到参数列表的最后面
  c.如果默认值参数后面还有参数,那么后面也必须是默认值参数形式  
```

```python
def speak(name,age,sex,hobby="抽烟,喝酒,烫头"):
    print(f"我叫{name},今年{age}岁,性别为{sex},爱好为{hobby}")

speak(name="涛哥",age=16,sex="男")
speak(name="涛哥",age=16,sex="男",hobby="音乐")
```

## 6.可变参数

```python
1.分类:
  a.可变位置参数: 在定义方法的时候,在形参名前面加 * ,就可以接收任意数量的位置参数了,并打包成一个元组
  b.可变关键字参数:在定义方法的时候,在形参名前面加 **,就可以接收任意数量的关键字参数了,并打包成一个字典
    
2.注意:
  a.可变位置参数,可变关键字参数,也能与其他类型的普通参数一起使用
  b.但是可变位置参数要在普通位置参数后面;可变关键字参数要在普通关键字参数后面
```

```python
"""
  a.可变位置参数,可变关键字参数,也能与其他类型的普通参数一起使用
    但是可变位置参数要在普通位置参数后面
"""
def method03(name,*args):
    print(name, args)
    
method03("tom",10,20,30)    

print("==================")

"""
  b.可变位置参数,可变关键字参数,也能与其他类型的普通参数一起使用
    但是可变关键字参数要在普通关键字参数后面
"""
def method04(name,**kwargs):
    print(name, kwargs)
    
method04(name="tom",age=18,hobby="抽烟")    
```

## 7.解包传参

```python
1.概述:如果方法的形参是定长参数,可以通过*和**对列表,元组,字典等解包传参
2.注意:
 *解的是元组,列表
 **解的是字典 -> 字典中key的名称和参数名称一致
```

```py
def method(a,b,c):
    print(a,b,c)

# method("张三","李四","王五")

tuple1 = ("张三","李四","王五")
method(*tuple1)

print("========================")
list1 = ["赵六","田七","朱八"]
method(*list1)

print("========================")
dict1 = {"a":"张三1","b":"李四1","c":"王五1"}
method(**dict1)
```

