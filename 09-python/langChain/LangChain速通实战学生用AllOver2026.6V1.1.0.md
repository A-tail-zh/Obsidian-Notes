# LangChain速通实战

尚硅谷讲师:周阳

2026.6V1.1.0

> *[根主题图片]*

## 理论概述
### 是什么
#### LangChain

> LangChain是2022年10月底，由哈佛大学的Harrison Chase（哈里森·蔡斯）发起的基于开源大语言模型的AI工程开发框架。
>
> 顾名思义，LangChain中的“Lang”自然是指大语言模型，“Chain”即“链”，也就是将大模型与其他组件连接成链，借此构建AI工程应用
>
> LangChain的发布比ChatGPT问世还要早一个月，从这个启动日期也可以看出创始人的眼光，占了先机的它迅速获得广泛关注和支持！
>
> [备注图片]
##### 等价于
###### LangChain For Python
#### LangChain4J

> 随着人工智能（AI）技术的迅猛发展，越来越多的开发者开始将目光投向AI应用的开发。然而，目前市场上大多数AI框架和工具如LangChain、PyTorch等主要支持Python，而Java开发者常常面临工具缺乏和学习门槛较高的问题，但是不用担心，谁让Java/Spring群体强大那？，O(∩_∩)O
>
> 任何一个框架/XXX云服务器，想要大面积推广，应该不会忘记庞大的Spring社区和Java程序员
##### 等价于
###### LangChain For Java
###### https://www.bilibili.com/video/BV1mX3NzrEu6/?spm_id_from=333.337.search-card.all.click
#### AB法则(Before | After)
##### Before

> [备注图片]
##### After

> [备注图片]
#### 一句话
##### 就是一套把大模型和外部世界连接起来的工具代码。
### 能干嘛
#### 大模型开发分类

> [备注图片]
#### Boss直聘对标岗位说明......
#### LLM大模型能干什么

> [备注图片]
##### controller
##### service
##### dao/mapper
#### LLM大模型应用技术架构

> [备注图片]
### 去哪下
#### 官网地址
##### 英文
###### https://docs.langchain.com/oss/python/langchain/overview
##### 中文
###### https://docs.langchain.org.cn/oss/python/langchain/overview
#### github地址：
##### https://github.com/langchain-ai
#### API 文档：
##### https://reference.langchain.com/python/langchain/
##### https://reference.langchain.com/python/langchain/langchain/
### 怎么玩
#### 为什么现在是学习LangChain的最佳时机？

