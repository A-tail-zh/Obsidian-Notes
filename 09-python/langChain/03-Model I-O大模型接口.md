---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_4f2f1412ab6c11f1b128525400f8a581
    ReservedCode1: 9ITOgJbiAiHKDdcwjDnGeZ5TqZ7J5CemUcs/qKdhZ01ZnwyY6KldjPUt1bl/8Hi1kJ+4y9T3aEaiAlJhVJWJfR3xegbXtokwJoVxGVI2G+WOJp/2jMs8bzRYjiLEgU1RGgxyF8V9ezsFrkxD1OTL7rVX/7DxjUp3Y76zvwjx2gN/JW2fs8YO8eqKZXo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_4f2f1412ab6c11f1b128525400f8a581
    ReservedCode2: 9ITOgJbiAiHKDdcwjDnGeZ5TqZ7J5CemUcs/qKdhZ01ZnwyY6KldjPUt1bl/8Hi1kJ+4y9T3aEaiAlJhVJWJfR3xegbXtokwJoVxGVI2G+WOJp/2jMs8bzRYjiLEgU1RGgxyF8V9ezsFrkxD1OTL7rVX/7DxjUp3Y76zvwjx2gN/JW2fs8YO8eqKZXo=
---

---
title: "Model I/O大模型接口"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# Model I/O大模型接口

![](LangChain速通实战_附件/img/img_0033.png)

## 官网
### https://docs.langchain.com/oss/python/langchain/models
### https://docs.langchain.com/oss/python/integrations/chat

## 是什么
### LangChain 的 Model I/O 模块是与大模型进行交互的核心组件<br>Model I/O：标准化各个大模型的输入和输出，包含输入模版，模型本身和格式化输出。

> <br>
>
> <br>
>
> ![](LangChain速通实战_附件/img/img_0034.png)
>

## I/O三件套
### 输入提示(Format)
#### 即指代Prompts Template提示词模板，通过模板管理大模型的输入。<br>将原始数据格式化成模型可以处理的形式，插入到一个模板问题中，然后送入模型进行处理
### 调用模型(Predict)
#### 即指代Models，使用通用接口调用不同的大语言模型。接受被送进来的问题，然后基于这个问题进行预测或生成回答。
### 输出解析(Parse)
#### 即指代Output Parser 部分，用来从模型的推理中提取信息，并按照预先设定好的模版来规范化输出。比如，格式化成一个结构化的JSON对象
### 一句话
#### 简单来说，就是输入、处理、输出这三个步骤。

## Model I/O之调用模型
### 一个 AI 应用的核心就是它所依赖的大语言模型，LangChain作为一个“工具”，不提供任何 LLMs，而是依赖于第三方集成各种大模型。比如：将 OpenAI、Anthropic、Hugging Face 、LlaMA、阿里Qwen、ChatGLM等平台的模型无缝接入到你的应用
### LangChain 模型接口可参考官方文档
#### https://reference.langchain.com/python/langchain_core/language_models/

## Model I/O之分类
### LangChain中将大语言模型分为以下几种，我们主要使用的是聊天对话模型

> ![](LangChain速通实战_附件/img/img_0035.png)
>

## Model I/O之模型参数
### 官网
#### https://docs.langchain.com/oss/python/langchain/models#parameters
### 在构建聊天模型时init_chat_model，有一些标准化参数

> ![](LangChain速通实战_附件/img/img_0036.png)
>
> 以上的标准参数，也只是适用于部分的大语言模型，有些参数在特定模型中可能是无效的，这些标准化参数仅对 LangChain 官方提供集成包的模型（如 langchain-openai、langchain-anthropic）生效，在langchain-community包中的第三方模型，则不需要遵守这些标准化参数的规则。
>
> ![](LangChain速通实战_附件/img/img_0037.png)
>
#### 举个栗子

> ![](LangChain速通实战_附件/img/img_0038.png)
>
### 案例ModelIO_Params.py

