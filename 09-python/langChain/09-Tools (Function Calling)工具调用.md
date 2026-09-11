---
title: "Tools (Function Calling)工具调用"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# Tools (Function Calling)工具调用

![](LangChain速通实战_附件/img/img_0125.png)

## 不调用如何

> ![](LangChain速通实战_附件/img/img_0126.png)
>
### 虽然大模型具备强大的语言理解和生成能力，但它本质上是静态的、不可交互的
#### 不具备访问数据库、调用 API 的能力
#### 不能执行代码或文件操作
#### 无法实时访问互联网或动态数据等

## 官网
### LangChain
#### https://docs.langchain.com/oss/python/langchain/tools
### LangChain内置工具列表
#### https://docs.langchain.com/oss/python/integrations/tools
### SpringAI
#### https://docs.spring.io/spring-ai/reference/api/tools.html
### SpringAI Alibba

> ![](LangChain速通实战_附件/img/img_0127.png)
>
#### https://java2ai.com/docs/1.0.0.2/tutorials/basics/tool-calling/?spm=5176.29160081.0.0.2856aa5cgvn0gm
### 一句话
#### LLM的外部utils工具类

## 是什么
### 通过 Tool（工具）机制，可以让模型具备“调用外部函数”的能力，使其能够与外部系统、API 或自定义函数交互，从而完成仅靠文本生成无法实现的任务
### 重要提示:
#### ToolCalling(也称为FunctionCalling)它允许大模型与一组API或工具进行交互，将 LLM 的智能与外部工具或 API无缝连接，从而增强大模型其功能。
#### LLM本身并不执行函数,它只是指示应该调用哪个函数以及如何调用

## 能干嘛
### 访问实时数据
#### 不调用如何

> ![](LangChain速通实战_附件/img/img_0128.png)
>
### 执行某种工具类/辅助类操作
#### 大语言模型(LLMs)不仅仅是文本生成的能手,它们还能触发并调用第3方函数，比如发邮件/查询微信/调用支付宝/查看顺丰快递单据号等等......

## 怎么玩
### 工作流程

> ![](LangChain速通实战_附件/img/img_0129.png)
>

## 自定义 Tool
### 使用@tool装饰器

> ![](LangChain速通实战_附件/img/img_0130.png)
>
### Tool 常用属性

> ![](LangChain速通实战_附件/img/img_0131.png)
>
> ![](LangChain速通实战_附件/img/img_0132.png)
>
### 基础案例 ，小试牛刀
#### 01_Tool_AddNumberHello.py

> from langchain.tools import tool<br><br>@tool<br>def add_number(a: int, b: int) -> int:<br>    """两个整数相加"""<br>    return a + b<br><br>print(f"{add_number.name=}\n{add_number.description=}\n{add_number.args=}")<br># add_number.name='add_number'<br># add_number.description='两个整数相加'<br># add_number.args={'a': {'title': 'A', 'type': 'integer'}, 'b': {'title': 'B', 'type': 'integer'}}<br><br>result = add_number.invoke({"a": 1, "b": 12})<br>print(result)<br><br><br>
>
#### Pydantic 说明

> ![](LangChain速通实战_附件/img/img_0133.png)
>
> <br>
>
> Pydantic = “类型注解 + 自动校验 + 转换”神器，让 Python 在运行时也能享受“静态类型”的安全感。
>
##### 一句话
###### Pydantic = “类型注解 + 自动校验 + 转换”神器，让 Python 在运行时也能享受“静态类型”的安全感。
##### 02_PydanticDemo.py

> from pydantic import BaseModel, ValidationError, StrictInt<br><br><br>class User(BaseModel):<br>    id: int<br>    name: str<br>    age: int = 0  # 可给默认值<br>try:<br>    # 自动把字符串转成 int<br>    u = User(id="41", name="z3") #  自动把字符串转成 int，可以通融。id: int<br>except ValidationError as e:<br>    print(e)<br>print(u.id, type(u.id))  # 42 <class 'int'><br><br>print()<br>print("#"*30)<br>print()<br><br><br>class User2(BaseModel):<br>    id: StrictInt  # 改用严格整数类型，拒绝类型转换<br>    name: str<br>    age: int = 0  # 可给默认值<br><br>try:<br>    User2(id="abc", name="Bob") # 传错类型就报错 id: StrictInt<br>except ValidationError as e:<br>    print(e)<br>"""<br>1 validation error for User2<br>id<br>Input should be a valid integer [type=int_type, input_value='abc', input_type=str]<br>"""<br><br><br>
>
#### 03_Tool_AddNumberPro.py

