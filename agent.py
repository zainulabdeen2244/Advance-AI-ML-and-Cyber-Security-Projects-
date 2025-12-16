from memory import memory

def ai_analyze(prompt: str):
    memory.stats["ai_calls"] += 1
    if "scan" in prompt.lower():
        msg = "AI recommends deep NMAP scan."
    else:
        msg = "AI ready for analysis."
    return {"type":"ai","text":msg}
