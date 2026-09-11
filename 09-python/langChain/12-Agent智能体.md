---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_560bfcafab6c11f18874525400287e28
    ReservedCode1: 03/kiduprgnlCYO8xVjvs4jKnZ01tshm28RY2pNa3mTUg5TS6cehFpdIULwtzYsF+2Ds9cygQXXwyDPaqmFemokWIYYAKgB3QXZS2WcUXktgKPDXFekFSA39Hvwa/8MJ2Nb9jUVNsoBvWaHQ7Fqez++cByNsxrca2tRu9oe/92CZWLiC0i0PCJEzzj8=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_560bfcafab6c11f18874525400287e28
    ReservedCode2: 03/kiduprgnlCYO8xVjvs4jKnZ01tshm28RY2pNa3mTUg5TS6cehFpdIULwtzYsF+2Ds9cygQXXwyDPaqmFemokWIYYAKgB3QXZS2WcUXktgKPDXFekFSA39Hvwa/8MJ2Nb9jUVNsoBvWaHQ7Fqez++cByNsxrca2tRu9oe/92CZWLiC0i0PCJEzzj8=
---

---
title: "Agent智能体"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# Agent智能体

![](LangChain速通实战_附件/img/img_0174.png)

## Agent 运行逻辑总体概述

> ![](LangChain速通实战_附件/img/img_0175.png)
>

## LangChain、LangGraph、DeepAgent 到底差在哪？

> ![](LangChain速通实战_附件/img/img_0176.png)
>
### 1. LangChain 是你设计好每一步让它按顺序走；
### 2. LangGraph 是你画好流程图它按图索骥、还能回头重试；
### 3. DeepAgent 则是你说个目标，它自己拆任务、安排子 Agent、反思改进——你根本不用管中间过程。
### 总结

> ![](LangChain速通实战_附件/img/img_0177.png)
>
#### https://docs.langchain.com/oss/python/deepagents/overview

## Agent智能体
### Tool VS Agent
#### Langchain 中的 Tool 和 Agent 是两个不同层次的概念，各自承担不同的职责
### Tool
#### 一句话
##### Tool：工具 = 能力的封装
#### Tool是一个可调用的函数，它封装了一个具体的能力，<br>类似Java中的Util工具类
##### 调用搜索引擎
##### 查询数据库
##### 运行 Python 代码
##### 调用 API
#### 结论
##### Tool 本身没有决策能力，它只是被动地等待被调用。
### Agent
#### 一句话
##### Agent：决策者 = 如何使用这些能力
#### Agent 是一个决策引擎
##### 决定什么时候调用哪个 Tool
##### 根据上下文决定下一步做什么
##### 处理 Tool 返回的结果并决定是否需要继续调用其他 Tool
#### 结论
##### Agent 的核心是 推理 + 行动（Reason + Act），也就是 ReAct 模式

> ![](LangChain速通实战_附件/img/img_0178.png)
>

![](LangChain速通实战_附件/img/img_0179.png)

> ![](LangChain速通实战_附件/img/img_0180.png)
>
> ![](LangChain速通实战_附件/img/img_0181.png)
>
### 为什么有了 Tool 还需要 Agent

> ![](LangChain速通实战_附件/img/img_0182.png)
>
### Tool 与 Agent 关系

> ![](LangChain速通实战_附件/img/img_0183.png)
>
> Tool 就像“工具箱里的螺丝刀、锤子”
>
> <br>
>
> Agent就像“一个有判断力的工匠”，他知道什么时候用螺丝刀，什么时候用锤子，甚至知道先用螺丝刀再用锤子。
>

## 演变过程
### 两版本对比

> ![](LangChain速通实战_附件/img/img_0184.png)
>
### 第一个智能体组装

> ![](LangChain速通实战_附件/img/img_0185.png)
>
### Agent工作原理V1.0

> 最下面还有笔记
>
> ![](LangChain速通实战_附件/img/img_0186.png)
> ![](LangChain速通实战_附件/img/img_0187.png)
>

## 案例代码
### 工具+判断
#### AgentSmartSelectV1.0.py
### React【思考(Reasoning)+行动(Acting)】
#### 是什么

> 智能体 Agent中的 ReAct 框架
>
> ReAct 框架的本质，是用统一的自然语言格式，把「思考（Reasoning）」和「行动（Acting）」拉到台面上，
>
> 让我们既能让模型自己规划步骤、调用工具，又能清晰地观察和调试整个过程。
>
> <br>
>
> 从工程视角，它是实现可控、可解释、多步智能体的一个干净范式；
>
> 从研究视角，它提供了一扇窗，让我们能真正「看见」大模型在复杂任务中的决策轨迹。
>
#### Agent搭建流程

> <br>
>
> ![](LangChain速通实战_附件/img/img_0188.png)
>
#### AgentReact.py
### A2A2A
#### 见代码
##### Agent2AgentV3.py
*（内容由AI生成，仅供参考）*
