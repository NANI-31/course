import os, glob, re, json

answers_dir = r"d:\Data\Github\course\mysql\questions\2\answers"
f26_path = os.path.join(answers_dir, "Phase 4 - Advanced SQL & Analytical Queries", "26. Full-Text Search and Advanced Table Features.md")

print(f"File 26 size: {os.path.getsize(f26_path)} bytes")
with open(f26_path, "r", encoding="utf-8") as f:
    text = f.read()

questions = re.findall(r"### \d+\..*|\b\d+\.\s+[^\n]+", text)
print(f"Total lines: {len(text.splitlines())}")
stubs = len(re.findall(r"- \*\*Direct Answer\*\*:\s*(\r?\n)", text))
print(f"Unfilled stubs: {stubs}")

# Check subagent transcript
log_path = r"C:\Users\Chowd\.gemini\antigravity\brain\b5bc6a54-6316-413d-a369-0140bafc2269\.system_generated\logs\transcript.jsonl"
with open(log_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
for l in lines[-5:]:
    d = json.loads(l)
    print(d.get("step_index"), d.get("type"), str(d.get("content", ""))[:150])
