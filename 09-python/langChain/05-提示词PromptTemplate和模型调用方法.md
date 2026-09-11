---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_510a73caab6c11f1b128525400f8a581
    ReservedCode1: Vl/HhxV5M8th3AqhKOyORraH54Vf1T2NQK16H19KDK5vZ1rpLimrZpkrw0xJiJlPuSZUHD621sKD6zm7IW4FSwXUNkbT9I43DItALV/bJ9pxBh78LPZjCX9Gk7j+mb7np/YC8Tk/RlVJEuvrVmK1/7UNoYkHEOtIpaj1ROudW/5E2rLF9xyf2hLE82o=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_510a73caab6c11f1b128525400f8a581
    ReservedCode2: Vl/HhxV5M8th3AqhKOyORraH54Vf1T2NQK16H19KDK5vZ1rpLimrZpkrw0xJiJlPuSZUHD621sKD6zm7IW4FSwXUNkbT9I43DItALV/bJ9pxBh78LPZjCX9Gk7j+mb7np/YC8Tk/RlVJEuvrVmK1/7UNoYkHEOtIpaj1ROudW/5E2rLF9xyf2hLE82o=
---

---
title: "提示词PromptTemplate和模型调用方法"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# 提示词PromptTemplate和模型调用方法

![](LangChain速通实战_附件/img/img_0061.png)

## DeepSeek提示词样例
### https://api-docs.deepseek.com/zh-cn/prompt-library/

> ![](LangChain速通实战_附件/img/img_0062.png)
>

## Prompt
### 官网

> ![](LangChain速通实战_附件/img/img_0063.png)
>
#### https://reference.langchain.com/python/langchain_core/prompts/
#### https://docs.langchain.com/langsmith/prompt-engineering-concepts
### 先从最简单的API调用说起

> ![](LangChain速通实战_附件/img/img_0064.png)
>
> 可以近似的理解<br>
>
> Prompt > Message > String Question
>
### Prompt演化历程
#### 简单纯字符串提问问题
##### 最初的Prompt只是简单的文本字符串。
#### 占位符(Prompt Template)
##### 引入占位符(如{it})以动态插入内容。
#### 多角色消息
##### 将消息分为不同角色（如用户、助手、系统等），设置功能边界，增强交互的复杂性和上下文感知能力
##### langchain4j

> ![](LangChain速通实战_附件/img/img_0065.png)
>
##### springAI

> ![](LangChain速通实战_附件/img/img_0066.png)
>
##### langchain

> ![](LangChain速通实战_附件/img/img_0067.png)
>
##### 上述也称为
###### Prompt 中的四大角色（Role）
### LangChain有一些内置的消息类型
#### SpringAI
##### 总体概述

> ![](LangChain速通实战_附件/img/img_0068.png)
>
###### 源码说明

> ![](LangChain速通实战_附件/img/img_0069.png)
>

![](LangChain速通实战_附件/img/img_0070.png)
###### 设定AI行为边界/角色/定位。指导AI的行为和响应方式，设置AI如何解释和回复输入的

![](LangChain速通实战_附件/img/img_0071.png)
###### 用户原始提问输入。代表用户的输入他们向AI提出的问题、命令或陈述。

![](LangChain速通实战_附件/img/img_0072.png)
###### AI返回的响应信息，定义为”助手角色”消息。用它可以确保上下文能够连贯的交互。
###### 记忆对话，积累回答

> ![](LangChain速通实战_附件/img/img_0073.png)
>

![](LangChain速通实战_附件/img/img_0074.png)
###### 桥接外部服务，可以进行函数调用如，支付/数据查询等操作，类似调用第3方util工具类，后面章节详细介绍
##### 小总结

> ![](LangChain速通实战_附件/img/img_0075.png)
>
#### LangChain
##### 官网
###### https://docs.langchain.com/oss/python/langchain/messages
##### SystemMessage
###### 系统消息，type为"system"，告诉大模型当前的背景是什么，应该如何做，并不是所有模型提供商都支持这个消息类型
###### 补充说明

> ![](LangChain速通实战_附件/img/img_0076.png)
>
##### HumanMessage
###### 人类消息，type为"user"，表示来自用户输入。
##### AIMessage
###### 表示模型输出的内容类型，type为"ai"，这可以是文本，也可以是调用工具的请求。
##### ToolMessage(v1.0)/FunctionMessage(v0.3)
###### 工具消息，type为"tool"，用于函数调用结果的消息类型
##### 小总结

> ![](LangChain速通实战_附件/img/img_0077.png)
>
###### ImportPromptEnv.py
#### 两版本对比0.3 VS 1.0

> ![](LangChain速通实战_附件/img/img_0078.png)
>