> [备注图片]
>
> 它生态太强了。
>
> ·你想用的任何工具(Google Search,Wikipedia, Notion, Gmai...），LangChain里都有现成的组件。
>
> ·你想用的任何技术(RAG,ReAct,MapReduce...，LangChain里都有现成的模板。
>
> 它就像AI届的Spring框架或者React框架，虽然臃肿，虽然有坑，但它是目前最快上手、资源最多的选择。
>
> 对于初学者，阳哥的建议是：
>
> 不要试图去学完LangChain的所有API，那是不可能的。
>
> 你只需要搞懂它的核心逻辑（后面会介绍的六大核心模块）
>
> 然后，用到什么再去查什么。把它当成一个工具箱，而不是一本教科书。
#### 总体架构图
##### V0.2 / V0.3 版本

> [备注图片]
>
> LangChain生态系统的主要组件及其分类，分为三个层次：架构(Architecture)、组件(Components)和部署(Deployment)。
>
> - 最底层是架构部分，包括LangChain和LangGraph，它们均开源(OSS)。LangChain负责提供基础的链条设计与构建功能，而LangGraph扩展了图形化建模能力，用于更加复杂的链条架构设计。
>
> - 中间层是组件部分，标注为开源(OSS)的Integrations模块，负责与外部工具或服务集成，例如与API、数据库或第三方模型交互，支持灵活扩展与适配。
>
> - 最顶层是部署部分，包括LangGraph Cloud和LangSmith。其中LangGraph Cloud是商业化的云端解决方案，支持跨平台部署与管理；LangSmith则提供一系列商业化的功能模块，如调试、交互式测试环境、提示管理、注释工具、性能测试以及监控功能，用于提升开发效率与产品稳定性。
##### LangChain 1.0架构：轻核心与模块化

> [备注图片]
>
> langchain-Core：基础抽象和LangChain表达式语言 (LCEL)，构成应用程序认知架构的Chains，Agents，Retrieval strategies等
>
> langchain-community：第三方集成，比如：合作伙伴包 langchain-openai，langchain-anthropic等
>
> LangGraph：LangGraph能够协调多个Chain，Agent，Tools完成更复杂的任务，并且还支持循环调用，是langchain图形化的增强版
###### LangChain所包含的包及其描述

> [备注图片]
#### 六大金刚

> [备注图片]
>
> LangChain的六大组件的耦合非常松散，各组件之间没有调用顺序，也没有固定的接口。开发者可以自由设计并组合它们
##### Models(模型)
##### Memory(记忆)
##### Retrieval(检索)
##### Chains(链)
##### Agents(智能体)
##### Callback(回调)
### LangChain是完美的吗？不，非常操蛋/(ㄒoㄒ)/~~

> 虽然LangChain现在是业界的扛把子，但它的糟心事也真的不少。
>
> 1，文档写得乱：这是公认的。LangChain更新太快了，大概两三天就是一个新版本。官方文档经常跟不上代码的更新速度，你在文档里看到的方法，可能在最新版代码里已经被改名或者删除了。这对新手极其不友好。
>
> 2，抽象过度：为了兼容所有的模型和数据库，LangChain封装了一层又一层。有时候你只想做一个简单的功能，结果发现要调用的类藏在很深的地方。这也导致了所谓的”LangChain很慢”的说法——不是运行慢，是调试代码的时候脑子转得慢，因为调用栈太深了。
>
> 3，版本不兼容：你今天写的代码，下个月升级了LangChain可能就跑不通了。
#### ChatModel

> [备注图片]
#### Agent

> [备注图片]
#### 还有其它......
### LangChain1.0与AI原生的未来

> LangChain正在从一个“代码库”进化成一套完整的“AI开发操作系统”。而且，随着大模型本身的能力越来越强（比如GPT-4的Context窗口越来越大，能一次性读完一本书），也许未来简单的RAG不需要那么复杂的切片逻辑了。
>
> 但Agent（智能体）的逻辑会越来越重要。
>
> 未来的AI应用，一定不是简单的”一问一答”，而是”一句话解决复杂任务”。
>
> 比如：“帮我写个游戏，然后发布到AppStore”。这中间涉及到写代码、画图、测试、填表单、上传等几十个步骤。
>
> LangChain就是在为这种未来打地基。
## 永远的HelloWorld
### 前置约定
#### LangChain支持的各种大型语言模型（LLMs）
##### https://docs.langchain.com/oss/python/integrations/providers/overview#popular-providers
##### 阳哥本次课程以阿里百炼平台(通义千问)为主并辅以DeepSeek模型+openrouter，当然，通过后续讲解配置规则，同时也适用于其他模型，为谷粉提供更广泛的适用性和灵活性学习思路
#### 动手前模型约定

> [备注图片]
##### *[图片]*
##### *[图片]*
#### 配置门道和关键点
##### 通过后续讲解配置规则，所有调用均基于 OpenAI协议标准或者具体模型官方推荐整合规则，实现一致的接口设计与规范，确保多模型切换的便利性，提供高度可扩展的开发支持
#### 两版本对比
##### 统一模型入口：init_chat_model

> [备注图片]
>
> 统一模型入口：init_chat_model
### 大模型服务平台

> LangChain作为一个“工具”，依赖于第三方集成各种大模型。
>
> 有许多提供大模型API服务的平台，使用时只需要注册、充值并创建API-Key，之后即可使用API-Key与URL来调用平台提供的相应的模型的服务。
#### CloseAI：https://platform.closeai-asia.com/

> 1）CloseAI：https://platform.closeai-asia.com/
>
> API-Key管理：https://platform.closeai-asia.com/developer/api
>
> API文档：https://doc.closeai-asia.com/tutorial/api/openai.html
>
> 模型：https://platform.closeai-asia.com/pricing
#### OpenRouter：https://openrouter.ai/

> 2）OpenRouter：https://openrouter.ai/
>
> API-Key管理：https://openrouter.ai/settings/keys
>
> API文档：https://openrouter.ai/docs/community/frameworks-and-integrations-overview
>
> 模型：https://openrouter.ai/models
#### 阿里云百炼：https://bailian.console.aliyun.com/

> 3）阿里云百炼：https://bailian.console.aliyun.com/
>
> API-Key管理：https://bailian.console.aliyun.com/?tab=model#/api-key
>
> API文档：https://bailian.console.aliyun.com/?tab=doc#/doc/?type=model
>
> 模型：https://bailian.console.aliyun.com/?tab=model#/model-market/all
#### 百度千帆：https://console.bce.baidu.com/qianfan/overview

> 4）百度千帆：https://console.bce.baidu.com/qianfan/overview
>
> API-Key管理：https://console.bce.baidu.com/qianfan/ais/console/apiKey
>
> API文档：https://cloud.baidu.com/doc/qianfan-docs/s/Mm8r1mejk
>
> 模型：https://console.bce.baidu.com/qianfan/modelcenter/model/buildIn/list
#### 硅基流动：https://www.siliconflow.cn/

> 5）硅基流动：https://www.siliconflow.cn/
>
> API-Key管理：https://cloud.siliconflow.cn/me/account/ak
>
> API文档：https://docs.siliconflow.cn/cn/userguide/capabilities/text-generation
>
> 模型：https://cloud.siliconflow.cn/me/models
### Python+LangChain安装依赖包

> [备注图片]
#### 实操命令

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
### 永远的HelloWorldV1---零基础入门
#### 阿里云百炼平台入口官网
##### 接入阿里百炼平台的通义模型<br>https://bailian.console.aliyun.com/

> [备注图片]
##### 大模型调用三件套
###### 获得Api-key

> [备注图片]
###### 获得模型名
- 1
    > [备注图片]
  - 1.1
      > [备注图片]
- 2
    > [备注图片]
- 模型名
  - qwen3.7-plus
  - qwen3.7-max
###### 获得baseUrl开发地址

> [备注图片]
##### 小总结
###### API Key
- sk-xxx你自己的API Key
###### 模型名
- qwen3.7-plus
- qwen3.7-max
###### 调用地址
- 使用SDK调用时需配置的base_url
  - https://dashscope.aliyuncs.com/compatible-mode/v1
#### 案例代码
##### 对比

> [备注图片]
##### LangChainV1.py
### 动嘴编程-提示词
#### 模板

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
#### 案例提示词(标准版)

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
### 问题思考，更进一步，O(∩_∩)O
#### 要求同时存在多种大模型产品在系统里共存使用
### 永远的HelloWorldV2---PlusPlus
#### DeepSeek官网
##### 用量信息
###### https://platform.deepseek.com/usage
##### 获得API Key
###### https://platform.deepseek.com/api_keys
##### DeepSeek API编码开发文档
###### https://api-docs.deepseek.com/zh-cn/
##### 大模型调用三件套
###### 获得Api-key

> [备注图片]
###### 获得模型名

> [备注图片]
- https://api-docs.deepseek.com/zh-cn/
###### 获得baseUrl开发地址

> [备注图片]
#### 动嘴编程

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
#### LangChainV2.py
#### 案例代码
##### LangChainV3.py
### 题外话：铺垫延展LangGraph
#### 核心理念变革：从“链式”到“图状”思维

> [备注图片]
## Model I/O大模型接口
### 官网
#### https://docs.langchain.com/oss/python/langchain/models
#### https://docs.langchain.com/oss/python/integrations/chat
### 是什么
#### LangChain 的 Model I/O 模块是与大模型进行交互的核心组件<br>Model I/O：标准化各个大模型的输入和输出，包含输入模版，模型本身和格式化输出。

> [备注图片]
### I/O三件套
#### 输入提示(Format)
##### 即指代Prompts Template提示词模板，通过模板管理大模型的输入。<br>将原始数据格式化成模型可以处理的形式，插入到一个模板问题中，然后送入模型进行处理
#### 调用模型(Predict)
##### 即指代Models，使用通用接口调用不同的大语言模型。接受被送进来的问题，然后基于这个问题进行预测或生成回答。
#### 输出解析(Parse)
##### 即指代Output Parser 部分，用来从模型的推理中提取信息，并按照预先设定好的模版来规范化输出。比如，格式化成一个结构化的JSON对象
#### 一句话
##### 简单来说，就是输入、处理、输出这三个步骤。
### Model I/O之调用模型
#### 一个 AI 应用的核心就是它所依赖的大语言模型，LangChain作为一个“工具”，不提供任何 LLMs，而是依赖于第三方集成各种大模型。比如：将 OpenAI、Anthropic、Hugging Face 、LlaMA、阿里Qwen、ChatGLM等平台的模型无缝接入到你的应用
#### LangChain 模型接口可参考官方文档
##### https://reference.langchain.com/python/langchain_core/language_models/
### Model I/O之分类
#### LangChain中将大语言模型分为以下几种，我们主要使用的是聊天对话模型

> [备注图片]
### Model I/O之模型参数
#### 官网
##### https://docs.langchain.com/oss/python/langchain/models#parameters
#### 在构建聊天模型时init_chat_model，有一些标准化参数

> [备注图片]
>
> 以上的标准参数，也只是适用于部分的大语言模型，有些参数在特定模型中可能是无效的，这些标准化参数仅对 LangChain 官方提供集成包的模型（如 langchain-openai、langchain-anthropic）生效，在langchain-community包中的第三方模型，则不需要遵守这些标准化参数的规则。
>
> [备注图片]
##### 举个栗子

> [备注图片]
#### 案例ModelIO_Params.py

> """模型参数演示"""import osfrom langchain.chat_models import init_chat_modelmodel = init_chat_model(    model="deepseek-v4-flash",    api_key=os.getenv("deepseek-api"),    base_url="https://api.deepseek.com",    temperature=0.1)# 3.调用模型for x in range(3):    print(model.invoke("写一句关于春天的词,14字以内").content)
##### 越小越稳定

> [备注图片]
##### 越大越发散

> [备注图片]
### Model I/O之模型返回（元数据）
#### Message组件
##### 调用模型后返回了一条AI消息:  AIMessage

> [备注图片]
##### 所有消息都有 type 、 content 、 response_metadata 等属性

> [备注图片]
### 接入大模型
#### 大纲
##### https://docs.langchain.com/oss/python/integrations/providers/overview#popular-providers
#### 接入OPENAI
##### 官网

> [备注图片]
###### https://docs.langchain.com/oss/python/integrations/providers/openai#model-interfaces
###### 说明
##### openai.OpenAI 和 langchain_openai.ChatOpenAI<br>的区别及选型建议
###### 核心结论先明确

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
###### 核心定位与所属生态的差异
- openai.OpenAI
    > 所属生态：
    > OpenAI 官方 Python SDK（包名：openai），是 OpenAI 官方提供的原生工具；
    > 核心定位：
    > 底层、纯粹的 API 调用工具，仅负责封装 OpenAI 的 API 接口，提供最直接的模型调用能力，无额外扩展功能；
    > 设计目标：
    > 让开发者快速、精准地调用 OpenAI 的各类模型（Chat、Completion、Embeddings 等），贴近原生 API 参数，无冗余封装。
- langchain_openai.ChatOpenAI
    > 所属生态：
    > LangChain 框架（包名：langchain-openai，LangChain v1.x 模块化拆分后的独立包），是 LangChain 对 OpenAI SDK 的二次封装；
    > 核心定位：
    > LangChain 框架的「模型适配器」，将 OpenAI 的聊天模型能力适配到 LangChain 的生态中，使其能与 LangChain 的其他组件（提示词模板、链、代理、记忆等）无缝协作；
    > 设计目标：
    > 让 OpenAI 模型融入复杂的 LLM 应用工作流，无需开发者手动处理组件间的适配逻辑
##### 案例代码ModelIO_OpenAI.py

> # Please install OpenAI SDK first: `pip install openai`import osfrom openai import OpenAIclient = OpenAI(    api_key=os.getenv("deepseek-api"),    base_url="https://api.deepseek.com")response = client.chat.completions.create(    model="deepseek-v4-pro",    messages=[        {"role": "system", "content": "You are a helpful assistant"},        {"role": "user", "content": "Hello,你是谁"},    ],    stream=False,    reasoning_effort="high",    # disabled关闭思考模式，模型直接输出结论，速度更快、token 消耗更少    extra_body={"thinking": {"type": "disabled"}})print(response.choices[0].message.content)
##### 案例代码ModelIO_ChatOpenAI.py

> from langchain_openai import ChatOpenAIimport oschatLLM = ChatOpenAI(    api_key=os.getenv("aliQwen-api"),    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",    # 此处以qwen3.7-plus为例，您可按需更换模型名称。    # 模型列表：https://help.aliyun.com/zh/model-studio/models    model="qwen3.7-plus",    # other params...)messages = [    {"role": "system", "content": "You are a helpful assistant."},    {"role": "user", "content": "你是谁？"}]response = chatLLM.invoke(messages)print(response.content)
##### 案例代码ModelIO_Init_chat_model.py

> # 1.导入依赖import osfrom langchain.chat_models import init_chat_model# 2.实例化模型model = init_chat_model(    model="deepseek-v4-pro",    api_key=os.getenv("deepseek-api"),    base_url="https://api.deepseek.com")# 3.调用模型print(model.invoke("你是谁").content)
#### 接入DeepSeek
##### 官网
###### https://docs.langchain.com/oss/python/integrations/providers/deepseek
###### https://docs.langchain.com/oss/python/integrations/chat/deepseek
##### 案例代码ModelIO_DeepSeek.py

> import osfrom langchain_deepseek import ChatDeepSeek# 初始化 deepseek# 给学生们看看ChatDeepSeek类的源码，解释为什么不写调用地址,chat_modesl.py源码第197行model = ChatDeepSeek(    model="deepseek-v4-flash",    temperature=0,    max_tokens=None,    timeout=None,    max_retries=2,    api_key=os.getenv("deepseek-api"),)# 打印结果print(model.invoke("什么是LangChain?100字以内回答，简洁"))
#### 接入通义千问
##### 官网
###### https://bailian.console.aliyun.com/cn-beijing/?tab=api#/api/?type=model&url=2587654
##### OpenAI 兼容模式
###### ModelIO_ChatOpenAI.py

> from langchain_openai import ChatOpenAIimport oschatLLM = ChatOpenAI(    api_key=os.getenv("aliQwen-api"),    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",    # 此处以qwen3.7-plus为例，您可按需更换模型名称。    # 模型列表：https://help.aliyun.com/zh/model-studio/models    model="qwen3.7-plus",    # other params...)messages = [    {"role": "system", "content": "You are a helpful assistant."},    {"role": "user", "content": "你是谁？"}]response = chatLLM.invoke(messages)print(response.content)
##### 阿里云百炼模式
###### ModelIO_Qwen.py

> #pip install langchain-community#pip install dashscope# https://bailian.console.aliyun.com/cn-beijing/?tab=api#/api/?type=model&url=2587654import osfrom langchain_community.chat_models.tongyi import ChatTongyifrom langchain_core.messages import HumanMessagechatLLM = ChatTongyi(    model="qwen-plus",    api_key=os.getenv("aliQwen-api"),    streaming=True)# 同步调用res_invoke = chatLLM.invoke("你是谁")print(res_invoke.content)print("*" * 60)# 流式调用stream()res_stream = chatLLM.stream([HumanMessage(content="你好，你是谁")])for r in res_stream:    print("chat resp:", r.content, end="\n")
## Ollama本地大模型部署
### LangChain官网
#### https://docs.langchain.com/oss/python/integrations/chat/ollama
### *[图片]*
#### LLM大模型工具Ollama
##### 是什么

> [备注图片]
###### 官网

> [备注图片]
###### Docker Hub玩镜像
###### Ollama Hub玩模型
##### 能干嘛
###### 产品定位

> [备注图片]
##### 去哪下

> [备注图片]  [备注图片]
###### https://ollama.com/download

> [备注图片]
##### 怎么玩

> [备注图片]
#### 安装Ollama
##### 自定义Ollama安装路径

> [备注图片]
##### 手动创建大模型存储目录

> [备注图片]
>
> 新建一个环境变量
>
> OLLAMA_MODELS
>
> D:\devSoft\Ollama\models
##### 复制转移大模型存储目录

> [备注图片]
#### 常用命令

> Ollama 常用命令速查表
>
> | 命令 | 一句话说明 |
>
> |---|---|
>
> | `ollama pull llama3` | 下载指定模型（例：llama3）。 |
>
> | `ollama run llama3` | 启动并进入该模型交互对话。 |
>
> | `ollama list` | 列出本机已下载的所有模型。 |
>
> | `ollama rm llama3` | 删除不再需要的模型以节省磁盘。 |
>
> | `ollama cp llama3 my-llama3` | 本地复制/重命名模型。 |
>
> | `ollama show llama3` | 查看模型详细信息（参数、大小等）。 |
>
> | `ollama create my-model -f Modelfile` | 用自定义 Modelfile 构建新模型。 |
>
> | `ollama serve` | 启动后台服务，供 API 调用。 |
>
> | `ollama ps` | 查看当前正在运行的模型进程。 |
>
> | `ollama stop llama3` | 停止正在运行的模型。 |
#### 安装通义千问大模型
##### 验证是否安装成功

> [备注图片]
>
> linux : PS -ef | grep 8080
>
> win: netstat -ano | findstr 11434
###### netstat -ano | findstr 11434
###### ollama --version
##### 千问模型为例

> [备注图片]  [备注图片]
###### ollama run qwen:4b
##### deepseek

> [备注图片]
###### ollama run deepseek-r1:14b
#### 退出

> [备注图片]
### LangChain整合Ollama调用本地大模型
#### Make sure you’re using the latest Ollama version!
##### pip install -qU langchain-ollama
##### pip install -U ollama
#### 案例代码
##### LangChain_Ollama.py

> # pip install -qU langchain-ollama# pip install -U ollamafrom langchain_ollama import ChatOllama# 设置本地模型，不使用深度思考model = ChatOllama(base_url="http://localhost:11434", model="qwen2.5:latest", reasoning=False)# 打印结果，print(model.invoke("什么是LangChain，100字以内回答").content)
## 提示词PromptTemplate和模型调用方法
### DeepSeek提示词样例
#### https://api-docs.deepseek.com/zh-cn/prompt-library/

> [备注图片]
### Prompt
#### 官网

> [备注图片]
##### https://reference.langchain.com/python/langchain_core/prompts/
##### https://docs.langchain.com/langsmith/prompt-engineering-concepts
#### 先从最简单的API调用说起

> [备注图片]
>
> 可以近似的理解
>
> Prompt > Message > String Question
#### Prompt演化历程
##### 简单纯字符串提问问题
###### 最初的Prompt只是简单的文本字符串。
##### 占位符(Prompt Template)
###### 引入占位符(如{it})以动态插入内容。
##### 多角色消息
###### 将消息分为不同角色（如用户、助手、系统等），设置功能边界，增强交互的复杂性和上下文感知能力
###### langchain4j

> [备注图片]
###### springAI

> [备注图片]
###### langchain

> [备注图片]
###### 上述也称为
- Prompt 中的四大角色（Role）
#### LangChain有一些内置的消息类型
##### SpringAI
###### 总体概述

> [备注图片]
- 源码说明
    > [备注图片]
###### *[图片]*
- 设定AI行为边界/角色/定位。指导AI的行为和响应方式，设置AI如何解释和回复输入的
###### *[图片]*
- 用户原始提问输入。代表用户的输入他们向AI提出的问题、命令或陈述。
###### *[图片]*
- AI返回的响应信息，定义为”助手角色”消息。用它可以确保上下文能够连贯的交互。
- 记忆对话，积累回答
    > [备注图片]
###### *[图片]*
- 桥接外部服务，可以进行函数调用如，支付/数据查询等操作，类似调用第3方util工具类，后面章节详细介绍
###### 小总结

> [备注图片]
##### LangChain
###### 官网
- https://docs.langchain.com/oss/python/langchain/messages
###### SystemMessage
- 系统消息，type为"system"，告诉大模型当前的背景是什么，应该如何做，并不是所有模型提供商都支持这个消息类型
- 补充说明
    > [备注图片]
###### HumanMessage
- 人类消息，type为"user"，表示来自用户输入。
###### AIMessage
- 表示模型输出的内容类型，type为"ai"，这可以是文本，也可以是调用工具的请求。
###### ToolMessage(v1.0)/FunctionMessage(v0.3)
- 工具消息，type为"tool"，用于函数调用结果的消息类型
###### 小总结

> [备注图片]
- ImportPromptEnv.py
##### 两版本对比0.3 VS 1.0

> [备注图片]
### python同步异步基本功-前置知识概要
#### 同步 VS 异步
##### 同步（傻等）
###### 任务 1 发请求 → 阻塞等待接口返回（CPU 闲置）→ 任务 1 结束才执行任务 2
##### 异步（await 切换）
###### 任务 1 发起请求 → await 挂起，切去执行任务 2；
###### 任务 2 发起请求 → await 挂起；
###### 任意接口先返回，就优先执行对应协程剩余代码。
#### async /await/ 协程 / 事件循环
##### 多线程 vs 协程
###### 基础定义
- 多线程
    > 多线程
    > 由操作系统内核管理的并发单元，一个进程可以开启多条线程，线程间切换由 OS 调度。
    > CPython 受 GIL 全局解释器锁限制：同一时刻一个进程内只有一条线程执行 Python 字节码。
- 协程（async/await）
    > 协程（async/await）
    > 用户态、单线程内的逻辑任务，由 Python 事件循环自行调度，切换不经过操作系统，完全在代码层控制。
###### 通俗理解运行逻辑
- 多线程（抢占式）
    > 操作系统随时打断任意线程，切去运行另一个线程。
    > 两段代码同时读写同一个变量，中途被打断 → 数据错乱，必须加锁保护。
    > 哪怕只是网络等待，线程切换也要消耗系统资源。
  - 抢占式，OS 强制切换，不可控；
- 协程（协作式）
    > 代码自己决定什么时候让出 CPU，只有写了 await 的地方才会切换。
    > 一段逻辑没执行完前，绝不会被打断，共享数据不用锁。
    > 等待网络 IO 时，线程完全空闲，事件循环自动跑其他协程，不浪费算力。
  - 协作式，主动 await 交出执行权，可控。
###### 一句话总结
- 线程是操作系统管理的 “轻量级进程”，抢占式切换，开销大、有线程安全问题；
- 协程是单线程内由代码调度的逻辑任务，仅 await 处切换，开销极低、无需加锁，IO 高并发首选；
##### async def：定义协程函数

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
##### await：挂起当前协程，让出 CPU
###### await 只能写在 async def 内部
- 作用
  - 遇到 IO 耗时操作（网络请求、接口调用、文件读写、数据库）时，暂停当前协程；
  - 把 CPU 控制权交还给事件循环；
  - 等 IO 操作完成后，事件循环再切回这个协程，从暂停处继续执行。
###### 示例

> async def query_qwen():
>
> # 网络请求是耗时IO，await 挂起，不占用CPU等待
>
> resp = await model.ainvoke("你好")
>
> print(resp.content)
##### 事件循环 EventLoop：协程的调度器
###### 相当于异步程序的 “总指挥”：
- 保存所有待执行协程；
- 某个协程遇到 await IO 阻塞，立刻切走；
- IO 完成收到响应，再把协程放回就绪队列执行；
- 自动来回切换多个协程，单线程内并发。
###### asyncio 库内置了 EventLoop 事件循环
- 执行过程
  - asyncio 库提供 run() 工具；
  - run() 内部实例化一个 EventLoop；
  - EventLoop 作为调度器执行你的协程；
  - 执行结束后关闭 EventLoop。
- 一句话总结
  - 它是 Python 内置标准异步 IO 库，是实现 async / await 协程并发的事件循环调度器。
###### asyncio -最常用基础 API
- ① asyncio.run()
    > import asyncio
    > async def chat():
    > print("请求大模型接口")
    > await asyncio.sleep(2)
    > print("拿到回复")
    > if __name__ == "__main__":
    > # 启动事件循环，执行协程
    > asyncio.run(chat())
- ② asyncio.create_task()
  - 并发多个协程，把协程丢进事件循环后台调度，不用等一个结束再跑下一个：
- ③ asyncio.gather()
  - 批量接收一堆协程，统一等待所有任务完成，收集全部返回结果：
- ④ asyncio.sleep (秒数)
  - 异步休眠，模拟网络 IO 等待，不会阻塞线程；对比 time.sleep() 是同步阻塞，会卡死整个线程。
###### asyncio 工作流程（极简）
- async def 定义协程函数；
- asyncio.run() 开启事件循环；
- 执行协程，遇到 await 暂停当前任务，让出线程；
- 事件循环调度其他就绪协程执行；
- IO 操作完成，切回原协程继续执行剩余代码；
- 所有协程执行完毕，关闭事件循环，程序退出。
#### 整体运行逻辑一句话总结
##### 单线程里由事件循环调度一堆协程；遇到网络 / IO 耗时操作时用 await 主动让出 CPU，线程不用阻塞等待，同一线程高效穿插执行多个任务，大幅提升 IO 密集场景效率。
#### 代码案例见
##### python同步异步基本功模块
### 模型调用方法
#### 案例代码见随堂讲解

> [备注图片]
#### 普通调用
##### invoke:
###### 普通调用，处理单条输入，等待LLM完全推理完成后再返回调用结果
###### LLM_Invoke.py
##### ainvoke
###### LangChain 提供 ainvoke() 异步调用接口，用于在 异步环境（async/await） 中高效并行地执行模型推理。它的核心作用是：让你同时调用多个模型请求而不阻塞主线程 ------特别适合大批量请求或 Web 服务场景（如 FastAPI）
###### LLM_aInvoke.py
#### 流式调用
##### stream:
###### 流式响应，是一种逐步返回大模型生成结果的技术，生成一点返回一点，允许服务器将响应内容分批次实时传输给客户端，而不是等待全部内容生成完毕后再一次性返回
###### LLM_Stream.py
##### astream
###### 异步流式响应
###### LLM_aStream.py
#### 批处理
##### batch:
###### 处理批量输入，一次性向模型提交多个输入并并行处理，从而显著提升吞吐量
###### LLM_Batch.py
##### abatch:
###### 异步处理批量输入
###### LLM_aBatch.py
#### 小总结

> [备注图片]
### PromptTemplate提示词模板
#### 占位符讲解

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
> :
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
> )
>
> if
>
> __name__ ==
>
> '__main__'
>
> :    hello(
>
> "li4"
>
> )
#### 是什么

> 在与大语言模型交互时，通常不会直接将用户的原始输入直接传递给大模型，而是会先进行一系列包装、组织和格式化操作。
>
> 这样做的目的是：更清晰地表达用户意图，更好地利用模型能力，这套结构化的提示词构建方式，就是 LangChain 中的 提示词模板（PromptTemplate）。
>
> 在应用开发中，一个关键的考量是提示词不能是一成不变的。其原因在于，应用开发需要适应多变的用户需求和场景。固定的提示词限制了模型的灵活性和适用范围。所以，prompt template 是一个模板化的字符串，可以用来生成特定的提示（prompts）。
>
> 你可以将变量插入到模板中，从而创建出不同的提示。这对于重复生成相似格式的提示非常有用
#### 提示词模板分类
##### PromptTemplate（字符串提示模板）：文本生成模型提示词模板，用字符串拼接变量生成提示词
##### ChatPromptTemplate（聊天提示模板）：聊天模型提示词模板，适用于如 gpt-3.5-turbo、gpt-4 等聊天模型
###### 消息模板包括
- ChatMessagePromptTemplate
- SystemMessagePromptTemplate
- HumanMessagePromptTemplate
- AIMessagePromptTemplate
#### 常用模板和核心方法
##### PromptTemplate文本提示词模板
###### 是什么

> PromptTemplate 针对文本生成模型的提示词模板，也是LangChain提供的最基础的模板，通过格式化字符串生成提示词，在执行invoke时将变量格式化到提示词模板中
###### 创建提示词PromptTemplate
- 使用构造方法
  - PromptTemplate_Constructor.py
- 使用 from_template方法
  - PromptTemplate_FromTemplate.py
##### ChatPromptTemplate对话提示词模板
###### 是什么

> ChatPromptTemplate 是 LangChain 中专门用于**结构化聊天对话提示**的核心组件，它比普通 `PromptTemplate` 更适合处理多角色、多轮次的对话场景。为与现代聊天模型的交互提供了一种上下文丰富和会话友好的方式
>
> [备注图片]
###### 创建提示词ChatPromptTemplate
- 两版本对比
    > [备注图片]
- 使用构造方法
  - ChatPromptTemplate_Constructor.py
- 调用from_messages(常用)
  - ChatPromptTemplate_FormatMessages.py
#### 外部加载Prompt
##### 可以将 prompt 保存为 JSON 或者 YAML 等格式的文件，通过读取指定路径的格式化文件，获取相应的 prompt。这样方便对 prompt 进行管理和维护
##### PromptLoadByJson.py
##### PromptLoadByYaml.py
## Parser输出解析器
### 官网
#### https://reference.langchain.com/python/langchain_core/output_parsers/
#### https://docs.langchain.com/oss/python/langchain/models#structured-output

> [备注图片]
### 为什么需要输出解析器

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
> [备注图片]
### 什么是输出解析器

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
### 输出解析器分类

> [备注图片]
### 输出解析器两大方法
#### parse
##### 将大模型输出的内容，格式化成指定的格式返回
##### JsonOutputParserDemo.py
#### get_format_instructions()
##### 它会返回一段清晰的格式说明字符串，告诉 model 希望输出成什么格式（比如 JSON，或者特定格式）
##### JsonOutputParser_GetFormatInstructions.py
### 常用输出解析器用法
#### 字符串解析器StrOutputParser
##### 是LangChain中最简单的输出解析器，它可以简单地将任何输入转换为字符串。从结果中提取content字段转换为字符串输出。
##### 案例代码StrOutputParserDemo.py

> """字符串解析器StrOutputParser它是LangChain中最简单的输出解析器，它可以简单地将任何输入转换为字符串。从结果中提取content字段转换为字符串输出。"""from langchain_core.output_parsers import StrOutputParserfrom langchain_core.prompts import ChatPromptTemplateimport osfrom langchain.chat_models import init_chat_modelfrom loguru import logger# 创建聊天提示模板，包含系统角色设定和用户问题输入chat_prompt = ChatPromptTemplate.from_messages(    [        ("system", "你是一个{role}，请简短回答我提出的问题"),        ("human", "请回答:{question}")    ])# 使用指定的角色和问题生成具体的提示内容prompt = chat_prompt.invoke({"role": "AI助手", "question": "什么是LangChain，简洁回答100字以内"})logger.info(prompt)# 初始化聊天模型model = init_chat_model(    model="qwen-plus",    model_provider="openai",    api_key=os.getenv("aliQwen-api"),    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")# 调用模型获取回答结果result = model.invoke(prompt)logger.info(f"模型原始输出:\n{result}")# 创建字符串输出解析器，用于解析模型返回的结果parser = StrOutputParser ()# 打印解析后的结构化结果response = parser.invoke(result)logger.info(f"解析后的结构化结果:\n{response}")logger.info("\n")# 打印类型logger.info(f"结果类型: {type(response)}")
#### Json解析器JsonOutputParser
##### 即JSON输出解析器，是一种用于将大模型的自由文本输出转换为结构化JSON数据的工具
##### 实现方式
###### 用户自己通过提示词指明返回Json格式
###### 借助JsonOutputParser的get_format_instructions() ，生成格式说明指导模型输出JSON 结构
##### 案例代码
###### 指定提示词指明返回 json 格式
- JsonOutputParserDemo.py
###### 借助JsonOutputParser的get_format_instructions()
- JsonOutputParser_GetFormatInstructions.py
#### TypedDict
##### Python3.8+标准库- TypedDict（必学，Python原⽣）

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
##### 案例代码
###### With_structured_output.py
## LCEL链式调用
### Runnable与LCEL
#### Runnable
##### 是什么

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
> [备注图片]
###### 将多个组件按特定顺序组合起来以便完成复杂任务的一个工作流或管道（Pipeline）
##### 源代码

> from langchain_core.runnables import Runnable
>
> class Runnable(ABC, Generic[Input, Output]):
>
> [备注图片]
>
> ABC：抽象基类 → 必须被继承，不能直接用
>
> Generic[Input, Output]：泛型 → 规定输入类型、输出类型
>
> 核心作用：统一所有 “可执行单元” 的调用方式
##### 一句话
###### Runnable = 一个 “能被运行” 的标准接口
###### 任何东西只要继承 Runnable，就必须实现 run () /invoke () 方法。
##### 为什么需要统一调用方式？
###### 没有统一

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
> 类似Java里面，定义个调用方法
>
> invoke()
>
> call()
>
> transfer()
>
> doXXX()
>
> 五花八门，各自为政......
###### 规范统一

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
##### Runnable 接口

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
##### 能干嘛
###### 统一 AI 调用
- 不管你是什么功能，调用方式永远一样：永远 invoke () 就行。
- LLM → Runnable
- Prompt → Runnable
- Tool → Runnable
- Chain → Runnable
###### 可以随意拼接链条
- A 的输出 → 自动变成 B 的输入
  - A | B | C | D
- 像管道一样串起来！
  - chain = prompt | llm | parser | tool
#### LCEL
##### 是什么
###### LangChain 表达式语言<br>(LangChain Expression Language)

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
> # 典型的 LCEL 链式写法
>
> chain = prompt | model | output_parser
>
> # Chain 本身也是 Runnable，可以通过标准方法invoke继续调用它
>
> result = chain.invoke({"topic": "编程"})
##### 一句话
###### 可组合性
###### 通过 LCEL（| 运算符、RunnableSequence、RunnableParallel 等）快速拼接多个 Runnable 为复杂工作流，支持条件分支、并行执行等
### Chain结构
#### 我们称使用 LCEL 创建的 Runnable 为“链”，“链”本身就是 Runnable。
#### Chain结构主要由三部分构成
##### 提示词模板+大模型+结果结构化解析器
#### 管道运算符
##### LCEL 最具特色的语法符号。多个 Runnable 对象可以通过 | 串联起来，形成清晰的数据处理链
#### 公式
##### *[图片]*
##### 像管道一样串起来！
###### chain = prompt | llm | parser | tool
### 链式调用基础用法案例代码
#### 小复习Python lambda（匿名函数）

> [备注图片]
##### MyLambdaDemo.py

> #
>
> 以下的
>
> lambda
>
> 函数没有参数：
>
> f =
>
> lambda
>
> :
>
> "Hello, world!"
>
> print
>
> (f())
>
> #
>
> 输出
>
> : Hello, world!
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
> )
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
> ，并返回结果
>
> x =
>
> lambda
>
> a : a +
>
> 10
>
> print
>
> (x(
>
> 5
>
> ))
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
> )
>
> #
>
> 设置多个参数，参数使用逗号
>
> ,
>
> 隔开
>
> x =
>
> lambda
>
> a, b : a * b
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
> ))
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
> )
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
> 一起使用，以便在集合上执行操作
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
> ]squared =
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
> , numbers))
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
#### 在 LangChain（langchain_core.runnables）中，以 RunnableXXX 命名的核心类，目前官方稳定版约 15 种

