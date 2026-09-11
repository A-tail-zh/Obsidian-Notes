---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_5301810bab6c11f18f50525400aeaaa3
    ReservedCode1: ePyHJS3rqSd1bA87OTB2sfeJA/ZelvUFUWtbBKeUkk8WwUnkTMcI9TC/2cFZnle3r8fZe256lqmL2vn6mECgtfQ3cUKw3nRxY4TBT0X/HBqqIIrnodbIIOHFxlTQZqiVWic5VLXavlPozS5lTTcxyRRBGcqv/43L7323JIv3/6YtETQ2M2fJLQDvoDA=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_5301810bab6c11f18f50525400aeaaa3
    ReservedCode2: ePyHJS3rqSd1bA87OTB2sfeJA/ZelvUFUWtbBKeUkk8WwUnkTMcI9TC/2cFZnle3r8fZe256lqmL2vn6mECgtfQ3cUKw3nRxY4TBT0X/HBqqIIrnodbIIOHFxlTQZqiVWic5VLXavlPozS5lTTcxyRRBGcqv/43L7323JIv3/6YtETQ2M2fJLQDvoDA=
---

---
title: "LCEL链式调用"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# LCEL链式调用

![](LangChain速通实战_附件/img/img_0087.png)

## Runnable与LCEL
### Runnable
#### 是什么

> 什么是 Runnable？
>
> - 定位：LangChain 中的抽象基类（ABC）
>
> - 目标：为所有可执行组件提供统一的操作接口
>
> - 核心理念：一切可执行的对象都应该有统一的调用方式
>
> Runnable 是 LangChain 核心抽象接口(定义在 langchain_core.runnables)统一组件调用方式，支持 LCEL 组合，适配同步 / 异步、流式、批量等场景，是构建工作流的基础
>
> ![](LangChain速通实战_附件/img/img_0088.png)
>
##### 将多个组件按特定顺序组合起来以便完成复杂任务的一个工作流或管道（Pipeline）
#### 源代码

> from langchain_core.runnables import Runnable
>
> class Runnable(ABC, Generic[Input, Output]):
>
> ![](LangChain速通实战_附件/img/img_0089.png)
>
> <br>
>
> ABC：抽象基类 → 必须被继承，不能直接用
>
> Generic[Input, Output]：泛型 → 规定输入类型、输出类型
>
> 核心作用：统一所有 “可执行单元” 的调用方式
>
#### 一句话
##### Runnable = 一个 “能被运行” 的标准接口
##### 任何东西只要继承 Runnable，就必须实现 run () /invoke () 方法。
#### 为什么需要统一调用方式？
##### 没有统一

> 假设没有统一调用方式，每个组件调用方式不同，组合时需要手动适配：
>
> Ø 提示词渲染用 .format()
>
> Ø 模型调用用 .invoke()
>
> Ø 解析器解析用 .parse()
>
> Ø 工具调用用 .run()
>
> <br>
>
> 类似Java里面，定义个调用方法
>
> <br>
>
> invoke()
>
> call()
>
> transfer()
>
> doXXX()
>
> <br>
>
> 五花八门，各自为政......
>
##### 规范统一

> Runnable 统一调用方式：
>
> # 统一的调用方式，无论什么组件 都有相同的方法集
>
> prompt.invoke({"topic": "AI"})        # 提示模板
>
> model.invoke(prompt_value)            # 语言模型
>
> parser.invoke(ai_message)           # 输出解析器
>
> chain.invoke({"question": "你好"})     # 整个链
>
> 本质：接口统一让组件具备了"即插即用"的能力！
>
#### Runnable 接口

