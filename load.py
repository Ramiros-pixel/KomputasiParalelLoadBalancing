class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers
        self.index = 0

    def get_next_server(self):
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        return server



servers = ["Server A", "Server B", "Server C"]

lb = LoadBalancer(servers)


for i in range(10):
    print(f"Request {i+1} -> {lb.get_next_server()}")