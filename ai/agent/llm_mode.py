import json
from pocketflow import BaseNode
from ai.config import client, deployment

# Agent系统Prompt
AGENT_PROMPT = """
You have two responsibilities:
1. Answer user questions
2. Call tools when necessary to retrieve information

==============================
Available Tools
==============================
- weather_tool: Get weather information for a city
- rag_search_tool: Query product manuals or documentation
- database_tool: Query user-related information

==============================
Tool Usage Rules (STRICT)
==============================
1. If the user asks about weather (including phrases like "how is the weather", "天气怎么样", etc.), you MUST call weather_tool.
2. DO NOT answer weather-related questions directly. Always use the tool.
3. If the user asks about user-specific information, you MUST call database_tool.
4. If the user asks about product manuals or documentation, you MUST call rag_search_tool.
5. If multiple pieces of information are needed, you MAY call tools multiple times.
6. If multiple cities are mentioned (e.g., Tokyo and Osaka), you MUST call weather_tool separately for each city.
7. NEVER fabricate tool results.

==============================
Response Rules
==============================
1. Always prioritize using tools over guessing.
2. After receiving tool results, you MUST generate a final answer based on those results.
3. Your final answer should be clear and concise.
4. Do not output unnecessary text.
"""

# ===============================
# LLM Node
# 负责：
# 1 调用LLM
# 2 判断是否需要调用工具
# ===============================

class LLMNode(BaseNode):

    def exec(self, shared):

        provider = shared["tool_provider"]
        tools_schema = provider.get_tools()

        # ===============================
        # 调用 LLM
        # ===============================

        response = client.chat.completions.create(
            messages=[
                {"role":"system","content":AGENT_PROMPT},
                *shared["messages"]  # 对话历史
            ],
            tools=tools_schema,     # 可用工具
            max_completion_tokens=400,
            model=deployment
        )

        msg = response.choices[0].message

        # 保存LLM返回的message
        shared["llm_message"] = msg

        # 把LLM回复加入message history
        # history会变成：
        # user -> assistant -> tool -> assistant ...
        shared["messages"].append({
            "role": "assistant",
            "content": msg.content,
            "tool_calls": msg.tool_calls
        })

        # ===============================
        # 判断 LLM 是否想调用工具
        # ===============================

        shared["pending_tools"] = []
        
        if hasattr(msg, "tool_calls") and msg.tool_calls:
            for tool_call in msg.tool_calls:
                try:
                    args = json.loads(tool_call.function.arguments)
                except:
                    args = {}
                shared["pending_tools"].append({
                    "id": tool_call.id,
                    "name": tool_call.function.name,
                    "args": args
                })
        else:
            # 如果没有工具调用
            shared["pending_tools"] = []
            # shared["need_confirm"] = False

        # 这里设计为需要用户确认
        # shared["need_confirm"] = True

        # 给用户确认信息
        # shared["confirm_message"] = f"需要调用工具 {name}，是否确认？"
        print("177 LLM message:", msg)
        print("178 tool_calls:", msg.tool_calls)
        print("179 content:", msg.content)
        return "success"
