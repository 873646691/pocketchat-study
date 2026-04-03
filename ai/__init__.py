from ai.agent.chat_flow import ChatFlow
from ai.tool_provider.mcp_tool_provider import MCPToolProvider
# from ai.tool_provider.local_tool_provider import LocalToolProvider

def create_chat_flow():

    # local <-> MCP 切换这里👇
    provider = MCPToolProvider("http://localhost:8001")
    # provider = LocalToolProvider()

    flow = ChatFlow(provider)

    return flow