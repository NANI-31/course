import json

log_path = r"C:\Users\Chowd\.gemini\antigravity\brain\b5bc6a54-6316-413d-a369-0140bafc2269\.system_generated\logs\transcript.jsonl"
with open(log_path, "r", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        if d.get("step_index") == 385:
            print(d.get("content"))