> 从 langchain_core.runnables 导出的 RunnableXXX 完整列表
>
> Runnable（基接口）
>
> RunnableSerializable（可序列化基类）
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
##### 一句话总结
###### 基础：RunnableSerializable（父类）
###### 流程：Sequence（顺序）、Parallel（并行）、Branch（分支）
###### 函数：RunnableLambda
#### RunnableSequence-顺序链

> [备注图片]
##### LCEL_RunnableSequenceDemo.py
##### chain = a | b | c
###### 实际返回的就是 RunnableSequence 对象
###### 顺序执行：A 输出 → B 输入 → B 输出 → C 输入
##### 用 | 创建 RunnableSequence（最常用）
###### MyRunnableSequenceDemo.py

> from langchain_core.runnables import RunnableLambda# 两个简单函数（都是 RunnableSerializable）step1 = RunnableLambda(lambda x: x.upper())step2 = RunnableLambda(lambda x: x + "!!!")# 用 | 串联 → 自动生成 RunnableSequencechain = step1 | step2# 执行print(chain.invoke("hello"))# 输出：HELLO!!!# 查看类型print(type(chain))# <class 'langchain_core.runnables.base.RunnableSequence'>
#### RunnableBranch-分支链

> RunnableBranch 使用条件分支判断 (条件，Runnable) 对列表和默认分支进行初始化。就是if-elif-else
>
> 对输入进行操作时，
>
> 选择第一个计算结果为 True 的条件，并在输入上运行相应的 Runnable。
>
> 如果没有条件为 True，则在输入上运行默认分支。
##### LCEL_RunnableBranchDemo.py
#### RunnableParallel-并行链

