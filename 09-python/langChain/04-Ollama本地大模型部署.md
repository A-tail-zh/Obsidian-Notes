---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: efc2ad83c0d01a15c92564cda2edb231_50186b23ab6c11f18f50525400aeaaa3
    ReservedCode1: ppaGEkExKdRNA52jeXbDYaVmdYAM1OY8dYqnl/BUUWBCUeSJCyvqDRO/23FTYvqVZnDoMkjCFvsqxNSOCHUpvrdR/E/bDt/GJfWfZXF8KQC0R2/PoSmOS9Qtxd8wjNYWqaNOy/1UIynf7dkl4oIGg3BVI4ZoPQeKq7Sup1/PEUGuofOCr/3qBCC3gQU=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: efc2ad83c0d01a15c92564cda2edb231_50186b23ab6c11f18f50525400aeaaa3
    ReservedCode2: ppaGEkExKdRNA52jeXbDYaVmdYAM1OY8dYqnl/BUUWBCUeSJCyvqDRO/23FTYvqVZnDoMkjCFvsqxNSOCHUpvrdR/E/bDt/GJfWfZXF8KQC0R2/PoSmOS9Qtxd8wjNYWqaNOy/1UIynf7dkl4oIGg3BVI4ZoPQeKq7Sup1/PEUGuofOCr/3qBCC3gQU=
---

---
title: "Ollama本地大模型部署"
course: LangChain速通实战（尚硅谷·周阳 2026.6V1.1.0）
source: LangChain速通实战学生用AllOver2026.6V1.1.0.mmap
---

# Ollama本地大模型部署

![](LangChain速通实战_附件/img/img_0044.png)

## LangChain官网
### https://docs.langchain.com/oss/python/integrations/chat/ollama

![](LangChain速通实战_附件/img/img_0045.png)
### LLM大模型工具Ollama
#### 是什么

> ![](LangChain速通实战_附件/img/img_0046.png)
>
##### 官网

> ![](LangChain速通实战_附件/img/img_0047.png)
>
##### Docker Hub玩镜像
##### Ollama Hub玩模型
#### 能干嘛
##### 产品定位

> ![](LangChain速通实战_附件/img/img_0048.png)
>
#### 去哪下

> ![](LangChain速通实战_附件/img/img_0049.png)
> ![](LangChain速通实战_附件/img/img_0050.png)
>
##### https://ollama.com/download

> ![](LangChain速通实战_附件/img/img_0051.png)
>
#### 怎么玩

> ![](LangChain速通实战_附件/img/img_0052.png)
>
### 安装Ollama
#### 自定义Ollama安装路径

> ![](LangChain速通实战_附件/img/img_0053.png)
>
#### 手动创建大模型存储目录

> ![](LangChain速通实战_附件/img/img_0054.png)
>
> 新建一个环境变量
>
> OLLAMA_MODELS
>
> D:\devSoft\Ollama\models
>
#### 复制转移大模型存储目录

> ![](LangChain速通实战_附件/img/img_0055.png)
>
### 常用命令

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
>
### 安装通义千问大模型
#### 验证是否安装成功

> ![](LangChain速通实战_附件/img/img_0056.png)
>
> linux : PS -ef | grep 8080
>
> win: netstat -ano | findstr 11434
>
##### netstat -ano | findstr 11434
##### ollama --version
#### 千问模型为例

> ![](LangChain速通实战_附件/img/img_0057.png)
> ![](LangChain速通实战_附件/img/img_0058.png)
>
##### ollama run qwen:4b
#### deepseek

> ![](LangChain速通实战_附件/img/img_0059.png)
>
##### ollama run deepseek-r1:14b
### 退出

> ![](LangChain速通实战_附件/img/img_0060.png)
>

## LangChain整合Ollama调用本地大模型
### Make sure you’re using the latest Ollama version!
#### pip install -qU langchain-ollama
#### pip install -U ollama
### 案例代码
#### LangChain_Ollama.py

> # pip install -qU langchain-ollama<br># pip install -U ollama<br><br>from langchain_ollama import ChatOllama<br><br># 设置本地模型，不使用深度思考<br>model = ChatOllama(base_url="http://localhost:11434", model="qwen2.5:latest", reasoning=False)<br># 打印结果，<br>print(model.invoke("什么是LangChain，100字以内回答").content)<br><br><br>
>
*（内容由AI生成，仅供参考）*