## python同步异步基本功-前置知识概要
### 同步 VS 异步
#### 同步（傻等）
##### 任务 1 发请求 → 阻塞等待接口返回（CPU 闲置）→ 任务 1 结束才执行任务 2
#### 异步（await 切换）
##### 任务 1 发起请求 → await 挂起，切去执行任务 2；
##### 任务 2 发起请求 → await 挂起；
##### 任意接口先返回，就优先执行对应协程剩余代码。
### async /await/ 协程 / 事件循环
#### 多线程 vs 协程
##### 基础定义
###### 多线程

> 多线程
>
> 由操作系统内核管理的并发单元，一个进程可以开启多条线程，线程间切换由 OS 调度。
>
> CPython 受 GIL 全局解释器锁限制：同一时刻一个进程内只有一条线程执行 Python 字节码。
>
###### 协程（async/await）

> 协程（async/await）
>
> 用户态、单线程内的逻辑任务，由 Python 事件循环自行调度，切换不经过操作系统，完全在代码层控制。
>
##### 通俗理解运行逻辑
###### 多线程（抢占式）

> 操作系统随时打断任意线程，切去运行另一个线程。
>
> 两段代码同时读写同一个变量，中途被打断 → 数据错乱，必须加锁保护。
>
> 哪怕只是网络等待，线程切换也要消耗系统资源。
>
- 抢占式，OS 强制切换，不可控；
###### 协程（协作式）

> 代码自己决定什么时候让出 CPU，只有写了 await 的地方才会切换。
>
> 一段逻辑没执行完前，绝不会被打断，共享数据不用锁。
>
> 等待网络 IO 时，线程完全空闲，事件循环自动跑其他协程，不浪费算力。
>
- 协作式，主动 await 交出执行权，可控。
##### 一句话总结
###### 线程是操作系统管理的 “轻量级进程”，抢占式切换，开销大、有线程安全问题；
###### 协程是单线程内由代码调度的逻辑任务，仅 await 处切换，开销极低、无需加锁，IO 高并发首选；
#### async def：定义协程函数

> # 普通同步函数
>
> def sync_func():
>
> pass
>
> # 协程函数（异步）
>
> async def async_func():
>
> pass
>
#### await：挂起当前协程，让出 CPU
##### await 只能写在 async def 内部
###### 作用
- 遇到 IO 耗时操作（网络请求、接口调用、文件读写、数据库）时，暂停当前协程；
- 把 CPU 控制权交还给事件循环；
- 等 IO 操作完成后，事件循环再切回这个协程，从暂停处继续执行。
##### 示例

> async def query_qwen():
>
> # 网络请求是耗时IO，await 挂起，不占用CPU等待
>
> resp = await model.ainvoke("你好")
>
> print(resp.content)
>
#### 事件循环 EventLoop：协程的调度器
##### 相当于异步程序的 “总指挥”：
###### 保存所有待执行协程；
###### 某个协程遇到 await IO 阻塞，立刻切走；
###### IO 完成收到响应，再把协程放回就绪队列执行；
###### 自动来回切换多个协程，单线程内并发。
##### asyncio 库内置了 EventLoop 事件循环
###### 执行过程
- asyncio 库提供 run() 工具；
- run() 内部实例化一个 EventLoop；
- EventLoop 作为调度器执行你的协程；
- 执行结束后关闭 EventLoop。
###### 一句话总结
- 它是 Python 内置标准异步 IO 库，是实现 async / await 协程并发的事件循环调度器。
##### asyncio -最常用基础 API
###### ① asyncio.run()

> import asyncio
>
> async def chat():
>
> print("请求大模型接口")
>
> await asyncio.sleep(2)
>
> print("拿到回复")
>
> if __name__ == "__main__":
>
> # 启动事件循环，执行协程
>
> asyncio.run(chat())
>
###### ② asyncio.create_task()
- 并发多个协程，把协程丢进事件循环后台调度，不用等一个结束再跑下一个：
###### ③ asyncio.gather()
- 批量接收一堆协程，统一等待所有任务完成，收集全部返回结果：
###### ④ asyncio.sleep (秒数)
- 异步休眠，模拟网络 IO 等待，不会阻塞线程；对比 time.sleep() 是同步阻塞，会卡死整个线程。
##### asyncio 工作流程（极简）
###### async def 定义协程函数；
###### asyncio.run() 开启事件循环；
###### 执行协程，遇到 await 暂停当前任务，让出线程；
###### 事件循环调度其他就绪协程执行；
###### IO 操作完成，切回原协程继续执行剩余代码；
###### 所有协程执行完毕，关闭事件循环，程序退出。
### 整体运行逻辑一句话总结
#### 单线程里由事件循环调度一堆协程；遇到网络 / IO 耗时操作时用 await 主动让出 CPU，线程不用阻塞等待，同一线程高效穿插执行多个任务，大幅提升 IO 密集场景效率。
### 代码案例见
#### python同步异步基本功模块

