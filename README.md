# 🎮 成语接龙游戏（RAG 智能版）

------

## 📖 项目介绍

这是一个**基于 RAG（检索增强生成）技术的本地智能成语接龙小游戏**，通过 LangChain 搭建检索增强链路，结合 Ollama 本地部署的轻量大模型，彻底解决大模型自创成语的问题，保证接龙的准确性与合规性。

项目采用 Streamlit 搭建可视化 Web 界面，全程本地离线运行，无需依赖云端 API，开箱即用，适合学习 RAG 技术与趣味交互。

------

## ✨ 核心功能

- 🎯 **严格接龙规则**：必须以用户输入成语的最后一个字为开头，仅输出合规四字成语
- 🧠 **RAG 检索增强**：从本地成语库精准检索，100% 杜绝大模型自创成语
- 🏠 **全本地部署**：基于 Ollama 本地大模型，全程离线运行，数据安全
- 🖥️ **友好 Web 界面**：Streamlit 快速搭建，浏览器即可访问，操作简单
- 🚀 **国内镜像优化**：内置 Hugging Face 国内镜像，解决模型下载慢 / 连不上的问题
- ⚡ **性能优化**：模型缓存加载，避免重复加载，提升运行效率

------

## 🛠️ 技术栈

|    模块    |        技术选型        |                说明                |
| :--------: | :--------------------: | :--------------------------------: |
|  前端界面  |       Streamlit        |       快速搭建 Web 交互界面        |
| 大模型框架 | LangChain（新版 LCEL） | 构建 RAG 检索链路，适配最新版依赖  |
| 本地大模型 | Ollama + qwen2.5:0.5b  | 轻量国产大模型，本地部署，响应快速 |
| 向量数据库 |         FAISS          |    本地向量存储，快速检索成语库    |
|  嵌入模型  | BAAI/bge-large-zh-v1.5 |     中文语义向量模型，检索精准     |
|   语料库   |   本地`chengyu.txt`    |     海量四字成语，支撑接龙需求     |

------

## 📋 环境准备

1. **Python 环境**：Python 3.10+（推荐 3.11，兼容所有依赖）
2. **虚拟环境（推荐）**：Anaconda/Miniconda，用于隔离项目依赖
3. Ollama：本地大模型部署工具，官网下载
4. **网络**：首次运行需联网下载模型，后续可完全离线使用

------

## 🚀 安装与部署

### 步骤 1：安装 Ollama 并下载大模型

1. 从Ollama 官网下载对应系统的安装包，完成安装
2. 打开命令行，执行以下命令下载`qwen2.5:0.5b`模型：

```
ollama pull qwen2.5:0.5b
```

1. 验证模型是否正常：

```
ollama run qwen2.5:0.5b
```

输入`你好`，能正常回复则说明模型部署成功。

### 步骤 2：创建并激活虚拟环境（推荐）

```
# 创建虚拟环境（命名为RAG）
conda create -n RAG python=3.11 -y
# 激活虚拟环境
conda activate RAG
```

### 步骤 3：安装项目依赖

执行以下命令一键安装所有依赖（使用国内清华镜像，加速下载）：

```
pip install streamlit langchain langchain-core langchain-community langchain-text-splitters langchain-ollama langchain-huggingface faiss-cpu sentence-transformers -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 步骤 4：项目结构与语料准备

确保项目目录结构如下：

```
成语接龙（RAG版）/
├── app.py                # 项目主程序（已适配新版LangChain，零报错）
└── chengyu.txt           # 成语库语料（纯文本，每行一个成语）
```

- `app.py`：项目核心代码，包含 RAG 链路、界面逻辑、规则约束
- `chengyu.txt`：本地成语库，可自行补充成语，提升接龙丰富度

### 步骤 5：运行项目

在项目目录下，激活虚拟环境后，执行启动命令：

```
streamlit run app.py
```

命令行将输出本地访问地址（默认`http://localhost:8501`），浏览器自动打开游戏界面，即可开始使用。

------

## 🎮 使用说明

1. 打开浏览器，访问`http://localhost:8501`进入游戏界面
2. 在输入框中输入一个四字成语（例如：`一心一意`）
3. 系统自动提取成语最后一个字，通过 RAG 检索 + 大模型生成合规接龙成语
4. 界面展示 AI 的接龙结果，即可继续输入下一个成语，完成多轮接龙

------

## 📁 项目结构

```
成语接龙（RAG版）/
├── app.py                # 项目主程序
├── chengyu.txt           # 成语库语料
├── models/               # （自动生成）模型缓存目录
├── .vscode/              # （可选）VSCode开发配置
└── README.md             # 项目说明文档
```

------

## ❌ 常见问题与解决方案

### 1. 模块缺失错误（`ModuleNotFoundError`）

**问题**：运行时提示`No module named 'xxx'`

**解决方案**：执行依赖安装命令，补齐所有依赖：

```
pip install streamlit langchain langchain-core langchain-community langchain-text-splitters langchain-ollama langchain-huggingface faiss-cpu sentence-transformers -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. API 连接错误（`APIConnectionError`）

**问题**：界面提示`Connection error`

**解决方案**：

- 确认 Ollama 服务已启动（打开 Ollama 软件即可）
- 确认模型`qwen2.5:0.5b`已完整下载：`ollama list`查看
- 检查代码中`base_url`配置为`http://localhost:11434`

### 3. `torch.classes`警告

**问题**：命令行提示`Examining the path of torch.classes raised: Tried to instantiate class '__path__._path'`

**解决方案**：该警告为 PyTorch 版本兼容提示，**不影响项目正常运行**，可忽略，无需处理。

### 4. Streamlit 启动错误

**问题**：用`python app.py`启动报错

**解决方案**：Streamlit 为 Web 框架，必须用专属命令启动：

```
streamlit run app.py
```

### 5. 大模型自创成语

**问题**：AI 输出非成语库中的自创成语

**解决方案**：

- 检查`chengyu.txt`中是否包含对应开头的成语
- 调整检索参数`search_kwargs={"k": 10}`，增加检索数量
- 降低大模型`temperature`参数（当前为 0.1，可进一步降低至 0.01）

------

## 🚧 后续优化方向

- 🎯 **多音字处理**：支持成语最后一个字的多音字接龙（如 “好” 的不同读音）
- 📖 **成语解释**：增加 AI 输出成语的释义、出处，提升知识性
- 📜 **历史记录**：记录多轮接龙历史，支持回溯
- 🎚️ **难度分级**：分初级 / 中级 / 高级难度，适配不同用户
- 🎨 **界面美化**：优化 Streamlit 界面，增加动画、音效，提升交互体验
- 🔄 **多轮接龙**：支持 AI 与用户连续多轮接龙，无需手动输入
- 🧩 **成语闯关**：增加闯关模式，设定关卡，提升趣味性
