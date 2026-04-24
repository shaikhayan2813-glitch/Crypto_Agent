class Agent:
    def __init__(self, name, description, tools):
        self.name = name
        self.description = description
        self.tools = tools

    def run(self, *args, **kwargs):
        return self.tools[0](*args, **kwargs)