import os, glob, re, json

log_path = r"C:\Users\Chowd\.gemini\antigravity\brain\b5bc6a54-6316-413d-a369-0140bafc2269\.system_generated\logs\transcript.jsonl"
with open(log_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for l in lines[-3:]:
    d = json.loads(l)
    print("STEP:", d.get("step_index"), d.get("type"))
    if "response" in d:
        print("Response:", str(d["response"])[:300])
    if "content" in d:
        print("Content:", str(d["content"])[:300])
