import os, re

fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

print("File size:", len(text))
directs = len(re.findall(r"-\s+\*\*Direct Answer\*\*:", text))
detaileds = len(re.findall(r"-\s+\*\*Detailed Explanation\*\*:", text))
sql_blocks = len(re.findall(r"```sql", text))
rust_blocks = len(re.findall(r"```rust", text))

print(f"Direct Answers: {directs}")
print(f"Detailed Explanations: {detaileds}")
print(f"```sql blocks: {sql_blocks}")
print(f"```rust blocks: {rust_blocks}")

# Let's see some questions around 20-25
qs = re.findall(r"(### \d+\..*?)(?=### \d+\.|\Z)", text, re.DOTALL)
print(f"Questions parsed: {len(qs)}")
if len(qs) >= 22:
    print("\nSample Q22:\n", qs[21][:400])
