# Finance

## 项目简介

这是一个金融投资顾问 Agent / A 股分析原型，目标是通过 LangGraph 多 Agent 工作流和 MCP server 提供单轮股票分析 demo。

本次整理的重点是让 `Finance` 工作区在 Windows + VS Code + PowerShell 环境下更接近“可复现 demo”，默认使用 API 模式，不启用本地 FinR1。

## 目录结构

```text
Finance/
├─ Financial-MCP-Agent/          # 主 Agent 项目
│  ├─ src/                       # Agent、工具与主入口
│  ├─ logs/                      # 运行日志输出目录
│  ├─ reports/                   # 分析报告输出目录
│  └─ .env.example               # 环境变量模板
├─ a-share-mcp-is-just-i-need/   # A 股 MCP server 项目
└─ requirements.txt              # 最小运行依赖
```

## LangGraph 多 Agent 工作流简介

`Financial-MCP-Agent` 使用 LangGraph 组织多个分析 Agent。典型流程是：

1. 接收用户查询，例如股票代码或公司名称。
2. 调用 MCP client 访问 A 股数据能力。
3. 分别执行基本面、技术面、估值、新闻等分析节点。
4. 由 `summary_agent` 汇总结果并生成 Markdown 报告。

当前默认定位是单轮分析 demo，而不是完整生产级调度系统。

## MCP Server / MCP Client 关系

- `Financial-MCP-Agent` 是 MCP client。
- `a-share-mcp-is-just-i-need` 是本地拉起的 MCP server。
- 主 Agent 通过 `src/tools/mcp_config.py` 中的 `uv run --directory ... python mcp_server.py` 方式启动 server。
- 因此，`uv` 是最小运行链路中的前置条件。

## 默认运行模式（API 模式）

默认环境变量为：

- `USE_LOCAL_MODEL=api`

这表示：

- 汇总阶段默认使用 OpenAI-compatible API。
- 不启用本地 FinR1。
- 这是当前最小 demo 的推荐模式。

本次不处理本地 FinR1 的 Linux 路径问题，默认通过 API 模式绕开。

## 环境要求（Windows / PowerShell / Python / uv）

建议环境：

- Windows
- PowerShell
- Python 3.10+
- `uv`

先检查版本：

```powershell
python --version
uv --version
```

## 安装依赖

在 PowerShell 中执行：

```powershell
cd D:\股票投资顾问Agent\Finance
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 创建 `.env`

进入主 Agent 目录并复制模板：

```powershell
cd D:\股票投资顾问Agent\Finance\Financial-MCP-Agent
Copy-Item .env.example .env
```

然后填写以下变量：

- `OPENAI_COMPATIBLE_API_KEY`
- `OPENAI_COMPATIBLE_BASE_URL`
- `OPENAI_COMPATIBLE_MODEL`
- 保持 `USE_LOCAL_MODEL=api`

`.env.example` 默认就是最小运行配置，不要求本地模型。

## 最小 demo 命令

```powershell
cd D:\股票投资顾问Agent\Finance\Financial-MCP-Agent
python -m src.main --command "分析茅台(600519)"
```

说明：

- 这是默认单轮分析命令。
- 默认使用 API 模式，不启用本地 FinR1。
- MCP server 会通过 `uv` 拉起。

## 输出位置

运行后重点检查以下目录：

- `D:\股票投资顾问Agent\Finance\Financial-MCP-Agent\logs`
- `D:\股票投资顾问Agent\Finance\Financial-MCP-Agent\reports`

通常：

- `logs/` 保存运行日志。
- `reports/` 保存生成的 Markdown 分析报告。

## 当前限制与可选增强

当前限制：

- 本次不修复 `Financial-MCP-Agent/src/agents/summary_agent.py` 中本地 FinR1 的 Linux 路径；默认通过 `USE_LOCAL_MODEL=api` 绕开。
- 本次不修复 `a-share-mcp-is-just-i-need/src/baostock_data_source.py` 中新闻情感/风险本地模型路径。
- 新闻分析链路仍可能受网页抓取、外部数据源和本地增强模型缺失影响。
- 目标是“最小 demo 可运行”，不是完整生产部署。

可选增强：

- 本地 FinR1
- Qwen 情感/风险模型
- `transformers` / `peft` / `huggingface-hub` 相关本地增强能力
- 训练脚本与本地模型权重

以下内容不属于本次最小运行范围：

- Docker
- Web UI
- RAG
- Redis
- monitor agent
- 模型训练
