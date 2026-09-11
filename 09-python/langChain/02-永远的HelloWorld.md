---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_4e310628ab6c11f18039525400461939
    ReservedCode1: Rtgtgx601RSf81iRJkwzb4Fmg5LOx9QReRgc+iH8WJxQFLx1nTYFUxAlaxi+zIAVe8BjAlu2DvtetS9YMejB3IrngvYSJD84xv8bUzhgTMgxU5hTT6QilhMjKRpmLjjD8fEA5RDBhXEMugk2OJuI4q8EREBNETMZE+SASeZbO4/vL670AzmLauFxykM=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_4e310628ab6c11f18039525400461939
    ReservedCode2: Rtgtgx601RSf81iRJkwzb4Fmg5LOx9QReRgc+iH8WJxQFLx1nTYFUxAlaxi+zIAVe8BjAlu2DvtetS9YMejB3IrngvYSJD84xv8bUzhgTMgxU5hTT6QilhMjKRpmLjjD8fEA5RDBhXEMugk2OJuI4q8EREBNETMZE+SASeZbO4/vL670AzmLauFxykM=
---

---
title: "永远的HelloWorld"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# 永远的HelloWorld

![](LangChain速通实战_附件/img/img_0016.png)

## 前置约定
### LangChain支持的各种大型语言模型（LLMs）
#### https://docs.langchain.com/oss/python/integrations/providers/overview#popular-providers
#### 阳哥本次课程以阿里百炼平台(通义千问)为主并辅以DeepSeek模型+openrouter，当然，通过后续讲解配置规则，同时也适用于其他模型，为谷粉提供更广泛的适用性和灵活性学习思路
### 动手前模型约定

> ![](LangChain速通实战_附件/img/img_0017.png)
>

![](LangChain速通实战_附件/img/img_0018.png)

![](LangChain速通实战_附件/img/img_0019.png)
### 配置门道和关键点
#### 通过后续讲解配置规则，所有调用均基于 OpenAI协议标准或者具体模型官方推荐整合规则，实现一致的接口设计与规范，确保多模型切换的便利性，提供高度可扩展的开发支持
### 两版本对比
#### 统一模型入口：init_chat_model

> ![](LangChain速通实战_附件/img/img_0020.png)
>
> <br>
>
> 统一模型入口：init_chat_model
>

## 大模型服务平台

> LangChain作为一个“工具”，依赖于第三方集成各种大模型。
>
> 有许多提供大模型API服务的平台，使用时只需要注册、充值并创建API-Key，之后即可使用API-Key与URL来调用平台提供的相应的模型的服务。
>
### CloseAI：https://platform.closeai-asia.com/

> 1）CloseAI：https://platform.closeai-asia.com/
>
> <br>
>
> API-Key管理：https://platform.closeai-asia.com/developer/api
>
> API文档：https://doc.closeai-asia.com/tutorial/api/openai.html
>
> 模型：https://platform.closeai-asia.com/pricing
>
### OpenRouter：https://openrouter.ai/

> 2）OpenRouter：https://openrouter.ai/
>
> API-Key管理：https://openrouter.ai/settings/keys
>
> API文档：https://openrouter.ai/docs/community/frameworks-and-integrations-overview
>
> 模型：https://openrouter.ai/models
>
### 阿里云百炼：https://bailian.console.aliyun.com/

> 3）阿里云百炼：https://bailian.console.aliyun.com/
>
> API-Key管理：https://bailian.console.aliyun.com/?tab=model#/api-key
>
> API文档：https://bailian.console.aliyun.com/?tab=doc#/doc/?type=model
>
> 模型：https://bailian.console.aliyun.com/?tab=model#/model-market/all
>
### 百度千帆：https://console.bce.baidu.com/qianfan/overview

> 4）百度千帆：https://console.bce.baidu.com/qianfan/overview
>
> API-Key管理：https://console.bce.baidu.com/qianfan/ais/console/apiKey
>
> API文档：https://cloud.baidu.com/doc/qianfan-docs/s/Mm8r1mejk
>
> 模型：https://console.bce.baidu.com/qianfan/modelcenter/model/buildIn/list
>
### 硅基流动：https://www.siliconflow.cn/

> <br>
>
> 5）硅基流动：https://www.siliconflow.cn/
>
> API-Key管理：https://cloud.siliconflow.cn/me/account/ak
>
> API文档：https://docs.siliconflow.cn/cn/userguide/capabilities/text-generation
>
> 模型：https://cloud.siliconflow.cn/me/models
>

## Python+LangChain安装依赖包

> ![](LangChain速通实战_附件/img/img_0021.png)
>
### 实操命令

> 想让当前虚拟环境以后默认走清华源，可先执行：
>
> pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
>
> - 安装langchain
>
> - 安装langchain-openai
>
> - 安装openai
>
> - 安装dotenv
>
> - 安装langchain-core
>
> - 安装langchain-deepseek
>
> pip install  langchainpip install  langchain-openaipip install  openaipip install python-dotenvpip install langchain-corepip install langchain-deepseek
>
> # langchain 提供核心框架（Chain, Agent, Memory, Retriever等）
>
> pip install  langchain -i https://pypi.tuna.tsinghua.edu.cn/simple
>
> # 提供OpenAI专用组件（LLM, Chat, Embeddings等），依赖 openai SDK
>
> pip install langchain-openai  -i https://pypi.tuna.tsinghua.edu.cn/simple
>
> pip install  openai -i https://pypi.tuna.tsinghua.edu.cn/simple
>
> # 通过 python-dotenv 库读取 env 文件中的环境变量，并加载到当前运行的环境中
>
> pip install python-dotenv -i https://pypi.tuna.tsinghua.edu.cn/simple
>
> pip install langchain-core
>

