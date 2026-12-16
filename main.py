line = "Sorry, running 10 minutes behind — I left on time, but traffic and one very confident wrong turn formed a committee and outvoted me."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