> from langchain.tools import tool<br><br>'''<br>使用@tool装饰器<br>装饰器默认使用函数名称作为工具名称，但可以通过参数name_or_callable 来覆盖此设置。<br>同时，装饰器将使用函数的文档字符串作为工具的描述，因此函数必须提供文档字符串<br>'''<br><br>'''<br>需求：<br>定义了一个名为add_number的工具函数，用于执行两个整数相加操作。主要功能包括：<br><br>使用Pydantic定义参数模型FieldInfo，指定两个整数参数a和b<br>通过@tool装饰器将函数注册为LangChain工具，绑定参数schema<br>打印工具的元信息（名称、参数、描述等）并调用工具执行加法运算并输出结果<br>'''<br>from langchain_core.tools import tool<br>from loguru import logger<br>from pydantic import BaseModel, Field<br><br># 使用Pydantic定义参数模型FieldInfo，指定两个整数参数a和b<br>'''<br>public class FieldInfo {<br>    private final int a;//第1个参数<br>    private final int b;//第2个参数<br>    public FieldInfo(int a, int b) {<br>        this.a = a;<br>        this.b = b;<br>    }<br>    //=====getter=====<br>}<br>'''<br><br><br>class FieldInfo(BaseModel):<br>    """<br>    定义加法运算所需的参数信息<br>    """<br>    a: int = Field(description="第1个参数")<br>    b: int = Field(description="第2个参数")<br><br><br># 通过args_schema定义参数信息，也可以定义name、description、return_direct参数<br>@tool(args_schema=FieldInfo)<br>def add_number(a: int, b: int) -> int:<br>    return a + b<br><br><br># 打印工具的基本信息<br>logger.info(f"name = {add_number.name}")<br>logger.info(f"args = {add_number.args}")<br>logger.info(f"description = {add_number.description}")<br>logger.info(f"return_direct = {add_number.return_direct}")<br><br># 调用工具执行加法运算<br>res = add_number.invoke({"a": 1, "b": 2})<br>logger.info(res)<br><br><br>
>

## 天气助手开发---实战案例
### Tool calling 原理

> 在发送信息给大模型的时候，携带着“工具”列表，这些工具列表代表着大模型能使用的工具。当大模型遇到用户提出的问题时，会先思考是否应该调用工具解决问题，如果需要调用工具，和普通消息不同，这种情况下会返回“function_call”类型的消息，请求方根据返回结果调用对应的工具得到工具输出，然后将之前的信息加上工具输出的信息一起发送给大模型，让大模型整合起来综合判断给出结果。
>
> <br>
>
> ![](LangChain速通实战_附件/img/img_0134.png)
>
### 需求

> 实现了一个天气查询功能。通过调用OpenWeather API获取指定城市的实时天气数据，并将结果以自然语言形式输出。
>
> <br>
>
> 主要步骤包括构建请求、发送HTTP请求、解析JSON响应并格式化为易读的中文描述
>
> 登录https://home.openweathermap.org/api_keys，免费获取API Key，并写入.env文件中，方便后续进行天气查询。
>
#### 天气免费官网
##### https://openweathermap.org/
### 定义工具
#### QueryWeatherTool.py

