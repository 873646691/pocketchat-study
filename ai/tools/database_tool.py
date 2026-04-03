users = {
    "1001": {"name": "Tom", "order": "Macbook"},
    "1002": {"name": "Alice", "order": "iPhone"}
}

def database_tool(user_id: str):

    return users.get(user_id, "用户不存在")