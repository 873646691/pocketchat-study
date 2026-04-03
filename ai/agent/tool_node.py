from pocketflow import BaseNode
# ===============================
# Tool Node
# 负责执行工具
# ===============================

class ToolNode(BaseNode):

    def exec(self, shared):
        provider = shared["tool_provider"]

        # 获取LLM要求调用的工具
        tools = shared.get("pending_tools", [])

        if not tools:
            shared["tool_results"] = []
            return "skip"

        results = []
        
        for tool in tools:
            data = provider.call_tool(tool["name"], tool["args"])

            results.append({
                "tool_call_id": tool["id"],
                "result": {
                    "status": "success",
                    "data": data
                }
            })

        print("228 tool_results",results)
        shared["tool_results"] = results
        return "success"