> Runnable 是 LangChain 中所有链的通用接口，用于描述“可以执行的数据流节点”。
>
> 用于构建所有链（Chain）组件。它代表“一个可以调用（运行）的流程单元”，无论是：
>
> 单个组件（如 prompt、model）
>
> 一个序列流程（如 prompt → model → parser）
>
> 并行、多路、多输入多输出的复合结构
>
> 只要实现了 Runnable 接口，它就可以像函数一样 .invoke()，或用管道符 | 组合。
>
> 你可以把它理解成：所有 “可执行任务” 的统一插座标准。
>
> 不管是函数、模型、工具、链、判断、循环……只要插得上这个插座，就能统一运行、统一组合。
>
> 在Runnable接口中定义了以下核心方法：
>
> invoke(input)：同步执行，处理单个输入，最常用的方法
>
> batch(inputs)：批量执行，处理多个输入，提升处理效率
>
> stream(input)：流式执行，逐步返回结果，经典的使用场景是大模型是一点点输出的，进行流式输出
>
> ainvoke(input)：异步执行，用于高并发场景
>
#### 能干嘛
##### 统一 AI 调用
###### 不管你是什么功能，调用方式永远一样：永远 invoke () 就行。
###### LLM → Runnable
###### Prompt → Runnable
###### Tool → Runnable
###### Chain → Runnable
##### 可以随意拼接链条
###### A 的输出 → 自动变成 B 的输入
- A | B | C | D
###### 像管道一样串起来！
- chain = prompt | llm | parser | tool
### LCEL
#### 是什么
##### LangChain 表达式语言<br>(LangChain Expression Language)

> 什么是 LCEL
>
> - 全称：LangChain Expression Language
>
> - 定位：专门用于组合 Runnable 组件的声明式语法
>
> - 核心操作符：管道符 |
>
> 核心思想：使用管道操作符 |  将多个Runnable对象，像拼积木一样组合起来。
>
> <br>
>
> # 典型的 LCEL 链式写法
>
> chain = prompt | model | output_parser
>
> <br>
>
> # Chain 本身也是 Runnable，可以通过标准方法invoke继续调用它
>
> result = chain.invoke({"topic": "编程"})
>
#### 一句话
##### 可组合性
##### 通过 LCEL（| 运算符、RunnableSequence、RunnableParallel 等）快速拼接多个 Runnable 为复杂工作流，支持条件分支、并行执行等

## Chain结构
### 我们称使用 LCEL 创建的 Runnable 为“链”，“链”本身就是 Runnable。
### Chain结构主要由三部分构成
#### 提示词模板+大模型+结果结构化解析器
### 管道运算符
#### LCEL 最具特色的语法符号。多个 Runnable 对象可以通过 | 串联起来，形成清晰的数据处理链
### 公式

![](LangChain速通实战_附件/img/img_0090.png)
#### 像管道一样串起来！
##### chain = prompt | llm | parser | tool

## 链式调用基础用法案例代码
### 小复习Python lambda（匿名函数）

> ![](LangChain速通实战_附件/img/img_0091.png)
>
#### MyLambdaDemo.py

> <br>
>
> #
>
> 以下的
>
> lambda
>
> 函数没有参数：<br>
>
> f =
>
> lambda
>
> :
>
> "Hello, world!"<br>
>
> print
>
> (f())
>
> #
>
> 输出
>
> : Hello, world!<br><br>
>
> print
>
> (
>
> "*"
>
> *
>
> 60
>
> )<br><br><br>
>
> #
>
> 使用
>
> lambda
>
> 创建匿名函数，设置一个函数参数
>
> a
>
> ，函数计算参数
>
> a
>
> 加
>
> 10
>
> ，并返回结果<br>
>
> x =
>
> lambda
>
> a : a +
>
> 10<br>
>
> print
>
> (x(
>
> 5
>
> ))<br><br>
>
> print
>
> (
>
> "*"
>
> *
>
> 60
>
> )<br><br>
>
> #
>
> 设置多个参数，参数使用逗号
>
> ,
>
> 隔开<br>
>
> x =
>
> lambda
>
> a, b : a * b<br>
>
> print
>
> (x(
>
> 5
>
> ,
>
> 6
>
> ))<br>
>
> print
>
> (
>
> "*"
>
> *
>
> 60
>
> )<br><br>
>
> # lambda
>
> 函数通常与内置函数如
>
> map()
>
> 、
>
> filter()
>
> 和
>
> reduce()
>
> 一起使用，以便在集合上执行操作<br>
>
> numbers = [
>
> 1
>
> ,
>
> 2
>
> ,
>
> 3
>
> ,
>
> 4
>
> ,
>
> 5
>
> ]<br>squared =
>
> list
>
> (
>
> map
>
> (
>
> lambda
>
> x: x**
>
> 2
>
> , numbers))<br>
>
> print
>
> (squared)
>
> #
>
> 输出
>
> : [1, 4, 9, 16, 25]
>
### 在 LangChain（langchain_core.runnables）中，以 RunnableXXX 命名的核心类，目前官方稳定版约 15 种

