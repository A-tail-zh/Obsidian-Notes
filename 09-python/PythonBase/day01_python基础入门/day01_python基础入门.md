# day01_python基础入门

# 第一章. python的介绍

## 1.python前言

### 1.1.计算机编程语言

```java
所谓计算机编程语言，就是人们使用编程语言对计算机下达的命令，让计算机完成人们需要的功能
java
C
PHP
Python
...    
```

### 1.2.计算机语言发展史

```java
1. 第一代：机器语言(计算机很庞大,都是0和1组成的指令,而且需要同时按下多个键才能完成一个指令,而且用0和1组成的一个一个指令,所以工程师们就要记住0和1的各种组合以及对应的指令)

2. 第二代：汇编语言(面向机器的语言,因为直接面对机器需要记一些 0 和1 的指令,很痛苦,所以就出现了很多助记词,比如:add.汇编语言现在还在使用,接近于机器语言,越接近机器语言,速度越快,而且最终还是转成0和1存储)

3. 第三代：高级语言(更接近我们人类语言,常见的有很多,比如C语言,java,python语言等)
```

> 不管是第几代最终都要向机器语言靠拢 -> 因为CPU只认0和1
> 我们电脑上所有能看到的内容都是cpu将0和1转换过来的

### 1.3.编译型和解释型语言介绍

#### 1.3.1.编译型语言

```java
1.执行特点:
  将代码编译生成特定的可执行文件(windows上是exe文件,exe文件放到其他系统上就运行不了),然后直接执行,不需要执行源代码
    
2.优缺点:
  a.优点:只需要编译一次,就可以给同一款操作系统使用
  b.缺点:不能跨平台,生成的可执行文件,只能在对应的操作系统上运行,放在其他操作系统上运行不了,只能重新编译对应系统能执行的可执行文件
      
3.比如:C语言,C++
```

<img src="image/image-20260209104207974.png" alt="image-20260209104207974" style="zoom:80%;" />

#### 1.3.2.解释型语言

```java
1.执行特点:
  a.用解释器直接一边解释,一边执行

2.优缺点:
  a.优点:跨平台,直接在不同的系统上安装不同版本的解释器
  b.缺点:多次执行,需要多次解释
      
5.比如:python,js      
```

<img src="image/image-20260209104220515.png" alt="image-20260209104220515" style="zoom:80%;" />

#### 1.3.3.编译+解释型语言

```java
1.代表型语言:java语言
2.特点:
  需要在不同的操作系统上安装不同版本的解释器(jvm)
  然后先静态预编译,然后生成一个class文件,再用不同版本的jvm,将class文件翻译成对应操作系统能看懂的代码
```

<img src="image/image-20260209110506377.png" alt="image-20260209110506377" style="zoom:80%;" />

#### 1.3.4.python语言执行方式

```python
1.python从宏观角度上说是解释型语言,主打的是解释器,所以我们出去说python就是一个解释型语言
2.但是python从细节上说是:编译+解释
3.为什么说python从细节上说是编译+解释型语言:python的环境中也有一个小的编译器,会将py文件编译成xx.pyc,但是这个文件默认不会出现在硬盘上,是在内存中(不过也有的时候会出现硬盘上,不用管),然后再由解释器将xxx.pyc翻译成不同操作系统能看懂的代码
```

<img src="image/image-20260209111647872.png" alt="image-20260209111647872" style="zoom:80%;" />

## 2.Python语言的介绍

<img src="image/image-20251201160113895.png" alt="image-20251201160113895" style="zoom:80%;" />

### 2.1.Python起源