## 模型调用方法
### 案例代码见随堂讲解

> ![](LangChain速通实战_附件/img/img_0079.png)
>
### 普通调用
#### invoke:
##### 普通调用，处理单条输入，等待LLM完全推理完成后再返回调用结果
##### LLM_Invoke.py
#### ainvoke
##### LangChain 提供 ainvoke() 异步调用接口，用于在 异步环境（async/await） 中高效并行地执行模型推理。它的核心作用是：让你同时调用多个模型请求而不阻塞主线程 ------特别适合大批量请求或 Web 服务场景（如 FastAPI）
##### LLM_aInvoke.py
### 流式调用
#### stream:
##### 流式响应，是一种逐步返回大模型生成结果的技术，生成一点返回一点，允许服务器将响应内容分批次实时传输给客户端，而不是等待全部内容生成完毕后再一次性返回
##### LLM_Stream.py
#### astream
##### 异步流式响应
##### LLM_aStream.py
### 批处理
#### batch:
##### 处理批量输入，一次性向模型提交多个输入并并行处理，从而显著提升吞吐量
##### LLM_Batch.py
#### abatch:
##### 异步处理批量输入
##### LLM_aBatch.py
### 小总结

> ![](LangChain速通实战_附件/img/img_0080.png)
>

## PromptTemplate提示词模板
### 占位符讲解

> <br><br>
>
> def
>
> hello
>
> (
>
> name
>
> :
>
> str
>
> ) ->
>
> None
>
> :<br>
>
> print
>
> (
>
> f"
>
> 你好：
>
> {
>
> name
>
> }
>
> "
>
> )<br><br><br>
>
> if
>
> __name__ ==
>
> '__main__'
>
> :<br>    hello(
>
> "li4"
>
> )
>
### 是什么

> 在与大语言模型交互时，通常不会直接将用户的原始输入直接传递给大模型，而是会先进行一系列包装、组织和格式化操作。
>
> <br>
>
> 这样做的目的是：更清晰地表达用户意图，更好地利用模型能力，这套结构化的提示词构建方式，就是 LangChain 中的 提示词模板（PromptTemplate）。
>
> 在应用开发中，一个关键的考量是提示词不能是一成不变的。其原因在于，应用开发需要适应多变的用户需求和场景。固定的提示词限制了模型的灵活性和适用范围。所以，prompt template 是一个模板化的字符串，可以用来生成特定的提示（prompts）。
>
> 你可以将变量插入到模板中，从而创建出不同的提示。这对于重复生成相似格式的提示非常有用
>
### 提示词模板分类
#### PromptTemplate（字符串提示模板）：文本生成模型提示词模板，用字符串拼接变量生成提示词
#### ChatPromptTemplate（聊天提示模板）：聊天模型提示词模板，适用于如 gpt-3.5-turbo、gpt-4 等聊天模型
##### 消息模板包括
###### ChatMessagePromptTemplate
###### SystemMessagePromptTemplate
###### HumanMessagePromptTemplate
###### AIMessagePromptTemplate
### 常用模板和核心方法
#### PromptTemplate文本提示词模板
##### 是什么

> PromptTemplate 针对文本生成模型的提示词模板，也是LangChain提供的最基础的模板，通过格式化字符串生成提示词，在执行invoke时将变量格式化到提示词模板中
>
##### 创建提示词PromptTemplate
###### 使用构造方法
- PromptTemplate_Constructor.py
###### 使用 from_template方法
- PromptTemplate_FromTemplate.py
#### ChatPromptTemplate对话提示词模板
##### 是什么

> ChatPromptTemplate 是 LangChain 中专门用于**结构化聊天对话提示**的核心组件，它比普通 `PromptTemplate` 更适合处理多角色、多轮次的对话场景。为与现代聊天模型的交互提供了一种上下文丰富和会话友好的方式
>
> ![](LangChain速通实战_附件/img/img_0081.png)
>
##### 创建提示词ChatPromptTemplate
###### 两版本对比

> ![](LangChain速通实战_附件/img/img_0082.png)
>
###### 使用构造方法
- ChatPromptTemplate_Constructor.py
###### 调用from_messages(常用)
- ChatPromptTemplate_FormatMessages.py
### 外部加载Prompt
#### 可以将 prompt 保存为 JSON 或者 YAML 等格式的文件，通过读取指定路径的格式化文件，获取相应的 prompt。这样方便对 prompt 进行管理和维护
#### PromptLoadByJson.py
#### PromptLoadByYaml.py
*（内容由AI生成，仅供参考）*