> 从 langchain_core.runnables 导出的 RunnableXXX 完整列表
>
> Runnable（基接口）
>
> RunnableSerializable（可序列化基类）
>
> <br>
>
> RunnableSequence
>
> RunnableParallel / RunnableMap
>
> RunnableLambda
>
> RunnablePassthrough
>
> RunnableBranch
>
> RunnableAssign
>
> RunnablePick
>
> RunnableEach
>
> RunnableBinding
>
> RunnableWithMessageHistory
>
> RunnableWithFallbacks
>
> RunnableRetry
>
> RunnableGenerator
>
> RouterRunnable
>
#### 一句话总结
##### 基础：RunnableSerializable（父类）
##### 流程：Sequence（顺序）、Parallel（并行）、Branch（分支）
##### 函数：RunnableLambda
### RunnableSequence-顺序链

> ![](LangChain速通实战_附件/img/img_0092.png)
>
#### LCEL_RunnableSequenceDemo.py
#### chain = a | b | c
##### 实际返回的就是 RunnableSequence 对象
##### 顺序执行：A 输出 → B 输入 → B 输出 → C 输入
#### 用 | 创建 RunnableSequence（最常用）
##### MyRunnableSequenceDemo.py

> from langchain_core.runnables import RunnableLambda<br><br># 两个简单函数（都是 RunnableSerializable）<br>step1 = RunnableLambda(lambda x: x.upper())<br>step2 = RunnableLambda(lambda x: x + "!!!")<br><br># 用 | 串联 → 自动生成 RunnableSequence<br>chain = step1 | step2<br><br># 执行<br>print(chain.invoke("hello"))<br># 输出：HELLO!!!<br><br># 查看类型<br>print(type(chain))<br># <class 'langchain_core.runnables.base.RunnableSequence'>
>
### RunnableBranch-分支链

> RunnableBranch 使用条件分支判断 (条件，Runnable) 对列表和默认分支进行初始化。就是if-elif-else
>
> 对输入进行操作时，
>
> 选择第一个计算结果为 True 的条件，并在输入上运行相应的 Runnable。
>
> 如果没有条件为 True，则在输入上运行默认分支。
>
#### LCEL_RunnableBranchDemo.py
### RunnableParallel-并行链

> 在 Langchain 中，创建并行链（Parallel Chains），是指同时运行多个子链（Chain），
>
> 并在它们都完成后汇总结果。
>
> <br>
>
> <br>
>
> 这在以下场景中非常有用：
>
> 同时问多个问题并聚合结果
>
> 多个 model 同时工作取最优答案
>
> 多路径推理、多模态处理（如图片+文字）
>
#### LCEL_RunnableParallelDemo.py
#### LangGraph提前预告
### RunnableLambda-函数链

> 函数转可执行链，
>
> 将普通Python函数融入Runnable流程
>
> RunnableLambda 是 LangChain 的一个包装器，它可以把一个普通的 Python 函数（lambda 或 def） 转换为一个 可执行的链（Runnable）。
>
> <br>
>
> 然后我们就可以像对待模型、Prompt、Parser 一样，把它与其他组件用 | 运算符连接
>
#### LCEL_RunnableLambdaDemo.py
*（内容由AI生成，仅供参考）*