> 在 Langchain 中，创建并行链（Parallel Chains），是指同时运行多个子链（Chain），
>
> 并在它们都完成后汇总结果。
>
> 这在以下场景中非常有用：
>
> 同时问多个问题并聚合结果
>
> 多个 model 同时工作取最优答案
>
> 多路径推理、多模态处理（如图片+文字）
##### LCEL_RunnableParallelDemo.py
##### LangGraph提前预告
#### RunnableLambda-函数链

> 函数转可执行链，
>
> 将普通Python函数融入Runnable流程
>
> RunnableLambda 是 LangChain 的一个包装器，它可以把一个普通的 Python 函数（lambda 或 def） 转换为一个 可执行的链（Runnable）。
>
> 然后我们就可以像对待模型、Prompt、Parser 一样，把它与其他组件用 | 运算符连接
##### LCEL_RunnableLambdaDemo.py
## 向量化和向量数据库
### 向量化及存储
#### 向量
##### 是什么

> [备注图片]
#### 文本视频图片.向量化
##### 向量化存储是什么

> [备注图片]
###### 官网-嵌入模型 (Embedding Model)
- https://docs.langchain.com/oss/python/integrations/text_embedding
- 说人话
    > [备注图片]
###### Embedding Store存储简介
- 翻译
    > [备注图片]
