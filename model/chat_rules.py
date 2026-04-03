"""
学习用的规则引擎，供教学演示使用。
"""
from datetime import datetime
from typing import Optional, Callable

class ChatRules:
    def __init__(self, agent_callable: Optional[Callable[[str], str]] = None):
        # self.weather_keywords = ["天气", "weather"]
        # self.time_keywords = ["时间", "现在", "time", "now"]
        self.greeting_keywords = ["你好", "您好", "hi", "hello"]

        self.agent_callable = agent_callable  # 注入 Agent

    def generate_reply(self, user_message: str) -> str:
        text = (user_message or "").lower()
        if any(k in text for k in self.greeting_keywords):
            return "您好！很高兴和您聊天。请告诉我您想聊什么话题？"
        # if any(k in text for k in self.weather_keywords):
        #     return "今天天气晴朗，适合外出活动。需要更具体的城市天气吗？"
        # if any(k in text for k in self.time_keywords):
        #     now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        #     return f"当前时间是 {now}"
        
        # 规则不匹配 → 调用 Agent
        if self.agent_callable:
            agent_reply = self.agent_callable(user_message)
            # Agent 处理后也可以在这里再加工或添加提示
            return f"[Agent回复]: {agent_reply}"
        
        return "这是一个学习用的规则对话系统。您可以继续尝试其他关键词。"