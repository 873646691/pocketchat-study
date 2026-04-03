import json
from pocketflow import Flow
from ai.agent.llm_mode import LLMNode
from ai.agent.tool_node import ToolNode

# ===============================
# Agent Flow
# 负责整个 Agent 推理循环
# ===============================

class ChatFlow(Flow):

    def __init__(self, provider):
        # 初始化节点
        self.llm_node = LLMNode()
        self.tool_node = ToolNode()
        self.provider = provider
        

    def run(self, question: str):
        print("入力",question)
        # shared 是整个Agent运行的共享状态
        shared = {
            "messages": [],
            "tool_provider": self.provider
        }

        # 把用户问题加入message history
        shared["messages"].append({
            "role": "user",
            "content": question
        })
        

        # ===============================
        # Agent Loop（ReAct推理循环）
        # 最多执行5步，防止无限循环
        # ===============================

        for i in range(5):
            print(f"flow执行第{i}次,","\n上下文:",shared)
            # 1 LLM推理
            self.llm_node.exec(shared)

            # 如果LLM没有调用tool
            # 说明已经得到最终答案
            msg = shared["llm_message"]
            if not shared.get("pending_tools"):
                return msg.content or "未获取到结果"

            # 如果需要确认工具调用
            # if shared.get("need_confirm"):
            #     return shared["confirm_message"]

            # 2 执行工具
            self.tool_node.exec(shared)

            # ===============================
            # 把tool执行结果写回message history
            # 这样LLM下一轮可以看到结果
            # ===============================
            for item in shared["tool_results"]:
                shared["messages"].append({
                    "role": "tool",
                    "tool_call_id": item["tool_call_id"],
                    "content": json.dumps(item["result"], ensure_ascii=False)
                })
        # 如果执行5轮仍然没有答案
        return "达到最大推理步骤，未得到最终答案"
