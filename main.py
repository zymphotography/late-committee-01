line = "I'll be ten minutes late. Google Maps said 12 minutes, and I made the mistake of believing in us both."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