> """<br>模型参数演示<br>"""<br>import os<br>from langchain.chat_models import init_chat_model<br><br>model = init_chat_model(<br>    model="deepseek-v4-flash",<br>    api_key=os.getenv("deepseek-api"),<br>    base_url="https://api.deepseek.com",<br>    temperature=0.1)<br><br># 3.调用模型<br>for x in range(3):<br>    print(model.invoke("写一句关于春天的词,14字以内").content)
>
#### 越小越稳定

> ![](LangChain速通实战_附件/img/img_0039.png)
>
#### 越大越发散

> ![](LangChain速通实战_附件/img/img_0040.png)
>

## Model I/O之模型返回（元数据）
### Message组件
#### 调用模型后返回了一条AI消息:  AIMessage

> ![](LangChain速通实战_附件/img/img_0041.png)
>
#### 所有消息都有 type 、 content 、 response_metadata 等属性

> ![](LangChain速通实战_附件/img/img_0042.png)
>

## 接入大模型
### 大纲
#### https://docs.langchain.com/oss/python/integrations/providers/overview#popular-providers
### 接入OPENAI
#### 官网

> ![](LangChain速通实战_附件/img/img_0043.png)
>
##### https://docs.langchain.com/oss/python/integrations/providers/openai#model-interfaces
##### 说明
#### openai.OpenAI 和 langchain_openai.ChatOpenAI<br>的区别及选型建议
##### 核心结论先明确

> 两者定位、功能场景差异显著，无绝对优劣，需根据业务需求选择 ——
>
> 本质区别：
>
> openai.OpenAI 是官方原生底层工具，langchain_openai.ChatOpenAI 是LangChain 生态的高层适配器；
>
> 选型核心：
>
> 简单调用用 openai.OpenAI（轻、快、纯），
>
> 复杂工作流用 langchain_openai.ChatOpenAI（强、全、易扩展）；
>
> <br>
>
> <br>
>
> <br>
>
##### 核心定位与所属生态的差异
###### openai.OpenAI

> 所属生态：
>
> OpenAI 官方 Python SDK（包名：openai），是 OpenAI 官方提供的原生工具；
>
> <br>
>
> 核心定位：
>
> 底层、纯粹的 API 调用工具，仅负责封装 OpenAI 的 API 接口，提供最直接的模型调用能力，无额外扩展功能；
>
> <br>
>
> <br>
>
> 设计目标：
>
> 让开发者快速、精准地调用 OpenAI 的各类模型（Chat、Completion、Embeddings 等），贴近原生 API 参数，无冗余封装。
>
###### langchain_openai.ChatOpenAI

> 所属生态：
>
> LangChain 框架（包名：langchain-openai，LangChain v1.x 模块化拆分后的独立包），是 LangChain 对 OpenAI SDK 的二次封装；
>
> <br>
>
> 核心定位：
>
> LangChain 框架的「模型适配器」，将 OpenAI 的聊天模型能力适配到 LangChain 的生态中，使其能与 LangChain 的其他组件（提示词模板、链、代理、记忆等）无缝协作；
>
> <br>
>
> <br>
>
> 设计目标：
>
> 让 OpenAI 模型融入复杂的 LLM 应用工作流，无需开发者手动处理组件间的适配逻辑
>
#### 案例代码ModelIO_OpenAI.py

> # Please install OpenAI SDK first: `pip install openai`<br>import os<br>from openai import OpenAI<br><br>client = OpenAI(<br>    api_key=os.getenv("deepseek-api"),<br>    base_url="https://api.deepseek.com"<br>)<br><br>response = client.chat.completions.create(<br>    model="deepseek-v4-pro",<br>    messages=[<br>        {"role": "system", "content": "You are a helpful assistant"},<br>        {"role": "user", "content": "Hello,你是谁"},<br>    ],<br>    stream=False,<br>    reasoning_effort="high",<br>    # disabled关闭思考模式，模型直接输出结论，速度更快、token 消耗更少<br>    extra_body={"thinking": {"type": "disabled"}}<br>)<br><br>print(response.choices[0].message.content)
>
#### 案例代码ModelIO_ChatOpenAI.py

