class ToolProvider:

    def get_tools(self):
        raise NotImplementedError

    def call_tool(self, name, args):
        raise NotImplementedError
    