import requests

class MCPToolProvider:

    def __init__(self, base_url):
        self.base_url = base_url

    def get_tools(self):
        return requests.get(f"{self.base_url}/tools").json()

    def call_tool(self, name, args):
        return requests.post(
            f"{self.base_url}/{name}",
            json=args
        ).json()