- 说人话
    > [备注图片]
###### 小总结

> [备注图片]
>
> [备注图片]
###### <br>Top integrations
- https://docs.langchain.com/oss/python/integrations/text_embedding#top-integrations
###### 案例1
- 维度
    > [备注图片]
- 如何确定相似
    > [备注图片]
###### 案例2
- 对比图片
    > [备注图片]
- 维度
    > [备注图片]
##### 小总结

> [备注图片]
>
> [备注图片]
#### 向量数据库
##### 是什么
###### 官网-向量存储(Vector Store)
- https://docs.langchain.com/oss/python/integrations/vectorstores
- 说人话
    > [备注图片]
###### 一种专门用于存储、管理和检索向量数据（即高维数值数组）的数据库系统。
###### 其核心功能是通过高效的索引结构和相似性计算算法，支持大规模向量数据的快速查询与分析，向量数据库维度越高，查询精准度也越高，查询效果也越好。
##### 下方是LangChain支持的向量数据库List清单
###### https://docs.langchain.com/oss/python/integrations/vectorstores
##### 下方是LangChain4J支持的向量数据库List清单
###### https://docs.langchain4j.dev/integrations/embedding-stores/
##### 下方是SpringAI支持的向量数据库List清单
###### https://docs.spring.io/spring-ai/reference/api/vectordbs.html
#### 能干嘛
##### 将文本、图像和视频转换为称为向量（Vectors）的浮点数数组在 VectorStore中，查询与传统关系数据库不同。它们执行相似性搜索，而不是精确匹配。当给定一个向量作为查询时，VectorStore 返回与查询向量“相似”的向量

> [备注图片]
##### 指征特点
###### 捕捉复杂的词汇关系（如语义相似性、同义词、多义词）
###### 向量嵌入为检索增强生成 (RAG) 应用程序提供支持
##### 小总结
###### 将文本映射到高维空间中的点，使语义相似的文本在这个空间中距离较近。
###### 例如，“肯德基”和”麦当劳”的向量可能会比”肯德基”和”新疆大盘鸡”的向量更接近
#### 知识谱图

> [备注图片]
#### 常用向量数据库
##### 官网
###### https://docs.langchain.com/oss/python/integrations/vectorstores#all-vector-stores
##### 包含但不限于

> [备注图片]
### Embedding 文本向量化
#### 是什么

> Embedding 是将文本字符串表示为向量（浮点数列表），通过计算向量之间的距离来衡量文本之间的相关性。
>
> 向量距离越小，表示文本之间的相关性越高；
>
> 距离越大，相关性越低。
>
> 常见的 Embedding 应用包括：
>
> 搜索：根据文本查询的相关性对结果进行排序
>
> 聚类：根据文本相似性将其分组
>
> 推荐：根据相关文本字符串推荐项目
>
> 异常检测：识别与其他内容相关性较低的异常点
>
> 多样性测量：分析相似性分布
>
> 分类：将文本字符串根据其最相似的标签进行分类
#### 入门案例
##### 官网
###### https://help.aliyun.com/zh/model-studio/use-bailian-in-langchain#e43d66bb40rpq
###### https://bailian.console.aliyun.com/cn-beijing/?tab=api#/api/?type=model&url=2587654

> [备注图片]
##### 代码
###### Text2Embedding_DashScopeHello.py
###### Text2Embedding_OpenAiHello.py
#### 阿里云百炼---文本嵌入模型（Embedding Model）
##### 案例代码
###### Text2Embedding_DashScope.py
###### Text2Embedding_DashScopePro.py
###### Text2Embedding_OpenAIEmbeddings.py
### 下载Docker Desktop
#### https://www.docker.com/products/docker-desktop/

> [备注图片]
### Embedding 文本向量化存入向量数据库-Redis版
#### 用redisStack作为向量存储
##### https://docs.langchain.com/oss/python/integrations/vectorstores/redis
##### RedisStack是什么

> [备注图片]
###### *[图片]*
##### RedisStack相比原生 Redis 的优势

> [备注图片]
##### RedisStack核心组件
###### RediSearch：
- 提供全文搜索能力，支持复杂的文本搜索、聚合和过滤，以及向量数据的存储和检索
###### RedisJSON：
- 原生支持JSON数据的存储、索引I和查询，可高效存储和操作嵌套的JSON文档。
###### RedisGraph：
- 支持图数据模型，使用Cypher查询语言进行图遍历查询。
###### RedisBloom:
- 支持 Bloom、Cuckoo、Count-Min Sketch等概率数据结构。
##### 一句话(重要)
###### RedisStack = 原生Redis + 搜索 + 图 + 时间序列 + JSON + 概率结构 + 可视化工具 + 开发框架支持
##### RedisStack安装
###### docker run -d --name redis-stack-server -p 6379:6379 redis/redis-stack-server
#### 案例代码
##### Redis向量数据库config检查
###### RedisEnvCheck.py
##### EmbeddingStoreRedis.py
##### EmbeddingStoreRedisV2.py
#### 命令辅助

> [备注图片]
#### 动嘴编程

