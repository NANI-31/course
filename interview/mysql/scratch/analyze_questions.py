import os, re

target_dir = r"d:\Data\Github\course\mysql\questions\2\questions"

phases_data = {}
total_files = 0
total_questions = 0

for root, dirs, files in os.walk(target_dir):
    phase = os.path.basename(root)
    if phase == "questions":
        continue
    phases_data[phase] = []
    for f in sorted(files):
        if f.endswith(".md"):
            total_files += 1
            fp = os.path.join(root, f)
            with open(fp, "r", encoding="utf-8") as file:
                lines = file.readlines()
            content = "".join(lines)
            
            # Extract H2 sections
            h2_sections = [l.strip() for l in lines if l.startswith("## ")]
            
            # Count numbered questions
            q_nums = [int(m) for m in re.findall(r"^\s*(\d+)\.\s", content, re.MULTILINE)]
            # Count distinct question numbers <= 120
            q_set = set(q_nums)
            max_q = max(q_nums) if q_nums else 0
            
            # Check for LaTeX
            has_latex = bool(re.search(r"\$[^\$]+\$|\\\([^\)]+\\\)|\\\[[^\]]+\\\]", content))
            
            # Count code snippets if any
            code_blocks = len(re.findall(r"```", content)) // 2
            
            phases_data[phase].append({
                "file": f,
                "lines": len(lines),
                "bytes": os.path.getsize(fp),
                "q_count": len(q_nums),
                "max_q": max_q,
                "sections": h2_sections,
                "has_latex": has_latex,
                "code_blocks": code_blocks
            })

print(f"Total files: {total_files}")
for p, flist in phases_data.items():
    print(f"\n### {p} ({len(flist)} files)")
    print("| File Name | Lines | Bytes | Questions | H2 Subtopics | LaTeX? |")
    print("| :--- | :--- | :--- | :--- | :--- | :--- |")
    for item in flist:
        fn = item["file"]
        ln = item["lines"]
        by = item["bytes"]
        qc = item["q_count"]
        sc = len(item["sections"])
        lx = item["has_latex"]
        print(f"| {fn} | {ln} | {by} | {qc} | {sc} | {lx} |")
