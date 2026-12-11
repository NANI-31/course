with open(r"d:\Data\Github\course\mysql\tasks.md", "r", encoding="utf-8") as f:
    lines = [f.readline() for _ in range(80)]
print("".join(lines))