## 永远的HelloWorldV1---零基础入门
### 阿里云百炼平台入口官网
#### 接入阿里百炼平台的通义模型<br>https://bailian.console.aliyun.com/

> ![](LangChain速通实战_附件/img/img_0022.png)
>
#### 大模型调用三件套
##### 获得Api-key

> ![](LangChain速通实战_附件/img/img_0023.png)
>
##### 获得模型名
###### 1

> ![](LangChain速通实战_附件/img/img_0024.png)
>
- 1.1
    > ![](LangChain速通实战_附件/img/img_0025.png)
###### 2

> ![](LangChain速通实战_附件/img/img_0026.png)
>
###### 模型名
- qwen3.7-plus
- qwen3.7-max
##### 获得baseUrl开发地址

> ![](LangChain速通实战_附件/img/img_0027.png)
>
#### 小总结
##### API Key
###### sk-xxx你自己的API Key
##### 模型名
###### qwen3.7-plus
###### qwen3.7-max
##### 调用地址
###### 使用SDK调用时需配置的base_url
- https://dashscope.aliyuncs.com/compatible-mode/v1
### 案例代码
#### 对比

> ![](LangChain速通实战_附件/img/img_0028.png)
>
#### LangChainV1.py

## 动嘴编程-提示词
### 模板

> 核心思路：分层结构化提示词（效果最优）
>
> 设计逻辑（教学原理）
>
> 身份定位：明确我是 Python LangChain 代码生成助手，只输出可运行完整代码；
>
> 硬性约束：指定使用init_chat_model、阿里云通义千问兼容 OpenAI 模式、固定参数；
>
> 代码规范要求：注释风格、变量命名、注释说明、代码结构分段；
>
> 输出格式限制：只给代码，附带极简解释，不冗余；
>
> 补充避坑规则：环境变量、接口地址、provider 固定值。
>
### 案例提示词(标准版)

> 【角色】你是专业LangChain Python代码生成助手，只输出完整可运行代码，附带少量行内注释与分段注释。
>
> 【需求】使用 langchain.chat_models.init_chat_model 实例化阿里云通义千问兼容OpenAI接口模型。
>
> 【强制固定参数，不可修改】
>
> 1. model名称："qwen3.7-max"
>
> 2. model_provider："openai"
>
> 3. api_key读取方式：os.getenv("aliQwen-api")，注释说明密钥存本地环境变量
>
> 4. base_url固定地址：https://dashscope.aliyuncs.com/compatible-mode/v1
>
> 【代码结构要求】
>
> 1. 顶部导入os和init_chat_model
>
> 2. 分两段：第一段实例化模型，添加注释解释关键字参数；第二段调用invoke完成对话
>
> 3. invoke入参："你是谁，50字内回复"，打印.content
>
> 4. 注释清晰、代码整洁、分段换行规范
>
> 【输出要求】仅输出完整Python代码，不要多余文字，代码注释完整易懂
>

## 问题思考，更进一步，O(∩_∩)O
### 要求同时存在多种大模型产品在系统里共存使用

## 永远的HelloWorldV2---PlusPlus
### DeepSeek官网
#### 用量信息
##### https://platform.deepseek.com/usage
#### 获得API Key
##### https://platform.deepseek.com/api_keys
#### DeepSeek API编码开发文档
##### https://api-docs.deepseek.com/zh-cn/
#### 大模型调用三件套
##### 获得Api-key

> ![](LangChain速通实战_附件/img/img_0029.png)
>
##### 获得模型名

> ![](LangChain速通实战_附件/img/img_0030.png)
>
###### https://api-docs.deepseek.com/zh-cn/
##### 获得baseUrl开发地址

> ![](LangChain速通实战_附件/img/img_0031.png)
>
### 动嘴编程

> 【角色】你是专业LangChain Python代码生成助手，只输出完整可运行代码，附带少量行内注释与分段注释。
>
> 【需求】使用 langchain.chat_models.init_chat_model 实例化阿里云通义千问兼容OpenAI接口模型。
>
> 【强制固定参数，不可修改】
>
> 1. model名称：一个py文件里定义两个model，一个是"qwen3.7-max"，另一个是deepseek-v4-pro
>
> 2. model_provider："openai"
>
> 3. 两个api_key读取方式：os.getenv("aliQwen-api")，    api_key=os.getenv("deepseek-api"),# 从环境变量配置中读取
>
> 4. 两个base_url固定地址：https://dashscope.aliyuncs.com/compatible-mode/v1，base_url="https://api.deepseek.com"
>
> 【代码结构要求】
>
> 1. 顶部导入os和init_chat_model
>
> 2. 分两段：第一段实例化模型，添加注释解释关键字参数；第二段调用invoke完成对话
>
> 3. invoke入参："你是谁，50字内回复"，打印.content
>
> 4. 注释清晰、代码整洁、分段换行规范
>
> 【输出要求】仅输出完整Python代码，不要多余文字，代码注释完整易懂
>
> 【其它要求】
>
> 同一个py文件里面，分别调用千问和deepseek两个模型
>
### LangChainV2.py
### 案例代码
#### LangChainV3.py

## 题外话：铺垫延展LangGraph
### 核心理念变革：从“链式”到“图状”思维

> ![](LangChain速通实战_附件/img/img_0032.png)
>
*（内容由AI生成，仅供参考）*