> import random<br><br>from langchain_core.tools import tool<br>import json<br>import os<br>import httpx<br><br><br>@tool<br>def get_weather(loc):<br>    """<br>    查询即时天气函数<br><br>    :param loc: 必要参数，字符串类型，用于表示查询天气的具体城市名称。<br>                注意，中国的城市需要用对应城市的英文名称代替，例如如果需要查询北京市天气，<br>                则 loc 参数需要输入 'Beijing'/'shanghai'。<br>    :return: OpenWeather API 查询即时天气的结果。具体 URL 请求地址为：<br>             https://home.openweathermap.org/users/sign_in。<br>             返回结果对象类型为解析之后的 JSON 格式对象，并用字符串形式进行表示，<br>             其中包含了全部重要的天气信息。<br>    """<br>    # Step 1. 构建请求 URL<br>    url = "https://api.openweathermap.org/data/2.5/weather"<br><br>    # Step 2. 设置查询参数，包括城市名、API Key、单位和语言<br>    # 程序没错，但是实际偶尔会有调用不成功的情况<br>    params = {<br>        "q": loc,<br>        "appid": os.getenv("OPENWEATHER_API_KEY"),  # 从环境变量中读取 API Key<br>        #"appid": "fc19f7b552b4c1ae467e36fe69556668",  # 从环境变量中读取 API Key<br>        "units": "metric",  # 使用摄氏度<br>        "lang": "zh_cn"  # 输出语言为简体中文<br>    }<br><br>    # Step 3. 发送 GET 请求获取天气数据 @GetMapping<br>    response = httpx.get(url, params=params, timeout=30)<br><br>    # Step 4. 解析响应内容为 JSON 并序列化为字符串返回<br>    data = response.json()<br>    #print(json.dumps(data))<br>    return json.dumps(data)<br><br><br># 测试<br>cityList = ["beijing", "shanghai", "chengdu", "guangzhou"]<br>targetCity = random.choice(cityList)<br>result = get_weather.invoke(targetCity)<br>print(result)<br><br># 网络报错，多调试几次或者等。。。。。。<br># httpx.ConnectTimeout: [WinError 10060] 由于连接方在一段时间后没有正确答复或连接的主机没有反应，连接尝试失败。<br><br>
>
### 大模型调用 Tool
#### 04_LLMQueryWeatherDemo.py

> import os<br>from langchain_core.output_parsers import JsonOutputKeyToolsParser, StrOutputParser<br>from langchain_core.prompts import PromptTemplate<br>from langchain_openai import ChatOpenAI<br>from loguru import logger<br>from QueryWeatherTool import get_weather<br><br># 初始化大语言模型实例，使用 qwen3:14b 模型<br>llm = ChatOpenAI(<br>    model="qwen-plus",<br>    api_key=os.getenv("aliQwen-api"),<br>    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"<br>)<br><br># 将模型与工具绑定，使其能够调用 get_weather 工具<br>llm_with_tools = llm.bind_tools([get_weather])<br><br># 创建解析器，用于提取工具调用结果中的 JSON 数据<br>parser = JsonOutputKeyToolsParser(key_name=get_weather.name, first_tool_only=True)<br><br># 构建工具调用链：模型 -> 解析器 -> 调用天气工具<br>get_weather_chain = llm_with_tools | parser | get_weather<br># print(get_weather_chain.invoke("你好， 请问北京的天气怎么样？"))<br># 定义输出提示模板，将 JSON 天气数据转换为自然语言描述<br>output_prompt = PromptTemplate.from_template(<br>    """你将收到一段 JSON 格式的天气数据{weather_json}，请用简洁自然的方式将其转述给用户。<br>    以下是天气 JSON 数据：<br>    请将其转换为中文天气描述，例如：<br>    “北京现在天气：多云，气温 28℃，体感有点闷热（约 32℃），湿度 75%，微风（东南风 2 米/秒），<br>    能见度很好，大约 10 公里。建议穿短袖短裤。适合做户外运动。"<br>    """<br>)<br><br># 创建字符串输出解析器<br>output_parser = StrOutputParser()<br><br># 构建最终输出链：提示模板 -> 模型 -> 输出解析器<br>output_chain = output_prompt | llm | output_parser<br><br># 构建完整的处理链：天气查询链 ->将天气数据包装为字典格式 -> 输出链<br>full_chain = get_weather_chain | (lambda x: {"weather_json": x}) | output_chain<br><br># 执行完整链路，查询上海天气并打印结果<br>result = full_chain.invoke("请问北京今天的天气如何？")<br>logger.info(result)
>
