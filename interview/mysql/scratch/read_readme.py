with open(r"d:\Data\Github\course\mysql\questions\2\answers\README.md", "r", encoding="utf-8") as f:
    text = f.read()

print("README length:", len(text))
print("First 1000 chars:\n", text[:1000])
print("\nLast 1000 chars:\n", text[-1000:])
