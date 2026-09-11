---
title: "MCP(模型上下文协议Model Context Protocol)"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# MCP(模型上下文协议Model Context Protocol)

![](LangChain速通实战_附件/img/img_0153.png)

## 为什么会有MCP出现，之前痛点是什么

> ![](LangChain速通实战_附件/img/img_0154.png)
> ![](LangChain速通实战_附件/img/img_0155.png)
>

## 钢铁侠:"贾维斯是我最好的伙伴! "

> ![](LangChain速通实战_附件/img/img_0156.png)
>
> ![](LangChain速通实战_附件/img/img_0157.png)
>
### 为什么需要 MCP 呢？

> ![](LangChain速通实战_附件/img/img_0158.png)
>

## MCP入门概念
### 是什么
#### MCP自身协议官网

> ![](LangChain速通实战_附件/img/img_0159.png)
>
> ![](LangChain速通实战_附件/img/img_0160.png)
>
##### https://modelcontextprotocol.io/introduction
#### LangChain支持MCP协议官网
##### https://docs.langchain.com/oss/python/langchain/mcp
##### https://docs.langchain.com/oss/python/langchain/mcp#custom-servers
#### 一句话
##### 大模型版的OpenFeign，OpenFeign用于微服务之间通讯，MCP用于大模型之间通讯

> MCP就像是AI世界的"万能适配器"。想象你有很多不同类型的服务和数据库，每个都有自己独特的"说话方式"。AI需要和这些服务交流时就很麻烦因为要学习每个服务的"语言"。MCP解决了这个问题 - 它就像一个统一的翻译官，让AI只需学一种"语言"就能和所有服务交流。这样开发者不用为每个服务单独开发连接方式，AI也能更容易获取它需要的信息。如果你是一个后端同学，那么应该接触或听说过gRPC。gRPC通过标准化的通信方式可以实现不同语言开发的服务之间进行通信，那么MCP专门为AI模型设计的"翻译官和接口管理器"，让AI能以统一方式与各种应用或数据源交互。
>
> <br>
>
### 能干嘛
#### 提供了一种标准化的方式来连接 LLMs 需要的上下文，MCP 就类似于一个 Agent 时代的 Type-C协议，希望能将不同来源的数据、工具、服务统一起来供大模型调用
##### 合久必分<br>分久必合

![](LangChain速通实战_附件/img/img_0161.png)
###### 分

> ![](LangChain速通实战_附件/img/img_0162.png)
>
###### 合

> ![](LangChain速通实战_附件/img/img_0163.png)
>
##### 小总结

> MCP 厉害的地方在于，不用重复造轮子。
>
> <br>
>
> 过去每个软件（比如微信、Excel）都要单独给 AI 做接口，
>
> <br>
>
> 现在 MCP 统一了标准，就像所有电器都用 USB-C 充电口，AI 一个接口就能连接所有工具
>
#### MCP就是比FunctionCalling的更高一级抽像，也是实现智能体Agent的基础
##### 举个栗子
###### 工作流程

> ![](LangChain速通实战_附件/img/img_0164.png)
>
###### 解释

> ![](LangChain速通实战_附件/img/img_0165.png)
>
### 怎么玩
#### 调用上万个通用的MCP
##### https://mcp.so/zh

> ![](LangChain速通实战_附件/img/img_0166.png)
>
##### 多说一句，自己本地搭建mcp客户端/服务端案例，P用没有，直接实战调用大厂真实对外暴露的服务

## MCP架构知识
### MCP遵循<br>客户端-服务器架构<br>包含以下几个核心部分

> ![](LangChain速通实战_附件/img/img_0167.png)
>
#### MCP 主机（MCP Hosts）：发起请求的 AI 应用程序，比如聊天机器人、AI 驱动的 IDE 等。
#### MCP 客户端（MCP Clients）：在主机程序内部，与 MCP 服务器保持 1:1 的连接。
#### MCP 服务器（MCP Servers）：为 MCP 客户端提供上下文、工具和提示信息。
#### 本地资源（Local Resources）：本地计算机中可供 MCP 服务器安全访问的资源，如文件、数据库。
#### 远程资源（Remote Resources）：MCP 服务器可以连接到的远程资源，如通过 API 提供的数据
### 在MCP通信协议中，一般有两种模式

> ![](LangChain速通实战_附件/img/img_0168.png)
>
#### STDIO(标准输入/输出)
##### 支持标准输入和输出流进行通信，主要用于本地集成、命令行工具等场景
#### SSE (Server-Sent Events)
##### 支持使用 HTTP POST 请求进行服务器到客户端流式处理，以实现客户端到服务器的通信
#### 两者对比

> ![](LangChain速通实战_附件/img/img_0169.png)
>