```java
Python（英国发音：/ˈpaɪθən/ 美国发音：/ˈpaɪθɑːn/）,是一门优雅而健壮的编程语言。
作者是荷兰人Guido van Rossum（吉多·范罗苏姆），1982年从阿姆斯特丹大学获得了数学和计算机硕士学位。然而，尽管他算得上是一位数学家，但他更加享受计算机带来的乐趣。
在那时，Guido接触并使用过诸如Pascal、C、Fortran等语言。这些语言的基本设计原则是让机器能更快运行。但为了增进效率，语言也迫使程序员像计算机一样思考。这种编程方式让Guido感到苦恼。即使Guido知道如何用C语言写出一个功能，但整个编写过程却也需要耗费大量的时间。他的另一个选择是shell。Bourne Shell(是一个交换式的命令解释器和命令编程语言)作为UNIX系统的解释器已经长期存在。shell可以像胶水一样，将UNIX下的许多功能连接在一起。许多C语言下上百行的程序，在shell下只用几行就可以完成。
Guido希望有一种语言既能像C语言那样全面调用计算机的功能接口，又可以像shell那样轻松的编程。1989年，为了打发聊的圣诞节假期，Guido开始编写Python语言的编译器。Python这个名字，来自Guido所挚爱的电视剧Monty Python's Flying Circus(飞行马戏团)。他希望这个新的叫做Python的语言，能符合他的理想：创造一种C和shell之间，功能全面，易学易用，可拓展的语言。
Python的设计哲学是“优雅”、“明确”、“简单”。
用一种方法，最好是只有一种方法来做一件事，如果面临多种选择，Python 开发者一般会拒绝花俏的语法，而选择明确没有或者很少有歧义的语法。
Python第一个公开发行版发行于1991年。
```

<img src="image/image-20251201160853316.png" alt="image-20251201160853316" style="zoom: 25%;" />

### 2.2.Python能干什么

```java
1.Python可以应用在以下方面:
  a.web应用开发:有Django,Flask等丰富的web开发框架,能快速完成网页的开发和web服务,其实这个不如java
  b.网络爬虫:可以按照一定规则自动抓取互联网信息,图片呀,数据等;在新闻采集,数据挖掘,网站检测,和舆情分析等方面应用广泛
  c.系统网络运维:自动化运维工作 -> 管理,监控,发布系统等
  d.数据分析和科学计算:常用Numpy、Scipy等库。可进行数据处理、清洗、转换和计算，还能实现统计分析和数据可视化，帮助理解数据规律和趋势
  e.人工智能和机器学习:是人工智能的主要开发语言，拥有TensorFlow、Keras等众多相关库，可用于机器学习、自然语言处理和计算机视觉等领域
  f.办公自动化:可用于处理ppt文件、图片处理、文件备份、系统监控等，还能与Excel、Word文档结合，实现数据清洗、分析、批量操作
  g.游戏开发
```

### 2.3.Python特点

#### 2.3.1.优点

```java
（1）易于学习：Python有相对较少的关键字，结构简单，和一个明确定义的语法，学习起来更加简单。
（2）广泛的标准库：Python最大的优势之一就是有着丰富的库。Python拥有一个强大的标准库，Python语言的核心只包含一些常见类型和函数，而Python标准库提供了系统管理、网络通信、文本处理、数据库接口、图形系统、XML处理等额外的功能。
（3）大量的第三方模块：Python社区提供了大量的第三方模块，使用方式与标准库类似。它们的功能覆盖科学计算、人工智能、机器学习、Web开发、数据库接口、图形系统等多个领域。
（4）互动模式：可以从终端输入执行代码并立即获得结果。
（5）可移植：基于其开放源代码的特性，Python已经被移植（也就是使其工作）到许多平台。其实就是跨平台
（6）可扩展：如果需要一段运行很快的关键代码，或者是想要编写一些不愿开放的算法，你可以使用C或C++完成那部分程序，然后从你的Python程序中调用。
（7）免费、开源。
```

#### 2.3.2.缺点

```java
（1）运行速度慢：和C程序相比非常慢，因为Python是解释型语言，代码在执行时会一行一行地翻译成CPU能理解的机器码，这个翻译过程非常耗时。而C程序是运行前直接编译成CPU能执行的机器码。
（2）代码不能加密：如果要发布Python程序，实际上就是发布源代码，这一点跟C语言不同，C语言不用发布源代码，只需要把编译后的可执行文件（也就是在Windows上常见的exe文件）发布出去。所以，凡是编译型的语言都没有这个问题，而解释型的语言则必须把源码发布出
```

### 2.4.Python版本

