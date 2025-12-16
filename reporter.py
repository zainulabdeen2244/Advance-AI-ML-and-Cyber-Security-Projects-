from datetime import datetime
from memory import memory

def generate_report():
    return {"generated":datetime.now().isoformat(),"stats":memory.stats,"vulnerabilities":memory.vulnerabilities}