> 我当前在用 LangChain 做 RAG 项目，需要一个新的向量库集成。
>
> 请帮我写 EmbeddingStoreRedis0528.py，放在 07_embedding 目录下，功能如下：
>
> 【场景】将本地文档向量化后存入 Redis，支持基础检索与带分值检索
>
> 【向量模型】DashScopeEmbeddings（阿里云通义）
>
> 【向量库】Redis
>
> 【API Key】aliQwen-api
>
> 【索引名】比如:redis_0528_index
>
> 【检索方式】simple_search / search_with_score / update_demo / del_all
>
> 请严格参考 EmbeddingStoreRedisV2.py 的代码结构，包括：
>
> - import 组织方式
>
> - 函数签名风格
>
> - 中文注释和打印格式
>
> - __name__ == "__main__" 的演示串联
### Embedding 文本向量化存入向量数据库-Milvus版（家庭作业）
#### milvus官网
##### https://milvus.io/zh
##### 标准中文译名：米尔维斯
###### *[图片]*
#### 在Docker中运行Milvus命令步骤
##### 在 Docker 中运行 Milvus（Windows）
###### https://milvus.io/docs/zh/install_standalone-windows.md

> [备注图片]
##### 步骤
###### 在管理员模式下右击并选择以管理员身份运行，打开 Docker Desktop，开启一个docker服务
###### 下载安装脚本并将其保存为standalone.bat

> 一定要在PowerShell模式下执行如下命令：
>
> 一定要在PowerShell模式下执行如下命令：
>
> 一定要在PowerShell模式下执行如下命令：
>
> Invoke-WebRequest https://raw.githubusercontent.com/milvus-io/milvus/refs/heads/master/scripts/standalone_embed.bat -OutFile standalone.bat
>
> [备注图片]
###### 运行下载的脚本，首次执行会先去下载镜像，之后将 Milvus 作为 Docker 容器启动
- .\standalone.bat start
    > [备注图片]
##### 说明

> 运行安装脚本后，包含以下内容：·名为Milvus-standalone的docker容器已在19530端口启动。·嵌入式etcd与Milvus安装在同一个容器中服务端口为2379。其配置文件被映射到当前文件夹中的embedEtcd.yaml。Milvus数据卷映射到当前文件夹中的volumes/milvus。
>
> [备注图片]
#### Milvus客户端图形化工具
##### 官网
###### https://github.com/zilliztech/attu/tags
##### 直接运行exe连接上本地Milvus向量数据库
###### 1

> [备注图片]
###### 2

> [备注图片]
#### Milvus数据模型

> [备注图片]
#### 代码步骤
##### pip install pymilvus
##### 见工程代码
## Tools (Function Calling)工具调用
### 不调用如何

> [备注图片]
#### 虽然大模型具备强大的语言理解和生成能力，但它本质上是静态的、不可交互的
##### 不具备访问数据库、调用 API 的能力
##### 不能执行代码或文件操作
##### 无法实时访问互联网或动态数据等
### 官网
#### LangChain
##### https://docs.langchain.com/oss/python/langchain/tools
#### LangChain内置工具列表
##### https://docs.langchain.com/oss/python/integrations/tools
#### SpringAI
##### https://docs.spring.io/spring-ai/reference/api/tools.html
#### SpringAI Alibba

> [备注图片]
##### https://java2ai.com/docs/1.0.0.2/tutorials/basics/tool-calling/?spm=5176.29160081.0.0.2856aa5cgvn0gm
#### 一句话
##### LLM的外部utils工具类
### 是什么
#### 通过 Tool（工具）机制，可以让模型具备“调用外部函数”的能力，使其能够与外部系统、API 或自定义函数交互，从而完成仅靠文本生成无法实现的任务
#### 重要提示:
##### ToolCalling(也称为FunctionCalling)它允许大模型与一组API或工具进行交互，将 LLM 的智能与外部工具或 API无缝连接，从而增强大模型其功能。
##### LLM本身并不执行函数,它只是指示应该调用哪个函数以及如何调用
### 能干嘛
#### 访问实时数据
##### 不调用如何

> [备注图片]
#### 执行某种工具类/辅助类操作
##### 大语言模型(LLMs)不仅仅是文本生成的能手,它们还能触发并调用第3方函数，比如发邮件/查询微信/调用支付宝/查看顺丰快递单据号等等......
### 怎么玩
#### 工作流程

> [备注图片]
### 自定义 Tool
#### 使用@tool装饰器

> [备注图片]
#### Tool 常用属性

> [备注图片]
>
> [备注图片]
#### 基础案例 ，小试牛刀
##### 01_Tool_AddNumberHello.py

> from langchain.tools import tool@tooldef add_number(a: int, b: int) -> int:    """两个整数相加"""    return a + bprint(f"{add_number.name=}\n{add_number.description=}\n{add_number.args=}")# add_number.name='add_number'# add_number.description='两个整数相加'# add_number.args={'a': {'title': 'A', 'type': 'integer'}, 'b': {'title': 'B', 'type': 'integer'}}result = add_number.invoke({"a": 1, "b": 12})print(result)
##### Pydantic 说明

> [备注图片]
>
> Pydantic = “类型注解 + 自动校验 + 转换”神器，让 Python 在运行时也能享受“静态类型”的安全感。
###### 一句话
- Pydantic = “类型注解 + 自动校验 + 转换”神器，让 Python 在运行时也能享受“静态类型”的安全感。
###### 02_PydanticDemo.py

> from pydantic import BaseModel, ValidationError, StrictIntclass User(BaseModel):    id: int    name: str    age: int = 0  # 可给默认值try:    # 自动把字符串转成 int    u = User(id="41", name="z3") #  自动把字符串转成 int，可以通融。id: intexcept ValidationError as e:    print(e)print(u.id, type(u.id))  # 42 <class 'int'>print()print("#"*30)print()class User2(BaseModel):    id: StrictInt  # 改用严格整数类型，拒绝类型转换    name: str    age: int = 0  # 可给默认值try:    User2(id="abc", name="Bob") # 传错类型就报错 id: StrictIntexcept ValidationError as e:    print(e)"""1 validation error for User2idInput should be a valid integer [type=int_type, input_value='abc', input_type=str]"""
##### 03_Tool_AddNumberPro.py

> from langchain.tools import tool'''使用@tool装饰器装饰器默认使用函数名称作为工具名称，但可以通过参数name_or_callable 来覆盖此设置。同时，装饰器将使用函数的文档字符串作为工具的描述，因此函数必须提供文档字符串''''''需求：定义了一个名为add_number的工具函数，用于执行两个整数相加操作。主要功能包括：使用Pydantic定义参数模型FieldInfo，指定两个整数参数a和b通过@tool装饰器将函数注册为LangChain工具，绑定参数schema打印工具的元信息（名称、参数、描述等）并调用工具执行加法运算并输出结果'''from langchain_core.tools import toolfrom loguru import loggerfrom pydantic import BaseModel, Field# 使用Pydantic定义参数模型FieldInfo，指定两个整数参数a和b'''public class FieldInfo {    private final int a;//第1个参数    private final int b;//第2个参数    public FieldInfo(int a, int b) {        this.a = a;        this.b = b;    }    //=====getter=====}'''class FieldInfo(BaseModel):    """    定义加法运算所需的参数信息    """    a: int = Field(description="第1个参数")    b: int = Field(description="第2个参数")# 通过args_schema定义参数信息，也可以定义name、description、return_direct参数@tool(args_schema=FieldInfo)def add_number(a: int, b: int) -> int:    return a + b# 打印工具的基本信息logger.info(f"name = {add_number.name}")logger.info(f"args = {add_number.args}")logger.info(f"description = {add_number.description}")logger.info(f"return_direct = {add_number.return_direct}")# 调用工具执行加法运算res = add_number.invoke({"a": 1, "b": 2})logger.info(res)
### 天气助手开发---实战案例
#### Tool calling 原理

> 在发送信息给大模型的时候，携带着“工具”列表，这些工具列表代表着大模型能使用的工具。当大模型遇到用户提出的问题时，会先思考是否应该调用工具解决问题，如果需要调用工具，和普通消息不同，这种情况下会返回“function_call”类型的消息，请求方根据返回结果调用对应的工具得到工具输出，然后将之前的信息加上工具输出的信息一起发送给大模型，让大模型整合起来综合判断给出结果。
>
> [备注图片]
#### 需求

> 实现了一个天气查询功能。通过调用OpenWeather API获取指定城市的实时天气数据，并将结果以自然语言形式输出。
>
> 主要步骤包括构建请求、发送HTTP请求、解析JSON响应并格式化为易读的中文描述
>
> 登录https://home.openweathermap.org/api_keys，免费获取API Key，并写入.env文件中，方便后续进行天气查询。
##### 天气免费官网
###### https://openweathermap.org/
#### 定义工具
##### QueryWeatherTool.py