```java
Python有2个版本，Python2 和 Python3。

2020年1月1日，官方宣布，停止 Python 2 的更新，Python 2.7被确定为最后一个 Python 2.x 版本

Python 3.x 是现在和未来主流的版本。相对于Python的早期版本是一个比较大的升级，且为了不带入过多的累赘， Python 3.0在设计的时候没有考虑向下兼容，因而许多早期Python版本设计的程序都无法在 Python 3.0上正常执行。但随着Python3使用越来越广泛，大部分新项目开始使用Python3，且大部分三方库已经支持Python3.x,Python3.x已经成为趋势。

Python 3.0发布于2008年

Python 3.13.1发布于2024年12月

当前课程使用的版本是Python3.12.8
```

> 建议安装3.11以及以后的,因为之前的有可能不能用一些语法

### 2.5.Python解释器

```java
1.概述:用于执行xxx.py文件的
    
2.分类:
  a.CPython:Python使用最为广泛的解释器,由C语言编写->下载安装Python3.x之后自动就安装了这个解释器
  b.IPython:是基于CPython之上的一个交互式解释器，也就是说，IPython只是在交互方式上有所增强，但是执行Python代码的功能和CPython是完全一样的。好比很多国产浏览器虽然外观不同，但内核其实都是调用了IE
  c.PyPy:主要用于提高代码执行速度,但是和CPython不一样的地方就是同一个程序在PyPy解释器上运行结果和Cpython不一样
  d.Jython:运行在java平台的解释器,可以将Python代码编译成Java字节码执行
  e.IronPython:IronPython和Jython类似，只不过IronPython是运行在微软.Net平台上的Python解释器，可以直接把Python代码编译成.Net的字节码
  
3.总的来说:Python的解释器很多，不用的解释器有一些差异,但使用最广泛的还是CPython。如果要和Java或.Net平台交互，最好的办法不是用Jython或IronPython，而是通过网络调用来交互，确保各程序之间的独立性。    
```

> 注意(不需要手动操作):python虽然是一个解释型语言,不需要我们手动编译成字节码就能直接运行,但是在执行的过程中会隐含一个编译步骤,但是它集成在运行的环节了,所以我们不需要手动编译,可以直接运行!
>
> ```python
> python -m compileall python文件名.py
> ```
>
> <img src="image/image-20251202160441552.png" alt="image-20251202160441552" style="zoom:80%;" />
>
> 显示文件扩展名:
>
> <img src="image/image-20260529095104293.png" alt="image-20260529095104293" style="zoom:80%;" />

# 第二章.python环境

## 1.Python的下载

```java
1.想要开发Python程序,就需要在本机上安装Python的解释器
2.下载地址: https://www.python.org/
```

<img src="image/image-20251201171936009.png" alt="image-20251201171936009" style="zoom:80%;" />

## 2.Python的安装

```java
按照下面图示安装 
```

<img src="image/image-20251201173747362.png" alt="image-20251201173747362" style="zoom:80%;" />

<img src="image/image-20251201173802988.png" alt="image-20251201173802988" style="zoom:80%;" />

<img src="image/image-20251201173823438.png" alt="image-20251201173823438" style="zoom:80%;" />

<img src="image/image-20251201174010504.png" alt="image-20251201174010504" style="zoom:80%;" />

```java
测试:
  1.打开cmd
  2.输入:python --version
```

<img src="image/image-20251201174216570.png" alt="image-20251201174216570" style="zoom:80%;" />



> 1.如何打开dos命令窗口:
>
>    a.win+r
>
> <img src="image/image-20260529103927788.png" alt="image-20260529103927788" style="zoom:80%;" />
>
>    b.输入cmd -> 回车

## 3.Python的卸载

```java
卸载的时候会不断弹出确认框,直接按住enter键不放手,直到卸载成功为止
```

<img src="image/image-20260421225134024.png" alt="image-20260421225134024" style="zoom:80%;" />

<img src="image/image-20260421225229362.png" alt="image-20260421225229362" style="zoom:80%;" />

# 第三章.pycharm开发工具

## 1.PyCharm开发工具的安装

