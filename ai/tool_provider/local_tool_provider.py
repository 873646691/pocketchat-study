from ai.tools.weather_tool import weather_tool
from ai.tools.rag_search_tool import rag_search_tool
from ai.tools.database_tool import database_tool

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "weather_tool",
            "description": "获取城市天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "rag_search_tool",
            "description": "查询用户手册",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "database_tool",
            "description": "查询用户数据库",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string"}
                },
                "required": ["user_id"]
            }
        }
    }
]

class LocalToolProvider:

    def __init__(self):
        self.tool_map = {
            "weather_tool": weather_tool,
            "rag_search_tool": rag_search_tool,
            "database_tool": database_tool
        }

    def get_tools(self):
        return TOOLS_SCHEMA

    def call_tool(self, name, args):
        return self.tool_map[name](**args)
    