## 案例实战
### 本案例必须跑在python3.12.7及以下版本
### pip install langchain-mcp-adapters
### mcp服务端
#### McpServer.py

> import json<br>import os<br>import httpx<br>from mcp.server.fastmcp import FastMCP<br>from loguru import logger<br><br><br># 创建FastMCP实例，用于启动天气服务器SSE服务<br>mcp = FastMCP("WeatherServerSSE", host="0.0.0.0", port=8000)<br><br><br><br>@mcp.tool()<br>def get_weather(city: str) -> str:<br>    """<br>    查询指定城市的即时天气信息。<br>    参数 city: 城市英文名，如 Beijing<br>    返回: OpenWeather API 的 JSON 字符串<br>    """<br>    url = "https://api.openweathermap.org/data/2.5/weather"<br>    params = {<br>        "q": city,<br>        "appid": os.getenv("OPENWEATHER_API_KEY"),<br>        "units": "metric",<br>        "lang": "zh_cn"<br>    }<br>    resp = httpx.get(url, params=params, timeout=10)<br>    data = resp.json()<br>    logger.info(f"查询 {city} 天气结果：{data}")<br>    return json.dumps(data, ensure_ascii=False)<br><br><br>if __name__ == "__main__":<br>    logger.info("启动 MCP SSE 天气服务器，监听 http://0.0.0.0:8000/sse")<br>    # 运行MCP客户端，使用Server-Sent Events(SSE)作为传输协议<br>    mcp.run(transport="sse")<br><br><br>'''<br>核心重点：202 Accepted 状态码的意义（结合 MCP SSE 场景）<br>HTTP 202 状态码和常见的200 OK有本质区别，适配 MCP SSE 的流式处理特性：<br>200 OK：请求已处理完成，服务端立即返回最终结果（适合一次性请求 - 响应的场景，比如普通接口查询）；<br>202 Accepted：请求已接收并受理，服务端会在后台处理（比如调用天气工具、执行 MCP 指令），<br>处理完成后通过 SSE 流将结果推送给客户端（适合耗时 / 流式处理的场景，这正是 MCP SSE 服务的设计逻辑）。<br>'''
>
### mcp配置文件
#### mcp.json

> {<br>  "mcpServers": {<br>    "weather": {<br>      "url": "http://127.0.0.1:8000/sse",<br>      "transport": "sse"<br>    },<br>    "fetch": {<br>      "command": "uvx",<br>      "args": [<br>        "mcp-server-fetch"<br>      ],<br>      "transport": "stdio"<br>    }<br>  }<br>}
>
##### 解释
###### 一个是本地网络服务（天气）

> Weather 服务（SSE 模式）
>
> <br>
>
> "weather": {  "url": "http://127.0.0.1:8000/sse",  "transport": "sse"}
>
> transport: "sse": 使用 Server-Sent Events 传输方式，通过 HTTP 长连接通信
>
> url: 服务运行在本地 8000 端口，/sse 端点提供流式事件接口
>
> 适用场景: 独立运行的服务、远程服务器、需要长期保持连接的工具
>
###### 一个是命令行网页抓取工具

> Fetch 服务（STDIO 模式）
>
> "fetch": {  "command": "uvx",  "args": ["mcp-server-fetch"],  "transport": "stdio"}
>
> <br>
>
> transport: "stdio": 使用 标准输入输出 传输方式，通过进程间通信
>
> command: "uvx": 使用 uvx（Python 包运行器，类似 npx）启动服务
>
> args: 运行 mcp-server-fetch 包，这是一个用于抓取网页内容的 MCP 服务器
>
> 适用场景: 本地轻量级工具、命令行程序、无需网络端点的服务
>
##### 作用
###### 调用 weather 服务获取天气数据
###### 调用 fetch 服务抓取并解析网页内容（让 AI 能阅读链接）
### mcp客户端
#### McpClient_DeepSeekV4.py
#### 首次启动

> ![](LangChain速通实战_附件/img/img_0170.png)
>
### 测试
#### 问题1
##### 调用mcp
###### 北京天气如何
#### 问题2
##### 调用fetch
###### https://github.langchain.ac.cn/langgraph/reference/mcp/总结这篇文档

## 小复习
### Tool Calling，为了让大模型使用Utils工具
### RAG，为了让大模型获取足够的上下文
### MCP，为了让大模型之间的调用
#### 1

> ![](LangChain速通实战_附件/img/img_0171.png)
>
#### 2

> ![](LangChain速通实战_附件/img/img_0172.png)
>
#### 3

> ![](LangChain速通实战_附件/img/img_0173.png)
>
### MCP-java版
#### https://www.bilibili.com/video/BV1pvWGznEqh?spm_id_from=333.788.videopod.sections&vd_source=f3f60f7acbef49d38b97c4d660d439fc&p=74
#### 74-80集