```java
1.概述:专门用于编写Python代码的开发工具
2.作用:
  加速代码的编写
  自动管理代码    
3.特点:
  自动保存,直接运行,有强大的功能和快捷键
4.下载地址:
  https://www.jetbrains.com/pycharm/download
```

<img src="image/image-20251202080650624.png" alt="image-20251202080650624" style="zoom:80%;" />

<img src="image/image-20251202080709249.png" alt="image-20251202080709249" style="zoom:80%;" />

<img src="image/image-20251202080726697.png" alt="image-20251202080726697" style="zoom:80%;" />

<img src="image/image-20251202080745753.png" alt="image-20251202080745753" style="zoom:80%;" />

<img src="image/image-20251202080809698.png" alt="image-20251202080809698" style="zoom:80%;" />

## 2.project操作

### 2.1.project的创建

<img src="image/image-20251202092623331.png" alt="image-20251202092623331" style="zoom:80%;" />

### 2.2.project的关闭

<img src="image/image-20251202094055431.png" alt="image-20251202094055431" style="zoom:80%;" />

## 3.python文件操作

```java
1.创建:右键 -> new -> python file -> 取名字
2.删除:右键 -> delete
3.重命名: 右键 -> rename
```

## 4.编写入门程序

```python
print("Hello World")
print("Hello World")
print("Hello World")
print("Hello World")
```

> 右键 -> run运行

## 5.pycharm基本设置

### 5.1.主题设置

<img src="image/image-20251202102309541.png" alt="image-20251202102309541" style="zoom:80%;" />

### 5.2.字体设置

<img src="image/image-20251202102437643.png" alt="image-20251202102437643" style="zoom:80%;" />

### 5.3.py文件模版配置

```python
"""
  @Author:yutao
  @Time:${DATE}
  @Desc:
"""
```

<img src="image/image-20260421230300656.png" alt="image-20260421230300656" style="zoom:80%;" />

## 6.快捷键使用

| 快捷键                    | 说明                                  |
| ------------------------- | ------------------------------------- |
| Ctrl + /                  | 行注释（可选中多行）  -> 记住         |
| Ctrl + Alt + L            | 代码格式化   -> 记住                  |
| Ctrl + C                  | 复制当前行或选定的代码块到剪贴板      |
| Ctrl + D                  | 复制并粘贴当前行或选定的代码  -> 记住 |
| Ctrl + Z                  | 撤销上次操作                          |
| Ctrl + Y                  | 可选为删除当前行或重做                |
| Ctrl + X                  | 剪切整行或选中代码                    |
| Ctrl + = / -              | 展开/折叠当前代码块                   |
| Ctrl + Backspace / Delete | 向前/向后删除一个单词                 |
| Ctrl + W                  | 选中单词或代码块                      |
| Ctrl + [ / ]              | 移动到行首/行尾或代码块起始/末尾      |
| Ctrl + Shift + ↑ / ↓      | 将当前行或当前方法上移或下移          |
| Ctrl + F / R              | 查找/替换                             |
| Tab / Shift + Tab         | 缩进/反向缩进当前行（可选中多行）     |
| Shift + Enter             | 换行，光标不在结尾处也可换行          |
| Alt + ↑ / ↓               | 光标上移或下移到另一个方法            |
| Alt + Shift + ↑ / ↓       | 将当前行上移或下移-> 记住             |
| Alt + J                   | 选中相同代码                          |
| Ctrl + P                  | 查看方法传参                          |

## 7.pycharm集成大模型

<img src="image/image-20260529113317066.png" alt="image-20260529113317066" style="zoom:80%;" />

# 第四章.注释

```python
1.概述:对代码的解释说明,在代码的执行过程中不起任何作用,仅仅是为了提高代码的可读性
2.作用:
  a.提高代码的可读性
  b.可以暂时不让某段代码执行
3.分类:
  a.单行注释:
    # 注释内容
        
  b.多行注释:可以是单引号,可以是双引号 -> 实际上是一个多行的字符串-> 字符串要是在输出语句中双引号不能直接换行,三引号可以
    '''
      注释内容
    '''
    
    """
      注释内容
    """
```

