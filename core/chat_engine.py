"""
学习版引擎：当前为占位实现，方便你理解后端逻辑与对接点。
未来可以替换为 PocketFlow 推理入口。
"""
from model.chat_rules import ChatRules
from ai import create_chat_flow

class ChatEngine:
    """聊天引擎：对外暴露 generate_reply 接口"""

    def __init__(self):
        self.agent = create_chat_flow()
         # 把 agent.run 传给 ChatRules
        self.rules = ChatRules(agent_callable=self.agent.run)

    def generate_reply(self, user_message: str) -> str:
        # 当前实现：通过规则引擎生成回复
        return self.rules.generate_reply(user_message)