> import randomfrom langchain_core.tools import toolimport jsonimport osimport httpx@tooldef get_weather(loc):    """    查询即时天气函数    :param loc: 必要参数，字符串类型，用于表示查询天气的具体城市名称。                注意，中国的城市需要用对应城市的英文名称代替，例如如果需要查询北京市天气，                则 loc 参数需要输入 'Beijing'/'shanghai'。    :return: OpenWeather API 查询即时天气的结果。具体 URL 请求地址为：             https://home.openweathermap.org/users/sign_in。             返回结果对象类型为解析之后的 JSON 格式对象，并用字符串形式进行表示，             其中包含了全部重要的天气信息。    """    # Step 1. 构建请求 URL    url = "https://api.openweathermap.org/data/2.5/weather"    # Step 2. 设置查询参数，包括城市名、API Key、单位和语言    # 程序没错，但是实际偶尔会有调用不成功的情况    params = {        "q": loc,        "appid": os.getenv("OPENWEATHER_API_KEY"),  # 从环境变量中读取 API Key        #"appid": "fc19f7b552b4c1ae467e36fe69556668",  # 从环境变量中读取 API Key        "units": "metric",  # 使用摄氏度        "lang": "zh_cn"  # 输出语言为简体中文    }    # Step 3. 发送 GET 请求获取天气数据 @GetMapping    response = httpx.get(url, params=params, timeout=30)    # Step 4. 解析响应内容为 JSON 并序列化为字符串返回    data = response.json()    #print(json.dumps(data))    return json.dumps(data)# 测试cityList = ["beijing", "shanghai", "chengdu", "guangzhou"]targetCity = random.choice(cityList)result = get_weather.invoke(targetCity)print(result)# 网络报错，多调试几次或者等。。。。。。# httpx.ConnectTimeout: [WinError 10060] 由于连接方在一段时间后没有正确答复或连接的主机没有反应，连接尝试失败。
#### 大模型调用 Tool
##### 04_LLMQueryWeatherDemo.py

> import osfrom langchain_core.output_parsers import JsonOutputKeyToolsParser, StrOutputParserfrom langchain_core.prompts import PromptTemplatefrom langchain_openai import ChatOpenAIfrom loguru import loggerfrom QueryWeatherTool import get_weather# 初始化大语言模型实例，使用 qwen3:14b 模型llm = ChatOpenAI(    model="qwen-plus",    api_key=os.getenv("aliQwen-api"),    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")# 将模型与工具绑定，使其能够调用 get_weather 工具llm_with_tools = llm.bind_tools([get_weather])# 创建解析器，用于提取工具调用结果中的 JSON 数据parser = JsonOutputKeyToolsParser(key_name=get_weather.name, first_tool_only=True)# 构建工具调用链：模型 -> 解析器 -> 调用天气工具get_weather_chain = llm_with_tools | parser | get_weather# print(get_weather_chain.invoke("你好， 请问北京的天气怎么样？"))# 定义输出提示模板，将 JSON 天气数据转换为自然语言描述output_prompt = PromptTemplate.from_template(    """你将收到一段 JSON 格式的天气数据{weather_json}，请用简洁自然的方式将其转述给用户。    以下是天气 JSON 数据：    请将其转换为中文天气描述，例如：    “北京现在天气：多云，气温 28℃，体感有点闷热（约 32℃），湿度 75%，微风（东南风 2 米/秒），    能见度很好，大约 10 公里。建议穿短袖短裤。适合做户外运动。"    """)# 创建字符串输出解析器output_parser = StrOutputParser()# 构建最终输出链：提示模板 -> 模型 -> 输出解析器output_chain = output_prompt | llm | output_parser# 构建完整的处理链：天气查询链 ->将天气数据包装为字典格式 -> 输出链full_chain = get_weather_chain | (lambda x: {"weather_json": x}) | output_chain# 执行完整链路，查询上海天气并打印结果result = full_chain.invoke("请问北京今天的天气如何？")logger.info(result)
## 检索增强生成RAG
### RAG (Retrieval-Augmented Generation)<br>检索增强生成
### 是什么
#### 官网
##### https://docs.langchain.com/oss/python/integrations/retrievers
##### RAG (Retrieval-Augmented Generation)
###### RAG

> [备注图片]
>
> LLM 的知识仅限于它所接受的训练数据。如果你想让一个 LLM 了解特定领域的知识或专有数据，你可以
###### What is RAG

> [备注图片]
>
> [备注图片]
>
> 幻觉？？？
- 幻觉
  - 已读乱回
  - 已读不回
  - 似是而非
#### 核心设计理念
##### RAG技术就像给AI大模型装上了「实时百科大脑」，为了让大模型获取足够的上下文，以便获得更加广泛的信息源，通过先查资料后回答的机制，让AI摆脱传统模型的”知识遗忘和幻觉回复”困境
#### 一句话
##### 类似考试时有不懂的，给你准备了小抄。
### 能干嘛
#### 通过引入外部知识源来增强LLM的输出能力，传统的LLM通常基于其训练数据生成响应，但这些数据可能过时或不够全面。RAG允许模型在生成答案之前，从特定的知识库中检索相关信息，从而提供更准确和上下文相关的回答
### 怎么玩
#### *[图片]*
#### RAG 流程分为两个不同的阶段：索引和检索
##### Index

> [备注图片]
>
> [备注图片]
##### Retrieval

> [备注图片]
### RAG文本处理核心知识
#### LangChain组件

> LangChain 框架提供了丰富的组件帮助我们搭建 RAG 应用，核心组件的介绍：
>
> [备注图片]
#### RAG标准流程
##### 在RAG准备阶段，LangChain通过文档加载器对各种格式的文档进行加载，转换为LangChain中的文档对象
##### 对文档对象进行分割，根据分割规则，分割成文档片段
##### 将文档片段通过文本嵌入模型组件，转换为向量，通过向量数据库组件，保存到向量数据库
##### 在RAG的使用阶段，用户首先提出问题，使用文本嵌入模型组件，将提问文本转换为向量数据，通过向量数据库检索器组件，进行相似性检索，返回关联的文本片段
##### 将相关的文档片段内容渲染到提示词模板中，作为提问问题的上下文传递给大模型，在上下文里做“阅读-理解-整合-生成”，最后把整理好的答案返回给用户
##### 总结
###### RAG的核心卖点正是让生成模型利用检索到的外部知识再做一次深加工，从而给出连贯、准确且带引用的回答

> [备注图片]
#### 文档加载器
##### https://docs.langchain.com/oss/python/integrations/document_loaders
##### 用于将各种格式的文档转换为Document对象
##### 常用的LangChain文档加载器

> [备注图片]
##### Document loaders Interface

> 每一个文档加载器都有自己特定的参数和方法，但它们有一个统一的load()方法来完成文档的加载，
>
> load()方法会返回一个Document类的对象列表，因为这些文档加载器都继承自BaseLoader基类
>
> [备注图片]
###### 代码继承关系

> [备注图片]
>
> [备注图片]
##### Document文档类

> 文档加载器无论从什么来源进行文档加载，最终都是为了将文档信息解析为Document对象，
>
> Document类中，主要包含两个重要属性：
>
> page_content：表示文档的内容，类型是字符串
>
> metadata ：与文档本身无关的元数据信息。可以保存文档 ID、文件名等任意信息，类型是字典
>
> [Document(metadata={'source': 'assets/sample.txt'}, page_content='LangChain 是一个用于构建基于大语言模型（LLM）应用的开发框架，旨在帮助开发者更高效地集成、管理和增强大语言模型的能力，构建端到端的应用程序。它提供了一套模块化工具和接口，支持从简单的文本生成到复杂的多步骤推理任务。')]
##### 文档加载器-代码案例
###### *[图片]*
- *[图片]*
#### 文本分割器
##### https://docs.langchain.com/oss/python/integrations/splitters
##### 为什么分割
###### 文档太大，一口吞不下
###### 文档太大，Token太费钱+有限制
##### LangChain提供了多种文本分割器，常用切分策略

> [备注图片]
>
> 大部分文本分割器都继承自TextSplitter基类，该基类定义了分割文本的核心方法：
>
> split_text()：将文本字符串分割成字符串列表
>
> split_documents()：将Document对象列表分割成更小文本片段的Document对象列表
>
> create_documents()：通过字符串列表创建Document对象
##### RecursiveCharacterTextSplitter(递归字符文本切分器)
###### 构造函数几个核心参数

> [备注图片]
###### 分割文本-案例代码
- 使用split_text()方法进行文本分割
- RecursiveTextSplitter.py
###### 分割文档对象-案例代码
- RecursiveCharacterTextSplitter不仅可以分割纯文本，还可以直接分割Document对象
- pip install python-magic-bin
- RecursiveDocumentSplitter.py
### 案例代码
#### 读取文档存入redis
##### RedisVectorStore.py
#### 查找向量数据库redis做相似比较分数
##### RedisVectorStore_SimilaritySearch.py
#### 需求说明
##### 某系统涉及后续自动化维护，需要根据响应码让大模型启动自迭代/自维护模式
##### 《alibaba-java.docx》
##### 需求
###### AI智能运维助手，通过提供的错误编码，给出异常解释辅助运维人员更好的定位问题和维护系统
###### LangChain+阿里百炼嵌入模型text-embedding-v3+向量数据库RedisStack+DeepSeek来实现RAG功能。
##### 案例代码
###### before
- # 没有使用RAG，直接查询大模型，出现歧义
###### after
- AIOM_Assistant.py
## MCP(模型上下文协议Model Context Protocol)
### 为什么会有MCP出现，之前痛点是什么

> [备注图片]  [备注图片]
### 钢铁侠:"贾维斯是我最好的伙伴! "

> [备注图片]
>
> [备注图片]
#### 为什么需要 MCP 呢？

> [备注图片]
### MCP入门概念
#### 是什么
##### MCP自身协议官网

> [备注图片]
>
> [备注图片]
###### https://modelcontextprotocol.io/introduction
##### LangChain支持MCP协议官网
###### https://docs.langchain.com/oss/python/langchain/mcp
###### https://docs.langchain.com/oss/python/langchain/mcp#custom-servers
##### 一句话
###### 大模型版的OpenFeign，OpenFeign用于微服务之间通讯，MCP用于大模型之间通讯