```python
#单行注释
print("Hello World")
"""
  多行注释
  如果用三引号可以做注释内容,还能做多行的字符串内容
  如果想表示字符串用双引号,双引号中的内容不能直接换行,三引号是可以的
"""

# print("Hello
#       World")

print("""
  多行注释1
  多行注释2
  多行注释3
""")
```

# 第五章.变量

## 1.变量的介绍和基本使用

```java
1.概述:在代码的运行过程中,其值可以随着不同的情况随时发生改变的数据
2.作用:临时保存一个值
3.定义格式:
  a.直接创建:  变量名 = 值   -> 将等号右边的值赋值给等号左边的变量
  b.创建多个相同值的变量: 变量名1 = 变量名2 = 值
  c.创建多个不同值的变量: 变量名1,变量名2 = 值1,值2  
```

```python
#基本定义格式
var1 = 10
var2 = 3
print(var1)
print(var2)
#两个变量做运算
result1 = var1 + var2
print(result1)
result2 = var1 - var2
print(result2)
result3 = var1 * var2
print(result3)
result4 = var1 / var2 #正常小数
print(result4)

# 定义两个相同值的变量
var3 = var4 = 10
print(var3)
print(var4)

# 定义多个不同值的变量
var5,var6 = 50,100
print(var5)
print(var6)
```

## 2.练习

```java
定义两个变量var1和var2,分别赋值为10和20,然后将a和b的值互换
```

```python
var1 = 10
var2 = 20
temp = var1
var1 = var2
var2 = temp
print(var1)
print(var2)
print("===================")
var3 = 10
var4 = 20
var3, var4 = var4, var3
print(var3)
print(var4)
```

## 3.标识符

```python
1.概述:在代码中自己取的名字
2.命名规范:
  a.只能包含字母,数字和下划线,且不能是数字开头(只要是代码,取的名字都不要以数字开头)
  b.区分大小写,比如:Name和name就是两个不同的名字
  c.不要和关键字重复(关键字是py提前定义好的具有特殊含义的单词)
  d.见名知意
3.标识符命名方法:
  a.大驼峰命名:给类取名字   -> 每个单词首字母大写
  b.蛇形命名:给变量,模块(py文件),方法取名字 -> 每个单词用_连接
  c.包名:全小写
  d.常量:全大写
```

> 关键字:python提前定义好的,具有特殊含义的单词 -> 不用背,学到哪里记到哪里
>
> <img src="image/image-20251202142106109.png" alt="image-20251202142106109" style="zoom: 80%;" />
>
> ```python
> import keyword #导入python中的关键字模块
> print(keyword.kwlist) #输出所有关键字
> ```

# 第六章.常量

```python
1.概述:
  在代码的运行过程中值不会随着不同的情况而发生改变的数据叫做常量(字面值)
2.注意:Python中没有内置的常量类型。一般约定使用全大写变量名来表示常量
```

```python
PI = 3.14
print(PI)
```

# 第七章.数据类型

```java
1.概述:Python不像java语言一样,定义变量之前需要声明这个变量的数据类型,而python在定义变量的时候没有指定具体的数据类型
      所以,python中的数据类型其实指的是等号右边那个值的类型
2.分类:
  基本类型->Number类型
      a.整型:int
      b.浮点型:float
      c.复数:complex -> 很少用到,不用管
      d.布尔型:bool   -> True False
  字符串: 用引号括起来,可以单引号,双引号,三引号
      str
  容器类型:
      a.列表  list
      b.元组  tuple
      c.集合  set
      d.字典  dict
  特殊类型:
      None(表示空值或缺失值，只有一个值 None。常用于方法没有返回值时，或者表示变量没有被赋值)
          
3.注意:
  a.其中Number类型,str类型,Tuple(元组)   -> 不可变数据 -> 只要重新赋值,会开辟新的空间
  b.list,dict,set -> 可变数据  -> 可以在数据原来的基础上改变
      
4.检测类型:
  a.type(值或者变量) 直接获取数据的类型   
```

```python
num1 = 10;
num2 = True
print(type(num1))#<class 'int'>
print(type(num2))#<class 'bool'>
```

