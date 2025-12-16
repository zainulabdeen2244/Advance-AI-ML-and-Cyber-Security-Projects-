from memory import memory

def run_tool(tool: str, target: str):
    logs=[{"type":"running","text":f"Executing {tool} on {target}"}]
    vulns=[]
    stats={"scans":1}
    memory.logs+=logs
    return logs,vulns,stats
