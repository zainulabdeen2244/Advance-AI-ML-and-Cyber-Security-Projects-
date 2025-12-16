class SessionMemory:
    def __init__(self):
        self.reset()

    def reset(self):
        self.logs = []
        self.vulnerabilities = []
        self.stats = {"scans":0,"vulns":0,"exploits":0,"ai_calls":0}

memory = SessionMemory()