## 1.int整型

```python
1.概述:python中的int型可以处理任意大小的整数,包括负数
2.注意:如果书写很大的数时,python3.6以及以上版本支持三位写一个_,增强可读性
```

```python
num1 = 10000000000
print(num1)

num2 = 10_000_000_000
print(num2)
```

> 1.小整数池
>
> 我们每创建一个变量,都会在内存中开辟新的空间,但是python对此做了优化,值只要是在-5到256之间的,都会维护在小整数池中,所以在这个范围内的数都会共享同一个对象.地址值是一样的
>
> 2.大整数池
>
> 如果超出了-5到256这范围,就会直接往大整数池中保存,但是有的时候相同的大整数也会指向同一个对象,这是因为python的优化,但是这个优化不是绝对的,不同的解释器可能不太一样
>
> ```python
> id(变量名)函数  -> 获取到这个变量的地址值
> ```
>
> ```java
> num3 = 30
> num4 = 40
> num5 = 30
> print(id(num3))#140726036262232
> print(id(num4))#140726036262552
> print(id(num5))#140726036262232
> 
> num6 = 300
> num7 = 300
> print(id(num6))#2545593008592
> print(id(num7))#2545593008592
> ```
>
> ```java
> 在pycharm中超出范围的数据对应的地址值是否一样效果不明显,需要进入到dos命令窗口中输入python,在命令窗口中写py代码会有效果
> ```

## 2.float浮点型

```python
1.概述:所有带小数点的都属于浮点型的数据->统一都用float表示
2.注意:使用浮点型的数据做计算的时候会出现误差
3.解决误差问题:
  使用Decimal对象解决
```

```python
from decimal import Decimal

num1 = 0.1
num2 = 0.2
print(num1+num2)#0.30000000000000004

num3 = Decimal("0.1")
num4 = Decimal("0.2")
print(num3+num4)
```

## 3.bool布尔型

```java
1.概述:用于接收True和False,首字母大写,主要用于判断
2.注意:
  a.在python3中,bool是int的子类
  b.True和False可以和数字相加
  c.True相当于1,False相当于0    
```

```python
bool1 = True
bool2 = False
print(bool1, bool2)

# True就是1  False就是0
print(True==1) #True
print(False==0)#True
```

## 4.string字符串型

### 4.1.字符串基本使用

```python
1.概述:在python中,字符串就是一系列的字符,凡是带引号的都是字符串
2.使用:
  a.普通字符串:
    '字符串内容'
    "字符串内容"
        
  b.多行字符串:  如果想要表示具有特殊格式的字符串,就要用三引号,不用带转义字符了,比如:html
    """
     多行字符串内容
    """    
```

```python
str1 = "atguigu"
str2 = 'atguigu'
print(str1)
print(str2)

#引号之间可以嵌套
str3 = "i am 'atguigu'"
str4 = 'i am "atguigu"'
print(str3)
print(str4)
print("===============================")

#多行字符串
str5 = """
    helloworld
"""
print(str5)
print("===============================")

str6 = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
   i am helloworld
</body>
</html>
"""
print(str6)
```

### 4.2.转义字符

```java
1.概述:\就代表转义字符
2.作用:
  a.将普通字符转义成具体特殊含义的字符
  b.将具有特殊含义的字符转成普通字符    
```

| 转义字符 | 说明             |
| -------- | ---------------- |
| \\\      | 反斜杠符号(重点) |
| \n       | 换行(重点)       |
| \t       | 横向制表符(重点) |

```python
str1 = "hello\nworld"
print(str1)
str2 = "hello\tworld"
print(str2)
str3 = "F:\\a\\b"
print(str3)
```

### 4.3.intern机制说明_了解,不用练习

```java
每个字符串,如果不夹杂空格或者特殊字符(比如空格),默认就会开启intern机制,就是内存共享,说白了相同的字符串会共享,内容一样,出来的地址值是一样的
```

```python
str15 = "helloworld"
str16 = "helloworld"
print(id(str15))#2417621901232
print(id(str16))#2417621901232
```

