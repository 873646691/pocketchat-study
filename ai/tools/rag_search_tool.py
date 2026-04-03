docs = {
    "如何重置密码": "在登录页面点击忘记密码即可重置。",
    "如何注册": "点击注册按钮填写邮箱即可。"
}

def rag_search_tool(query: str):

    for k, v in docs.items():
        if k in query:
            return v

    return "未找到相关文档"