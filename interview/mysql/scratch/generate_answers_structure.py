import os, re

q_root = r"d:\Data\Github\course\mysql\questions\2\questions"
a_root = r"d:\Data\Github\course\mysql\questions\2\answers"

os.makedirs(a_root, exist_ok=True)

phases = sorted(os.listdir(q_root))

generated_files = []
total_questions = 0

for phase in phases:
    phase_q_dir = os.path.join(q_root, phase)
    if not os.path.isdir(phase_q_dir):
        continue
    
    phase_a_dir = os.path.join(a_root, phase)
    os.makedirs(phase_a_dir, exist_ok=True)
    
    for f in sorted(os.listdir(phase_q_dir)):
        if not f.endswith(".md"):
            continue
        
        q_file_path = os.path.join(phase_q_dir, f)
        a_file_path = os.path.join(phase_a_dir, f)
        
        with open(q_file_path, "r", encoding="utf-8") as qf:
            lines = qf.readlines()
            
        a_content = []
        file_questions = 0
        
        # Process title and metadata
        title = lines[0].strip() if lines else f"# {f[:-3]}"
        a_title = title.replace("Interview Questions", "Interview Answers & Explanations")
        if "Answers & Explanations" not in a_title:
            a_title = a_title.replace("Questions", "Answers & Explanations")
            
        a_content.append(f"{a_title}\n\n")
        
        # Companion link & metadata
        companion_rel = f"../questions/{phase}/{f}"
        a_content.append(f"> **Category**: {f[:-3]}  \n")
        a_content.append(f"> **Questions Companion**: [{f}](file:///d:/Data/Github/course/mysql/questions/2/questions/{phase}/{f})  \n")
        a_content.append(f"> **Database Environment**: MySQL 8.4 LTS (`course_db`)  \n")
        a_content.append(f"> **Target Level**: Junior (L3) to Senior (L5) Database Engineers & Backend Developers  \n\n")
        a_content.append("---\n\n")
        
        in_code_block = False
        in_recs = False
        
        for l in lines[1:]:
            s = l.strip()
            
            if s.startswith("```"):
                in_code_block = not in_code_block
                a_content.append(l)
                continue
            if in_code_block:
                a_content.append(l)
                continue
                
            if s.lower().startswith("## recommended preparation order") or s.lower().startswith("## question distribution"):
                in_recs = True
                a_content.append(f"{s}\n\n")
                continue
                
            if in_recs:
                a_content.append(l)
                continue
                
            # Headers
            if s.startswith("## ") or s.startswith("### "):
                a_content.append(f"{s}\n\n")
                continue
                
            # Question matches
            qm = re.match(r"^(\d+)\.\s+(.*)", s)
            if qm:
                file_questions += 1
                q_num = qm.group(1)
                q_text = qm.group(2)
                a_content.append(f"### Question {q_num}: {q_text}\n\n")
                a_content.append("- **Direct Answer**: \n")
                a_content.append("- **Detailed Explanation**: \n")
                a_content.append("- **SQL / course_db Verification**: \n\n---\n\n")
            elif s and not s.startswith("Category") and not s.startswith("These 100"):
                # keep descriptive intro lines if any
                pass

        with open(a_file_path, "w", encoding="utf-8") as af:
            af.write("".join(a_content))
            
        generated_files.append((phase, f, file_questions, os.path.getsize(a_file_path)))
        total_questions += file_questions

print(f"Generated {len(generated_files)} files across {len(phases)} phases with {total_questions} question templates.")

# Generate Master README for answers/
readme_path = os.path.join(a_root, "README.md")
readme_lines = [
    "# MySQL Technical Interview Preparation: Master Answers Suite (Version 2)\n\n",
    "> **Companion Questions Directory**: [mysql/questions/2/questions/](file:///d:/Data/Github/course/mysql/questions/2/questions/)  \n",
    "> **Database Environment**: MySQL 8.4 LTS (`course_db`)  \n",
    "> **Target Level**: Junior (L3) to Senior (L5) Database Engineers & Backend Developers  \n\n",
    "---\n\n",
    "## Directory Architecture & Master Index\n\n",
    "```rust\n",
    "d:\\Data\\Github\\course\\mysql\\questions\\2\\\n",
    "├── questions/                   # 100-Question Banks per Topic (36 Files)\n",
    "└── answers/                     # Direct Answers & Explanations per Topic (36 Files)\n",
    "```\n\n",
    "| Phase | Topic # & Title | Questions Source | Answers File | Total Questions |\n",
    "| :--- | :--- | :--- | :--- | :--- |\n"
]

for phase, f, q_count, sz in generated_files:
    q_link = f"[{f}](file:///d:/Data/Github/course/mysql/questions/2/questions/{phase}/{f})"
    a_link = f"[{f}](file:///d:/Data/Github/course/mysql/questions/2/answers/{phase}/{f})"
    readme_lines.append(f"| {phase} | {f[:-3]} | {q_link} | {a_link} | {q_count} |\n")

with open(readme_path, "w", encoding="utf-8") as rmf:
    rmf.write("".join(readme_lines))

print(f"Master README created at {readme_path}")