```python
在dos命令窗口中输入python命令,在dos命令窗口中写python代码
====================================================
str6 = "hello world"
str7 = "hello world"
print(id(str6))
print(id(str7))    
```

### 4.4.编码和解码

```java
1.概述:数据传输和接收的过程中存在编码和解码的过程,发送数据就是编码,接收数据就是解码,那么编码和解码在计算机上都是有规则的
       如果编码和解码的规则不一致就会出现问题
2.常见的两个编码规则:
  UTF-8:一个汉字占三个字节
  GBK:一个汉字占两个字节
3.编码和解码的函数:
  a.编码:encode("编码规则")
  b.解码:decode("编码规则")
```

```python
str = "中"
print(str.encode("utf8"))
print(str.encode("utf8").decode("utf8"))

str2 = "国"
print(str2.encode("gbk"))
print(str2.encode("gbk").decode("gbk"))
```

# 第八章.类型转换

## 1.自动类型转换

```java
1.什么时候发生:
  a.两个不同类型的数据进行运算,比如int和float型做运算,int就会提升为float型
  b.两个int型的数据做除法,结果也会变成float型(python不能整除)
2.注意:
  python中不支持int型以及float型和string型做拼接
```

```python
num1 = 2
num2 = 3.0
sum = num1 + num2
print(sum,type(sum))#5.0 <class 'float'>
print("=====================================")
num3 = 5
num4 = 1;
div = num3 / num4
print(div,type(div))#5.0 <class 'float'>
print("=====================================")
var5 = 10
var6 = 2.5
# print(var5+"")
# print(var6+"")
```

## 2.强制类型转换

```java
1.概述:其实说白了就是利用python中的方法对数据的类型进行转换
2.注意:不用完全记住,混个脸熟就行
```

| 函数                 | 说明                                                         |
| -------------------- | ------------------------------------------------------------ |
| int(x [,base])       | 将x转换为一个整数，x若为字符串可用base指定进制  -> 记住      |
| float(x)             | 将x转换为一个浮点数   -> 记住                                |
| complex(real[,imag]) | 创建一个实部为real，虚部为imag的复数->做web开发,数据分析,办公自动化用比不上,如果做科学计算,游戏引擎,通信信号处理,机器学习有可能会用到复数->目前先混个脸熟 |
| str(x)               | 将对象x转换为一个字符串  -> 记住                             |
| repr(x)              | 将对象x转换为一个字符串，可以转义字符串中的特殊字符          |
| eval(x)              | 执行x字符串表达式，并返回表达式的值                          |
| bin(x)               | 将一个整数转换为一个二进制字符串                             |
| oct(x)               | 将一个整数转换为一个八进制字符串                             |
| hex(x)               | 将一个整数转换为一个十六进制字符串                           |
| ord(x)               | 将一个字符转换为它的ASCII整数值                              |
| chr(x)               | 将一个整数转换为一个Unicode字符                              |
| tuple(s)             | 将序列s转换为一个元组                                        |
| list(s)              | 将序列s转换为一个列表                                        |
| set(s)               | 转换s为可变集合                                              |

```python
a = 1
b = "11"
c = "11.1"
# print(a+b)
print(a+int(b))
print(a+float(c))
print(str(a)+b)
```

# 第九章.运算符

## 1.算数运算符

| 运算符 | 说明               | 实例                              |
| ------ | ------------------ | --------------------------------- |
| +      | 加                 | a + b                             |
| -      | 减、或取负         | a - b                             |
| *      | 乘                 | a * b                             |
| /      | 除                 | a / b ->正常小数,不会只取整数部分 |
| //     | 整除，除后向下取整 | a // b                            |
| %      | 模，返回除法的余数 | a % b                             |
| *\*    | 幂                 | a ** b ->a的b次方                 |

```python
var1 = 10
var2 =3
#加法
result1 = var1 + var2
print(result1)

#减法
result2 = var1 - var2
print(result2)

#乘法
result3 = var1 * var2
print(result3)

#除法
result4 = var1 / var2
print(result4)

#整除,如果不能整除向下取整
result5 = var1 // var2
print(result5)

#取模
result6 = var1 % var2
print(result6)

#幂运算
result7 = var1 ** var2
print(result7)
```

