"""
MCP服务器配置模块 - 包含连接A股MCP服务器的配置信息
"""
import os


finance_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)
a_share_mcp_root = os.path.join(finance_root, "a-share-mcp-is-just-i-need")


SERVER_CONFIGS = {
    "a_share_mcp_v2": {
        "command": "uv",
        "args": [
            "run",
            "--directory",
            a_share_mcp_root,
            "python",
            "mcp_server.py"
        ],
        "transport": "stdio",
    }
}
