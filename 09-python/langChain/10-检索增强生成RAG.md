---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_55042695ab6c11f18f50525400aeaaa3
    ReservedCode1: HMQxI8FhpRzUYv803YUOw7BE/uPy3o2BQo7UQsOLWjtckjF2g/iF1a6oekbgXFwvCdYlCxHZr/ZZ3jZ1zb3bdrYMzQrSv7p41Kw4oHOLNjmE59V4huaggkAfGhcmD6jTk7xr3xdocdVL6lwlL29o1aioklXV60uOeiLgMObHR/Q7+Ygb7P5qBDy69QU=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_55042695ab6c11f18f50525400aeaaa3
    ReservedCode2: HMQxI8FhpRzUYv803YUOw7BE/uPy3o2BQo7UQsOLWjtckjF2g/iF1a6oekbgXFwvCdYlCxHZr/ZZ3jZ1zb3bdrYMzQrSv7p41Kw4oHOLNjmE59V4huaggkAfGhcmD6jTk7xr3xdocdVL6lwlL29o1aioklXV60uOeiLgMObHR/Q7+Ygb7P5qBDy69QU=
---

---
title: "检索增强生成RAG"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# 检索增强生成RAG

![](LangChain速通实战_附件/img/img_0135.png)

## RAG (Retrieval-Augmented Generation)<br>检索增强生成

## 是什么
### 官网
#### https://docs.langchain.com/oss/python/integrations/retrievers
#### RAG (Retrieval-Augmented Generation)
##### RAG

> ![](LangChain速通实战_附件/img/img_0136.png)
>
> LLM 的知识仅限于它所接受的训练数据。如果你想让一个 LLM 了解特定领域的知识或专有数据，你可以
>
##### What is RAG

> ![](LangChain速通实战_附件/img/img_0137.png)
>
> ![](LangChain速通实战_附件/img/img_0138.png)
>
> <br>
>
> 幻觉？？？
>
###### 幻觉
- 已读乱回
- 已读不回
- 似是而非
### 核心设计理念
#### RAG技术就像给AI大模型装上了「实时百科大脑」，为了让大模型获取足够的上下文，以便获得更加广泛的信息源，通过先查资料后回答的机制，让AI摆脱传统模型的”知识遗忘和幻觉回复”困境
### 一句话
#### 类似考试时有不懂的，给你准备了小抄。

## 能干嘛
### 通过引入外部知识源来增强LLM的输出能力，传统的LLM通常基于其训练数据生成响应，但这些数据可能过时或不够全面。RAG允许模型在生成答案之前，从特定的知识库中检索相关信息，从而提供更准确和上下文相关的回答

## 怎么玩

![](LangChain速通实战_附件/img/img_0139.png)
### RAG 流程分为两个不同的阶段：索引和检索
#### Index

> ![](LangChain速通实战_附件/img/img_0140.png)
>
> ![](LangChain速通实战_附件/img/img_0141.png)
>
#### Retrieval

> ![](LangChain速通实战_附件/img/img_0142.png)
>

## RAG文本处理核心知识
### LangChain组件

> LangChain 框架提供了丰富的组件帮助我们搭建 RAG 应用，核心组件的介绍：
>
> ![](LangChain速通实战_附件/img/img_0143.png)
>
### RAG标准流程
#### 在RAG准备阶段，LangChain通过文档加载器对各种格式的文档进行加载，转换为LangChain中的文档对象
#### 对文档对象进行分割，根据分割规则，分割成文档片段
#### 将文档片段通过文本嵌入模型组件，转换为向量，通过向量数据库组件，保存到向量数据库
#### 在RAG的使用阶段，用户首先提出问题，使用文本嵌入模型组件，将提问文本转换为向量数据，通过向量数据库检索器组件，进行相似性检索，返回关联的文本片段
#### 将相关的文档片段内容渲染到提示词模板中，作为提问问题的上下文传递给大模型，在上下文里做“阅读-理解-整合-生成”，最后把整理好的答案返回给用户
#### 总结
##### RAG的核心卖点正是让生成模型利用检索到的外部知识再做一次深加工，从而给出连贯、准确且带引用的回答