> MCP就像是AI世界的"万能适配器"。想象你有很多不同类型的服务和数据库，每个都有自己独特的"说话方式"。AI需要和这些服务交流时就很麻烦因为要学习每个服务的"语言"。MCP解决了这个问题 - 它就像一个统一的翻译官，让AI只需学一种"语言"就能和所有服务交流。这样开发者不用为每个服务单独开发连接方式，AI也能更容易获取它需要的信息。如果你是一个后端同学，那么应该接触或听说过gRPC。gRPC通过标准化的通信方式可以实现不同语言开发的服务之间进行通信，那么MCP专门为AI模型设计的"翻译官和接口管理器"，让AI能以统一方式与各种应用或数据源交互。
#### 能干嘛
##### 提供了一种标准化的方式来连接 LLMs 需要的上下文，MCP 就类似于一个 Agent 时代的 Type-C协议，希望能将不同来源的数据、工具、服务统一起来供大模型调用
###### 合久必分<br>分久必合
- 分
    > [备注图片]
- 合
    > [备注图片]
###### 小总结

> MCP 厉害的地方在于，不用重复造轮子。
>
> 过去每个软件（比如微信、Excel）都要单独给 AI 做接口，
>
> 现在 MCP 统一了标准，就像所有电器都用 USB-C 充电口，AI 一个接口就能连接所有工具
##### MCP就是比FunctionCalling的更高一级抽像，也是实现智能体Agent的基础
###### 举个栗子
- 工作流程
    > [备注图片]
- 解释
    > [备注图片]
#### 怎么玩
##### 调用上万个通用的MCP
###### https://mcp.so/zh

> [备注图片]
###### 多说一句，自己本地搭建mcp客户端/服务端案例，P用没有，直接实战调用大厂真实对外暴露的服务
### MCP架构知识
#### MCP遵循<br>客户端-服务器架构<br>包含以下几个核心部分

> [备注图片]
##### MCP 主机（MCP Hosts）：发起请求的 AI 应用程序，比如聊天机器人、AI 驱动的 IDE 等。
##### MCP 客户端（MCP Clients）：在主机程序内部，与 MCP 服务器保持 1:1 的连接。
##### MCP 服务器（MCP Servers）：为 MCP 客户端提供上下文、工具和提示信息。
##### 本地资源（Local Resources）：本地计算机中可供 MCP 服务器安全访问的资源，如文件、数据库。
##### 远程资源（Remote Resources）：MCP 服务器可以连接到的远程资源，如通过 API 提供的数据
#### 在MCP通信协议中，一般有两种模式

> [备注图片]
##### STDIO(标准输入/输出)
###### 支持标准输入和输出流进行通信，主要用于本地集成、命令行工具等场景
##### SSE (Server-Sent Events)
###### 支持使用 HTTP POST 请求进行服务器到客户端流式处理，以实现客户端到服务器的通信
##### 两者对比

> [备注图片]
### 案例实战
#### 本案例必须跑在python3.12.7及以下版本
#### pip install langchain-mcp-adapters
#### mcp服务端
##### McpServer.py

> import jsonimport osimport httpxfrom mcp.server.fastmcp import FastMCPfrom loguru import logger# 创建FastMCP实例，用于启动天气服务器SSE服务mcp = FastMCP("WeatherServerSSE", host="0.0.0.0", port=8000)@mcp.tool()def get_weather(city: str) -> str:    """    查询指定城市的即时天气信息。    参数 city: 城市英文名，如 Beijing    返回: OpenWeather API 的 JSON 字符串    """    url = "https://api.openweathermap.org/data/2.5/weather"    params = {        "q": city,        "appid": os.getenv("OPENWEATHER_API_KEY"),        "units": "metric",        "lang": "zh_cn"    }    resp = httpx.get(url, params=params, timeout=10)    data = resp.json()    logger.info(f"查询 {city} 天气结果：{data}")    return json.dumps(data, ensure_ascii=False)if __name__ == "__main__":    logger.info("启动 MCP SSE 天气服务器，监听 http://0.0.0.0:8000/sse")    # 运行MCP客户端，使用Server-Sent Events(SSE)作为传输协议    mcp.run(transport="sse")'''核心重点：202 Accepted 状态码的意义（结合 MCP SSE 场景）HTTP 202 状态码和常见的200 OK有本质区别，适配 MCP SSE 的流式处理特性：200 OK：请求已处理完成，服务端立即返回最终结果（适合一次性请求 - 响应的场景，比如普通接口查询）；202 Accepted：请求已接收并受理，服务端会在后台处理（比如调用天气工具、执行 MCP 指令），处理完成后通过 SSE 流将结果推送给客户端（适合耗时 / 流式处理的场景，这正是 MCP SSE 服务的设计逻辑）。'''
#### mcp配置文件
##### mcp.json

> {  "mcpServers": {    "weather": {      "url": "http://127.0.0.1:8000/sse",      "transport": "sse"    },    "fetch": {      "command": "uvx",      "args": [        "mcp-server-fetch"      ],      "transport": "stdio"    }  }}
###### 解释
- 一个是本地网络服务（天气）
    > Weather 服务（SSE 模式）
    > "weather": {  "url": "http://127.0.0.1:8000/sse",  "transport": "sse"}
    > transport: "sse": 使用 Server-Sent Events 传输方式，通过 HTTP 长连接通信
    > url: 服务运行在本地 8000 端口，/sse 端点提供流式事件接口
    > 适用场景: 独立运行的服务、远程服务器、需要长期保持连接的工具
- 一个是命令行网页抓取工具
    > Fetch 服务（STDIO 模式）
    > "fetch": {  "command": "uvx",  "args": ["mcp-server-fetch"],  "transport": "stdio"}
    > transport: "stdio": 使用 标准输入输出 传输方式，通过进程间通信
    > command: "uvx": 使用 uvx（Python 包运行器，类似 npx）启动服务
    > args: 运行 mcp-server-fetch 包，这是一个用于抓取网页内容的 MCP 服务器
    > 适用场景: 本地轻量级工具、命令行程序、无需网络端点的服务
###### 作用
- 调用 weather 服务获取天气数据
- 调用 fetch 服务抓取并解析网页内容（让 AI 能阅读链接）
#### mcp客户端
##### McpClient_DeepSeekV4.py
##### 首次启动

> [备注图片]
#### 测试
##### 问题1
###### 调用mcp
- 北京天气如何
##### 问题2
###### 调用fetch
- https://github.langchain.ac.cn/langgraph/reference/mcp/总结这篇文档
### 小复习
#### Tool Calling，为了让大模型使用Utils工具
#### RAG，为了让大模型获取足够的上下文
#### MCP，为了让大模型之间的调用
##### 1

> [备注图片]
##### 2

> [备注图片]
##### 3

> [备注图片]
#### MCP-java版
##### https://www.bilibili.com/video/BV1pvWGznEqh?spm_id_from=333.788.videopod.sections&vd_source=f3f60f7acbef49d38b97c4d660d439fc&p=74
##### 74-80集
## Agent智能体
### Agent 运行逻辑总体概述

> [备注图片]
### LangChain、LangGraph、DeepAgent 到底差在哪？

> [备注图片]
#### 1. LangChain 是你设计好每一步让它按顺序走；
#### 2. LangGraph 是你画好流程图它按图索骥、还能回头重试；
#### 3. DeepAgent 则是你说个目标，它自己拆任务、安排子 Agent、反思改进——你根本不用管中间过程。
#### 总结

> [备注图片]
##### https://docs.langchain.com/oss/python/deepagents/overview
### Agent智能体
#### Tool VS Agent
##### Langchain 中的 Tool 和 Agent 是两个不同层次的概念，各自承担不同的职责
#### Tool
##### 一句话
###### Tool：工具 = 能力的封装
##### Tool是一个可调用的函数，它封装了一个具体的能力，<br>类似Java中的Util工具类
###### 调用搜索引擎
###### 查询数据库
###### 运行 Python 代码
###### 调用 API
##### 结论
###### Tool 本身没有决策能力，它只是被动地等待被调用。
#### Agent
##### 一句话
###### Agent：决策者 = 如何使用这些能力
##### Agent 是一个决策引擎
###### 决定什么时候调用哪个 Tool
###### 根据上下文决定下一步做什么
###### 处理 Tool 返回的结果并决定是否需要继续调用其他 Tool
##### 结论
###### Agent 的核心是 推理 + 行动（Reason + Act），也就是 ReAct 模式

> [备注图片]
##### *[图片]*

> [备注图片]
>
> [备注图片]
#### 为什么有了 Tool 还需要 Agent

> [备注图片]
#### Tool 与 Agent 关系

> [备注图片]
>
> Tool 就像“工具箱里的螺丝刀、锤子”
>
> Agent就像“一个有判断力的工匠”，他知道什么时候用螺丝刀，什么时候用锤子，甚至知道先用螺丝刀再用锤子。
### 演变过程
#### 两版本对比

> [备注图片]
#### 第一个智能体组装

> [备注图片]
#### Agent工作原理V1.0

> 最下面还有笔记
>
> [备注图片]  [备注图片]
### 案例代码
#### 工具+判断
##### AgentSmartSelectV1.0.py
#### React【思考(Reasoning)+行动(Acting)】
##### 是什么

> 智能体 Agent中的 ReAct 框架
>
> ReAct 框架的本质，是用统一的自然语言格式，把「思考（Reasoning）」和「行动（Acting）」拉到台面上，
>
> 让我们既能让模型自己规划步骤、调用工具，又能清晰地观察和调试整个过程。
>
> 从工程视角，它是实现可控、可解释、多步智能体的一个干净范式；
>
> 从研究视角，它提供了一扇窗，让我们能真正「看见」大模型在复杂任务中的决策轨迹。
##### Agent搭建流程

> [备注图片]
##### AgentReact.py
#### A2A2A
##### 见代码
###### Agent2AgentV3.py