## 2.赋值运算符

| 运算符 | 说明                                                         | 实例                                                     |
| ------ | ------------------------------------------------------------ | -------------------------------------------------------- |
| =      | 赋值                                                         | a = 1                                                    |
| +=     | 加法赋值                                                     | a += 2，等同于a = a + 2                                  |
| -=     | 减法赋值                                                     | a -= 2，等同于a = a - 2                                  |
| *=     | 乘法赋值                                                     | a *= 2，等同于a = a * 2                                  |
| /=     | 除法赋值                                                     | a /= 2，等同于a = a / 2                                  |
| //=    | 整除赋值                                                     | a //= 2，等同于a = a // 2                                |
| %=     | 模赋值                                                       | a %= 2，等同于a = a % 2                                  |
| *\*=   | 幂赋值                                                       | a \**= 2，等同于a = a ** 2                               |
| :=     | 海象运算符，在表达式中同时进行赋值和返回赋值的值。Python3.8 版本新增 | num1 = 20<br>print((num2 := 3**2) > num1)<br>print(num2) |

```python
data1 = 10
data1+=10
print(data1)

data2 = 10
data2//=3
print(data2)

print("===================")
data3 = 10
print(data3)
# print(data3 = 10)
print(data3:=10)
```

## 3.比较运算符

| 运算符 | 说明               | 实例   |
| ------ | ------------------ | ------ |
| ==     | 相等，比较两者的值 | a == b |
| !=     | 不相等             | a != b |
| >      | 大于               | a > b  |
| <      | 小于               | a < b  |
| >=     | 大于等于           | a >= b |
| <=     | 小于等于           | a <= b |

```python
#比较运算符
var7 = 10
var8 = 20
var9 = 10
print(var7 == var9)
print(var7 != var8)
print(var7 > var8)
print(var7 < var8)
print(var7 >= var9)
print(var7 <= var9)
```

## 4.逻辑运算符

```java
作用:连接多个判断条件
```

| 运算符 | 说明                                                         |
| ------ | ------------------------------------------------------------ |
| and    | 与，有假则假,如果and前面的条件为false,后面不看了(有短路效果) |
| or     | 或，有真则真,如果or前面的条件为true,后面的不看了(有短路效果) |
| not    | 非，取反                                                     |

```python
#逻辑运算符
var1 = 10
var2 = 20
var3 = 10

result01 = (var1 > var2) and (var1==var3)
print(result01)# False
result02 = (var1 > var2) or (var1==var3)
print(result02)# True
result03 = not (var1 > var2)
print(result03)# True
```

## 5.成员运算符

| 运算符 | 说明                                                        | 实例                     |
| ------ | ----------------------------------------------------------- | ------------------------ |
| in     | 判断在序列中是否有指定的值,如果有返回True,否则返回False     | a in ['a', 'b', 'c']     |
| not in | 判断在序列中是否没有指定的值,如果没有返回True,否则返回False | a not in ['a', 'b', 'c'] |

```python
"""
  成员运算符
"""
var12 = [1,2,3,4,5]
print(1 in var12)
print(6 not in var12)
```

## 6.身份运算符

| 运算符 | 说明                               | 实例                                                         |
| ------ | ---------------------------------- | ------------------------------------------------------------ |
| is     | 判断两个标识符是不是引用自相同对象 | a is b，类似id(a) == id(b)。如果引用的是同一个对象则返回True，否则返回False |
| not is | 判断两个标识符是不是引用自不同对象 | a is not b，类似id(a) != id(b)。如果引用的不是同一个对象则返回True，否则返回False |

```python
var13 = [1,2,3,4,5]
var14 = [1,2,3,4,5]
print(var13 is var14) #False
print(var13 is not var14)# True
```

## 7.三元运算符

```python
1.语法:
  结果1 if 判断条件 else 结果2
2.执行流程:
  先走判断条件,如果是True就走if前面的结果1,否则饿就走else后面的结果2
```

```python
var1 = 1
result01 = "及格" if var1>=60 else "不及格"
print(result01)
```
