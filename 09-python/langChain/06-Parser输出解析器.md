---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_520531b3ab6c11f18039525400461939
    ReservedCode1: dzbkMXQLcYeST4kbnHHCVCv61UCVgPNEIdDrwTVqyJh1anap1d7RAFPgpaw4+CSmwwOlkZdwlpAIOvdIX4hvHhmTV0p2p6kwoShGMY2fD5W9pDqZB8SWGc8syZH3pBSiszJ/wzugcndliJXY8lcmSDm3ieWGtwn0iQvRWChy6arVQnVe+3im1Yt4D3Q=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_520531b3ab6c11f18039525400461939
    ReservedCode2: dzbkMXQLcYeST4kbnHHCVCv61UCVgPNEIdDrwTVqyJh1anap1d7RAFPgpaw4+CSmwwOlkZdwlpAIOvdIX4hvHhmTV0p2p6kwoShGMY2fD5W9pDqZB8SWGc8syZH3pBSiszJ/wzugcndliJXY8lcmSDm3ieWGtwn0iQvRWChy6arVQnVe+3im1Yt4D3Q=
---

---
title: "Parser输出解析器"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# Parser输出解析器

![](LangChain速通实战_附件/img/img_0083.png)

## 官网
### https://reference.langchain.com/python/langchain_core/output_parsers/
### https://docs.langchain.com/oss/python/langchain/models#structured-output

> ![](LangChain速通实战_附件/img/img_0084.png)
>

## 为什么需要输出解析器

> 语言模型返回的内容通常都是字符串的格式（文本格式），但在实际AI应用开发过程中，
>
> 往往希望大模型可以返回更直观、更格式化的内容，以确保应用能够顺利进行后续的逻辑处理。
>
> 此时，LangChain提供的输出解析器就派上用场了。
>
> 输出解析器（Output Parser）负责获取 model 的输出并将其转换为更合适的格式。
>
> 这在应用开发中极其重要。
>
> ![](LangChain速通实战_附件/img/img_0085.png)
>

## 什么是输出解析器

> 输出解析器是LangChain框架中的重要组件，它的作用是
>
> 将大语言模型的原始输出内容解析为如JSON、XML、YAML等结构化数据。
>
> 在LangChain中，输出解析器位于模型和最终数据输出之间，作为数据处理的中间层。通过输出解析器，可以实现如下目的：
>
> 指定格式输出：将模型的文本输出转换指定格式
>
> 数据校验：确保输出内容符合预期的格式和类型
>
> 错误处理：当解析失败时，进行错误修复和重试
>
> 输出格式提示词：生成对应格式要求的提示词，如要生成JSON的具体描述，可以通过提示词传递给大模型，达到返回特定格式数据的目的
>

## 输出解析器分类

> ![](LangChain速通实战_附件/img/img_0086.png)
>

## 输出解析器两大方法
### parse
#### 将大模型输出的内容，格式化成指定的格式返回
#### JsonOutputParserDemo.py
### get_format_instructions()
#### 它会返回一段清晰的格式说明字符串，告诉 model 希望输出成什么格式（比如 JSON，或者特定格式）
#### JsonOutputParser_GetFormatInstructions.py

## 常用输出解析器用法
### 字符串解析器StrOutputParser
#### 是LangChain中最简单的输出解析器，它可以简单地将任何输入转换为字符串。从结果中提取content字段转换为字符串输出。
#### 案例代码StrOutputParserDemo.py

> """<br>字符串解析器StrOutputParser<br>它是LangChain中最简单的输出解析器，它可以简单地将任何输入转换为字符串。<br>从结果中提取content字段转换为字符串输出。<br>"""<br>from langchain_core.output_parsers import StrOutputParser<br>from langchain_core.prompts import ChatPromptTemplate<br>import os<br>from langchain.chat_models import init_chat_model<br>from loguru import logger<br><br># 创建聊天提示模板，包含系统角色设定和用户问题输入<br>chat_prompt = ChatPromptTemplate.from_messages(<br>    [<br>        ("system", "你是一个{role}，请简短回答我提出的问题"),<br>        ("human", "请回答:{question}")<br>    ]<br>)<br><br># 使用指定的角色和问题生成具体的提示内容<br>prompt = chat_prompt.invoke({"role": "AI助手", "question": "什么是LangChain，简洁回答100字以内"})<br>logger.info(prompt)<br><br># 初始化聊天模型<br>model = init_chat_model(<br>    model="qwen-plus",<br>    model_provider="openai",<br>    api_key=os.getenv("aliQwen-api"),<br>    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"<br>)<br><br># 调用模型获取回答结果<br>result = model.invoke(prompt)<br>logger.info(f"模型原始输出:\n{result}")<br># 创建字符串输出解析器，用于解析模型返回的结果<br>parser = StrOutputParser ()<br><br># 打印解析后的结构化结果<br>response = parser.invoke(result)<br>logger.info(f"解析后的结构化结果:\n{response}")<br>logger.info("\n")<br># 打印类型<br>logger.info(f"结果类型: {type(response)}")
>
### Json解析器JsonOutputParser
#### 即JSON输出解析器，是一种用于将大模型的自由文本输出转换为结构化JSON数据的工具
#### 实现方式
##### 用户自己通过提示词指明返回Json格式
##### 借助JsonOutputParser的get_format_instructions() ，生成格式说明指导模型输出JSON 结构
#### 案例代码
##### 指定提示词指明返回 json 格式
###### JsonOutputParserDemo.py
##### 借助JsonOutputParser的get_format_instructions()
###### JsonOutputParser_GetFormatInstructions.py
### TypedDict
#### Python3.8+标准库- TypedDict（必学，Python原⽣）

> TypedDict 是 Python 3.8+ 引入的类型注解工具
>
> 一句话：它是给人看、给工具提示的类型规范仅静态检查，不是运行时的数据验证器。
>
> 作用：
>
> TypedDict = 字典的类型注解，定义键名 + 值类型
>
> 只做静态检查，不做运行时校验（不会拦着你赋错类型的值），除非上类型检查工具（mypy）
>
> Annotated 只是注释，不影响校验
>
> 最终生成的对象就是普通字典
>
> 与 Annotated 的关系
>
> Annotated 只是给类型加备注 / 元数据
>
> 对 TypedDict 没有任何校验作用
>
> 同样不会限制非法值
>
#### 案例代码
##### With_structured_output.py
*（内容由AI生成，仅供参考）*