> from langchain_openai import ChatOpenAI<br>import os<br><br>chatLLM = ChatOpenAI(<br>    api_key=os.getenv("aliQwen-api"),<br>    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",<br>    # 此处以qwen3.7-plus为例，您可按需更换模型名称。<br>    # 模型列表：https://help.aliyun.com/zh/model-studio/models<br>    model="qwen3.7-plus",<br>    # other params...<br>)<br><br>messages = [<br>    {"role": "system", "content": "You are a helpful assistant."},<br>    {"role": "user", "content": "你是谁？"}]<br><br>response = chatLLM.invoke(messages)<br><br>print(response.content)
>
#### 案例代码ModelIO_Init_chat_model.py

> # 1.导入依赖<br>import os<br>from langchain.chat_models import init_chat_model<br><br># 2.实例化模型<br>model = init_chat_model(<br>    model="deepseek-v4-pro",<br>    api_key=os.getenv("deepseek-api"),<br>    base_url="https://api.deepseek.com"<br>)<br><br># 3.调用模型<br>print(model.invoke("你是谁").content)
>
### 接入DeepSeek
#### 官网
##### https://docs.langchain.com/oss/python/integrations/providers/deepseek
##### https://docs.langchain.com/oss/python/integrations/chat/deepseek
#### 案例代码ModelIO_DeepSeek.py

> import os<br>from langchain_deepseek import ChatDeepSeek<br><br><br># 初始化 deepseek<br># 给学生们看看ChatDeepSeek类的源码，解释为什么不写调用地址,chat_modesl.py源码第197行<br>model = ChatDeepSeek(<br>    model="deepseek-v4-flash",<br>    temperature=0,<br>    max_tokens=None,<br>    timeout=None,<br>    max_retries=2,<br>    api_key=os.getenv("deepseek-api"),<br>)<br><br># 打印结果<br>print(model.invoke("什么是LangChain?100字以内回答，简洁"))
>
### 接入通义千问
#### 官网
##### https://bailian.console.aliyun.com/cn-beijing/?tab=api#/api/?type=model&url=2587654
#### OpenAI 兼容模式
##### ModelIO_ChatOpenAI.py

> from langchain_openai import ChatOpenAI<br>import os<br><br>chatLLM = ChatOpenAI(<br>    api_key=os.getenv("aliQwen-api"),<br>    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",<br>    # 此处以qwen3.7-plus为例，您可按需更换模型名称。<br>    # 模型列表：https://help.aliyun.com/zh/model-studio/models<br>    model="qwen3.7-plus",<br>    # other params...<br>)<br><br>messages = [<br>    {"role": "system", "content": "You are a helpful assistant."},<br>    {"role": "user", "content": "你是谁？"}]<br><br>response = chatLLM.invoke(messages)<br><br>print(response.content)
>
#### 阿里云百炼模式
##### ModelIO_Qwen.py

> #pip install langchain-community<br>#pip install dashscope<br># https://bailian.console.aliyun.com/cn-beijing/?tab=api#/api/?type=model&url=2587654<br>import os<br>from langchain_community.chat_models.tongyi import ChatTongyi<br>from langchain_core.messages import HumanMessage<br><br>chatLLM = ChatTongyi(<br>    model="qwen-plus",<br>    api_key=os.getenv("aliQwen-api"),<br>    streaming=True<br>)<br><br># 同步调用<br>res_invoke = chatLLM.invoke("你是谁")<br>print(res_invoke.content)<br>print("*" * 60)<br><br># 流式调用stream()<br>res_stream = chatLLM.stream([HumanMessage(content="你好，你是谁")])<br>for r in res_stream:<br>    print("chat resp:", r.content, end="\n")<br><br>
>
*（内容由AI生成，仅供参考）*