> ![](LangChain速通实战_附件/img/img_0144.png)
>
### 文档加载器
#### https://docs.langchain.com/oss/python/integrations/document_loaders
#### 用于将各种格式的文档转换为Document对象
#### 常用的LangChain文档加载器

> ![](LangChain速通实战_附件/img/img_0145.png)
>
#### Document loaders Interface

> 每一个文档加载器都有自己特定的参数和方法，但它们有一个统一的load()方法来完成文档的加载，
>
> load()方法会返回一个Document类的对象列表，因为这些文档加载器都继承自BaseLoader基类
>
> ![](LangChain速通实战_附件/img/img_0146.png)
>
##### 代码继承关系

> ![](LangChain速通实战_附件/img/img_0147.png)
>
> ![](LangChain速通实战_附件/img/img_0148.png)
>
#### Document文档类

> 文档加载器无论从什么来源进行文档加载，最终都是为了将文档信息解析为Document对象，
>
> Document类中，主要包含两个重要属性：
>
> page_content：表示文档的内容，类型是字符串
>
> metadata ：与文档本身无关的元数据信息。可以保存文档 ID、文件名等任意信息，类型是字典
>
> <br>
>
> [Document(metadata={'source': 'assets/sample.txt'}, page_content='LangChain 是一个用于构建基于大语言模型（LLM）应用的开发框架，旨在帮助开发者更高效地集成、管理和增强大语言模型的能力，构建端到端的应用程序。它提供了一套模块化工具和接口，支持从简单的文本生成到复杂的多步骤推理任务。')]
>
#### 文档加载器-代码案例

![](LangChain速通实战_附件/img/img_0149.png)

![](LangChain速通实战_附件/img/img_0150.png)
### 文本分割器
#### https://docs.langchain.com/oss/python/integrations/splitters
#### 为什么分割
##### 文档太大，一口吞不下
##### 文档太大，Token太费钱+有限制
#### LangChain提供了多种文本分割器，常用切分策略

> ![](LangChain速通实战_附件/img/img_0151.png)
>
> 大部分文本分割器都继承自TextSplitter基类，该基类定义了分割文本的核心方法：
>
> <br>
>
> split_text()：将文本字符串分割成字符串列表
>
> split_documents()：将Document对象列表分割成更小文本片段的Document对象列表
>
> create_documents()：通过字符串列表创建Document对象
>
#### RecursiveCharacterTextSplitter(递归字符文本切分器)
##### 构造函数几个核心参数

> ![](LangChain速通实战_附件/img/img_0152.png)
>
##### 分割文本-案例代码
###### 使用split_text()方法进行文本分割
###### RecursiveTextSplitter.py
##### 分割文档对象-案例代码
###### RecursiveCharacterTextSplitter不仅可以分割纯文本，还可以直接分割Document对象
###### pip install python-magic-bin
###### RecursiveDocumentSplitter.py

## 案例代码
### 读取文档存入redis
#### RedisVectorStore.py
### 查找向量数据库redis做相似比较分数
#### RedisVectorStore_SimilaritySearch.py
### 需求说明
#### 某系统涉及后续自动化维护，需要根据响应码让大模型启动自迭代/自维护模式
#### 《alibaba-java.docx》
#### 需求
##### AI智能运维助手，通过提供的错误编码，给出异常解释辅助运维人员更好的定位问题和维护系统
##### LangChain+阿里百炼嵌入模型text-embedding-v3+向量数据库RedisStack+DeepSeek来实现RAG功能。
#### 案例代码
##### before
###### # 没有使用RAG，直接查询大模型，出现歧义
##### after
###### AIOM_Assistant.py
*（内容由AI生成，仅供参考）*
